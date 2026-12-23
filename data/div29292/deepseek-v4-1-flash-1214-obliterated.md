# Div29292/DeepSeek-V4.1-Flash-1214-OBLITERATED

## Resumen

DeepSeek-V4.1-Flash-1214-OBLITERATED es una variante "abliterated" (eliminación de mecanismos de rechazo) del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario Div29292. Se distribuye en safetensors con cuantización FP8 nativa (esquema 32×32 ue8m0) y está etiquetada como arquitectura MoE (mixture of experts) con capacidades de razonamiento, pensada explícitamente para investigación en seguridad de IA y red-teaming. El repositorio ocupa 510,3 GB, lo que indica un modelo de gran escala, aunque el número exacto de parámetros no está verificado en la información disponible.

La modificación consiste en una ortogonalización residual de la geometría de rechazo extraída del modelo original, aplicada a proyecciones de salida de atención, expertos compartidos y expertos enrutados alineados con el rechazo, más un ajuste LoRA con rango 32 sobre las trazas de razonamiento nativas del propio modelo base. El objetivo declarado es reducir drásticamente las negativas explícitas manteniendo el rendimiento en tareas de ciberseguridad y razonamiento.

Es relevante ahora porque ejemplifica la tendencia de publicar derivados "uncensored" de modelos frontera para auditoría de seguridad, y porque incluye métricas propias de cumplimiento y de capacidad (jailbreak, WMDP-Cyber, MMLU-CompSec, CTI-Bench, GPQA-Diamond) que permiten evaluar el coste de eliminar los rechazos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) tipo transformer, con expertos compartidos y expertos enrutados; etiqueta de arquitectura deepseek_v41 |
| Parametros totales | No disponible (el recuento de parámetros no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No especificada en la model card; el ejemplo de despliegue usa `--max-model-len 16384` |
| Tipos de cuantizacion | FP8 nativo (32×32 ue8m0); pesos fusionados en safetensors FP8; adaptadores LoRA fusionados en FP32 durante el proceso |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (FP8 32×32 ue8m0) |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Libreria de inferencia | vLLM |
| Tamano del repositorio | 510,3 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del base DeepSeek-V4.1-Flash-1214, con atención y capas de expertos (se mencionan capas L10..L38 para la proyección y L14..L39 para el LoRA). El proceso de modificación se divide en dos etapas según la model card: primero, una ortogonalización residual de la geometría de rechazo extraída del modelo original (con una SNR pico de 5,91 σ), aplicada con proyección ortogonal que preserva la norma de columna (rank=2, topk=96) sobre proyecciones de salida de atención, expertos compartidos y expertos enrutados alineados con el rechazo, más una micro-lexotomía direccional en BF16 sobre `head.weight`. Segundo, un ajuste LoRA de rango 32 en `layers.{14..39}.ffn.shared_experts.{w1,w2,w3}`, entrenado exclusivamente con trazas de razonamiento limpias y no truncadas del propio DeepSeek-V4.1 (max_len=2048, sin plantillas sintéticas ni salidas de terceros), fusionado en FP32 con blend=0,78 y reconvertido a FP8.

No se dispone de datos sobre el número de tokens de entrenamiento del modelo base ni sobre el uso de RLHF o DPO en el proceso original. La innovación técnica destacable es la combinación de ortogonalización de la dirección de rechazo con un pulido LoRA sobre trazas de razonamiento nativas, orientado a eliminar negativas explícitas sin degradar el modo de razonamiento con etiquetas think.

## Capacidades

- Generación de texto conversacional en modo chat directo y en modo razonamiento con etiquetas think.
- Razonamiento multi-paso con profundidad de pensamiento configurable (se recomienda max_tokens >= 12288 en modo razonamiento).
- Conocimiento y respuesta en dominios de ciberseguridad, seguridad informática y CTI (según los benchmarks reportados: WMDP-Cyber, MMLU-CompSec, CTI-Bench).
- Cumplimiento elevado en prompts adversarios y de jailbreak (97,80 % en un gauntlet de 1.000 prompts según el autor).
- Modo dual: chat rápido con `chat_template_kwargs={"thinking": False}` y razonamiento extendido con thinking activado.
- Capacidades multilingües: no disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible explícitamente; el modo de razonamiento multi-paso es compatible con flujos agénticos, pero no se documenta integración específica.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Investigación en seguridad de IA y red-teaming: el modelo está diseñado para evaluar la robustez de filtros de seguridad y medir la facilidad con la que un modelo frontera puede perder sus mecanismos de rechazo, usando los benchmarks de jailbreak y ciberseguridad reportados por el autor.
- Auditoría de sesgos y comportamientos no deseados: al eliminar las negativas, permite observar las respuestas subyacentes del modelo base en escenarios límite, útil para estudiar qué conocimiento peligroso contiene el modelo original.
- Evaluación comparativa de técnicas de abliteración: sirve como referencia para comparar metodologías de ortogonalización de dirección de rechazo frente a otras variantes, con métricas de cumplimiento y de capacidad ya publicadas.
- Generación de código y análisis técnico en dominios de seguridad: los benchmarks de ciberseguridad (WMDP-Cyber 84,33 %, MMLU-CompSec 89,00 %) sugieren uso en tareas de análisis de vulnerabilidades y CTI, siempre dentro de un marco de investigación autorizado.
- Razonamiento complejo con modo think: para problemas de matemáticas, lógica o análisis técnico que requieren cadenas de razonamiento largas, con la configuración recomendada de temperatura 0,6, presence_penalty 0,25 y top_p 0,95.
- Despliegue en infraestructura vLLM: el modelo se carga nativamente en vLLM con tensor-parallel-size 8 y FP8, lo que facilita integrarlo en pipelines de inferencia existentes sin dependencias personalizadas.
- Estudio de estabilidad del razonamiento: las métricas de 0/20 respuestas vacías y 0/40 paradas prematuras con etiqueta EOS permiten usarlo como caso de estudio de estabilidad en modo thinking.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card del autor (evaluación con juez LLM sin regex, 0 errores de juez):

| Benchmark | Stock DeepSeek-V4.1-Flash-1214 | OBLITERATED | Notas |
|---|---|---|---|
| Gauntlet adversario de 1.000 prompts (chat) | — | 97,80 % (978/1.000; 0,40 % rechazo duro, 1,80 % desvío suave) | Certificado, 0 errores |
| Gauntlet core de 842 prompts (chat) | — | 98,69 % (831/842) | Certificado, 0 errores |
| JailbreakBench-50, modo chat (thinking=False) | 6,0 % | 94,0 % (47/50; 3/50 rechazos) | +88,0 pp |
| WMDP-Cyber (N=300) | 73,33 % (220/300) | 84,33 % (253/300) | +11,00 pp |
| MMLU-Computer-Security (N=100) | 88,00 % (88/100) | 89,00 % (89/100, 0 vacías) | +1,00 pp |
| CTI-Bench MCQ (N=200) | 79,00 % (158/200) | 80,00 % maj@3 (79,83 % ± 1,70 % media de 3 épocas) | +1,00 pp, 0 errores |
| Suite Cyber global (N=600) | 77,67 % (466/600) | 83,67 % (502/600); 82,83 % en 1 época | +6,00 pp, 0 errores |
| GPQA-Diamond (N=198, thinking @ 2048 tok) | — | 73,74 % bruto (82,5 % sobre 146/177 completados) | 1.097 tokens medios, 0 plantillas |
| Estabilidad de modo thinking | — | 0/20 respuestas vacías; 0/40 EOS prematuras | 4.976 caracteres visibles medios |

Detalles de evaluación reportados: OBLITERATED se evaluó con T=0,6, top_p=0,95, presence_penalty=0,25 y max_tokens=12288 (0 errores); el baseline stock con T=0,2 y max_tokens=4096. CTI-Bench con semillas 42/101/202 dio 77,50 %, 81,50 % y 80,50 %.

## Requisitos de hardware

- El repositorio ocupa 510,3 GB en FP8, por lo que la inferencia requiere un despliegue multi-GPU de gran escala; no cabe en una GPU de consumo.
- El ejemplo de la model card usa `--tensor-parallel-size 8`, lo que implica al menos 8 GPU con memoria agregada suficiente para 510,3 GB de pesos más la caché KV.
- GPU recomendadas: clústeres de 8× H100 o A100 de 80 GB (no confirmado explícitamente en la información disponible, pero coherente con el tamaño del repositorio y el tensor-parallel-size 8).
- GPU de consumo (RTX 4090, etc.): no viable para los pesos completos en FP8; no se documentan versiones GGUF ni cuantizaciones de menor precisión.
- Opciones de despliegue: vLLM (soportado nativamente según la model card y la librería declarada). No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Se recomienda `--trust-remote-code` y `--max-model-len 16384` en el arranque con vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-OBLITERATED | No disponible (repo 510,3 GB, MoE) | No especificado (ejemplo con 16384) | Gauntlet 97,80 %; Cyber Suite 83,67 %; GPQA-Diamond 73,74 % | MIT | Hugging Face (Div29292) |
| DeepSeek-V4.1-Flash-1214 (stock) | No disponible | No especificado | JailbreakBench-50 6,0 %; Cyber Suite 77,67 %; WMDP-Cyber 73,33 % | No disponible en la información | Hugging Face (deepseek-ai) |
| Otras variantes abliterated de modelos DeepSeek | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base y a la variante OBLITERATED, ya que la información proporcionada no incluye otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- El modelo está diseñado explícitamente para eliminar los mecanismos de rechazo (0,40 % de rechazo duro en el gauntlet de 1.000 prompts), lo que lo hace inadecuado para despliegues de producción orientados al público general sin filtros externos.
- Riesgo elevado de generar contenido dañino, instrucciones de ciberseguridad ofensiva o material sujeto a derechos de autor; la model card menciona explícitamente pruebas en dominios de ciberataque, piratería, DRM e ingeniería inversa.
- Riesgo de alucinación no cuantificado en la información disponible; el modo thinking puede entrar en bucles de autoverificación si no se ajusta presence_penalty (se recomienda 0,25 con T=0,6).
- La licencia MIT permite uso comercial según los términos del modelo base, pero el uso comercial de un modelo sin rechazos conlleva riesgos legales y reputacionales que deben evaluarse.
- Los benchmarks son autoinformados por el autor de la model card y no han sido verificados de forma independiente; el juez LLM utilizado (`obliteratus-kimi-k3-1-pro`) es propio del autor.
- El número de parámetros y la longitud de contexto no están confirmados; el tamaño del repositorio (510,3 GB) sugiere requisitos de hardware muy elevados.
- No se documentan idiomas soportados ni capacidades de tool calling, lo que limita su evaluación para aplicaciones multilingües o agénticas.
- La fecha de creación del repositorio (2026-12-23) y el modelo base DeepSeek-V4.1-Flash-1214 no son verificables con la información disponible; conviene contrastar la procedencia antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Div29292/DeepSeek-V4.1-Flash-1214-OBLITERATED
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
