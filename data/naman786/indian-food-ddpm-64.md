# naman786/indian-food-ddpm-64

## Resumen

`indian-food-ddpm-64` es un modelo de difusion condicional por clase de pequeno tamano (20,77 millones de parametros) desarrollado por el usuario naman786. Implementa un UNet2DModel de la libreria diffusers entrenado desde cero para generar imagenes de 64x64 pixeles de 15 platos de comida india, desde biryani hasta vadapav. El modelo se presenta explicitamente como un experimento didactico y no como una herramienta de produccion.

El modelo resuelve un problema acotado: demostrar que es posible entrenar un DDPM funcional desde cero en hardware de consumo (una unica GPU T4 gratuita de Kaggle) en aproximadamente 35 minutos. No compite con modelos generativos de proposito general ni con sistemas texto-a-imagen; su valor esta en servir como referencia reproducible para quienes quieren entender el ciclo completo de entrenamiento de un modelo de difusion condicional.

Es relevante ahora por su caracter de ejemplo minimo y verificable: arquitectura conocida (UNet2DModel), dataset publico (CC0), hiperparametros documentados y pesos en formato safetensors con licencia MIT. Su utilidad practica se limita a experimentacion, docencia y pruebas de pipelines de difusion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet2DModel (difusion DDPM), canales 64/128/192/256, atencion en los dos bloques mas profundos, class embedding de 16 slots |
| Parametros totales | 20.766.019 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; admite fp16 por autocast) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

El modelo es un UNet2DModel de diffusers con cuatro niveles de canales (64, 128, 192 y 256) y mecanismos de atencion en los dos bloques mas profundos. La condicionamiento por clase se implementa mediante un embedding de 16 slots, donde los 15 primeros corresponden a las clases de plato y el ultimo es la etiqueta "sin clase" empleada para classifier-free guidance. El schedule de ruido es DDPM con 1000 pasos de entrenamiento, `squaredcos_cap_v2` y prediccion de epsilon.

El entrenamiento se realizo sobre el dataset `shardulkamde/indian-foods-dataset` (CC0 1.0), con 4.770 fotos de 300x300 repartidas en 15 clases; se usaron tanto el split de train como el de test. Se aplico augmentacion de flip horizontal aleatorio y un 10% de label dropout para habilitar classifier-free guidance. El optimizador fue AdamW con learning rate 3e-4, batch de 64, autocast fp16 y EMA de pesos (los pesos publicados son los de EMA). El entrenamiento completo consistio en 59 epocas (4.366 pasos) con una perdida final de batch de 0,058, ejecutado en una unica T4 de Kaggle durante unos 35 minutos.

## Capacidades

- Generacion de imagenes incondicionales y condicionales por clase de 64x64 pixeles.
- Clasificacion implicita de 15 clases de comida india: biryani, cholebhature, dabeli, dal, dhokla, dosa, jalebi, kathiroll, kofta, naan, pakora, paneer, panipuri, pavbhaji y vadapav.
- Soporte de classifier-free guidance mediante la etiqueta "sin clase" (indice 15).
- Muestreo con DDIMScheduler (el autor usa 100 pasos en el ejemplo de uso).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision, audio ni ninguna capacidad multimodal mas alla de la generacion de imagen.

## Casos de uso

- Docencia sobre difusion: el modelo sirve para explicar paso a paso el proceso de entrenamiento DDPM, el schedule de ruido y la condicionalidad por clase, ya que toda la configuracion esta documentada y los pesos son ligeros (0,1 GB).
- Pruebas de pipelines de diffusers: util para verificar la integracion de UNet2DModel con DDIMScheduler y la logica de classifier-free guidance en entornos de desarrollo sin necesidad de GPUs grandes.
- Experimentos de ablation: su tamano reducido permite repetir entrenamientos completos en menos de una hora por ejecucion, lo que facilita comparar schedules de ruido, tasas de aprendizaje o estrategias de augmentacion.
- Generacion de placeholders visuales: puede producir miniaturas abstractas de tematica alimentaria para maquetas de interfaces o pruebas de layout, asumiendo su baja fidelidad.
- Benchmark de infraestructura: sirve como carga de trabajo ligera para medir throughput de inferencia en distintas GPUs o configuraciones de fp16.
- Prototipado de clasificadores condicionales: el embedding de clase y el esquema de label dropout son un ejemplo reutilizable para construir modelos condicionales de mayor escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta la perdida final de entrenamiento (0,058 en el ultimo batch) y una valoracion cualitativa de la calidad: resultados borrosos y con formas poco definidas a 64x64, con variacion notable entre clases.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 para el UNet de 20,77 M de parametros; el ejemplo del autor ejecuta en una T4 con `cuda` sin restricciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; T4, RTX 2060, RTX 3060, RTX 4090, A100 o H100 son sobradamente suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: diffusers con PyTorch (via `UNet2DModel.from_pretrained`), integrable en pipelines de Hugging Face; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion de imagen).
- Latencia y throughput estimados: no disponibles de forma oficial; el autor solo indica 35 minutos de entrenamiento en una T4, sin datos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Contexto de condicionamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| indian-food-ddpm-64 | 20,77 M | 64x64 | 15 clases de comida india | MIT | Hugging Face |
| DDPM CIFAR-10 (referencia) | ~35 M | 32x32 | incondicional | variable | multiple |
| Modelos texto-a-imagen tipo SD 1.5 | ~860 M (UNet) | 512x512 | texto | CreativeML OpenRAIL-M | Hugging Face |

La comparacion con modelos de difusion de proposito general no es directa: `indian-food-ddpm-64` es un modelo de juguete especializado, sin condicionamiento textual ni resolucion utilizable en produccion. Frente a implementaciones DDPM de referencia como la de CIFAR-10, comparte espiritu didactico pero se enfoca en un dominio concreto (comida india) y en condicionamiento por clase.

## Limitaciones y advertencias

- Resolucion fija de 64x64: las imagenes son borrosas y con formas poco definidas; no es apto para uso visual realista.
- Dominio cerrado: solo genera 15 clases de platos indios; no admite prompts de texto ni categorias fuera del vocabulario.
- Calidad desigual entre clases: algunas categorias producen formas "derretidas" y desviaciones de color notables.
- Datos de entrenamiento pequenos (4.770 imagenes) y de origen web, con posible ruido de etiquetado pese a la licencia CC0 del dataset.
- Sin filtros de seguridad: el autor indica que no hay safety filtering porque el modelo solo conoce clases de comida; no obstante, no debe asumirse robustez frente a usos indebidos.
- Sin garantias de produccion: el propio autor lo describe como "a small experiment, not a production model".
- Licencia MIT permisiva para uso comercial, pero la calidad tecnica hace inviable cualquier aplicacion comercial seria.
- No soporta texto, audio ni otras modalidades; no hay informacion sobre sesgos mas alla de los del dataset de origen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naman786/indian-food-ddpm-64
- Dataset de entrenamiento: https://huggingface.co/datasets/shardulkamde/indian-foods-dataset
- Libreria diffusers: https://github.com/huggingface/diffusers
- Documentacion de UNet2DModel: https://huggingface.co/docs/diffusers/api/models/unet2d
- Documentacion de DDIMScheduler: https://huggingface.co/docs/diffusers/api/schedulers/ddim
