# lightbyte/z-image-turbo-litert-int4

## Resumen

Z-Image Turbo LiteRT INT4 es una version cuantizada a 4 bits del modelo de generacion de imagenes Z-Image Turbo (Tongyi-MAI), empaquetada en formato LiteRT/TFLite para ejecucion on-device en Android y CPU. El repositorio, mantenido por el usuario lightbyte, incluye el transformer de imagenes, el codificador de texto Qwen3 4B, el tokenizador y el decoder/encoder TAEF1 en un total de 5,4 GB de ficheros, lo que permite generar imagenes de 320 px en un telefono sin GPU ni PyTorch.

La relevancia de esta ficha radica en que demuestra una via practica de despliegue de difusion de texto a imagen en hardware movil: cuantizacion GPTQ a 4 bits aplicada con datos de calibracion reales, un pipeline de 4 pasos y un decoder ligero (TAEF1) que reduce el coste de decodificacion. Segun la model card, en un Pixel 11 con 4 hilos de CPU la lectura del prompt tarda 2,7 s y cada paso 6,6 s a 320 px.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion texto-a-imagen (transformer de imagenes) con codificador de texto Qwen3 4B y decoder/encoder TAEF1 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (prompts de hasta ~150 tokens, ~110 palabras) |
| Tipos de cuantizacion | INT4 con GPTQ (calibrado con entradas grabadas); el codificador de texto usa tabla de embeddings en int8 (`embed_i8.bin`) |
| Idiomas soportados | en (ingles); prompts en chino no probados |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT / TFLite (ficheros `te0`-`te3`, `words`, `text2`, `cond`, `x0`, `s0`-`s5`, `final`, `dec`, `enc`) |

## Arquitectura y entrenamiento

El modelo es una version cuantizada del Z-Image Turbo original de Alibaba Tongyi Lab, que combina un transformer de difusion para imagenes con un codificador de texto Qwen3 4B y un autoencoder ligero TAEF1 (MIT, de Ollin Boer Bohan) para codificar y decodificar imagenes. El pipeline completo se divide en ficheros LiteRT separados: tokenizador y tabla de palabras, codificador de texto (160 tokens), transformer de imagenes a 320 px con sus pasos `s0` a `s5`, y decoder/encoder de imagen.

La cuantizacion se realizo redondeando los pesos a 4 bits mediante GPTQ contra entradas grabadas. Segun el autor, el redondeo ingenuo a 4 bits producia imagenes con bandas y artefactos, mientras que con GPTQ las imagenes a 3 o 4 pasos eran comparables a la version de 8 bits con la mitad del tamano. No se detallan el numero de tokens de entrenamiento ni la composicion del dataset original, ya que esta ficha describe una cuantizacion, no un entrenamiento nuevo.

## Capacidades

- Generacion de imagenes texto-a-imagen cuadradas de 320 px.
- Inferencia en 3 o 4 pasos de difusion (modelo "turbo" de pocos pasos).
- Ejecucion on-device en CPU de telefono Android mediante LiteRT/TFLite, sin GPU ni PyTorch.
- Codificador de texto integrado (Qwen3 4B) con tokenizador propio.
- Prompts en ingles de hasta ~150 tokens (~110 palabras).
- No se documenta soporte de tool calling, agentes, vision de entrada, audio ni modo de razonamiento.

## Casos de uso

- Generacion de imagenes en aplicaciones Android sin conexion: el modelo corre en CPU con LiteRT, por lo que puede integrarse en una app movil para crear ilustraciones o avatares localmente sin enviar prompts a la nube.
- Prototipado rapido en escritorio: con `run.py` y `ai-edge-litert` se puede generar una imagen de 4 pasos en unos 20 s en un Core i7-14700KF, util para validar prompts antes de pasar a un modelo mayor.
- Filtros y fondos generativos en apps de edicion: imagenes de 320 px ampliables con un upscaler, adecuadas para fondos, miniaturas o placeholders en interfaces.
- Educacion y demos de IA on-device: sirve como referencia de pipeline LiteRT (orden de las partes, entradas y esquema de ruido en ~110 lineas) para ensenar despliegue de difusion en movil.
- Generacion de ilustraciones estilizadas (anime, oleo, acuarela, fotografia): los prompts de ejemplo de la model card cubren estos estilos y el autor indica que el redondeo se ajusto con prompts de ilustracion en ingles.
- Privacidad por diseno: al ejecutarse localmente, los prompts no salen del dispositivo, lo que encaja en escenarios con datos sensibles o sin conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que la calidad se juzgo a ojo, no con una metrica. Si se documentan tiempos de ejecucion:

| Dispositivo | Lectura del prompt | Un paso a 320 px | Notas |
|---|---|---|---|
| Pixel 11, 4 hilos de CPU | 2,7 s | 6,6 s | Medido en app Android; el decoder tarda ~1,5 s adicionales |
| Core i7-14700KF, 8 hilos | 3 s | 3 s | `run.py`; ~20 s por imagen de 4 pasos con carga incluida |

## Requisitos de hardware

- Almacenamiento: 5,4 GB de ficheros LiteRT (descarga inicial).
- VRAM: no requiere GPU; la inferencia es sobre CPU.
- GPU recomendadas: no aplica; el diseno es para CPU de movil y escritorio.
- Cabe en hardware consumer: si, en telefonos Android (probado en Pixel 11 con 4 hilos) y en CPUs de escritorio (Core i7-14700KF con 8 hilos).
- Opciones de despliegue: LiteRT (`ai-edge-litert`) con el script `run.py` de referencia; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~6,6 s por paso a 320 px en Pixel 11 (4 hilos) y ~3 s por paso en Core i7-14700KF (8 hilos); ~20 s por imagen de 4 pasos en escritorio con carga incluida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Z-Image Turbo LiteRT INT4 (este) | no disponible | 320 px, prompts ~150 tokens | 3-4 pasos; ~20 s/imagen en i7-14700KF | Apache 2.0 | Hugging Face (LiteRT/TFLite) |
| Tongyi-MAI/Z-Image-Turbo (original) | no disponible | no disponible en esta ficha | referencia de calidad del cuantizado | Apache 2.0 | Hugging Face |
| TAEF1 (decoder/encoder) | no disponible | no disponible | componente de decodificacion | MIT | Hugging Face (madebyollin/taef1) |

No se dispone de datos suficientes para comparar con otros modelos de difusion on-device (por ejemplo, variantes LiteRT de Stable Diffusion) en parametros, contexto o benchmarks.

## Limitaciones y advertencias

- Resolucion fija de 320 px cuadrados; para mayor tamano hay que aplicar un upscaler externo.
- Prompts limitados a ~150 tokens (~110 palabras).
- El ajuste de cuantizacion se hizo principalmente con prompts de ilustracion en ingles; los prompts en chino no se probaron.
- La calidad se evaluo visualmente, sin benchmark objetivo.
- Riesgo de alucinacion y artefactos visuales propio de modelos de difusion cuantizados a 4 bits; el autor reporta que el redondeo ingenuo producia imagenes con bandas, mitigado con GPTQ.
- Es una version no oficial, modificada, no revisada ni respaldada por Alibaba Tongyi Lab, Alibaba Cloud ni Ollin Boer Bohan.
- Licencia Apache 2.0 para el conjunto, con componentes bajo MIT (TAEF1); revisar `NOTICE.txt` para atribuciones.
- No se documentan sesgos especificos ni restricciones de uso comercial adicionales a la licencia Apache 2.0.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lightbyte/z-image-turbo-litert-int4
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- TAEF1: https://huggingface.co/madebyollin/taef1
- Organizacion Tongyi-MAI: https://huggingface.co/Tongyi-MAI
- Script de referencia: https://huggingface.co/lightbyte/z-image-turbo-litert-int4/resolve/main/run.py
