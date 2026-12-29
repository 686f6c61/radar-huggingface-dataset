# litert-community/Qwen3.5-2B

## Resumen

Qwen3.5-2B (formato LiteRT-LM) es la conversion del modelo Qwen/Qwen3.5-2B de Alibaba a `.litertlm`, el formato de ejecucion on-device de Google LiteRT-LM (el runtime que sustituye a TensorFlow Lite). La publica la organizacion `litert-community` y su proposito es llevar un modelo hibrido de 2.000 millones de parametros a moviles Android, iPhone, Mac y PC, incluyendo aceleracion por GPU, sin depender de la nube.

La relevancia actual reside en dos frentes: por un lado, Qwen3.5 emplea una arquitectura hibrida que intercala bloques GatedDeltaNet (atencion lineal con regla delta con puerta) con unos pocos bloques de atencion completa con puerta, lo que permite mantener ventanas de contexto mas largas con un coste lineal en el tramo recurrente; por otro, el repositorio ofrece cuatro variantes del artefacto (CPU int8, GPU composite int8/fp16, GPU para Mac y una version vision `-VL_int8`) con requisitos de memoria que van de 1.93 GB a 3.15 GB, lo que lo hace viable en dispositivos de gama media y alta.

El repo acumula 12.542 descargas y 8 likes, con licencia Apache-2.0, y se actualizo el 27 de diciembre de 2026. La model card documenta mediciones reales en Galaxy S26, Pixel 8a, Pixel 9 Pro, Pixel 11 Pro, iPhone 18 Pro, Raspberry Pi 5 y Apple M4/M5 Max, lo que permite dimensionar despliegues con datos concretos y no estimaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: GatedDeltaNet (atencion lineal con regla delta con puerta) intercalada con bloques de atencion completa con puerta |
| Parametros totales | 2B (segun nombre del modelo; no disponible el desglose exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como limite oficial; las pruebas documentadas usan contextos de 2.048 y 4.096 tokens |
| Tipos de cuantizacion | int8 (pesos), fp16 (en los artefactos GPU composite y Mac GPU) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM), cuatro artefactos en el repo |
| Tamano del repositorio | 30,4 GB |
| Libreria | litert-lm (>= 0.15; >= 0.16 para vision; >= 0.20 para los archivos GPU composite 2026-12-23 y Mac GPU) |
| Modelo base | Qwen/Qwen3.5-2B |
| Pipeline | text-generation (y image-text-to-text en el build VL) |

## Arquitectura y entrenamiento

Qwen3.5-2B sigue la arquitectura hibrida de Alibaba para la familia Qwen3.5: alterna bloques GatedDeltaNet, una forma de atencion lineal basada en una regla delta con puerta, con un numero reducido de bloques de atencion completa con puerta. La model card de esta conversion menciona que el kernel gated-delta de rango <=4 es delegable a GPU, lo que es la pieza tecnica que permite acelerar en hardware heterogeneo (Adreno en Android, GPU integrada en Apple Silicon, GPUs de portatil). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La contribucion especifica de esta ficha es la cadena de conversion: los archivos de fecha 2026-12-15 y 2026-12-23 se generan desde un export del propio grafo Qwen3.5 de `litert-torch` (el conversor de PyTorch de LiteRT, antes `ai-edge-torch`), y el archivo para Mac se deriva del segundo. Segun la model card, un modelo PyTorch convertido sin modificar con `litert_torch.convert` coincide con el original hasta 4e-7 en un Galaxy S26 (LiteRT 2.2.0, Android 16). Tambien se documenta que los archivos GPU composite usan int8 para los pesos y fp16 en las capas que lo requieren, con un pico de memoria de unos 3 GB en un Mac M4 Max frente a unos 6 GB de la version anterior de 2026-12-15.

## Capacidades

- Generacion de texto y razonamiento multi-turno con plantilla de chat propia y tokens de parada incluidos en el artefacto.
- Generacion de codigo y matematicas (capacidad heredada del modelo base Qwen3.5-2B; no hay benchmarks publicados en esta conversion).
- Comprension de imagenes en el build `Qwen3.5-2B-VL_int8.litertlm`: responde a preguntas sobre imagenes (el resto de artefactos son solo texto).
- Ejecucion on-device en CPU y GPU de Android, iPhone, Mac y PC con LiteRT-LM.
- Delegacion completa a GPU: en el benchmark del build VL en Galaxy S26 con LiteRT-LM 0.16.0 se delegaron todas las operaciones (25.703 ops).
- Modo "thinking": la model card menciona explicitamente probar el archivo Mac en un Galaxy S26/SM8850 y Pixel 9 Pro "con thinking off", lo que implica soporte de etiquetas think en la plantilla del modelo.
- No se documenta soporte de tool calling ni de function calling en la informacion disponible.
- No se documenta soporte de audio ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- **Asistente de texto en movil sin conexion**: con `Qwen3.5-2B_int8.litertlm` (2,12 GB) o el archivo GPU composite (2,04 GB) se puede integrar un asistente de chat local en Android/iOS. La arquitectura hibrida mantiene contextos de 2.048-4.096 tokens con coste lineal en el tramo recurrente, y la delegacion a GPU reduce la latencia percibida en interacciones cortas.
- **Clasificacion y resumen de texto en el dispositivo**: para aplicaciones de privacidad (mensajes, notas, correo local) el modelo puede resumir o etiquetar contenido sin enviarlo a un servicio externo. La variante int8 cabe en un Pixel 8a (8 GB) con margen medido en prompt de 1.024+ tokens segun la model card.
- **OCR asistido y preguntas sobre imagenes**: con el build `Qwen3.5-2B-VL_int8.litertlm` (3,15 GB) se monta un flujo de captura de camara -> pregunta sobre la imagen -> respuesta, util en accesibilidad, lectura de tickets o etiquetas de producto sin red.
- **Procesamiento por lotes en Raspberry Pi 5**: la medicion documentada (CPU, 4 hilos, decode 4,2 tok/s, prefill 56 tok/s, TTFT 5,04 s) encaja en tareas offline no interactivas: generacion de descripciones de metadatos, resumen de archivos de log o clasificacion de correos en un edge industrial.
- **Chat de baja latencia en GPU movil**: en Galaxy S26 con LiteRT-LM 0.16.0 se midio decode 17,5 tok/s, prefill 450 tok/s y TTFT 520 ms en GPU; con esa tasa el modelo sirve para autocompletado y respuestas cortas en apps nativas.
- **Prototipado en Mac Apple Silicon**: el archivo `Qwen3.5-2B_int8_fp16_mac_gpu_v0200.litertlm` (1,93 GB) rinde 1,18 veces mas rapido que el archivo composite en un M5 Max (LiteRT-LM 0.21.0, contexto 4.096), suficiente para iterar prompts y validar plantillas antes de empaquetar en Android.
- **Procesamiento de texto en portatil Windows con GPU**: la model card cita pruebas en un PC con GeForce RTX 5080 Laptop GPU con el archivo composite, lo que permite integrar el modelo en herramientas de escritorio offline (editores, IDEs ligeros, asistentes de documentacion local).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se incluyen metricas de rendimiento en dispositivo medidos con LiteRT-LM:

| Dispositivo | Runtime / backend | Decode (tok/s) | Prefill (tok/s) | TTFT |
|---|---|---|---|---|
| Galaxy S26 (SM8850) | LiteRT-LM 0.16.0, GPU | 17,5 | 450 | 520 ms |
| Galaxy S26 (SM8850) | LiteRT-LM 0.16.0, CPU | 19,0 | 181 | 1,20 s |
| Raspberry Pi 5 | LiteRT-LM 0.16.1, CPU, 4 hilos | 4,2 | 56 | 5,04 s |
| Apple M5 Max | LiteRT-LM 0.21.0, GPU, archivo Mac, contexto 4.096 | 1,18x frente al archivo composite | — | — |

Las tres primeras filas corresponden a un build VL anterior (sha256 `f8821e40...`) segun la model card; no son valores del build de texto.

## Requisitos de hardware

- **VRAM / memoria residente**: entre 1,93 GB (archivo Mac GPU, int8+fp16) y 3,15 GB (build VL int8) de tamano de pesos; en Mac M4 Max el proceso completo pico en unos 3 GB con el archivo composite de 2026-12-23.
- **GPU recomendadas**: Apple Silicon (M4 Max, M5 Max), Adreno en Android (Galaxy S26, Pixel 11 Pro, Pixel 8a), GPU de portatil (GeForce RTX 5080 Laptop).
- **Cabe en GPU de consumo**: si, en telefonos y Mac Apple Silicon; no hay datos especificos para GPUs de sobremesa Nvidia con este formato, aunque el runtime tambien soporta PC.
- **Opciones de despliegue**: exclusivamente LiteRT-LM (>= 0.15 texto, >= 0.16 vision, >= 0.20 archivos GPU composite y Mac GPU). No se documentan formatos GGUF, safetensors ni soporte de vLLM, llama.cpp, Ollama o TGI para este repositorio.
- **Latencia y throughput estimados**: 17,5 tok/s de decode con TTFT 520 ms en Galaxy S26 GPU; 19,0 tok/s con TTFT 1,20 s en CPU del mismo telefono; 4,2 tok/s y TTFT 5,04 s en Raspberry Pi 5.
- **Compatibilidad importante**: los archivos GPU composite no deben usarse con LiteRT-LM 0.19.2 (devuelve texto corrupto sin error). El archivo de 2026-12-15 debe sustituirse por el de 2026-12-23 en despliegues GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B (LiteRT-LM) | 2B | No disponible (pruebas con 2.048-4.096) | `.litertlm` | Apache-2.0 | Hugging Face, litert-community |
| Qwen3.5-0.8B (LiteRT-LM) | 0,8B | No disponible | `.litertlm` | Apache-2.0 | Hugging Face, litert-community |
| Qwen3.5-4B (LiteRT-LM) | 4B | No disponible | `.litertlm` | Apache-2.0 | Hugging Face, litert-community |
| Qwen/Qwen3.5-2B (original) | 2B | No disponible | Pesos originales | Apache-2.0 | Hugging Face, Qwen |

La model card indica que la conversion sigue "la misma ruta" que Qwen3.5-0.8B y Qwen3.5-4B de la misma organizacion, lo que convierte esos dos modelos en las alternativas naturales por presupuesto de memoria. No hay datos en la informacion disponible para comparar rendimiento numerico entre ellos.

## Limitaciones y advertencias

- **Compatibilidad de version critica**: el archivo `Qwen3.5-2B_int8_fp16_gpu_composite_v0200.litertlm` en LiteRT-LM 0.19.2 produce texto corrupto sin lanzar error; hay que forzar >= 0.20.0. Los archivos GPU composite no funcionan con versiones anteriores a 0.20.0.
- **Archivo de 2026-12-15 obsoleto**: debe sustituirse por el de 2026-12-23; el archivo antiguo consumia unos 6 GB en Mac M4 Max frente a unos 3 GB de la version corregida.
- **Vision solo en un artefacto**: los cuatro archivos GPU y CPU de texto no aceptan imagenes; solo `Qwen3.5-2B-VL_int8.litertlm` soporta image-text-to-text, con 3,15 GB de peso.
- **Idiomas no declarados**: la model card no lista idiomas soportados; el rendimiento en castellano no esta verificado.
- **Contexto maximo no declarado**: no se especifica la ventana oficial; las pruebas publicadas usan 2.048 y 4.096 tokens, por lo que no debe asumirse nada mayor sin validar.
- **Ausencia de benchmarks de calidad**: no hay MMLU, HumanEval ni GSM8K publicados en esta conversion; las unicas cifras son de rendimiento en dispositivo.
- **Riesgo de alucinacion**: es un modelo de 2B cuantizado a int8; la cuantizacion y el tamano aumentan la probabilidad de errores factuales en tareas largas o de razonamiento complejo.
- **Tool calling y agentes no documentados**: antes de usarlo en pipelines con herramientas hay que verificar empiricamente si la plantilla expone funcionamiento de function calling.
- **Ecosistema cerrado**: al ser un artefacto `.litertlm`, no es portable a runtimes de la comunidad (llama.cpp, vLLM); un cambio de runtime obliga a reconvertir o reentrenar.
- **Licencia Apache-2.0**: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-2B para confirmar obligaciones heredadas de atribucion.

## Enlaces

- Repositorio LiteRT-LM de Qwen3.5-2B: https://huggingface.co/litert-community/Qwen3.5-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante 0.8B: https://huggingface.co/litert-community/Qwen3.5-0.8B
- Variante 4B: https://huggingface.co/litert-community/Qwen3.5-4B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Artefacto Mac GPU (1,93 GB): https://huggingface.co/litert-community/Qwen3.5-2B/blob/main/Qwen3.5-2B_int8_fp16_mac_gpu_v0200.litertlm
- Artefacto GPU composite (2,04 GB): https://huggingface.co/litert-community/Qwen3.5-2B/blob/main/Qwen3.5-2B_int8_fp16_gpu_composite_v0200.litertlm
- Artefacto CPU int8 (2,12 GB): https://huggingface.co/litert-community/Qwen3.5-2B/blob/main/Qwen3.5-2B_int8.litertlm
- Artefacto vision (3,15 GB): https://huggingface.co/litert-community/Qwen3.5-2B/blob/main/Qwen3.5-2B-VL_int8.litertlm
- Benchmark de validacion de litert-torch en Android: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
- Ficha de mediciones edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/qwen35-2b-vl-int8/CARD.md
