# litert-community/Mage-VL-Cowork

## Resumen

Mage-VL-Cowork es un agente GUI multimodal de 4.000 millones de parametros desarrollado por Microsoft y distribuido aqui como conversion a LiteRT-LM (`.litertlm`) por la comunidad `litert-community`. Combina un codificador de vision de 24 capas con un decodificador de texto Qwen3-4B y está entrenado para, ante una captura de pantalla y una instruccion, razonar un paso y emitir una accion de computer use: pensamiento en etiquetas think, una linea `Action:` en una frase y una llamada a herramienta (`tool_call`) con coordenadas normalizadas de 0 a 999.

Su relevancia actual es la ejecucion en dispositivo (`on-device`): mediante LiteRT-LM 0.19.0 de Google se puede ejecutar en GPU de Apple Silicon, iPhone, Pixel y Galaxy sin servidor. El modelo acepta una captura por peticion, reescalada a 1920 x 1088 (2.040 tokens de imagen), y opera con una ventana de 4.096 tokens que contiene el prompt de sistema, la imagen, la instruccion, los pasos previos y la respuesta.

Ambos artefactos pesan entre 3,19 GB y 3,80 GB, con el decodificador cuantizado a int4 por bloques de 128 y una tabla de embeddings int8, lo que permite inferencia local interactiva en telefonos y portatiles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo vision-lenguaje (VLM) con codificador de vision de 24 capas y decodificador de texto Qwen3-4B |
| Parametros totales | 4B (decodificador Qwen3-4B + codificador de vision) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens (incluye prompt de sistema, imagen, instruccion y pasos previos) |
| Tipos de cuantizacion | Decodificador int4 (bloques de 128) con activaciones fp16; embeddings int8; codificador de vision y adaptador fp32 o fp16 segun fichero |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`) |

Artefactos distribuidos:

| Fichero | Decodificador / vision | Tamano | SHA-256 |
|---|---|---|---|
| `Mage-VL-Cowork.litertlm` | GPU / GPU | 3,80 GB | `6002f24c039e3b8c572185ee939f7fd46246de29e50983573c437c318d02d2ee` |
| `Mage-VL-Cowork_vision-fp16.litertlm` | GPU / CPU | 3,19 GB | `9bbb1fdf50d9aba64b8e28dec66499ebdeb9f8898ac62524c9351da974ce5aba` |

## Arquitectura y entrenamiento

El modelo original de Microsoft sigue una arquitectura de dos torres: un codificador de vision de 24 capas procesa la captura y un decodificador Qwen3-4B genera la respuesta. La conversion a LiteRT-LM mantiene esa separacion, colocando cada torre en la GPU o la CPU segun el dispositivo objetivo, y usa una cache KV de 4.096 tokens en la GPU.

En la conversion, el decodificador lleva pesos int4 con bloques de 128 y activaciones fp16 con una ruta exacta de codificacion rotatoria (RoPE); la tabla de embeddings es int8 y la vision y el adaptador son fp32 en el fichero principal (con activaciones fp32 declaradas para GPU) o fp16 en el fichero `vision-fp16` para la ruta fp16 de XNNPACK. El formato de la respuesta es fijo en etapas: razonamiento en etiquetas think, linea `Action:` de una frase y `tool_call` con coordenadas 0-999, pensado para ser consumido por un bucle de agente de computer use.

No se ha publicado en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni el detalle de las fases de alineacion (RLHF, DPO o similares).

## Capacidades

- Generacion de texto y razonamiento multimodal sobre capturas de pantalla.
- Comprension de elementos de interfaz (paneles, botones, barras laterales, campos de texto) y de estados de aplicacion.
- Emision de acciones de GUI en llamadas a herramienta `computer_use` con clics y coordenadas normalizadas de 0 a 999.
- Razonamiento multi-paso encadenado: el modelo recibe los pasos anteriores como una linea cada uno.
- Razonamiento explicito en etiquetas think antes de la accion.
- Ejecucion local en dispositivo en Apple Silicon, iPhone, Pixel y Galaxy.
- Idioma: solo ingles.
- No soporta audio ni video; una unica captura por peticion.

## Casos de uso

- Automatizacion de escritorio en equipo local: ejecutar en un Mac o un movil un agente que, ante una captura, decide el siguiente clic para completar tareas de interfaz sin enviar imagenes a un servidor, gracias a los 3,80 GB del fichero principal.
- Pruebas de interfaz y QA visual: el modelo puede usarse para validar que un elemento esperado aparece en la pantalla y generar la accion correcta, integrándose en un pipeline de pruebas de sistemas de escritorio o movil.
- Asistentes de accesibilidad: en telefono (iPhone 18 Pro, Pixel 11 Pro o Galaxy S26 segun variante) el modelo convierte una captura en la accion a ejecutar, util para usuarios con dificultades motoras que controlan interfaces por voz.
- Prototipado de agentes de computer use: el formato `tool_call` con coordenadas 0-999 y la linea `Action:` permiten construir el bucle captura-accion-comprobacion en Python con `litert-lm` y Pillow.
- Automatizacion de tareas de configuracion administrativa en entornos aislados: por ejemplo, abrir una seccion de Configuracion y activar una opcion, con todo el procesamiento en el dispositivo y sin dependencia de conectividad.
- Portabilidad de un agente de escritorio a movil sin reentrenamiento: el mismo modelo funciona con vision en GPU o en CPU segun la variante de fichero y el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Se ofrecen datos de latencia y prueba de correccion:

| Dispositivo | Configuracion | Latencia por peticion |
|---|---|---|
| Mac M4 Max | GPU (decodificador + vision) | 10,3 s (desde el arranque hasta la salida) |
| Mac M4 Max | CPU | 56-62 s |
| iPhone 18 Pro | Metal, GPU | 26,16 s (telefono frio, sin creacion del motor) |
| iPhone 18 Pro | CPU | 85,36 s |
| Galaxy S26 | GPU + vision en CPU (fichero fp16) | 50,75 s |
| Galaxy S26 | CPU | 159,7-182,7 s |
| Pixel 11 Pro | GPU + vision en GPU (fichero principal) | no disponible |

En las pruebas de correctness, las cuatro configuraciones indicadas pasaron el mismo conjunto de 120 capturas. Las ejecuciones consecutivas en los telefonos tienen mayor latencia que los valores indicados.

## Requisitos de hardware

- VRAM estimada: los ficheros ocupan 3,80 GB y 3,19 GB; el fichero principal necesita el decodificador y el codificador de vision en GPU con activaciones fp16 y fp32 respectivamente.
- GPU de escritorio recomendadas: Apple Silicon (probado en Mac M4 Max). No se ha validado en GPU NVIDIA de escritorio en la informacion disponible.
- Dispositivos moviles probados: iPhone 18 Pro (Metal), Pixel 11 Pro y Galaxy S26 (este ultimo con el fichero de vision fp16 y la vision en CPU).
- Opciones de despliegue: LiteRT-LM 0.19.0 con la libreria `litert-lm` y Python (`cowork_step.py`), o integracion equivalente en aplicaciones nativas; no se indica soporte de vLLM, llama.cpp, Ollama ni TGI al no ser GGUF ni safetensors.
- Latencia: 10,3 s por peticion en Mac M4 Max GPU y 26,16 s en iPhone 18 Pro; las rutas solo CPU multiplican la latencia entre 5 y 6 veces.
- Advertencia de plataforma: en Galaxy S26 el codificador de vision en GPU finaliza el proceso, por lo que hay que usar el fichero `vision-fp16` con `--vision-backend cpu`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano distribuido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mage-VL-Cowork (LiteRT-LM) | 4B | 4.096 tokens | 3,80 GB / 3,19 GB | Apache-2.0 | Hugging Face, libreria `litert-lm` |
| `microsoft/Mage-VL-Cowork` (original) | 4B | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Otros agentes GUI 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion con otros agentes GUI no puede detallarse porque la informacion proporcionada no incluye resultados de modelos alternativos.

## Limitaciones y advertencias

- El modelo solo esta entrenado y etiquetado para ingles; peticiones en castellano no estan soportadas por la model card.
- Riesgo de alucinacion en la interpretacion de interfaces: el propio ejemplo de la model card muestra el razonamiento parcialmente en primera persona y deduce elementos a partir de la captura, por lo que conviene validar el resultado antes de ejecutar acciones destructivas.
- Contexto muy limitado: 4.096 tokens que incluyen la imagen (2.040 tokens), el prompt de sistema, la instruccion y los pasos previos; deja margen reducido para historicos largos.
- Una sola captura por peticion y reescalado fijo a 1920 x 1088 por interpolacion bicubica, sin relleno; interfaces con texto muy pequeno pueden degradarse.
- Coordenadas normalizadas 0-999: es responsabilidad del cliente convertir a pixeles; errores de conversion provocan clics fuera del elemento objetivo.
- Compatibilidad de dispositivo restringida: el codificador de vision en GPU en Galaxy S26 provoca el cierre del proceso; hay que usar la variante fp16 con vision en CPU.
- Licencia Apache-2.0: uso comercial permitido con atribucion y aviso de licencia; no hay restricciones adicionales conocidas.
- El repositorio pesa 14,0 GB y contiene dos artefactos de 3-4 GB; es probable necesitar descarga parcial de ficheros concretos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/Mage-VL-Cowork
- Modelo base: https://huggingface.co/microsoft/Mage-VL-Cowork
- LiteRT-LM (Google AI Edge): https://github.com/google-ai-edge/LiteRT-LM
- Conversion `hf-to-litertlm` y script de ejemplo: https://github.com/john-rocky/hf-to-litertlm
- Script `cowork_step.py`: https://github.com/john-rocky/hf-to-litertlm/blob/main/magevlcowork_work/cowork_step.py
