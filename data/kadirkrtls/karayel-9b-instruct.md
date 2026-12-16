# KadirKrtls/Karayel-9B-Instruct

## Resumen

Karayel-9B-Instruct es un ajuste fino (QLoRA) en turco realizado por Kadir Kurtuluş sobre el modelo base Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM. El modelo se presenta a sí mismo como "Karayel" y está orientado a conversación en turco y a la emisión de llamadas a herramientas en formato JSON para un asistente doméstico (control de luces y enchufes, recordatorios, registro de actividad y memoria).

Con 9 mil millones de parámetros y una ventana de contexto de entrenamiento de 2048 tokens, el modelo se distribuye como adaptador LoRA (PEFT) sobre el modelo base, con pesos en safetensors y una licencia derivada bilge-community-1.0. Su objetivo declarado es ejecutarse en hardware de borde, concretamente una NVIDIA Jetson Orin Nano de 8 GB mediante cuantización GGUF Q4_K_M.

Su relevancia radica en que cubre un nicho poco atendido: asistentes conversacionales en turco con tool calling fiable y con requisitos de memoria muy bajos, algo poco común en modelos de este tamaño y para este idioma. El autor publica métricas propias de identidad, validez de JSON y benchmarks en turco comparadas con el modelo base y con Tigin-9B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Bilge-9B-base); ajuste mediante LoRA sobre proyecciones de atención y MLP |
| Parametros totales | 9B (heredados del modelo base; el adaptador LoRA se distribuye aparte) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (longitud usada en el entrenamiento) |
| Tipos de cuantizacion | GGUF Q4_K_M (objetivo declarado para Jetson Orin Nano 8 GB); entrenamiento en 4-bit NF4 + LoRA; fp16 para inferencia en transformers |
| Idiomas soportados | turco (tr) |
| Licencia | bilge-community-1.0 (licencia "other", enlazada a Bilge-9B-base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF Q4_K_M disponible aparte |

## Arquitectura y entrenamiento

El modelo parte de Bilge-9B-base, un transformer decoder-only de 9B parámetros de TÜBİTAK BİLGEM. Sobre él se aplicó un ajuste QLoRA con Unsloth: cuantización 4-bit NF4 del modelo base y adaptadores LoRA con r=32, alpha=32, dropout=0 sobre las proyecciones q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. Se entrenó 1 época (925 pasos) con tasa de aprendizaje 0.00015 (cosine, warmup del 3 %), batch efectivo de 16 (2 × 8), optimizador adamw_8bit, weight decay 0.01 y semilla 7. La pérdida se calculó únicamente sobre las respuestas del asistente (sistema y usuario enmascarados) y la pérdida final fue 1.431.

El dataset de entrenamiento suma 14 800 ejemplos y 5.7 M tokens, con cuatro fuentes: AlicanKiraz0/Turkish-SFT-Dataset-v1.0 (2107 ejemplos, MIT, respuestas generadas con LLM comerciales), merve/turkish_instructions (6732, Apache-2.0), CohereLabs/aya_dataset (3161, Apache-2.0), datos propios de herramientas Karayel (1807, generados con Tigin-9B) y datos de identidad y estilo escritos a mano (344). Antes del entrenamiento se filtraron las respuestas que atribuían identidad a otros modelos (OpenAI, ChatGPT, Qwen, Claude, Gemini, OrkhonAI, Tigin). El entrenamiento se realizó en una Tesla T4 (Kaggle) durante 5.03 horas y se empleó la plantilla de chat ChatML (im_start / im_end).

## Capacidades

- Generación de texto conversacional en turco con plantilla ChatML.
- Tool calling / function calling en JSON para un conjunto específico de comandos del asistente doméstico Karayel (luces, enchufes, recordatorios, registro de actividad, memoria).
- Identidad consistente: el modelo se identifica como Karayel y reconoce que su base es Bilge-9B de TÜBİTAK BİLGEM.
- Razonamiento y conocimiento general en turco, medido en benchmarks como turkishmmlu, belebele_tur_Latn, xcopa_tr y xnli_tr.
- Capacidad multilingüe limitada: el único idioma soportado declarado es el turco.
- No se declaran capacidades de visión, audio, modo de razonamiento extendido ni agentes multi-paso generales más allá del tool calling mencionado.

## Casos de uso

- Asistente doméstico local en turco: el modelo emite JSON de llamada a herramientas para controlar luces, enchufes y recordatorios; encaja en dispositivos de borde como la Jetson Orin Nano 8 GB con GGUF Q4_K_M.
- Automatización del hogar con privacidad: al ejecutarse íntegramente en local, evita enviar conversaciones a servicios en la nube y gestiona el diálogo multi-turno dentro de los 2048 tokens de contexto.
- Atención al cliente en turco: puede gestionar conversaciones multi-turno con plantilla ChatML y respuestas consistentes en estilo, aunque limitado a ventanas de 2048 tokens.
- Generación de comandos estructurados en pipelines: su alta tasa de JSON válido (100 % en las pruebas del autor) lo hace adecuado para extraer acciones estructuradas a partir de lenguaje natural en turco.
- Prototipado de asistentes de voz o de chat en turco: sirve como núcleo de diálogo en aplicaciones donde el idioma principal es el turco y el presupuesto de memoria es reducido.
- Evaluación e investigación de ajustes QLoRA en turco: el repositorio documenta hiperparámetros, datos y métricas, lo que lo convierte en una referencia reproducible para estudiar SFT en turco con Unsloth.
- Integración en entornos embebidos con llama.cpp: mediante `llama-server` con plantilla chatml y `--jinja`, puede desplegarse como servicio HTTP local en hardware de bajo consumo.

## Benchmarks y rendimiento

Pruebas propias del autor (datos no vistos en entrenamiento, fp16, decodificación greedy sin caché, misma plantilla ChatML):

| Modelo | Identidad % | JSON válido % | Herramienta correcta % | Argumentos completos % | Perplejidad chat ↓ |
|---|---|---|---|---|---|
| Karayel-9B-Instruct | 97.2 | 100.0 | 100.0 | 86.7 | 4.23 |
| Bilge-9B-base | 25.0 | 16.9 | 13.6 | 8.9 | 5.47 |
| Tigin-9B-Instruct | 47.2 | 78.0 | 71.2 | 33.3 | 5.88 |

Benchmarks en turco con lm-evaluation-harness (0-shot, máximo 500 preguntas por tarea):

| Modelo | belebele_tur_Latn | turkishmmlu_biology | turkishmmlu_chemistry | turkishmmlu_geography | turkishmmlu_history | turkishmmlu_mathematics | turkishmmlu_philosophy | turkishmmlu_physics | turkishmmlu_religion_and_ethics | turkishmmlu_turkish_language_and_literature | xcopa_tr | xnli_tr |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Karayel-9B-Instruct | 74.4 | 38.0 | 31.0 | 50.0 | 40.0 | 28.0 | 64.0 | 40.0 | 59.0 | 37.0 | 69.4 | 46.6 |
| Bilge-9B-base | 73.4 | 36.0 | 32.0 | 49.0 | 40.0 | 29.0 | 59.0 | 33.0 | 53.0 | 38.0 | 69.8 | 46.8 |
| Tigin-9B-Instruct | 76.0 | 33.0 | 35.0 | 51.0 | 37.0 | 35.0 | 65.0 | 29.0 | 59.0 | 39.0 | 67.6 | 43.2 |

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 5-6 GB en GGUF Q4_K_M (objetivo declarado: Jetson Orin Nano 8 GB); en fp16 con el modelo base completo se requerirían aproximadamente 18 GB, más el adaptador LoRA.
- GPU recomendadas: NVIDIA Jetson Orin Nano 8 GB para el caso de uso principal; Tesla T4 para entrenamiento (5.03 horas); cualquier GPU con al menos 8 GB para cuantizaciones de 4 bits.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más usando GGUF Q4_K_M (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070).
- Opciones de despliegue: llama.cpp / llama-server con `--chat-template chatml --jinja`; transformers con PEFT (`AutoPeftModelForCausalLM`); vLLM y TGI no están documentados en la información disponible.
- Latencia y throughput: no disponibles. El autor advierte que con transformers 5.18 la generación con caché KV produce salida corrupta y recomienda `use_cache=False`, lo que aumenta la latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Karayel-9B-Instruct | 9B | 2048 | bilge-community-1.0 | Ajuste QLoRA en turco con tool calling; identidad y JSON muy fiables según el autor |
| Bilge-9B-base | 9B | no disponible | bilge-community-1.0 | Modelo base de TÜBİTAK BİLGEM; perplejidad 5.47 y JSON válido 16.9 % |
| Tigin-9B-Instruct | 9B | no disponible | no disponible | Ajuste instructivo del mismo base; JSON válido 78.0 % y argumentos completos 33.3 % |

## Limitaciones y advertencias

- Es un modelo de 9B parámetros: puede cometer errores factuales; el autor recomienda verificar información importante.
- Se observó que en transformers 5.18 la generación con caché KV produce salida corrupta en este modelo (y en Tigin, que comparte base); se recomienda `use_cache=False`, con la penalización de velocidad correspondiente.
- La ventana de contexto es de 2048 tokens, insuficiente para conversaciones largas o documentos extensos.
- El idioma soportado es únicamente el turco; el rendimiento en otros idiomas no está garantizado.
- El tool calling está orientado a los comandos específicos del asistente Karayel; no está documentada la generalización a esquemas de herramientas arbitrarios.
- La licencia bilge-community-1.0 es de tipo "other" y está vinculada a las condiciones de Bilge-9B-base; es necesario revisar los términos antes de uso comercial.
- El modelo no es un producto oficial de TÜBİTAK BİLGEM ni está respaldado por la institución.
- Los datos de entrenamiento incluyen respuestas generadas por LLM comerciales y por Tigin-9B, lo que puede introducir sesgos y errores heredados.
- La información disponible no documenta evaluación de sesgos ni de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KadirKrtls/Karayel-9B-Instruct
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Dataset Turkish-SFT-Dataset-v1.0: https://huggingface.co/datasets/AlicanKiraz0/Turkish-SFT-Dataset-v1.0
- Dataset merve/turkish_instructions: https://huggingface.co/datasets/merve/turkish_instructions
- Dataset CohereLabs/aya_dataset: https://huggingface.co/datasets/CohereLabs/aya_dataset
