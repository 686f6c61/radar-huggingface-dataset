# AmanT08/sd15-lcm-local

## Resumen

`AmanT08/sd15-lcm-local` es un repositorio de redistribucion que empaqueta Stable Diffusion v1.5 en formato q8_0 GGUF junto con el adaptador LCM-LoRA para SD 1.5, con el objetivo de facilitar la generacion de imagenes local y offline mediante `stable-diffusion.cpp`. No se trata de un modelo entrenado desde cero por el autor, sino de una conversion de pesos y una agregacion de artefactos ya existentes: el checkpoint base de RunwayML y Stability AI y el LoRA de consistencia latente de `latent-consistency`.

El interes practico del paquete es la combinacion de dos piezas: la cuantizacion q8_0 reduce el peso del UNet y del VAE para su uso en CPU o GPUs con poca VRAM, mientras que LCM-LoRA permite muestrear en muy pocos pasos (tipicamente entre 4 y 8) en lugar de los 20-50 habituales de un sampler clasico. El resultado es un pipeline de difusion ligero, adecuado para prototipado rapido y entornos sin conexion.

El modelo cuenta con 1.066.247.386 parametros (dato de los safetensors del repo) y un tamano de repositorio de 3,4 GB. La licencia es CreativeML OpenRAIL-M, con la restriccion adicional de que el LoRA se distribuye bajo OpenRAIL++. No hay pipeline declarado ni idiomas especificados, ya que se trata de un modelo texto-a-imagen y no de un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusion latente (Stable Diffusion v1.5) con text encoder CLIP y VAE; adaptador LCM-LoRA de consistencia latente |
| Parametros totales | 1.066.247.386 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; el prompt se trunca a 77 tokens en CLIP) |
| Tipos de cuantizacion | q8_0 GGUF (UNet/VAE); LoRA en safetensors sin cuantizar |
| Idiomas soportados | no disponibles (prompts en ingles recomendado por el modelo base) |
| Licencia | creativeml-openrail-m (modelo base); LCM-LoRA bajo OpenRAIL++ |
| Formato de pesos | GGUF (q8_0) y safetensors |

## Arquitectura y entrenamiento

El modelo base es Stable Diffusion v1.5, un modelo de difusion latente compuesto por un autoencoder VAE, un text encoder CLIP ViT-L/14 y un UNet con bloques de atencion cruzada que recibe la condicion textual. La generacion se realiza en el espacio latente del VAE (resolucion 64x64 para salidas de 512x512), lo que reduce el coste computacional frente a la difusion en pixeles. El checkpoint original fue entrenado por RunwayML y Stability AI sobre un subconjunto filtrado de LAION-5B; el repositorio no aporta detalles adicionales sobre el dataset ni sobre el proceso de entrenamiento.

LCM-LoRA es un adaptador de bajo rango entrenado con destilacion de consistencia latente sobre SD 1.5, que aproxima el flujo de difusion para permitir muestreo en muy pocos pasos. El autor del repositorio no ha reentrenado ni ajustado estos pesos: se limita a convertir el UNet y el VAE a GGUF q8_0 para `stable-diffusion.cpp` y a redistribuir el LoRA sin cambios. No consta informacion sobre RLHF, DPO ni otras tecnicas de alineacion, algo esperable en un modelo de difusion de esta generacion.

## Capacidades

- Generacion de imagenes texto-a-imagen a 512x512 con el checkpoint SD 1.5.
- Muestreo acelerado en 4-8 pasos gracias a LCM-LoRA, con un sampler compatible con consistencia latente.
- Ejecucion local y offline mediante `stable-diffusion.cpp` con pesos GGUF.
- Control de la generacion mediante prompt positivo y negativo, CFG scale y semilla.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, vision de entrada ni audio.
- Capacidades multilingues limitadas al tokenizador CLIP del modelo base, con rendimiento claramente superior en ingles.

## Casos de uso

- Prototipado rapido de conceptos visuales: con 4-8 pasos por imagen y pesos q8_0, se pueden iterar decenas de variaciones en minutos sobre una GPU de gama media o incluso CPU, lo que agiliza la exploracion de ideas antes de pasar a un modelo de mayor calidad.
- Generacion de imagenes en entornos sin conexion: el paquete GGUF y el LoRA caben en un directorio de pocos GB y se ejecutan con `stable-diffusion.cpp`, lo que permite desplegarlo en equipos aislados, laboratorios o portatiles sin acceso a internet.
- Ilustracion de documentacion tecnica y material interno: para diagramas conceptuales, placeholders o imagenes de apoyo en manuales donde no se requiere fotorrealismo y prima la disponibilidad local.
- Educacion y experimentacion con difusion latente: el repositorio permite estudiar el efecto de LCM-LoRA frente a samplers clasicos con el mismo checkpoint, comparando calidad y numero de pasos en un entorno reproducible.
- Creacion de assets para videojuegos o prototipos: generacion de texturas, iconos o bocetos a 512x512 que luego se retocan manualmente, aprovechando la baja latencia del muestreo LCM.
- Pruebas de pipelines de inferencia: util como caso de prueba para integrar `stable-diffusion.cpp` en herramientas propias, medir throughput en distintos hardware o validar la carga de GGUF y LoRA en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB con los pesos q8_0 en `stable-diffusion.cpp`, dependiendo del backend y de la resolucion de salida.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060); en gamas altas (RTX 4090, A100, H100) el modelo queda limitado por latencia de kernel mas que por memoria.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU dedicada moderna; tambien puede ejecutarse en CPU, aunque con mayor latencia por imagen.
- Opciones de despliegue: `stable-diffusion.cpp` es el backend previsto por el autor para los GGUF; alternativas como ComfyUI o A1111 requeririan convertir los pesos o cargar el checkpoint original en safetensors junto con el LoRA.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; con LCM-LoRA se espera un coste proporcional a 4-8 pasos de UNet en lugar de 20-50, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Muestreo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sd15-lcm-local (este repo) | 1.066 M | 512x512 | 4-8 pasos (LCM-LoRA) | CreativeML OpenRAIL-M + OpenRAIL++ | GGUF q8_0 + LoRA safetensors |
| Stable Diffusion v1.5 original | 983 M (UNet+VAE+CLIP) | 512x512 | 20-50 pasos | CreativeML OpenRAIL-M | safetensors / ckpt |
| SDXL | ~2.600 M (UNet) + refiner | 1024x1024 | 20-30 pasos | CreativeML OpenRAIL++-M | safetensors |
| SD 1.5 + LCM-LoRA (referencia) | 983 M + LoRA | 512x512 | 4-8 pasos | CreativeML OpenRAIL-M + OpenRAIL++ | safetensors |

La comparativa se limita a modelos de difusion de la misma familia; no se dispone de datos de benchmarks que permitan comparar calidad objetiva entre ellos en este repositorio.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos de LAION-5B y del checkpoint SD 1.5, con posibles sesgos de genero, etnia y representacion en las imagenes generadas.
- Riesgo de alucinacion visual: el modelo puede generar anatomias incorrectas, texto ilegible y detalles incoherentes, especialmente con prompts complejos o poco frecuentes.
- Limitaciones de contexto e idioma: el prompt se trunca a 77 tokens de CLIP y el rendimiento es notablemente peor en idiomas distintos del ingles.
- Restricciones de licencia: CreativeML OpenRAIL-M impone restricciones de uso (prohibicion de usos daninos y de ciertas aplicaciones descritas en la licencia); el LoRA anade OpenRAIL++. Es necesario revisar ambas antes de un uso comercial.
- Calidad limitada frente a modelos actuales: SD 1.5 a 512x512 queda por debajo de SDXL y de modelos de difusion mas recientes en fidelidad y seguimiento de prompt.
- Repositorio de terceros: se trata de una conversion no oficial; no hay garantia de mantenimiento, de pipeline declarado ni de soporte por parte de Stability AI o RunwayML.
- Uso en produccion: al no haber benchmarks ni metricas de latencia publicadas, conviene medir el rendimiento en el hardware objetivo antes de desplegarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AmanT08/sd15-lcm-local
- Modelo base Stable Diffusion v1.5: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- LCM-LoRA para SD 1.5: https://huggingface.co/latent-consistency/lcm-lora-sdv1-5
- Licencia CreativeML OpenRAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
- `stable-diffusion.cpp` (backend previsto para los GGUF): no disponible en la informacion proporcionada
