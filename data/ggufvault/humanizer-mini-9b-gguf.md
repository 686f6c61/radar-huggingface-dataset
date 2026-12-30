# ggufvault/humanizer-mini-9b-GGUF

## Resumen

`ggufvault/humanizer-mini-9b-GGUF` es una colección de pesos cuantizados en formato GGUF del modelo `ecogpt/humanizer-mini-9b`, una variante destilada y orientada a la generación de texto con "voz de escritura" humana (humanizer) y capacidades multimodales de imagen-texto. La ficha corresponde a la edición cuantizada publicada por ggufvault, pensada para despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo base deriva de la línea Qwen3.5-9B y emplea la arquitectura `Qwen3_5ForConditionalGeneration`, con 8.953.803.264 parámetros en los metadatos del Hub y 2,69B parámetros activos según la model card (lo que sugiere una arquitectura MoE, aunque la model card no lo detalla explícitamente). Incluye un proyector multimodal (`mmproj`) para entrada de imagen, y está orientado a tareas de reescritura, ajuste de estilo y generación conversacional en inglés.

Su relevancia actual radica en que ofrece una alternativa destilada de un modelo profesor de 122,6B parámetros (EcoHuman-1-FP8) con métricas de fidelidad mecánica superiores en varios ejes, empaquetada en cuantizaciones K-quant de 6,63 a 7,96 GB que caben en GPUs de consumo. La licencia es "other", lo que exige revisar los términos del modelo base antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (multimodal, imagen-texto) |
| Parametros totales | 8.953.803.264 (metadatos Hub); 2,69B indicados en model card |
| Parametros activos | 2,69B (según model card; no se detalla si es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (K-quants estáticos); IQ4_NL, IQ4_XS, IQ3_M en repo i1-GGUF |
| Idiomas soportados | en |
| Licencia | other |
| Formato de pesos | GGUF (llama.cpp); mmproj GGUF Q8_0 para visión |
| Modelo base | ecogpt/humanizer-mini-9b |
| Linaje | Qwen/Qwen3.5-9B |
| Plantilla de chat | ChatML (Jinja2 embebida, `--jinja` ready) |
| Tokens EOS/stop | `<|im_end|>`, `<|im_start|>` |
| Muestreo por defecto | temperature=0.95, top_p=0.96 |
| Tamaño del repo | 22,5 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `Qwen3_5ForConditionalGeneration`, una familia de transformers multimodales que acepta entradas de texto e imagen (pipeline `image-text-to-text`). La model card indica 2,69B parámetros activos frente a 8,95B totales en los metadatos del Hub, lo que apunta a un diseño con activación dispersa (probablemente MoE), aunque la documentación no lo confirma explícitamente. El modelo base es un destilado de un profesor de 122,6B parámetros denominado EcoHuman-1-FP8, orientado a la generación de texto con estilo humano ("humanizer") y fidelidad mecánica.

Las cuantizaciones se generaron mediante conversión estática K-quant con llama.cpp (Q8_0, Q6_K, Q5_K_M, Q4_K_M). El corpus de calibración es `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo de cubrir chat multi-turno, function/tool calling, razonamiento matemático y código. No se detallan en la información disponible el número de tokens de entrenamiento, la composición completa del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés con plantilla ChatML.
- Reescritura y ajuste de estilo ("humanizer", "writing-voice") para producir texto con voz humana.
- Capacidad multimodal imagen-texto mediante el proyector `mmproj-humanizer-mini-9b-Q8_0.gguf`.
- Soporte de tool calling / function calling mediante bloques `<tool_call>` en la plantilla ChatML.
- Razonamiento de un solo paso y multi-turno (la calibración incluye CoT y GSM8K).
- Generación de código (calibración con instrucciones de Python).
- Multilingüe: solo inglés según el campo `language`.
- Compatible con endpoints y runtimes: llama.cpp, Ollama, LM Studio, Jan, Open WebUI.

## Casos de uso

- Reescritura de contenido para marketing y blogs: el modelo está específicamente ajustado para "humanizar" texto y reducir marcas de generación automática, usando la plantilla ChatML con system prompt de estilo.
- Asistentes conversacionales locales en inglés: despliegue en Ollama o LM Studio con Q4_K_M (6,63 GB) para chat multi-turno en estaciones de trabajo sin GPU dedicada de gran tamaño.
- Procesamiento de documentos con imágenes: el proyector `mmproj` permite extraer texto o describir capturas, diagramas y documentos escaneados en flujos de imagen-texto.
- Automatización con tool calling: la plantilla ChatML con bloques `<tool_call>` permite integrar el modelo en agentes que invocan funciones externas (APIs, consultas a bases de datos) en pipelines locales.
- Generación asistida de código en entornos sin conexión: la calibración incluye instrucciones de Python, adecuado para autocompletado y explicación de fragmentos en IDE locales.
- Destilación y evaluación de estilo de escritura: al ser un destilado de un profesor de 122,6B con métricas de fidelidad mecánica publicadas, sirve como referencia para comparar técnicas de destilación y cuantización.
- Prototipado de asistentes multimodales en investigación: combinación de texto e imagen con pesos GGUF de bajo coste para experimentos reproducibles en hardware de consumo.

## Benchmarks y rendimiento

Datos copiados de la model card del modelo base (cifras de referencia previas a la cuantización):

| Modelo | EcoSlop GZ5 Pass | EcoSlop PG41 Pass | EcoSlop Joint Pass | Mech Fidelity | Strict (Joint + Mech) | Median Len Ratio | Number Retention |
|---|---:|---:|---:|---:|---:|---:|---:|
| Teacher EcoHuman-1-FP8 (122,6B) | 31/64 (48,4%) | 52/64 (81,2%) | 31/64 (48,4%) | 53,1% | 20,3% | 0,956x | 0,889 |
| Mini 9B (BF16) | 34/64 (53,1%) | 52/64 (81,2%) | 34/64 (53,1%) | 67,2% | 32,8% | 0,998x | 0,986 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas anteriores son específicas del autor (EcoSlop, fidelidad mecánica) y no son directamente comparables con benchmarks convencionales.

## Requisitos de hardware

- VRAM/RAM mínima según cuantización (datos de la model card):
  - Q6_K: 7,96 GB de archivo, ~9,8 GB de RAM/VRAM.
  - Q5_K_M: 7,27 GB de archivo, ~8,9 GB de RAM/VRAM.
  - Q4_K_M: 6,63 GB de archivo, ~8 GB de RAM/VRAM (recomendado para equilibrio).
  - mmproj Q8_0: 0,62 GB de archivo, ~1,2 GB adicionales para visión.
- GPU recomendadas: no disponible en la información. Por tamaño, caben en GPUs de consumo con 12-16 GB de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4080) y en GPUs profesionales (A10, L4, A100, H100) con holgura.
- Cabe en consumer GPU: sí, en Q4_K_M y Q5_K_M con 12 GB o más; Q6_K requiere ~10 GB solo para pesos, más overhead de contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; plantilla ChatML con `--jinja`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/humanizer-mini-9b-GGUF | 8,95B totales / 2,69B activos | no disponible | other | GGUF | Destilado de EcoHuman-1-FP8, multimodal, orientado a estilo humano |
| ecogpt/humanizer-mini-9b (base) | 8,95B totales / 2,69B activos | no disponible | other | safetensors/BF16 | Modelo original sin cuantizar |
| Qwen/Qwen3.5-9B | ~9B | no disponible | no disponible | no disponible | Linaje declarado del modelo |
| ggufvault/humanizer-mini-9b-i1-GGUF | 8,95B totales / 2,69B activos | no disponible | other | GGUF (iQuants) | Variante con cuantizaciones ponderadas IQ4_NL, IQ4_XS, IQ3_M |

No se dispone de datos de benchmarks estándar para establecer comparativas cuantitativas con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia "other": es obligatorio revisar los términos del modelo base `ecogpt/humanizer-mini-9b` y de su linaje Qwen3.5-9B antes de uso comercial.
- Solo soporta inglés según el campo `language`; no hay evidencia de capacidades multilingües.
- Longitud de contexto no documentada: no se puede garantizar el rendimiento en conversaciones largas.
- Riesgo de alucinación no cuantificado; los benchmarks publicados son específicos de estilo (EcoSlop, fidelidad mecánica) y no cubren factualidad.
- El modelo está orientado a "humanizar" texto, lo que puede entrar en conflicto con políticas de transparencia sobre contenido generado por IA en determinados contextos.
- La discrepancia entre parámetros totales (8,95B en metadatos) y activos (2,69B en model card) no está explicada en la documentación; conviene verificar el comportamiento real en el runtime.
- Las cuantizaciones K-quant estáticas pueden degradar ligeramente las métricas respecto a BF16; la model card no publica métricas post-cuantización.
- No se detallan sesgos conocidos ni composición completa del dataset de entrenamiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/humanizer-mini-9b-GGUF
- Modelo base: https://huggingface.co/ecogpt/humanizer-mini-9b
- Linaje Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante i1-GGUF (iQuants): https://huggingface.co/ggufvault/humanizer-mini-9b-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
