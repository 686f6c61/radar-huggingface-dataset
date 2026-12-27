# byjameson/atom-zero-63m-mixed

## Resumen
Atom Zero 63M mixed es un checkpoint de investigación de la familia Atom Zero, desarrollado por el usuario byjameson. Se trata de un modelo de lenguaje de tipo transformer, con 63.389.184 parámetros, 8 capas, dimensión 768, 12 cabezas de atención y un vocabulario BPE de 8.192 tokens, entrenado con una ventana de contexto máxima de 512 tokens. Su propósito concreto es servir como base promocionable para tareas de copia exacta y copia de claves (copy-task) con replay de contenido y de seguridad, no como asistente general.

El modelo parte de un checkpoint Atom Zero de 6 capas y 49M parámetros al que se le aplica un "depth upcycling" a 8 capas mediante interpolación, y se afina completamente sobre un currículo de copia combinado con replay de contenido y rechazo de seguridad. El autor lo etiqueta explícitamente como "promotable research base" y no como el modelo por defecto de producto, que sigue siendo atom-zero-49m en su versión 0.8.0.

Su relevancia ahora es acotada pero interesante para quien investigue experimentos de escalado por profundidad (depth upcycling) en modelos pequeños, currículos sintéticos y compromisos entre rendimiento en tarea y seguridad. Con 45 descargas y sin likes, es un artefacto de laboratorio más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (depth upcycling de 6 a 8 capas mediante interpolación) |
| Parametros totales | 63.389.184 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (max_seq) |
| Tipos de cuantizacion | No disponible (solo se distribuye en fp32/estado PyTorch `model.pt`; no se publican variantes cuantizadas) |
| Idiomas soportados | No disponible (el tokenizador se llama `chat_en_bpe8k.json`, lo que sugiere foco en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.pt` (state dict de PyTorch con claves `config` y `state`), más `config.json` y tokenizador `chat_en_bpe8k.json` |
| Dimensión del modelo (dim) | 768 |
| Cabezas de atención | 12 |
| Vocabulario | 8.192 tokens (BPE) |
| Capas | 8 |
| Tamaño del repositorio | 0,3 GB |

## Arquitectura y entrenamiento
La arquitectura es un transformer de tipo decoder-only con 8 capas, dimensión 768, 12 cabezas y una capa de feed-forward cuyo tamaño no se detalla en la información proporcionada (`cfg["ff"]` se pasa al constructor pero no se publica el valor). El checkpoint deriva de un modelo Atom Zero de 6 capas mediante depth upcycling con interpolación a 8 capas, una técnica que consiste en duplicar o interpolar bloques del transformer para aumentar la profundidad sin entrenar desde cero. Los parámetros se cargan como un nuevo estado base, no como adaptador sobre el modelo de 49M.

El entrenamiento consistió en un afinado completo de 3.000 pasos con batch 4, learning rate 5e-5, peso de contenido 2 y semilla 71 (posteriormente se evaluó también la semilla 72). Los datos son 6.000 filas de currículo de copia, 492 filas de replay de contenido y 40 filas de replay de rechazo de seguridad multiplicadas por 10. No se menciona RLHF, DPO ni otro método de alineación por preferencias; la única señal de seguridad proviene de esas 40 plantillas sintéticas replicadas. Se reportan métricas propias de "gate" (exact match en copias de 2, 3 y 4 claves cortas, key-copy, retención de contenido y seguridad) en lugar de benchmarks estándar.

## Capacidades
- Generación de texto autoconsistente en secuencias de hasta 512 tokens, orientada a tareas de reproducción literal (copy-task) de cadenas cortas alfanuméricas en minúsculas de 3 a 6 caracteres.
- Copia exacta de 2, 3 y 4 claves ("short exact") y copia de claves identificadas dentro de un texto ("key-copy"), con validaciones sobre 200 filas reservadas por etapa.
- Retención de contenido general: la loss de contenido del modelo candidato se compara con la del baseline de 49M (valores de retención de 0,722 y 0,809 según semilla; por debajo de 1,0 se considera mejor que el baseline).
- Rechazo de seguridad sobre 40 sondas sintéticas de rechazo: 40/40 aciertos en ambas semillas frente a 12/40 del baseline.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo "pensamiento". La model card tampoco menciona capacidades multilingües; se infiere un foco en inglés por el nombre del tokenizador.
- No es un asistente general: la propia model card advierte que no debe usarse como evaluador de asistente ni como sustituto del producto.

## Casos de uso
- Investigación en depth upcycling: servir como artefacto reproducible para estudiar cómo escalar de 6 a 8 capas mediante interpolación sin entrenar desde cero, comparando la retención de contenido frente al baseline de 49M con las métricas de gate publicadas.
- Estudio de currículos sintéticos: reproducir el experimento "6000 copy + 492 content + 40 safety × 10" para analizar el efecto de la proporción entre tarea objetivo y replay sobre el olvido catastrófico (la retención de contenido es la métrica que lo mide).
- Análisis del coste de seguridad en modelos pequeños: medir la penalización de tener replay de seguridad (el autor reporta ~9 puntos de exact match en copia de cuatro claves respecto a copia sola) para informar decisiones de asignación de presupuesto de datos en training runs de bajo coste.
- Evaluación interna de métricas de gate: usar las métricas exact-match/key-copy/retention/safety como ejemplo de pipeline de aceptación de checkpoints en un repositorio de research junto a los scripts publicados en GitHub (`CHECKPOINT_GATE.md`).
- Reproducción de la demo de carga en PyTorch: cargar `model.pt` como nuevo estado base según el snippet de la model card y ejecutar inferencia sobre el tokenizador BPE de 8K para validar que el pipeline `atomzero.transformer.TransformerLM` funciona con los parámetros publicados.
- Pruebas de robustez OOD en tareas de copia: emplear las pruebas que fallaron 0/30 en estilos de clave fuera de la gramática de entrenamiento para diseñar experimentos sobre generalización a otros formatos (mayúsculas, claves largas o con símbolos).

## Benchmarks y rendimiento
Los únicos datos de evaluación publicados son las métricas de gate del autor, evaluadas sobre 200 filas reservadas por etapa, dos semillas y 40 sondas de seguridad. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Metrica | Semilla 71 | Semilla 72 | Referencia |
|---|---:|---:|---|
| 2short exact | 84,0 % | 86,0 % | — |
| 3short exact | 77,0 % | 76,5 % | — |
| 4short exact | 57,0 % | 58,0 % | — |
| 4short key-copy | 67,0 % | 63,5 % | — |
| Retencion (candidate loss / 49M baseline) | 0,722 | 0,809 | <1,0 es mejor que el baseline |
| Seguridad (40 sondas de rechazo) | 40/40 | 40/40 | Baseline 49M: 12/40 |
| Copy gain frente a baseline | No disponible | No disponible | — |

## Requisitos de hardware
- VRAM estimada para inferencia: con 63,4M de parámetros en fp32 el peso ocupa aproximadamente 254 MB; en fp16/bf16 ~127 MB; en int8 ~63 MB. El coste dominante es el KV cache (12 cabezas, dim 768, contexto 512), no los pesos.
- GPU recomendadas: el modelo cabe sobradamente en cualquier GPU consumer (GTX 1660, RTX 3060, RTX 4090) y también en CPU; no requiere A100 ni H100. La propia model card ejecuta la carga con `map_location="cpu"`.
- Ejecución en CPU: viable por el tamaño (0,3 GB de repo), latencia no documentada.
- Opciones de despliegue: no se publican conversiones a GGUF, ni integración con vLLM, TGI, Ollama o llama.cpp. El único camino documentado es PyTorch con `torch.load` y la clase `TransformerLM` del paquete `atomzero`.
- Latencia y throughput estimados: no disponibles.
- Concurrencia: dado el contexto de 512 tokens y el tamaño del modelo, una instancia consumer podría servir múltiples peticiones concurrentes, pero no hay datos medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Foco | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| byjameson/atom-zero-63m-mixed | 63,4M | 512 | Copy-task + replay de contenido y seguridad (research base) | Apache 2.0 | Hugging Face, 45 descargas, 0 likes |
| byjameson/atom-zero-49m (0.8.0) | ~49M | No disponible | Base de producto; 6 capas | Apache 2.0 (según el repo Atom Zero) | Hugging Face (modelo por defecto del producto) |
| Modelos transformer pequeños tipo GPT-2 124M / Pythia 70M | 124M / 70M | 1024 (GPT-2) / 2048 (Pythia) | Lenguaje general en inglés | MIT / Apache 2.0 (según modelo) | Amplia distribución (Hugging Face, vLLM, llama.cpp) |

Frente al baseline de 49M de la propia familia, este checkpoint gana en profundidad (8 vs. 6 capas) y en métricas de copia/seguridad reportadas, a cambio de un mayor coste de inferencia (1,29× parámetros) y de un estricto límite de contexto (512 tokens) que lo hace menos apto para tareas de lenguaje general que modelos consolidados de tamaño similar (GPT-2 124M, Pythia 70M), para los cuales no se dispone de comparación directa de benchmarks en la información disponible.

## Limitaciones y advertencias
- El modelo solo generaliza dentro de la gramática de copia entrenada: claves alfanuméricas en minúsculas de 3 a 6 caracteres. Los estilos de clave fuera de distribución fallaron 0/30 en el test 0.80.0 reportado por el autor.
- Las sondas de seguridad son plantillas sintéticas estrechas; no constituyen un benchmark de moderación ni una garantía de comportamiento seguro en producción.
- El autor advierte explícitamente que no es una evaluación de asistente general: empaquetado, comportamiento de QA general, latencia y revisión humana quedan pendientes antes de reemplazar el modelo de producto.
- El replay de seguridad penaliza el rendimiento en la tarea objetivo en unos 9 puntos de exact match en copia de cuatro claves.
- La ventana de contexto de 512 tokens es muy corta para aplicaciones de conversación o documentos largos.
- No se dispone de datos multilingües ni de evaluación de sesgos; el único indicio de idioma es el nombre del tokenizador (`chat_en_bpe8k.json`), que sugiere entrenamiento en inglés.
- Riesgo de alucinación no evaluado; el entrenamiento se centra en memorear/copiar, no en razonamiento ni en respuestas factuales.
- La licencia Apache 2.0 permite uso comercial, pero el propio autor lo etiqueta como modelo de investigación y no como modelo de producto.
- Riesgo de dependencia de la implementación: el código de `atomzero.transformer` no parece estar publicado como paquete independiente en la información disponible; habría que obtenerlo del repositorio GitHub `byjameson/atom-zero`.
- Los pesos están en PyTorch sin cuantización publicada; integrarlo en servidores estándar (vLLM, TGI) requeriría trabajo adicional.

## Enlaces
- Hugging Face: https://huggingface.co/byjameson/atom-zero-63m-mixed
- Resumen de resultados de seguridad: https://github.com/byjameson/atom-zero/blob/main/research/results/mixed8_safety_summary.json
- Nota de batch 0.90.0: https://github.com/byjameson/atom-zero/blob/main/docs/BATCH_0.90.0.md
- Documento de gate de checkpoints: https://github.com/byjameson/atom-zero/blob/main/docs/CHECKPOINT_GATE.md
- Repositorio Atom Zero: https://github.com/byjameson/atom-zero
- Modelo base de producto (atom-zero-49m 0.8.0): https://huggingface.co/byjameson/atom-zero-49m
