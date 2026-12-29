# litert-community/Zamba2-2.7B-instruct

## Resumen

Zamba2-2.7B-instruct en formato LiteRT-LM es la conversion a `.litertlm` del modelo instructivo Zyphra/Zamba2-2.7B-instruct, realizada por la comunidad litert-community para ejecucion en dispositivo (on-device) con el runtime LiteRT-LM de Google. El modelo original lo desarrolla Zyphra y pertenece a su familia Zamba2, caracterizada por una arquitectura hibrida que combina un backbone de escaneo selectivo Mamba2 con bloques transformer compartidos.

La relevancia de esta publicacion es practica: lleva un modelo instructivo de 2.7B parametros a un formato optimizado para edge, con una unica variante int8 de 2.80 GB que cabe en dispositivos moviles y SBC. La model card reporta mediciones reales en Raspberry Pi 5 (CPU, 4 hilos): 1.0 tok/s en decode, 15 tok/s en prefill y un TTFT de 18.46 s, ademas de 8/8 en una prueba de cordura en iPhone 17 Pro con backend CPU.

Existe un historico de versiones del archivo: el 2026-12-29 se sustituyo el archivo anterior por uno con el tokenizer corregido para evitar un error de generacion con emojis tras linea en blanco. La licencia es Apache 2.0 y el repo ocupa 14.0 GB, aunque el archivo de pesos int8 concreto es de 2.803.605.935 bytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: backbone Mamba2 de escaneo selectivo (54 capas) con dos bloques transformer compartidos aplicados alternativamente en 9 posiciones intercaladas |
| Parametros totales | 2.7B (segun nombre del modelo; desglose no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | int8 dinamica en lineales y embedding; convoluciones y scan en float; activaciones fp32 declaradas para GPU |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`), archivo unico `Zamba2-2.7B-instruct_int8.litertlm` de 2.80 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Zamba2 en su tamano intermedio: un backbone Mamba2 de escaneo selectivo con 54 capas y dos bloques transformer compartidos que se aplican de forma alternada en 9 posiciones intercaladas. Cada bloque aporta un conjunto de pesos de atencion y MLP, reutilizado en sus posiciones y especializado mediante adaptadores LoRA por posicion en el MLP. La atencion opera sobre la concatenacion del estado oculto corriente y los embeddings originales; a este tamano no se emplea rotary embedding.

Los detalles de entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. En cuanto a la conversion, la model card indica que el export en float coincide con el modelo HF en modo teacher-forced a lo largo de 48 posiciones de decode: top-1 y top-5 identicos en todas las posiciones, correlacion media de logits por posicion de 1.0000 y KL media cercana a 0. Se exportan seis firmas de prefill (1024, 256, 64, 16, 4 y 1) para que el runtime elija chunks ajustados. La conversion incluye ademas una correccion estructural: `transformers` (5.14.x y main a 2026-08-14) no puede cargar checkpoints Zamba2 de dos bloques porque `Zamba2Model.get_layers` asigna `block_id` por indice global de capa, mientras el layout del checkpoint sigue el orden de aparicion hibrido; el parche de conversion corrige esto.

## Capacidades

- Generacion de texto instructiva en un unico archivo `.litertlm` para inferencia on-device.
- Ejecucion en CPU y, con la variante declarada para GPU, en backend GPU del runtime LiteRT-LM.
- Plantilla de chat actualizada el 2026-09-21 para aceptar la forma de content-parts de litert-lm 0.18 (la forma de cadena no cambia).
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling, function calling, modo thinking, vision, audio y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Prueba de cordura de 8 preguntas superada 8/8 en todas las configuraciones probadas (CPU y GPU, litert-lm 0.15.0 y 0.16.0).
- Robustez frente a longitud de prompt verificada mediante barrido de chunks de prefill (rellenos CPU 12-51 y GPU 12-31, todos limpios).

## Casos de uso

- Asistentes de texto en Raspberry Pi 5: con 2.80 GB de archivo y el runtime LiteRT-LM, el modelo cabe en una SBC; las mediciones de la card (1.0 tok/s de decode, 15 tok/s de prefill) lo hacen apto para respuestas cortas o generacion asincrona, no para chat interactivo fluido.
- Aplicaciones moviles Android con backend CPU: el formato `.litertlm` y la API de litert-lm permiten integrar generacion de texto en una app sin servidor; el backend CPU es el camino probado.
- Pruebas de concepto de inferencia hibrida Mamba2 en edge: util para investigadores que quieran medir el comportamiento de una arquitectura Mamba2+transformer hibrida en CPU movil o SBC antes de escalar.
- Evaluacion de cuantizacion int8 en modelos pequenos: el archivo int8 dinamico con convs y scan en float sirve para comparar calidad frente al modelo HF original usando la verificacion teacher-forced reportada.
- Banco de pruebas de runtimes: la card documenta fallos concretos del runtime (error `Stable text shrunk compared to released.` con emojis tras linea en blanco en la version anterior del archivo, y reutilizacion de estado entre conversaciones en litert-lm 0.18.0), lo que lo convierte en un caso de regresion util para desarrolladores del runtime.
- Generacion offline en entornos sin red: el archivo unico descargable y ejecutable con `litert-lm run` encaja en escenarios desconectados donde no hay GPU ni servidor de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos de rendimiento medidos en dispositivo que reporta la model card son:

| Medicion | Dispositivo y configuracion | Resultado |
|---|---|---|
| Decode | Raspberry Pi 5, LiteRT-LM 0.16.1, CPU, 4 hilos | 1.0 tok/s |
| Prefill | Raspberry Pi 5, LiteRT-LM 0.16.1, CPU, 4 hilos | 15 tok/s |
| TTFT | Raspberry Pi 5, LiteRT-LM 0.16.1, CPU, 4 hilos | 18.46 s (2026-09-02) |
| Prueba de cordura 8 preguntas | CPU y GPU, litert-lm 0.15.0 y 0.16.0 | 8/8 en todas las configuraciones |
| Prueba compuesta 8 items | iPhone 17 Pro, backend CPU | 8/8, sin degeneracion |
| Coincidencia teacher-forced (48 posiciones) | Export float vs HF | top-1 y top-5 identicos, correlacion 1.0000, KL ≈ 0 |

## Requisitos de hardware

- Almacenamiento: archivo unico de 2.80 GB (`Zamba2-2.7B-instruct_int8.litertlm`, 2.803.605.935 bytes); el repo completo ocupa 14.0 GB.
- VRAM/RAM de inferencia: no cuantificada en la card; como referencia practica corre en Raspberry Pi 5 (CPU) e iPhone 17 Pro (12 GB, backend CPU).
- GPU recomendadas: no disponibles. El backend Metal no ejecuta este tamano en un telefono de 12 GB; en Galaxy S26, la creacion del motor GPU reinicio el telefono.
- Consumer GPU: no se proporcionan datos de ejecucion en GPU de escritorio; el runtime objetivo es edge (LiteRT-LM).
- Opciones de despliegue: `litert-lm run ./Zamba2-2.7B-instruct_int8.litertlm --prompt "..."` y con `--backend gpu --cache no`; se requiere litert-lm ≥ 0.15 y versiones recientes (0.21.0 en las pruebas del archivo nuevo). No hay informacion sobre vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: 1.0 tok/s decode y 15 tok/s prefill en Raspberry Pi 5 CPU 4 hilos; sin mediciones publicadas para otros dispositivos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / ejecucion | Licencia | Rendimiento reportado |
|---|---|---|---|---|---|
| litert-community/Zamba2-2.7B-instruct | 2.7B | no disponible | `.litertlm` int8, LiteRT-LM | Apache 2.0 | 8/8 cordura; 1.0 tok/s en Raspberry Pi 5 CPU |
| Zyphra/Zamba2-2.7B-instruct (original) | 2.7B | no disponible | Pesos HF/PyTorch | Apache 2.0 | Base de la conversion; logits coincidentes con el export |
| litert-community/Zamba2-1.2B | 1.2B | no disponible | `.litertlm` | Apache 2.0 | Mismo autor; conversion hermana de la familia Zamba2 |

No se dispone de datos de benchmarks ni de especificaciones detalladas de Zamba2-1.2B mas alla de su existencia como conversion hermana.

## Limitaciones y advertencias

- La model card advierte que la medicion de rendimiento corresponde a archivos anteriores; el archivo actual solo cambio el tokenizer, no los pesos ni el grafo.
- Archivo anterior al 2026-12-29: puede terminar una respuesta con el error `Stable text shrunk compared to released.` cuando aparece un emoji justo despues de una linea en blanco. Si se descargo antes de esa fecha, hay que volver a descargarlo con `hf download litert-community/Zamba2-2.7B-instruct Zamba2-2.7B-instruct_int8.litertlm --local-dir .`; las descargas parciales deben borrarse.
- `litert-lm run --from-huggingface-repo` reutiliza copias en `~/.litert-lm/cache/huggingface/`, incluso anteriores a la sustitucion o cortadas con versiones anteriores a 0.21.0; deben eliminarse manualmente.
- Bug de runtime en litert-lm 0.18.0: un Engine que ya ejecuto una conversacion reutiliza su estado recurrente al iniciar otra (reutiliza tokens de prompt compartidos y no resetea el estado). La card recomienda crear un Engine nuevo por conversacion; el arreglo aterrizo en main el 2026-11-03 y en v0.20.0, pero este modelo no se probo con Engine compartido en v0.20.0.
- Backend GPU: la creacion del motor GPU reinicio un Galaxy S26; el backend Metal no ejecuta este tamano en un telefono de 12 GB. El camino probado es CPU.
- `transformers` actual (5.14.x y main a 2026-08-14) no puede cargar checkpoints Zamba2 de dos bloques por un fallo de asignacion de `block_id`; para usar el modelo original hay que aplicar la correccion estructural.
- Idiomas soportados no documentados; no hay garantias de cobertura multilingue.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada, pero aplican los habituales de un modelo instructivo de 2.7B sin datos de evaluacion publicados.
- Licencia Apache 2.0: permite uso comercial, con las obligaciones habituales de atribucion y aviso de licencia; no se identifican restricciones adicionales en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Zamba2-2.7B-instruct
- Modelo base: https://huggingface.co/Zyphra/Zamba2-2.7B-instruct
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Ficha edge-compat con la medicion en Raspberry Pi 5: https://github.com/john-rocky/edge-compat/blob/main/cards/zamba2-2.7b-instruct/CARD.md
- Issue de conversaciones en un mismo Engine: https://github.com/google-ai-edge/LiteRT-LM/issues/3165
- Commit del arreglo en LiteRT-LM main: https://github.com/google-ai-edge/LiteRT-LM/commit/e1f86b05bf8a731331622a2622440e9f93d9a9f5
- Release LiteRT-LM v0.20.0: https://github.com/google-ai-edge/LiteRT-LM/releases/tag/v0.20.0
- Archivo anterior en el historial del repo: https://huggingface.co/litert-community/Zamba2-2.7B-instruct/tree/1f1b2f9b191f9c3e86c430321342aca62f9b8eb2
