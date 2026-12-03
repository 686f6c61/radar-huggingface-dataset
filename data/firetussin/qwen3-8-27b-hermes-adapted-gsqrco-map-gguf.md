# firetussin/Qwen3.8-27B-hermes-adapted-GSQRCO-map-GGUF

## Resumen

Qwen3.8-27B-hermes-adapted-GSQRCO-map-GGUF es una cuantización comunitaria en formato GGUF del modelo Qwen/Qwen3.8-27B de Alibaba Qwen, con un adaptador LoRA de tipo Hermes (orientado a agentes) fusionado previamente a la cuantización. El autor de la subida es el usuario firetussin, y el adaptador procede de harness-hub. El objetivo declarado es ofrecer builds de bajo peso (entre 8,4 y 11,8 GB) para equipos con poca memoria, manteniendo la arquitectura híbrida del modelo base.

El modelo base tiene 26.895.998.464 parámetros (unos 26,9 mil millones), arquitectura híbrida con 64 capas de las cuales solo 16 son de atención completa y el resto son capas de atención lineal con estado fijo, lo que reduce drásticamente la caché KV. La ventana de contexto máxima es de 262.144 tokens (262K), con un coste de caché KV de aproximadamente 64 KiB por token en f16.

La relevancia de esta ficha es doble: por un lado, demuestra una técnica de "trasplante de asignación" de cuantización (reutilizar el mapa de tipos por tensor y la imatrix de ISTA-DASLab sobre pesos cuantizados con llama-quantize estándar); por otro, advierte explícitamente de que el adaptador fue entrenado en BF16 y que las cuantizaciones de 2,5 a 3,5 bits por peso pueden desviarse de los resultados reportados por el autor del adaptador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (atención completa + atención lineal), 64 capas, 16 de atención completa |
| Parámetros totales | 26.895.998.464 (~26,9 B) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 262.144 tokens (máximo); ejemplos de uso a 32K |
| Tipos de cuantización | IQ2_XS (2,50 bpw), IQ2_S (2,75 bpw), IQ3_XXS (3,00 bpw), IQ3_S (3,50 bpw); mezcla interna IQ2–IQ4, Q-types y BF16 para tensores sensibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); mmproj BF16 para visión |
| Tamaño de archivos | 8,42 GB / 9,26 GB / 10,09 GB / 11,77 GB; mmproj 0,93 GB |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3.8-27B |
| Adaptador | harness-hub/Qwen3.8-27B-hermes-adapted (LoRA fusionado) |
| Cabecera MTP | no incluida (sin decodificación especulativa multi-token) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura híbrida: de sus 64 capas, solo 16 usan atención completa y las 48 restantes son capas de atención lineal con un estado recurrente de tamaño fijo. Esta combinación reduce el coste de la caché KV a unos 64 KiB por token en f16, muy por debajo de un transformer denso equivalente. El adaptador Hermes de harness-hub se entrenó sobre los pesos BF16 del modelo base y está orientado a flujos de agentes; su model card recomienda desactivar el modo de razonamiento (reasoning off) y usar cuantizaciones Q8_0 por la deriva que introducen los bits bajos.

El proceso de cuantización de esta subida se realizó íntegramente en CPU: fusión del LoRA con PEFT `merge_and_unload()`, conversión a GGUF con `convert_hf_to_gguf.py` en modo sin fusión de tensores (para conservar las 851 entradas del mapa de ISTA-DASLab) y cuantización con `llama-quantize` estándar usando la imatrix de ISTA y los ficheros de tipos por tensor convertidos a regex ancladas. No se ejecutó GSQ ni se reentrenó RCO: solo se reutiliza el mapa de asignación de bits y la imatrix. El resultado son pesos cuantizados por llama.cpp estándar, no los pesos GSQ originales de ISTA.

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo (hasta 262K tokens).
- Capacidades de agente y razonamiento multi-paso, potenciadas por el adaptador Hermes.
- Soporte de tool calling / function calling (heredado del modelo base y del adaptador orientado a agentes).
- Entrada de imagen a texto mediante el proyector mmproj BF16 del modelo base (no probado en estos builds).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento (etiquetas think) disponible en el modelo base, pero el autor recomienda desactivarlo (`--reasoning off` o `{"enable_thinking": false}`) por coherencia con el entrenamiento del adaptador.
- Sin cabecera MTP: no admite decodificación especulativa multi-token nativa, aunque se puede usar un modelo draft externo (el autor probó con uno de 1,27 GB).

## Casos de uso

- Asistente de agentes en local: el adaptador Hermes y el soporte de tool calling permiten construir agentes que ejecutan funciones y razonan en varios pasos sobre hardware de consumo, con contexto de 32K y ~11-12 GB de memoria total en IQ2_XS.
- Atención al cliente automatizada: la ventana de 262K tokens y la caché KV reducida (~64 KiB/token) permiten mantener conversaciones largas con historial extenso sin disparar el consumo de memoria.
- Procesamiento de documentos largos con imagen: usando el mmproj se puede alimentar el modelo con capturas, formularios o páginas escaneadas junto a texto, aunque el autor advierte que la visión no está probada en estos builds.
- Despliegue en equipos sin GPU: los builds están pensados para CPU y memoria unificada; el autor midió el arranque en un Mac mini M6 de 32 GB, por lo que encaja en estaciones de trabajo modestas.
- Prototipado de pipelines de código y razonamiento: el modelo base cubre generación de código y matemáticas, y el adaptador añade orientación a agentes para integrarse en flujos de CI/CD o automatización de tareas.
- Investigación sobre cuantización de bajo bit: estos ficheros sirven como caso de estudio de "trasplante de asignación" (mapa de ISTA sobre pesos llama-quantize) y de la deriva que introduce fusionar un LoRA antes de cuantizar a 2,5-3,5 bpw.
- Evaluación comparativa de adaptadores: útil para medir cuánto se degrada un adaptador entrenado en BF16 al pasar a IQ2/IQ3 en tareas de agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que solo se ha ejecutado "un pequeño conjunto de benchmarks en una máquina" y remite a la pestaña Community para resultados de terceros. No se ofrecen cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM/memoria estimada: IQ2_XS ~11,5 GB sin draft ni mmproj; IQ2_S ~12,4 GB; IQ3_XXS ~13,4 GB; IQ3_S ~15,3 GB. Añadir 0,93 GB si se carga el mmproj y ~1,27 GB si se usa un modelo draft.
- Regla práctica del autor: tamaño de archivo + caché KV para el contexto + ~1 GB de buffers (+0,93 GB de mmproj).
- Caché KV: ~64 KiB/token en f16; 8K = 0,5 GiB, 32K = 2 GiB, 128K = 8 GiB, 262K = 16 GiB (la mitad en q8_0).
- Medición real: Mac mini M6 con 32 GB de memoria unificada y motor Splash; asignación de arranque entre 13,7 GB (IQ2_XS) y 17,5 GB (IQ3_S) con contexto de 241K-262K, mmproj y draft cargados.
- GPU recomendadas: no disponibles en la información proporcionada; el autor solo probó CPU/memoria unificada. Por tamaño, IQ2_XS a 32K debería caber en GPUs de 12-16 GB (RTX 4060 Ti 16 GB, RTX 4070 Ti Super, RTX 4080) y en A100/H100 sin problema, pero no hay mediciones publicadas.
- Despliegue: llama.cpp (`llama-server`, `llama-cli`), con `--jinja --reasoning off`; compatible con endpoints. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (IQ2_XS a IQ3_S) | ~26,9 B | 262K | 2,5-3,5 bpw GGUF | Apache 2.0 | Adaptador Hermes fusionado; sin MTP; visión no probada |
| ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF | ~26,9 B | 262K | GSQ/RCO propietario | Apache 2.0 (según base) | Pesos GSQ originales; referencia del mapa e imatrix reutilizados |
| 0bserverx/Qwen3.8-27B-Heretic-GSQ-RCO-GGUF | ~26,9 B | 262K | GSQ/RCO | Apache 2.0 (según base) | Otra release comunitaria con el mismo enfoque de trasplante |
| vmarcelo/Sabi-Noema-IQ3_S-GSQ-RCO-GGUF | ~26,9 B | 262K | IQ3_S GSQ-RCO | Apache 2.0 (según base) | Variante IQ3_S con trasplante de asignación |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No son los pesos GSQ de ISTA: solo se reutilizan el mapa de asignación y la imatrix; los pesos se cuantizaron con llama-quantize estándar, sin ejecutar GSQ ni RCO.
- Sin cabecera MTP: no hay decodificación especulativa multi-token nativa.
- Deriva por cuantización: el adaptador se entrenó en BF16 y su card advierte de que los bits bajos "se desvían más", recomienda Q8_0 y señala que las versiones GGUF no se han reevaluado. Estos ficheros son de 2,5-3,5 bpw.
- Modo de razonamiento: debe mantenerse desactivado para alinearse con el entrenamiento del adaptador.
- Visión no probada: el mmproj es del modelo base y el LoRA no tocó visión; úsese solo si se necesita entrada de imagen.
- Pruebas limitadas: un único conjunto pequeño de benchmarks en una sola máquina; el autor pide compartir resultados en la pestaña Community.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; aplican los del modelo base y el adaptador.
- Idiomas: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del adaptador por separado.
- Algunas aplicaciones autoajustan el contexto al máximo y disparan el consumo de memoria; fijar `-c` explícitamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/firetussin/Qwen3.8-27B-hermes-adapted-GSQRCO-map-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador Hermes: https://huggingface.co/harness-hub/Qwen3.8-27B-hermes-adapted
- GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF
- Release comunitaria de 0bserverx: https://huggingface.co/0bserverx/Qwen3.8-27B-Heretic-GSQ-RCO-GGUF
- Release comunitaria de vmarcelo: https://huggingface.co/vmarcelo/Sabi-Noema-IQ3_S-GSQ-RCO-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Papers citados en los tags: arxiv:2604.18556 y arxiv:2605.00649 (no verificados en la información disponible)
