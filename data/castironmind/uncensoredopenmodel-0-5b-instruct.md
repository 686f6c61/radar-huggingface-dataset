# CastIronMind/UncensoredOpenModel-0.5b-Instruct

## Resumen

UncensoredOpenModel-0.5b-Instruct es un modelo de lenguaje denso de 485 millones de parámetros desarrollado por CastIronMind, publicado como sibling SFT del modelo base `CastIronMind/UncensoredOpenModel-0.5b`. Se trata de un transformer decoder-only de 21 capas entrenado desde cero con Grouped-Query Attention y MLP, sobre un total de 50.400 millones de tokens de texto crudo, seguido de una fase de Supervised Fine-Tuning sobre 987 millones de tokens de datos públicos de diálogo, rol e instrucciones.

Su relevancia radica en dos características poco habituales: por un lado, no ha recibido ningún tipo de alineación de seguridad (sin RLHF, sin DPO, sin filtrado), lo que el autor describe como un modelo "sin rechazos"; por otro, está diseñado específicamente para escritura creativa, roleplay y contenido para adultos. Con 0,5B de parámetros y cuantizaciones GGUF disponibles, apunta a despliegue en dispositivos de borde y GPU de consumo.

El modelo está orientado a un nicho concreto: ficción interactiva, fanfiction y juegos de rol conversacionales, con soporte declarado para inglés y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso, 21 capas, Grouped-Query Attention, MLP |
| Parametros totales | 485.013.120 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (pesos publicados en fp32); cuantizaciones GGUF publicadas en repo separado |
| Idiomas soportados | en, ru |
| Licencia | Apache-2.0 (la model card menciona "MIT / Apache-2.0") |
| Formato de pesos | safetensors (fp32, 1.94 GB), .pt (state dict crudo) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 21 capas con Grouped-Query Attention y MLP, entrenado desde cero sobre 8 GPU Tesla V100 de 32 GB. La pretensión del autor es explícita: no se parte de ningún modelo existente, sino que se entrena el modelo base sobre 50.400 millones de tokens de texto crudo (fanfiction, foros, imageboards, libros, código, wikis) hasta el paso 48.071.

Sobre ese checkpoint base se aplica una fase de Supervised Fine-Tuning entre los pasos 48.071 y 49.951 (987 millones de tokens) con datos públicos de diálogo, roleplay e instrucciones, sin trazas de razonamiento y sin ninguna etapa de RLHF, DPO ni filtrado de seguridad. El autor insiste en que el modelo es "no alineado desde el primer token". El tokenizador es un BPE a nivel de byte de 32.768 tokens, y el formato de prompt emplea etiquetas especiales `<system>`, `<user>` y `<assistant>` concatenadas sin espacios, con parada en `</assistant>` (id 13) o `<eos>`.

## Capacidades

- Generación de texto conversacional multi-turno siguiendo el formato de etiquetas `system`/`user`/`assistant`.
- Escritura creativa y narrativa: ficción, fanfiction y roleplay de personajes.
- Contenido adulto explícito sin filtros ni rechazos (el autor lo advierte expresamente).
- Conversación en inglés y ruso.
- Instrucciones simples mediante SFT (sin trazas de razonamiento preservadas).
- No se declara soporte de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Roleplay conversacional de personajes: el modelo está entrenado específicamente sobre datos de rol y fanfiction, con un formato de prompt de turnos encadenados, adecuado para personajes con vocabulario y registro consistente.
- Escritura de fanfiction asistida: como de 0,5B y ejecutable en local, es viable usarlo como generador de borradores y completar escenas de ficción en ciclos rápidos.
- Proyectos de investigación sobre modelos no alineados: permite estudiar comportamiento sin refusals, sesgos de corpus y efectos de SFT sin RLHF, al ser entrenado desde cero con datos documentados.
- Despliegue en dispositivos de borde: 485M de parámetros en fp32 ocupan unos 1,94 GB, y las GGUF citadas permiten ejecución en hardware modesto sin GPU dedicada.
- Generación de texto en ruso: uno de los pocos modelos pequeños de 0,5B que declara soporte de ruso junto con inglés, útil para experimentos bilingües de bajo coste.
- Base para fine-tuning comunitario: al estar publicada la base y las recetas de SFT, sirve como punto de partida para ajustes de personaje o de estilo con datasets propios.
- Evaluación de perplejidad y BPC: el autor publica evaluación en su propio conjunto BenchText, útil para comparar modelos pequeños en tareas de predicción de siguiente carácter.

## Benchmarks y rendimiento

La model card referencia gráficas de benchmark (BPC medio en BenchText, conjunto propio del autor), pero no se han incluido valores numéricos en la información proporcionada.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Pesos fp32: aproximadamente 1,94 GB de VRAM/modelo en memoria.
- Cuantizaciones GGUF publicadas en repo separado, que reducen la huella por debajo del GB y permiten inferencia en CPU.
- GPU recomendadas: el autor entrenó con 8×Tesla V100 32GB; para inferencia basta una GPU de consumo como una RTX 3060 o superior en fp32, y GPUs de gama baja o CPU con las GGUF.
- Cabe en GPU de consumo actuales (RTX 30/40 series) sin problema por tamaño.
- Opciones de despliegue: transformers con `trust_remote_code=True`; GGUF para llama.cpp/Ollama; no se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| UncensoredOpenModel-0.5b-Instruct | 485M | no disponible | Apache-2.0 | Base propia entrenada desde cero, sin alineación |
| CastIronMind/UncensoredOpenModel-0.5b | 485M | no disponible | Apache-2.0 (según repo) | Modelo base antes de SFT |
| Qwen2.5-0.5B-Instruct | ~494M | no disponible en esta ficha | Apache-2.0 | Alternativa establecida de 0,5B con alineación y soporte multilingüe amplio |
| SmolLM2-360M-Instruct | 360M | no disponible en esta ficha | Apache-2.0 | Modelo pequeño alineado, mayor cobertura de instrucciones |

## Limitaciones y advertencias

- Ausencia total de alineación de seguridad: el modelo no rechaza peticiones y reproduce contenido adulto extremadamente explícito del corpus.
- Riesgo elevado de alucinación: con 485M de parámetros y 50,4B tokens de entrenamiento, la capacidad de razonamiento factual es limitada.
- Sesgos de corpus: los datos de pretraining incluyen foros e imageboards sin depuración, con los sesgos y toxicidad asociados.
- Idiomas limitados a inglés y ruso; el español y otros idiomas no están soportados de forma declarada.
- Longitud de contexto no documentada; el formato multi-turno requiere atención a los tokens especiales para no romper la conversación.
- Licencia: se declara Apache-2.0 con verificación de copyright, aunque la model card menciona "MIT / Apache-2.0" de forma ambigua.
- La model card se marca como "not-for-all-audiences": no apta para menores ni para entornos productivos sin moderación.
- El repo requiere `trust_remote_code=True` por código personalizado (`modeling_uncensoredopenmodel.py`), lo que implica auditar el código antes de ejecutarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CastIronMind/UncensoredOpenModel-0.5b-Instruct
- Modelo base: https://huggingface.co/CastIronMind/UncensoredOpenModel-0.5b
- Cuantizaciones GGUF: https://huggingface.co/CastIronMind/UncensoredOpenModel-0.5b-Instruct-GGUF-Qwen4Max-Claude-Roleplay-NSFW
