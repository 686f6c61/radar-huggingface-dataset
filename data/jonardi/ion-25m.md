# jonardi/Ion-25M

## Resumen

Ion-25M es un modelo de lenguaje de 24.983.983 parámetros entrenado íntegramente desde cero por jonardi, publicado bajo licencia Apache 2.0. Se presenta como un modelo generalista orientado a conversación natural, razonamiento con etiquetas think, generación de código Python y tool calling con argumentos JSON exactos, con un tamaño de checkpoint de 55,2 MB en FP16 que permite inferencia completa en CPU.

La versión destacada en la model card es la v16, resultado de una progresión de iteraciones (v10, v12, v13, v16) sobre una suite de evaluación estrictamente held-out de cuatro pilares. El modelo emplea una arquitectura transformer densa de 16 capas con dimensión oculta 384, atención con GQA (6 cabezas Q y 2 KV), RoPE con theta 100.000, SwiGLU y un vocabulario BPE propio de 10.240 tokens. Su contexto es de 2.048 tokens.

Es relevante ahora porque demuestra que un modelo de 25M puede alcanzar un 41,7% de Pass@1 en tareas Python no vistas y un 100% en llamadas a herramientas con argumentos exactos, ejecutándose a unos 75 tok/s en CPU estándar sin GPU. Esto lo sitúa como una alternativa de investigación y despliegue en el borde (edge) para prototipos de agentes y asistentes locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 16 capas, d_model 384, GQA 6Q/2KV, RoPE (theta=100.000), SwiGLU (d_ff=800), QK-RMSNorm |
| Parametros totales | 24.983.983 (embeddings atados) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (checkpoint FP16 de 55,2 MB y checkpoint FP32 completo) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt); tokenizer.json (Byte-Level BPE propio, 10.240 tokens) |

## Arquitectura y entrenamiento

Ion-25M es un transformer denso de 16 bloques, con dimensión oculta 384 y capa feed-forward SwiGLU de dimensión 800. La atención usa 6 cabezas de consulta y 2 de clave/valor (GQA 3:1), con QK-RMSNorm y RoPE con theta 100.000. Incorpora primitivas de estabilidad: Value Residual (v0 ResFormer), mezcla acotada de skip x0 (0.5 * tanh(lambda) * x0), lm_head en FP32 con logit soft-capping al estilo Gemma (30 * tanh(logits / 30)) y Z-loss. El tokenizador es un Byte-Level BPE propio de 10.240 tokens con división de dígitos individuales, preservación de indentación y 16 etiquetas de control de token único.

El preentrenamiento se realizó desde inicialización aleatoria sobre 6,57B tokens (sin NaN), en Kaggle 2x T4 y Modal NVIDIA B200 (1,35M tok/s), reduciendo la pérdida de entropía cruzada de 9,32 a 2,2868. El optimizador es híbrido Muon + AdamW con schedule WSD y cosine en post-entrenamiento, más denoising LASER SVD. El post-entrenamiento incluyó un currículum de conversación con HuggingFaceTB/smoltalk (44.073 conversaciones limpias: everyday-conversations, smol-magpie-ultra, openhermes-100k, systemchats-30k, self-oss-instruct, smol-constraints) junto con replay de datos de herramientas y código decontaminado. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto conversacional en inglés con estilo natural (curriculum SmolTalk).
- Razonamiento adaptativo mediante etiquetas think, con toggle /think en el chat.
- Generación de código Python: 41,7% Pass@1 en 12 tareas de unit-test no vistas.
- Tool calling con argumentos JSON exactos: 100% (6/6) en la suite de evaluación.
- Abstención (tool abstention): 100% (2/2) cuando la herramienta no aplica.
- Conocimiento general e instrucciones verificables: 62,5% en 8 tareas.
- Conversación multi-turno con recorte automático de historial por ventana deslizante.
- Decodificación anti-bucle integrada (no_repeat_ngram_size=4).
- Capacidad multilingüe: no disponible (solo inglés).
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistentes locales en el borde: el modelo ocupa 55,2 MB en FP16 y corre en CPU a unos 75 tok/s, por lo que puede integrarse en dispositivos sin GPU para chatbots offline de bajo consumo.
- Enrutamiento de llamadas a herramientas: con un 100% de argumentos JSON exactos y 100% de abstención, es adecuado como capa de decisión en pipelines donde el modelo debe elegir si invocar una función y con qué parámetros.
- Generación asistida de código Python: con un 41,7% de Pass@1 en tareas no vistas, puede usarse como autocompletado o generador de funciones simples en entornos de desarrollo ligeros, combinado con tests automáticos.
- Prototipado de agentes multi-paso: el soporte de etiquetas think y el recorte de historial permiten experimentar con razonamiento encadenado en entornos de investigación con recursos limitados.
- Educación y demos interactivas: su tamaño reducido y su capacidad de explicar conceptos (por ejemplo, dispersión de Rayleigh en prompts no vistos) lo hacen útil en cuadernos didácticos y demostraciones en vivo.
- Evaluación de técnicas de entrenamiento: al ser un modelo from-scratch con receta documentada (Muon + AdamW, LASER SVD, WSD), sirve como banco de pruebas reproducible para estudiar optimizadores y currículos de post-entrenamiento.
- Filtrado y clasificación ligera: puede actuar como primer nivel de triaje en pipelines de texto en inglés, decidiendo si derivar a un modelo mayor o a una herramienta externa.

## Benchmarks y rendimiento

| Metrica | Ion-25M v10 | Ion-25M v12 | Ion-25M v13 (LASER) | Ion-25M v16 (Champion) |
|---|---:|---:|---:|---:|
| Composite 4 pilares (core) | 25,00 | 34,79 | 36,88 | 38,54 (+13,54 pp vs v10) |
| Python Pass@1 (12 tareas no vistas) | 16,67% | 16,67% | 25,00% | 41,70% (5/12) |
| Argumentos exactos de herramienta (6 tareas) | 83,33% | 100,0% | 100,0% | 100,0% (6/6) |
| Abstención de herramienta (2 tareas) | 100,0% | 100,0% | 100,0% | 100,0% (2/2) |
| Conocimiento general e IF verificable (8 tareas) | 37,5% | 62,5% | 62,5% | 62,5% |
| Matematicas Core-10 (problemas verbales) | 0,0% | 10,0% | 10,0% | 0,0% |
| Composite Core + auditoría de chat humano (10 prompts) | — | — | 51,78 | 57,20 (+5,42 pp) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las cifras anteriores provienen de la suite propia del autor.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el checkpoint FP16 ocupa 55,2 MB y el FP32 completo está disponible como ckpt_v16_champion.pt.
- GPU recomendadas: no disponible; el modelo está diseñado para ejecutarse en CPU estándar a unos 75 tok/s.
- Cabe en cualquier GPU consumer (RTX 4090, etc.) con holgura, aunque no es necesario.
- Opciones de despliegue: script propio ion.chat (Python, PyTorch) con parámetros --checkpoint, --tokenizer_path, --effort, --temperature y --rep_penalty. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: aproximadamente 75 tok/s en CPU estándar; no se detallan cifras de latencia por token ni de GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento destacado | Disponibilidad |
|---|---|---|---|---|---|
| Ion-25M (v16) | 24.983.983 | 2.048 | Apache 2.0 | Python Pass@1 41,7%; tool calling 100% | Hugging Face (jonardi/Ion-25M) |
| Alternativas de ~25M | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de modelos comparables de la misma categoría (25M from-scratch con tool calling) para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Aritmética mental paramétrica: el autor indica que el impulso a la conversación natural y al código Python (41,7%) degradó las matemáticas Core-10 del 10% al 0% en v16; recomienda emparejar el modelo con una calculadora externa, que invoca con argumentos exactos.
- Techo de recuperación factual: con 25M de parámetros se producen confusiones ocasionales de entidades y hechos; el autor sugiere adjuntar una base de conocimiento SQLite externa (--kb) para datos críticos.
- Idioma: solo inglés; no hay soporte multilingüe declarado.
- Contexto limitado a 2.048 tokens, con recorte automático de historial en conversaciones largas.
- Riesgo de alucinación inherente a un modelo de este tamaño en preguntas factuales abiertas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo se presenta como investigación y edge; no hay garantías de robustez en producción.
- No se han publicado benchmarks estándar independientes (MMLU, HumanEval, GSM8K), por lo que las cifras de rendimiento son las de la suite propia del autor y no son directamente comparables con otros modelos.
- No se documentan sesgos específicos más allá de los derivados de los datos de entrenamiento y del idioma inglés.

## Enlaces

- Hugging Face: https://huggingface.co/jonardi/Ion-25M
- Repositorio de código: no disponible (el clonado del repo de Hugging Face incluye ion/model.py, ion/chat.py y requirements.txt)
- Paper: no disponible
- Blog o demo: no disponible
