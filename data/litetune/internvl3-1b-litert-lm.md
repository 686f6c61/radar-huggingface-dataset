# litetune/internvl3-1b-litert-lm

## Resumen

InternVL3-1B for LiteRT-LM es una conversion cuantizada del modelo multimodal `OpenGVLab/InternVL3-1B-hf` (familia InternVL3 de OpenGVLab) empaquetada en un unico fichero `.litertlm` para ejecutarse en el runtime LiteRT-LM 0.21.0 de Google, orientado a inferencia on-device. El modelo original combina un codificador visual InternViT con un modelo de lenguaje Qwen2.5 de 1.000 millones de parametros y acepta entradas intercaladas de imagen, video y texto, devolviendo respuestas en texto.

El repositorio, publicado por litetune, no aporta pesos nuevos: ofrece el bundle `int8/model.litertlm` (962 MB) que incluye tanto el decodificador como el codificador visual, con cuantizacion dinamica de pesos a int8 y activaciones en fp32 (`dynamic_wi8_afp32`). Es relevante porque permite desplegar un modelo vision-language de 1B en CPU de dispositivos moviles (Android, iOS, web, Flutter) sin GPU ni servidor, un escenario hasta ahora reservado a modelos mucho mas pequenos.

La model card reporta que la cuantizacion no degrada de forma medible la calidad frente al original en una prueba de 500 imagenes del conjunto VizWiz validation (25,4 % frente a 24,4 % del original), aunque el autor advierte explicitamente de que ese test verifica la conversion, no el rendimiento del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: codificador visual InternViT + LLM Qwen2.5 |
| Parametros totales | 1B (modelo base InternVL3-1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Dynamic W8A32 (pesos int8, activaciones fp32) del decodificador; el bundle incluye el codificador visual |
| Idiomas soportados | no disponible |
| Licencia | Qwen LICENSE AGREEMENT (licencia `other`, `license_name: qwen`) |
| Formato de pesos | `.litertlm` (bundle LiteRT-LM, 961.662.784 bytes para `int8/`) |

## Arquitectura y entrenamiento

El modelo base InternVL3-1B empareja un backbone de vision InternViT con un modelo de lenguaje Qwen2.5 de 1B parametros en su implementacion de Transformers (`OpenGVLab/InternVL3-1B-hf`, revision `014c0583`). La entrada admite imagenes, video y texto intercalados en formato conversacional; el bundle `.litertlm` conserva la plantilla de chat y el codificador visual, de modo que el runtime puede procesar mensajes con imagen directamente.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo original a partir de la informacion proporcionada. La innovacion principal de esta publicacion no esta en el entrenamiento, sino en la cadena de conversion: litetune 0.13.1 convierte y cuantiza el checkpoint con la receta `dynamic_wi8_afp32` y `litetune verify` comprueba, antes de medir, que el fichero responde (sin respuestas vacias, repetidas ni tokens especiales) y que el runtime y el modelo original generan los mismos tokens de prompt alrededor de la imagen. La verificacion se ejecuto en el backend CPU de LiteRT-LM 0.21.0 sobre un Apple M5 Pro.

## Capacidades

- Generacion de texto a partir de imagenes y texto intercalados (image-text-to-text).
- Comprension visual y respuesta a preguntas sobre fotografias (VQA), incluyendo respuestas de una palabra o frase corta.
- Entrada intercalada de imagenes y texto en un mismo mensaje conversacional.
- Soporte declarado de video en el modelo base InternVL3 (la model card describe entrada intercalada de imagen, video y texto).
- Conversacion multi-turno mediante el objeto `conversation` de LiteRT-LM, con la plantilla de chat incluida en el bundle.
- Ejecucion en CPU de LiteRT-LM con backends separados para texto y vision (`backend` y `vision_backend`).
- No se documenta soporte de tool calling, function calling ni modo razonamiento (thinking) en la informacion disponible.

## Casos de uso

- Accesibilidad movil: una app Android o iOS puede describir fotografias en el propio dispositivo llamando al bundle int8 en CPU; el modelo devuelve respuestas cortas utiles para lectura en voz alta y no requiere enviar imagenes a un servidor.
- Asistente de camara sin conexion: la entrada imagen-texto se construye con la foto primero y la pregunta despues, como en el ejemplo de la model card, lo que encaja en apps de reconocimiento de productos, plantas o documentos en entornos sin red.
- Clasificacion visual con etiqueta corta: la prueba VizWiz valida el formato de pregunta con instruccion de responder una palabra o frase, un patron aplicable a triaje de fotos medicas o de mantenimiento.
- Automatizacion de soporte con imagenes: integrado en un pipeline que recibe capturas de error o fotos de producto, el modelo genera una primera descripcion textual que luego consume un flujo de ticketing.
- Prototipado de agentes embebidos: el runtime expone conversaciones multi-turno en Python (`litert_lm.Engine`), adecuado para probar prototipos de asistente visual en Flutter, web o escritorio antes de llevarlos a produccion.
- Inferencia en portatiles sin GPU: el bundle de 962 MB corre solo en CPU, lo que permite demos y validacion de calidad en un Mac o portatil Linux sin acelerador dedicado.
- Fine-tuning y redistribucion en dispositivo: litetune documenta como ajustar el modelo con datos propios y medir el fichero resultante, util para equipos que necesitan un VLM especializado en un dominio concreto empaquetado como `.litertlm`.

## Benchmarks y rendimiento

La model card solo publica la prueba de calidad de la conversion sobre 500 imagenes del conjunto VizWiz validation, con respuesta exacta frente a la respuesta mayoritaria de diez anotadores:

| Modelo | Precision | Cambio frente al original |
|---|---|---|
| Original (`OpenGVLab/InternVL3-1B-hf`, float32) | 24,4 % | — |
| `int8/model.litertlm` | 25,4 % | +1,0 puntos (sin diferencia clara) |

El autor indica que el intervalo de confianza al 95 % de la diferencia emparejada (McNemar) es de -0,0100 ±0,0188, por lo que la diferencia no es estadisticamente clara. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MMMU, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el runtime probado es CPU. El fichero `int8/model.litertlm` ocupa 961.662.784 bytes (unos 917 MiB), de modo que la memoria necesaria es del orden de 1 GB mas las activaciones y el codificador visual.
- GPU recomendadas: no disponible. La model card solo documenta ejecucion en CPU.
- Cabe en hardware de consumo: si, en CPU; el autor lo probo en el CPU de un Apple M5 Pro. No hay datos de ejecucion en GPUs consumer como RTX 4090.
- Opciones de despliegue: LiteRT-LM 0.21.0 (libreria `litert-lm==0.21.0`, backend CPU para texto y vision), con instrucciones para integrar los ficheros en apps Android, iOS, web y Flutter. No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

La model card enlaza mediciones de litetune que comparan tres modelos visuales pequenos para dispositivo: LFM2.5-VL-450M, SmolVLM2-500M e InternVL3-1B. No se incluidos los valores numericos de esa comparativa en la informacion disponible.

| Modelo | Parametros | Contexto | Formato on-device | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InternVL3-1B (esta ficha, `litetune/internvl3-1b-litert-lm`) | 1B | no disponible | `.litertlm` int8, CPU | Qwen LICENSE AGREEMENT | Hugging Face, 0 descargas al crear la ficha |
| LFM2.5-VL-450M | 450M | no disponible | comparado por litetune | no disponible | no disponible |
| SmolVLM2-500M | 500M | no disponible | comparado por litetune | no disponible | no disponible |

## Limitaciones y advertencias

- La precision del modelo original en la prueba VizWiz es baja (24,4 % con respuesta exacta): el autor avisa de que no es un benchmark del modelo, sino un control de la conversion, por lo que no debe extrapolarse a calidad general.
- La cuantizacion int8 es dinamica de pesos con activaciones fp32; no se documenta el impacto en tareas distintas de la respuesta corta a preguntas sobre fotos.
- No hay datos publicados de sesgos, idiomas soportados ni longitud de contexto en la informacion disponible.
- El motor LiteRT-LM rechaza mensajes con imagen si no se especifica `vision_backend`; el orden recomendado es imagen primero y pregunta despues, lo que condiciona el diseno de prompts.
- La licencia es el Qwen LICENSE AGREEMENT con aviso `NOTICE` obligatorio; hay que revisar sus condiciones antes de uso comercial y de redistribucion, y conservar las atribuciones del modelo derivado.
- El repositorio no tiene descargas ni likes en el momento de la consulta y solo se ha probado en CPU de Apple M5 Pro con LiteRT-LM 0.21.0: otros backends y versiones del runtime no estan verificados.
- La medicion de calidad usa un unico conjunto (VizWiz validation, 500 imagenes) y una metrica de coincidencia exacta; no cubre generacion libre, video ni conversaciones multi-turno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litetune/internvl3-1b-litert-lm
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3-1B-hf
- Ficha en litetune.dev: https://litetune.dev/models/internvl3-1b
- Mediciones comparativas: https://litetune.dev/measurements#three-picture-models-lfm25-vl-450m-smolvlm2-500m-and-internvl3-1b
- Mediciones de ajuste y conversion: https://litetune.dev/measurements#internvl3-1b-on-beans-pictures
- Repositorio litetune: https://github.com/DenisovAV/litetune
- Guia de uso en apps: https://github.com/DenisovAV/litetune/blob/main/docs/apps.md
- Metodologia de verificacion: https://github.com/DenisovAV/litetune/blob/main/docs/verify.md
- Sitio del proyecto: https://litetune.dev
