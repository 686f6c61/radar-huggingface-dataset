# mikelmh025/DuelGAN

## Resumen

DuelGAN es una implementacion en PyTorch de la tecnica DuelGAN publicada en ECCV 2022, que estabiliza el entrenamiento de GAN mediante un "duelo" entre dos discriminadores con objetivos duros o suaves e intercambio de logits auxiliares acotados. Este repositorio de Hugging Face, publicado por el usuario mikelmh025, contiene 18 generadores incondicionales de imagenes de baja resolucion (32 x 32) entrenados desde cero durante 250 epocas sobre STL-10 (5.000 imagenes etiquetadas redimensionadas a 32 x 32) y CIFAR-10.

El modelo resuelve un problema concreto de investigacion: disponer de checkpoints reproducibles (tres semillas por configuracion) para estudiar el entrenamiento de GAN y sus modos de fallo, sin necesidad de reentrenar. Cada checkpoint incorpora los pesos EMA finales del generador en formato SafeTensors, con un latente de 100 dimensiones muestreado uniformemente en [-1, 1] que produce tensores de forma (N, 3, 32, 32).

Es relevante ahora como material docente y de replicacion: el autor no incluye los checkpoints originales del paper ni pesos del discriminador, y el repositorio (0,2 GB) se publico el 22 de diciembre de 2026. No es un modelo de produccion, sino un banco de pruebas para analizar estabilidad de GAN y politicas de aumento de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GAN convolucional (generador Deep32 para STL-10; generador convolucional para CIFAR-10) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (generacion de imagenes a partir de latente de 100 dimensiones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de generacion de imagenes) |
| Licencia | no disponible (la model card indica que no se asigna licencia nueva) |
| Formato de pesos | SafeTensors (exportacion desde PyTorch) |
| Resolucion de salida | 32 x 32 RGB |
| Dimension del latente | 100 (uniforme en [-1, 1]) |
| Version | v1.0.0 |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

DuelGAN emplea dos discriminadores que intercambian objetivos duros o suaves durante el entrenamiento, con logits auxiliares acotados y promediado exacto de pares por minibatch. El repositorio incluye 18 checkpoints que combinan 6 configuraciones de modelo (`stl10-soft`, `stl10-hard`, `stl10-soft-independent`, `stl10-soft-shared`, `cifar10-soft`, `cifar10-hard`) con 3 semillas de entrenamiento (0, 1 y 2), nombrados como `<model>-<seed>.safetensors`.

Los modelos de STL-10 usan el generador Deep32 entrenado sobre las 5.000 imagenes etiquetadas del split de entrenamiento, redimensionadas a 32 x 32; CIFAR-10 usa un generador convolucional sobre su split de entrenamiento. El entrenamiento ignora las etiquetas de clase (generacion incondicional) y dura 250 epocas. Las variantes "independent" y "shared" aplican politicas adicionales de vistas con traslaciones diferenciables y jitter fotometrico. El estudio de aumento incluye un control sin duelo que obtuvo 51,58 con vistas compartidas.

## Capacidades

- Generacion incondicional de imagenes RGB de 32 x 32 a partir de ruido latente de 100 dimensiones.
- Muestreo por lotes: produce tensores (N, 3, 32, 32) para N imagenes simultaneas.
- Ejecucion en CPU o GPU via PyTorch, con script de muestreo que descarga, verifica SHA-256 y guarda una rejilla de 64 imagenes.
- Reproduccion controlada mediante semilla de entrenamiento (0, 1, 2) y semilla de ruido.
- No soporta tool calling, agentes, razonamiento multi-paso, vision de entrada ni audio.

## Casos de uso

- Estudio de estabilidad de GAN: usar los pares `stl10-soft`/`stl10-hard` y `cifar10-soft`/`cifar10-hard` para comparar objetivos duros frente a suaves con el mismo protocolo y semillas.
- Investigacion de politicas de aumento de datos: las variantes `-independent` y `-shared` permiten analizar el efecto de traslaciones diferenciables y jitter fotometrico sobre FID.
- Reproducibilidad academica: los manifiestos `generators.csv` con hashes de los ficheros originales y exponer el FID por semilla facilitan auditar experimentos.
- Docencia en vision por computador: el muestreo en CPU con un unico script permite mostrar generacion de imagenes en un aula sin GPU.
- Generacion de conjuntos sinteticos de baja resolucion: util para prototipar clasificadores de 32 x 32 o pipelines de preprocesado antes de pasar a modelos de mayor calidad.
- Analisis de modos de fallo: las imagenes borrosas o repetitivas documentadas sirven como referencia negativa en estudios sobre colapso de modo.
- Comparacion metodologica: contrastar con el control sin duelo (FID 51,58 con vistas compartidas) para medir la contribucion real del esquema DuelGAN.

## Benchmarks y rendimiento

La model card publica FID-5k (media ± desviacion estandar muestral sobre 3 semillas), comparando 5.000 imagenes generadas con 5.000 imagenes de entrenamiento. Los resultados no son directamente comparables con los del paper ECCV, que empleo otro protocolo.

| Modelo | Vistas de entrenamiento | FID-5k medio ± SD |
|---|---|---:|
| `stl10-soft` | Baseline | 56,60 ± 1,38 |
| `stl10-hard` | Baseline | 57,30 ± 1,62 |
| `stl10-soft-independent` | Independent | 52,25 ± 1,44 |
| `stl10-soft-shared` | Shared | 52,75 ± 2,13 |
| `cifar10-soft` | Baseline | 66,28 ± 1,62 |
| `cifar10-hard` | Baseline | 66,17 ± 1,79 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa 0,2 GB, por lo que un unico generador de 32 x 32 cabe con holgura en cualquier GPU de consumo.
- GPU recomendadas: no hay requisitos especificos; el autor documenta un flujo de muestreo en CPU. Cualquier GPU NVIDIA con PyTorch (por ejemplo RTX 3060 o superior) acelera el muestreo sin necesidad de VRAM elevada.
- Cabe en GPU de consumo: si, en practicamente todas las GPU actuales, y tambien en CPU.
- Opciones de despliegue: PyTorch con el script `python -m modern.pretrained` del repositorio; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un GAN.
- Latencia y throughput estimados: no disponibles. El script de referencia genera una rejilla de 64 imagenes en una sola ejecucion.

## Comparativa con modelos similares

| Modelo | Tipo | Resolucion | Parametros | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| DuelGAN (este repositorio) | GAN incondicional, 2 discriminadores | 32 x 32 | no disponible | no disponible | 18 checkpoints SafeTensors |
| DuelGAN original (ECCV 2022) | GAN incondicional | no disponible en la informacion | no disponible | no disponible | Checkpoints originales no incluidos |
| Control sin duelo (vistas compartidas) | GAN incondicional | no disponible en la informacion | no disponible | no disponible | Referencia de FID (51,58) en el estudio de aumento |

No se dispone de datos de otros GAN comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; los modelos entrenan sobre STL-10 y CIFAR-10, cuyas distribuciones condicionan las imagenes generadas.
- Riesgo de alucinacion: no aplica en el sentido de texto; en su lugar, los autores advierten de imagenes borrosas o repetitivas (colapso de modo).
- Limitaciones de contexto o idioma: no aplica; es un modelo de generacion de imagenes sin entrada textual.
- Restricciones de licencia: la model card indica que no se asigna licencia nueva; el uso comercial queda sin definir y debe consultarse con los autores del paper y del codigo original.
- FID: los valores solo son comparables dentro del mismo conjunto de datos y protocolo; el paper ECCV uso otro protocolo y tres semillas dejan una incertidumbre sustancial.
- Contenido del release: solo pesos del generador (EMA finales); no hay estado del optimizador, datos de entrenamiento, pesos del discriminador ni checkpoints originales del paper.
- Uso previsto: investigacion del entrenamiento de GAN y sus modos de fallo, no generacion de imagenes en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/mikelmh025/DuelGAN
- Paper (ECCV 2022): https://arxiv.org/abs/2101.07524
- Repositorio GitHub: https://github.com/mikelmh025/DuelGAN
- Release v1.0.0: https://github.com/mikelmh025/DuelGAN/releases/tag/v1.0.0
- Pagina del proyecto y comparador interactivo: https://mikelmh025.github.io/Minghao-web-page/labs/duelgan/
- Manifiesto de checkpoints (generators.csv): https://huggingface.co/mikelmh025/DuelGAN/blob/main/generators.csv
- Estudio de aumento de datos: https://github.com/mikelmh025/DuelGAN/blob/v1.0.0/modern/studies/README.md#independent-versus-shared-views
