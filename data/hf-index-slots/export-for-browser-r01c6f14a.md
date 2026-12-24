# hf-index-slots/export-for-browser-r01c6f14a

## Resumen

`hf-index-slots/export-for-browser-r01c6f14a` es una exportacion a ONNX (formato transformers.js) de un modelo Whisper base afinado para transcribir notas de inventario y almacen escritas en ingles. Lo publica el usuario `hf-index-slots` y deriva de `hf-index-slots/fx-export-for-browser`, que a su vez es un fine-tuning de Whisper base orientado a terminologia de almacen.

El objetivo del repositorio no es nuevo entrenamiento, sino distribuir un artefacto cuantizado y empaquetado para ejecutarse directamente en el navegador y en Node mediante `@huggingface/transformers` (>= 4.x) con backend ONNX Runtime Web (CPU/WASM), sin necesidad de configurar opciones de pipeline. El repo ocupa unos 0,1 GB y la descarga completa del pipeline ronda los 130 MB.

Es relevante para desarrolladores que necesitan reconocimiento de voz local, sin GPU ni servicio externo, centrado en un dominio concreto (dictado de stock en almacenes). La arquitectura es la de Whisper base: encoder-decoder de tipo transformer con atencion estandar, pesos en ONNX y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper base (transformer encoder-decoder, exportado a ONNX) |
| Parametros totales | ~74 M (Whisper base; dato no explicito en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio estandar de Whisper: hasta 30 s por chunk (no explicita en la model card) |
| Tipos de cuantizacion | Encoder int8 QDQ con convs y pos-embedding uint8; decoder con pesos fp16, LayerNorms y biases fp32; `dtype = "q8"` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/encoder_model_quantized.onnx` y `onnx/decoder_model_merged_quantized.onnx`), mas `config.json` |

## Arquitectura y entrenamiento

El modelo es un Whisper base estandar con la arquitectura transformer encoder-decoder propia de la familia, especializado mediante fine-tuning para notas de stock en almacen segun la model card del repo original. El artefacto publicado aplica una cuantizacion especifica: el encoder usa matmuls int8 con esquema QDQ y convoluciones y pos-embedding en uint8; el decoder incluye KV-cache con rama `use_cache_branch`, mantiene los embeddings en fp16 y deja LayerNorms y biases en fp32.

La configuracion `transformers.js_config.dtype = "q8"` del `config.json` hace que los ficheros `_quantized` se carguen automaticamente en CPU/WASM tanto en Node como en navegador. El autor declara una verificacion frente al modelo PyTorch fp32 con decodificacion greedy sobre los 24 audios de ejemplo del repo original: texto identico (ignorando mayusculas y espacios) en 24 de 24 casos.

## Capacidades

- Transcripcion de voz a texto en ingles (`automatic-speech-recognition`).
- Orientacion especifica a notas de inventario y almacen (terminologia de stock) gracias al fine-tuning del modelo base.
- Ejecucion en navegador y en Node via ONNX Runtime Web, sin servidor de inferencia.
- Carga directa con `pipeline('automatic-speech-recognition', repo)` y entrada de audio en float32 a 16 kHz.
- No se documentan capacidades de vision, audio generativo, tool calling ni modo thinking.
- No se documenta traduccion multilingue; el idioma declarado es solo ingles.

## Casos de uso

- Aplicacion web de dictado de inventarios en almacen: el modelo puede integrarse con `@huggingface/transformers` para transcribir notas de stock desde el microfono del navegador sin enviar audio a un servidor.
- Terminales o tablets de almacen sin conectividad: al ejecutarse con ONNX/WASM en CPU, permite dictar altas y bajas de stock en entornos con red intermitente.
- Integracion en herramientas Electron/Node: un proceso local puede transcribir grabaciones a 16 kHz y volcarlas a sistemas de gestion de inventario en formato estructurado simple.
- Prototipado rapido de asistentes de voz para operarios: la carga en una sola linea de pipeline y la descarga de ~130 MB facilitan pruebas sin GPU ni infraestructura.
- Filtrado o clasificacion de notas de voz cortas en lotes: chunks de hasta 30 s permiten procesar clips grabados por turnos de trabajo para auditoria de movimientos.
- Demostraciones educativas de ASR en navegador: sirve como ejemplo reproducible de cuantizacion Q8 en encoder y fp16 en decoder con verificacion documentada frente al fp32 de referencia.
- Evaluacion de fine-tunings de dominio: el repo es un punto de partida para comparar terminologia especializada frente a Whisper base en tareas de stock.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks publicos (WER, MMLU, GSM8K u otros) en la informacion disponible. El unico dato cuantitativo de validacion es la equivalencia de texto frente al modelo PyTorch fp32 en decodificacion greedy sobre los 24 audios del repo original: 24/24 coincidencias ignorando mayusculas y espacios.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el artefacto esta disenado para CPU/WASM, por lo que no requiere GPU.
- GPU recomendadas: no requeridas; la cuantizacion int8/uint8 en encoder y fp16 en decoder esta pensada para ejecucion en CPU.
- Ejecucion en consumer: cabe en cualquier equipo consumer al ser un modelo de ~74 M de parametros y ~130 MB de descarga total; funciona en navegadores modernos con WASM.
- Opciones de despliegue: `@huggingface/transformers` >= 4.x (Node y navegador) sobre ONNX Runtime Web. No se documentan configuraciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; dependera de la CPU y del navegador.
- Repositorio: tamano de 0,1 GB; la descarga del pipeline suma 129.991.396 bytes repartidos en 7 ficheros.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| export-for-browser-r01c6f14a (Whisper base afinado) | ~74 M | 30 s por chunk | Ingles | Apache 2.0 | ONNX/transformers.js |
| Whisper base original (OpenAI) | ~74 M | 30 s por chunk | Multilingue (en version base) | MIT | PyTorch y ONNX comunitarios |
| Whisper tiny | ~39 M | 30 s por chunk | Multilingue | MIT | PyTorch y ONNX comunitarios |
| Whisper small | ~244 M | 30 s por chunk | Multilingue | MIT | PyTorch y ONNX comunitarios |

Comparativa de rendimiento frente a estas alternativas: no disponible (no hay WER ni benchmarks publicados). La diferencia principal frente a Whisper base es el fine-tuning de dominio para notas de stock, la cuantizacion Q8 y el empaquetado para navegador.

## Limitaciones y advertencias

- Sesgo de dominio: el modelo esta afinado para notas de stock en almacen y puede transcribir peor conversaciones generales o vocabulario ajeno al dominio.
- Solo ingles; no se garantiza comportamiento en castellano ni en otros idiomas.
- Riesgo de alucinacion: como todo Whisper con decodificacion greedy, puede inventar texto ante silencio o ruido; la verificacion 24/24 se hizo sobre audios de ejemplo, no en condiciones reales de ruido de almacen.
- Ventana de audio segmentada en chunks de 30 s; no se documenta gestion de audios largos.
- No se han publicado evaluaciones de WER, latencia ni consumo de memoria, por lo que el rendimiento en produccion debe medirse por el usuario.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y no se ofrecen garantias.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente sin validacion comunitaria.
- La cuantizacion int8/uint8 puede degradar la precision en audio con ruido o habituales lejos del microfono; se recomienda comparar contra el modelo PyTorch fp32 antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/hf-index-slots/export-for-browser-r01c6f14a
- Modelo base: https://huggingface.co/hf-index-slots/fx-export-for-browser
- Documentacion de `@huggingface/transformers`: no disponible en la busqueda web proporcionada
- Paper de Whisper (OpenAI): no disponible en la busqueda web proporcionada
- Repositorio con `samples/` del modelo base: no disponible en la busqueda web proporcionada
