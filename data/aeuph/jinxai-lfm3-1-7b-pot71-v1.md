# AEUPH/jinxai-lfm3-1.7b-pot71-v1

## Resumen

AEUPH/jinxai-lfm3-1.7b-pot71-v1 es una compilación cuantizada del modelo base LiquidAI/LFM3-1.7B, publicada por el usuario AEUPH bajo la familia JINXAI EISEN-NC7. El modelo aplica una cuantización de precisión ultra baja (aproximadamente 3,324 bits por peso) mediante un codebook de potencias de dos en puntos fijos por fila, complementada con un 2 % de valores de escape en FP16 sin recortar. El resultado es un artefacto de 1,06 GB que reduce el tamaño de los pesos originales en un factor de 3,05x respecto a los 3,22 GB del modelo en formato raw.

La relevancia actual de esta ficha radica en que permite ejecutar un modelo conversacional de 1,7 mil millones de parámetros en hardware muy limitado, con un coste de memoria cercano al de un modelo de 300-500 millones de parámetros en FP16. Está orientado a desarrolladores que quieren integrar generación de texto en entornos con restricciones de VRAM o de almacenamiento, y viene acompañado de un cargador personalizado (`pot71_loader.py`) y de metadatos de telemetría por capa.

La información disponible es escasa y proviene casi exclusivamente de la model card y de los metadatos de Hugging Face. No se detallan parámetros activos, idiomas soportados ni resultados de benchmarks estándar como MMLU o HumanEval, que se marcan como no disponibles.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada; se infiere transformer del modelo base LiquidAI/LFM3-1.7B |
| Parametros totales | 1,7 mil millones (heredado de LFM3-1.7B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Codebook power-of-two per-row ({0, ±s, ±2s, ±4s}, s = 2^e con exponente int8) de 3 bits más 2 % de escapes FP16; aproximadamente 3,324 bpw |
| Idiomas soportados | No disponible |
| Licencia | other (condiciones no detalladas en la información disponible) |
| Formato de pesos | safetensors (`model.pot71.safetensors`), con tensores packed, exponentes int8 y escapes FP16 |
| Numero de capas cuantizadas | 142 (144 tensores frontera mantenidos sin pérdida) |
| Tamano del repositorio | 1,2 GB |
| Libreria | safetensors (con código personalizado para desempaquetado) |
| Similitud coseno media | 0,981593 |
| Retencion de superpesos atipicos | 1,0 |
| SHA-256 del modelo | 28140ab1b06c48ece93885da98e4b114e11dd46d933b57d5cd2126a514baf17b |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a LiquidAI/LFM3-1.7B, un modelo de 1,7 mil millones de parámetros del que esta versión es un afinado cuantizado. La información proporcionada no detalla el tipo exacto de bloque (transformer, SSM o híbrido), el número de capas, las dimensiones ocultas ni la longitud de contexto nativa. Tampoco se describen los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO. No se indica ninguna innovación arquitectónica adicional.

La contribución técnica específica de esta versión es el esquema de cuantización PoT 7+1 (power-of-two 7+1). Cada fila de las capas lineales cuantizadas se representa con un codebook de 7 niveles de 3 bits más un nivel de escape: los niveles son {0, ±s, ±2s, ±4s}, donde `s = 2^e` y `e` es un exponente int8 por fila. Adicionalmente, un 2 % de los elementos por fila se almacenan como valores FP16 sin recortar, seleccionados por magnitud de peso (`|w|`). El resultado son aproximadamente 3,324 bits por peso en las capas lineales. Las capas frontera (embeddings, normas, `lm_head` y sesgos) se mantienen sin cuantizar con sus nombres y dtypes originales. Los pesos originales pasan de 3,22 GB a 1,06 GB, una reducción de 3,05x. La decodificación se realiza mediante `unpack_pot71(packed_u8, exp_i8, esc_fp16, shape)`.

## Capacidades

- Generación de texto en modo conversacional, según el pipeline declarado (`text-generation`, `conversational`).
- Razonamiento y generación de código: la información disponible no confirma estas capacidades de forma explícita, aunque son habituales en el modelo base.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo se asocia a la etiqueta `mcp` y a un gateway MCP 2.0 en los enlaces de la familia, lo que sugiere integración con agentes, pero no se detalla el mecanismo.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo de razonamiento, visión, audio): no disponible.
- Compatibilidad de despliegue con GPU verificadas: el autor enlaza a una página de benchmarks en GPU, pero no se detallan resultados en la model card.

## Casos de uso

- Atención al cliente automatizada en entornos con hardware limitado: el modelo ocupa 1,06 GB en disco y puede cargarse en GPUs de consumo o incluso en CPU, lo que permite desplegar un asistente conversacional multi-turno en dispositivos sin VRAM dedicada. La longitud de contexto, sin embargo, no está indicada.
- Generación de texto en un portátil o mini-PC: con un peso de 3,324 bpw, el modelo es apto para ejecutarse en un portátil con GPU integrada o en CPU, útil para prototipado de aplicaciones conversacionales sin infraestructura de servidor.
- Prototipado de agentes MCP: el autor publica un gateway MCP 2.0 y etiqueta el modelo con `mcp`; un desarrollador puede conectar el modelo a ese gateway para explorar flujos agente-herramienta, siempre que se valide el soporte real de tool calling.
- Experimentación con cuantización extrema: investigadores que estudian los límites de la cuantización power-of-two encontrarán el codebook PoT 7+1 y el mecanismo de escapes FP16 como objeto de estudio, con métricas de similitud coseno (0,981593) y retención de superpesos (1,0) publicadas.
- Evaluación de degradación de calidad: la model card publica perplejidad en un corpus de 6 textos (PPL 357,11 frente a 171,41 del FP16), lo que permite usar el modelo como referencia en estudios de robustez frente a cuantización agresiva.
- Despliegue en pipelines de CI/CD para pruebas de regresión: al ser un checkpoint pequeño con un cargador personalizado, se puede integrar en tests automatizados que validen la salida del modelo antes de actualizaciones de un sistema conversacional.
- Educación y demostraciones offline: el tamaño reducido facilita distribuir el modelo junto con un cuaderno de demostración que muestre la carga y el desempaquetado por capa mediante `pot71_loader.py`.

## Benchmarks y rendimiento

La model card publica únicamente una tabla de perplejidad medida con un protocolo propio (fp16, 6 textos fijos de 2.837 bytes UTF-8, RTN zero-shot, selección del 2 % de aristas por saliencia de activación `|w| * activation_L2`, `lm_head` sin cuantizar, en NVIDIA A16, 412 tokens, sin plantilla de chat):

| Régimen | bpw | PPL | BPB | Top-1 vs FP16 | Top-5 vs FP16 | KL vs FP16 |
|---|---:|---:|---:|---:|---:|---:|
| FP16 baseline | 16,00 | 171,41 | 1,923 | 100,0 % | 100,0 % | 0,000 |
| PoT71_2pctEsc_3.26b | 3,26 | 357,11 | 2,197 | 49,3 % | 79,4 % | 1,097 |

Nota del autor: la medición de PPL seleccionó el 2 % de aristas con `|w| * activation_L2`, mientras que esta versión empaqueta el 2 % de aristas solo por `|w|`, por lo que los pesos desplegados pueden diferir ligeramente de los de la medición de PPL.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 1,06 GB en el formato PoT 7+1; durante la inferencia hay que sumar el estado de activaciones, búferes de atención y el proceso de desempaquetado por capa, por lo que el pico real debe validarse experimentalmente (no se proporciona).
- GPU recomendadas: la model card menciona ejecución en NVIDIA A16 para las mediciones de PPL; no se indican otras GPU recomendadas.
- Cabida en GPU de consumo: por tamaño de pesos (1,06 GB), es compatible con GPUs de consumo con 6 GB o más de VRAM si el desempaquetado se hace por capa, aunque no se aporta confirmación empirica.
- Opciones de despliegue: se requiere código personalizado (`pot71_loader.py`) para desempaquetar; no se declara compatibilidad directa con vLLM, llama.cpp, Ollama o TGI. El autor publica un Space de agente interactivo (ver enlaces).
- Latencia y throughput estimados: no disponibles.
- Nota importante: el guardado en safetensors se acompaña de `custom_code`, lo que implica que las herramientas de inferencia estándar no cargarán el modelo sin ese código de desempaquetado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LiquidAI/LFM3-1.7B (base) | 1,7 mil millones | No disponible | PPL 171,41 en el corpus del autor | No disponible en esta ficha | Hugging Face |
| AEUPH/jinxai-lfm3-1.7b-pot71-v1 | 1,7 mil millones | No disponible | PPL 357,11; BB 2,197; similitud coseno 0,9816 | other | Hugging Face (0 descargas, 0 likes en el momento de la ficha) |
| Alternativas de 1-2 mil millones en cuantización estándar (p. ej. formatos GGUF Q4) | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con terceros modelos cuantizados de tamaño similar no está respaldada por datos proporcionados; los únicos datos empíricos disponibles son las métricas del propio autor frente al baseline FP16.

## Limitaciones y advertencias

- Degradación de calidad medible: la perplejidad se más que duplica (357,11 frente a 171,41) y el Top-1 frente a FP16 cae al 49,3 %, con un KL de 1,097. Para producción, la calidad puede ser insuficiente en tareas sensibles.
- Discrepancia entre el protocolo de medición y el archivo publicado: la PPL se midió seleccionando escapes por saliencia de activación, pero el release empaqueta los escapes solo por magnitud, por lo que el rendimiento desplegado puede no coincidir con el medido.
- Dependencia de código personalizado: el formato PoT 7+1 no es estándar; requiere `pot71_loader.py`, y cualquier integración con vLLM, llama.cpp o similares exige escribir un adaptador.
- Licencia "other": no se detallan las condiciones de uso comercial ni las obligaciones de atribución, por lo que es imprescindible consultar los términos completos antes de usar el modelo en producción.
- Idiomas: no se especifican los idiomas soportados, lo que impide evaluar su comportamiento en castellano u otros idiomas sin pruebas propias.
- Contexto: no se indica la longitud de contexto máxima, un dato crítico para aplicaciones conversacionales o de documentos largos.
- Sesgos: no se han documentado sesgos conocidos; al tratarse de una cuantización del modelo base, heredará los sesgos y las alucinaciones potenciales de ese base, no evaluados en la información disponible.
- Riesgo de alucinación: la cuantización tan agresiva con Top-1 de 49,3 % aumenta el riesgo de salidas incoherentes o incorrectas.
- Adopción mínima: 0 descargas y 0 likes en el momento de la ficha, sin revisión independiente ni comunidad que valide el formato.
- Procedencia: el modelo se publica en un repositorio de usuario (AEUPH) y no se aportan referencias revisadas por pares sobre el esquema PoT 7+1.

## Enlaces

- Hugging Face: https://huggingface.co/AEUPH/jinxai-lfm3-1.7b-pot71-v1
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Space de agente interactivo: https://huggingface.co/spaces/AEUPH/jinxai-nc5-ue-pro-agent-studio
- Benchmarks verificados en GPU: https://mcp.dubwarz.live/benchmarks
- Gateway MCP 2.0: https://mcp.dubwarz.live/MCP
