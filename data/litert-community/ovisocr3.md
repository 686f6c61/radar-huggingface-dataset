# litert-community/OvisOCR3

## Resumen

OvisOCR3 es un modelo de vision-lenguaje orientado a OCR y comprension de documentos, desarrollado originalmente por ATH-MaaS y empaquetado por la comunidad litert-community para el runtime LiteRT-LM de Google. Su proposito es ejecutar reconocimiento de texto, tablas, formulas y extraccion de informacion clave directamente en dispositivos moviles y equipos de escritorio, sin depender de la nube.

El modelo esta construido sobre Qwen3.5-0.8B, lo que lo situa en la gama de menos de mil millones de parametros, y se distribuye en formato `.litertlm` con cuantizacion int8 en tres variantes: una para CPU y dos para GPU (Snapdragon Galaxy S26 y Apple M5 Max, segun la version de LiteRT-LM). La longitud de contexto declarada en los manifiestos es de 4096 tokens.

Es relevante porque demuestra que tareas de parsing documental complejas (tablas, formulas, derivaciones manuscritas) pueden ejecutarse en un telefono en tiempos de entre 10 y 13 segundos por peticion, con licencia Apache 2.0 y soporte oficial de idiomas ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language sobre Qwen3.5-0.8B (detalles especificos no disponibles) |
| Parametros totales | No disponible (modelo base de 0.8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | int8 (todos los ficheros `.litertlm` son int8) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna ni el proceso de entrenamiento. Se sabe que el modelo deriva de Qwen3.5-0.8B, un modelo de lenguaje de 0,8 mil millones de parametros al que se ha anadido capacidad de vision para tareas de imagen-a-texto (pipeline `image-text-to-text`). El tag `base_model_relation: quantized` indica que el repositorio contiene una conversion cuantizada del modelo original `ATH-MaaS/OvisOCR3`.

Los tres ficheros incluidos (`OvisOCR3_int8.litertlm`, `OvisOCR3_int8_gpu_v0200.litertlm` y `OvisOCR3_int8_gpu_snapdragon_s26.litertlm`) contienen los mismos pesos; solo cambia el backend de ejecucion y la version de runtime compatible. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO. El manifiesto declara `stateful: true`, `temperature: 0.0` como valor por defecto y que no hay modo de razonamiento (thinking declarado como `false`).

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes de documentos.
- Parsing de documentos estructurados.
- Reconocimiento de tablas.
- Reconocimiento de formulas matematicas.
- Extraccion de informacion clave (key information extraction).
- Vision-lenguaje e imagen-a-texto (pipeline `image-text-to-text`).
- Ejecucion en dispositivo (on-device / edge) mediante LiteRT-LM.
- Soporte de backend CPU y GPU en Android y macOS.
- Idiomas: ingles y chino.
- No declara modo de razonamiento explicito (`thinking: false`) ni soporte de audio (`audio: false`).
- No se menciona soporte de tool calling ni de agentes en la informacion disponible.

## Casos de uso

- Digitalizacion de recibos y facturas en movil: el modelo procesa fotos de recibos en el dispositivo con backend CPU; segun la model card acierta en la mayoria de casos, aunque falla en recibos pequenos.
- Extraccion de tablas de documentos escaneados: la capacidad de table recognition permite convertir tablas de PDF o fotos en datos estructurados sin enviar el documento a un servidor.
- Conversion de formulas matematicas a texto o LaTeX: util para digitalizar apuntes y libros tecnicos, con la advertencia de que falla en paginas con ecuaciones densas.
- Parsing de documentos en aplicaciones Android offline: los ficheros `.litertlm` se ejecutan en runtime LiteRT-LM 0.19+ sobre Snapdragon Galaxy S26 y Pixel 11 Pro, con contexto de 4096 tokens.
- Procesamiento de documentos en macOS con GPU: la variante `OvisOCR3_int8_gpu_v0200.litertlm` funciona en Apple M5 Max con LiteRT-LM 0.20.0 a 0.21.0 via API Python.
- Extraccion de informacion clave de formularios: el modelo puede localizar y devolver campos relevantes de un formulario escaneado, util en flujos de back-office sin conexion.
- Digitalizacion de texto manuscrito: la model card reporta fallos en una derivacion manuscrita, por lo que el caso es viable solo con revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni similares). La model card si incluye mediciones propias de la conversion a LiteRT-LM:

| Prueba | Resultado |
|---|---|
| Aciertos en CPU (Snapdragon Galaxy S26 y Pixel 11 Pro, `OvisOCR3_int8.litertlm`) | 14 de 18 casos coinciden con la respuesta del modelo original |
| Casos fallidos en CPU | Recibo pequeno, muestra de caligrafia, pagina de ecuaciones densas, derivacion manuscrita |
| Latencia CPU (Snapdragon Galaxy S26) | 10,1-11,3 s para un parrafo; 13,2-13,4 s para una pagina |
| Aciertos en GPU (ambos telefonos, `OvisOCR3_int8.litertlm`) | 5 fallos de 18 casos |
| Latencia GPU vs CPU (Snapdragon Galaxy S26, `OvisOCR3_int8.litertlm`) | La peticion en GPU tarda 3,5-5,4 veces mas que en CPU |
| CER de `OvisOCR3_int8_gpu_snapdragon_s26.litertlm` vs CPU | Como maximo 0,0031 superior en 12 de 13 imagenes evaluadas |
| Salida de `OvisOCR3_int8_gpu_v0200.litertlm` (S26 GPU y M5 Max GPU) | Identica a la de `OvisOCR3_int8_gpu_snapdragon_s26.litertlm` en la pagina cronometrada (909 caracteres) |

## Requisitos de hardware

- VRAM/RAM: el repo ocupa 4,0 GB con los tres ficheros; cada variante int8 debe caber en memoria del dispositivo, aunque no se publica el tamano exacto de cada fichero.
- Dispositivos recomendados por el autor:
  - CPU: Galaxy S26 (Snapdragon SM8850) y Pixel 11 Pro (Tensor G6 con Imagination PowerVR), ambos con LiteRT-LM 0.19.0 o superior.
  - GPU Android: Galaxy S26 (Snapdragon SM8850). Con LiteRT-LM 0.20.0-0.21.0 usar `OvisOCR3_int8_gpu_v0200.litertlm`; con LiteRT-LM 0.19.x usar `OvisOCR3_int8_gpu_snapdragon_s26.litertlm`.
  - GPU macOS: Apple M5 Max con LiteRT-LM 0.20.0, 0.20.1 y 0.21.0 usando `OvisOCR3_int8_gpu_v0200.litertlm`.
- No se reporta compatibilidad con GPUs de escritorio tipo A100, H100 o RTX 4090, ni con llama.cpp, vLLM, Ollama o TGI.
- Opciones de despliegue: runtime LiteRT-LM (`litert_lm_advanced_main` en Android, API Python en macOS). Version minima 0.19.0; 0.20.0 para la variante GPU `v0200`.
- Latencia: 10,1-11,3 s por parrafo y 13,2-13,4 s por pagina en la CPU del Galaxy S26; la GPU es entre 3,5 y 5,4 veces mas lenta en ese dispositivo. No se reporta throughput.

## Comparativa con modelos similares

No se han publicado comparativas oficiales frente a otros modelos en la informacion disponible. Cualitativamente, respecto a soluciones de OCR en la nube o a modelos de mayor tamano (no comparables dentro de esta ficha), OvisOCR3 ofrece ejecucion local en movil con licencia Apache 2.0; las alternativas locales de OCR con vision-lenguaje no estan documentadas en el material recibido.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| litert-community/OvisOCR3 | 0.8B (base Qwen3.5-0.8B) | 4096 | Apache 2.0 | `.litertlm` (int8) | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; no se declara soporte de espanol ni de otros idiomas.
- La model card advierte explicitamente de fallos de precision en recibos pequenos, caligrafia, paginas de ecuaciones densas y derivaciones manuscritas.
- `OvisOCR3_int8.litertlm` no debe usarse en GPU: provoca 5 fallos de 18 y es 3,5-5,4 veces mas lento que en CPU.
- Riesgo de incompatibilidad por version de runtime: `OvisOCR3_int8_gpu_v0200.litertlm` produce texto sin sentido en LiteRT-LM 0.19.x, y `OvisOCR3_int8_gpu_snapdragon_s26.litertlm` no carga en 0.20.0-0.21.0. Ademas, el fichero `snapdragon_s26` fallo al cargar en la GPU de un Mac y en GPU emulada por software.
- La evaluacion reportada es limitada: 18 casos, una ejecucion por dispositivo, sin datos publicos de benchmarks estandar.
- No se documentan sesgos conocidos ni tasas de alucinacion; al ser un modelo vision-lenguaje, las salidas de texto extraido deben validarse en produccion cuando la precision sea critica.
- Licencia Apache 2.0: uso comercial permitido con atribucion, sin restricciones adicionales conocidas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/OvisOCR3
- Modelo base: https://huggingface.co/ATH-MaaS/OvisOCR3
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
