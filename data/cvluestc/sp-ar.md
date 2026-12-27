# CVLUESTC/SP-AR

## Resumen

SP-AR (Learning Spatial-Pyramid Visual Representations for Autoregressive Image Generation) es un modelo de generacion de imagenes autoregresiva y condicional por clase, desarrollado por el grupo CVL de la Universidad de Ciencia y Tecnologia Electronica (UESTC) y presentado en ICLR 2027. Genera una imagen de 256x256 o 512x512 a partir de un identificador de clase de ImageNet-1K: primero muestrea 16 tokens globales uno a uno y despues predice en paralelo todos los tokens de cada nivel mas fino de la piramide espacial, lo que reduce la generacion a 19 rondas de muestreo a 256x256 y 20 rondas a 512x512.

El modelo se distribuye en tres variantes (SP-AR-B-256, SP-AR-L-256 y SP-AR-B-512) con checkpoints de pesos EMA separados para encoder/vector quantizer, decoder y generador autoregresivo. Su relevancia radica en que combina representaciones en piramide espacial con generacion autoregresiva por niveles, logrando FID de generacion de 1.21 en ImageNet 256x256 con CFG (variante L), una cifra competitiva frente a modelos de difusion y otros autoregresivos de la misma categoria.

El repo ocupa 8.0 GB e incluye los tres checkpoints, recursos de entrenamiento y evaluacion, y listas de checksums SHA-256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoregresiva con representaciones en piramide espacial (global tokens secuenciales + niveles finos en paralelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (240 tokens en variantes 256, 496 tokens en SP-AR-B-512) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de generacion de imagenes, no de texto) |
| Licencia | Codigo Apache 2.0; licencia de pesos no disponible explicitamente |
| Formato de pesos | safetensors (EMA: encoder_ema, decoder_ema, generator_ema) |

## Arquitectura y entrenamiento

SP-AR emplea un esquema autoregresivo sobre representaciones visuales en piramide espacial. En lugar de generar todos los tokens de una imagen de forma secuencial, el modelo muestrea primero 16 tokens globales uno a uno y, a continuacion, predice en paralelo todos los tokens de cada nivel mas fino de la piramide. Este diseno reduce el numero de rondas de muestreo a 19 en 256x256 y 20 en 512x512. El pipeline consta de tres componentes: un encoder con vector quantizer, un decoder que reconstruye imagenes a partir de tokens y un generador autoregresivo entrenado tras una fase FDPT.

El entrenamiento se realiza sobre ILSVRC/imagenet-1k de forma condicional por clase. El modelo soporta classifier-free guidance (CFG) y, en SP-AR-B-512, tambien internal guidance mediante el parametro `ar_aux_sampling_weight` (peso 2.0 sin CFG y 1.6 con CFG). No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF/DPO (no aplicables a un generador de imagenes). Los checkpoints publicados son pesos EMA.

## Capacidades

- Generacion de imagenes condicional por clase a partir de un class ID de ImageNet-1K.
- Generacion a dos resoluciones: 256x256 (variantes B y L) y 512x512 (variante B).
- Muestreo autoregresivo jerarquico con 19 rondas (256x256) y 20 rondas (512x512).
- Soporte de classifier-free guidance con escalas recomendadas de 1.5 (256x256) y 1.6 (512x512).
- Internal guidance en SP-AR-B-512 mediante `ar_aux_sampling_weight`.
- Reconstruccion de imagenes a partir de tokens mediante el decoder (evaluable con rFID).
- Generacion de rejillas de muestras por clase (demo de 16 imagenes por class ID).

## Casos de uso

- Evaluacion comparativa de generacion condicional en ImageNet: el modelo permite reproducir gFID, rFID e IS con y sin CFG usando los comandos de generacion y scoring del repositorio, util para benchmarking academico frente a modelos de difusion y autoregresivos.
- Investigacion en representaciones en piramide espacial: el diseno jerarquico (tokens globales secuenciales + niveles finos en paralelo) sirve como base para estudiar trade-offs entre rondas de muestreo y calidad de imagen.
- Reconstruccion y analisis de tokens visuales: el encoder/vector quantizer y el decoder permiten tokenizar imagenes de ImageNet y medir rFID, util en estudios de compresion y cuantizacion visual.
- Generacion de datasets sinteticos etiquetados: al condicionar por class ID, se pueden generar imagenes etiquetadas por clase para aumentar datos de entrenamiento o validacion en tareas de clasificacion.
- Demo y visualizacion de rejillas por clase: la demo con 16 muestras por clase (por ejemplo, class ID 980) permite inspeccionar cualitativamente la diversidad y fidelidad del modelo con solo tres archivos safetensors y una GPU CUDA.
- Reproducibilidad de resultados de paper: los checksums SHA-256 y los recursos de evaluacion publicados facilitan la replicacion de las cifras de ICLR 2027 en entornos de investigacion.

## Benchmarks y rendimiento

Resultados reportados en el paper (ImageNet-1K). Menor FID y mayor IS son mejores.

| Checkpoint | Tokens | rFID ↓ | gFID / IS sin CFG | gFID / IS con CFG | Escala CFG |
|---|---:|---:|---:|---:|---:|
| SP-AR-B-256 | 240 | 1.58 | 2.78 / 178.2 | 1.59 / 254.4 | 1.5 |
| SP-AR-L-256 | 240 | 1.34 | 1.96 / 232.9 | 1.21 / 283.1 | 1.5 |
| SP-AR-B-512 | 496 | 2.46 | 3.10 / 165.9 | 1.71 / 258.2 | 1.6 |

SP-AR-B-512 usa ademas internal guidance (`ar_aux_sampling_weight`) con peso 2.0 sin CFG y 1.6 con CFG.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 8.0 GB e incluye tres checkpoints, por lo que la demo con SP-AR-B-256 (tres archivos safetensors) es la opcion mas ligera.
- GPU recomendadas: no disponible; la demo requiere una GPU CUDA (`GPU_IDS=0`).
- Cabe en GPU consumer: no disponible; no se especifica VRAM minima ni modelos de GPU soportados.
- Opciones de despliegue: scripts del repositorio oficial (`runs/ar_gen.sh`) con configuracion `configs/experiments/SPAR-B-256.yaml`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible; solo se conocen el numero de rondas de muestreo (19 a 256x256, 20 a 512x512).

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas directas con otros modelos de generacion autoregresiva de imagenes. Los unicos puntos de referencia son las tres variantes del propio SP-AR:

| Modelo | Tokens | rFID ↓ | gFID con CFG ↓ | IS con CFG ↑ | Resolucion |
|---|---:|---:|---:|---:|---|
| SP-AR-B-256 | 240 | 1.58 | 1.59 | 254.4 | 256x256 |
| SP-AR-L-256 | 240 | 1.34 | 1.21 | 283.1 | 256x256 |
| SP-AR-B-512 | 496 | 2.46 | 1.71 | 258.2 | 512x512 |

## Limitaciones y advertencias

- Modelo condicional por clase de ImageNet-1K: no acepta prompts de texto ni imagenes de referencia; solo class IDs del dataset.
- No es un modelo de lenguaje: no tiene capacidades de texto, codigo, tool calling ni agentes.
- La licencia de los pesos no esta indicada explicitamente en la informacion disponible; el codigo es Apache 2.0 salvo excepciones, con avisos de terceros y fuentes de recursos que deben revisarse antes de uso comercial.
- Riesgo de sobreajuste al dominio ImageNet: el rendimiento fuera de las 1.000 clases de ILSVRC/imagenet-1k no esta evaluado.
- La evaluacion de reconstruccion (rFID) requiere las imagenes de validacion de ImageNet-1K, y el entrenamiento conjunto y la reconstruccion requieren descargar el backbone VGG16 de PyTorch por separado.
- No se dispone de informacion sobre sesgos, tasas de alucinacion visual ni comportamiento fuera de distribucion.
- El modelo se publica como investigacion (ICLR 2027); no hay evidencia de despliegue en produccion ni soporte de cuantizacion para reducir VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/CVLUESTC/SP-AR
- arXiv: https://arxiv.org/abs/2612.30465
- OpenReview: https://openreview.net/forum?id=o6IsUtKlgQ
- Project page: https://nuanbaobao.github.io/SP-AR/
- Codigo y entrenamiento: https://github.com/CVL-UESTC/SP-AR
- Licencia del codigo: https://github.com/CVL-UESTC/SP-AR/blob/main/LICENSE
- Avisos de terceros: https://github.com/CVL-UESTC/SP-AR/blob/main/THIRD_PARTY_NOTICES.md
- Fuentes y licencias de recursos: https://huggingface.co/CVLUESTC/SP-AR/blob/main/resources/SOURCES.md
