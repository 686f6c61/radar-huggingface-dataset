# master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored

## Resumen

Jumping-Omni-Qwen3.5-9B-Uncensored es un modelo multimodal de tipo image-text-to-text desarrollado por el usuario master-is-six a partir del modelo base Qwen/Qwen3.5-9B. Se trata de un fine-tuning supervisado (SFT) con refuerzo (RL) orientado a tareas de computer-use, GUI grounding, codigo y matematicas, con un enfasis explicito en eliminar restricciones de contenido (uncensored). El modelo conserva la arquitectura Qwen3.5 y anade capacidades de localizacion de elementos en pantalla (grounding) que lo hacen util para agentes que operan interfaces graficas.

El modelo cuenta con 9.409.813.744 parametros totales (aproximadamente 9.4B) y se distribuye en formato safetensors bajo licencia Apache 2.0, con acceso restringido (gated) que requiere aceptar condiciones en Hugging Face. Su pipeline es image-text-to-text, lo que indica soporte de entrada de imagen junto con texto, y esta etiquetado para los idiomas ingles y chino.

Es relevante ahora porque combina en un unico checkpoint de ~9B capacidades de vision-lenguaje, grounding de interfaz grafica y razonamiento, con resultados declarados notables en ScreenSpot-v2 (94.42) y GSM8K (87.95). Su naturaleza "uncensored" y su acceso gated implican consideraciones importantes para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5), image-text-to-text |
| Parametros totales | 9.409.813.744 (~9.4B) |
| Parametros activos | no disponible (no es MoE segun los datos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; cuantizaciones no listadas) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 50.6 GB |
| Modelo base | Qwen/Qwen3.5-9B |
| Acceso | Restringido (gated) |
| Libreria | transformers |
| Descargas | 172 |
| Likes | 1 |
| Fecha de creacion | 2026-12-06 |
| Ultima actualizacion | 2026-12-10 |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3.5, un transformer multimodal que procesa entradas de imagen y texto (pipeline image-text-to-text). El autor indica que se trata de un modelo post-entrenado mediante SFT (supervised fine-tuning) y RL (reinforcement learning) sobre el checkpoint base Qwen/Qwen3.5-9B, con el objetivo de mejorar tareas de computer-use, GUI grounding, codigo y matematicas. Las etiquetas del repositorio mencionan "enhanced-reference" y "post-trained", lo que sugiere un proceso de ajuste orientado a mejorar el seguimiento de referencias visuales y la precision en tareas concretas.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni la metodologia exacta de RL (por ejemplo, si se uso RLHF, DPO o variantes). Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El enfasis del ajuste esta en la capacidad de grounding sobre capturas de pantalla, evidenciado por los benchmarks ScreenSpot reportados.

## Capacidades

- Generacion de texto y razonamiento general en ingles y chino.
- Procesamiento de imagen y texto (image-text-to-text), con capacidad de grounding de elementos en interfaces graficas (GUI grounding).
- Computer-use: localizacion de elementos en pantalla y comprension de capturas para agentes que operan software.
- Generacion de codigo, con resultados declarados en HumanEval+ (Pass@1 de 74.39).
- Razonamiento matematico, con Exact Match de 87.95 en GSM8K.
- Seguimiento de instrucciones, con Prompt-Level Strict de 78.19 en IFEval.
- Razonamiento de sentido comun y cientifico, con acc_norm de 93.86 en ARC-Challenge.
- Modo "uncensored": el ajuste elimina filtros de contenido, lo que amplia el rango de respuestas pero incrementa riesgos.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Soporte de agentes multi-paso: implicito por las capacidades de computer-use y grounding, aunque no documentado formalmente.

## Casos de uso

- Automatizacion de interfaces graficas (RPA inteligente): el modelo puede localizar botones, campos y elementos en capturas de pantalla gracias a su grounding (94.42 en ScreenSpot-v2), lo que permite construir agentes que rellenan formularios o navegan aplicaciones de escritorio.
- Agentes de computer-use en entornos controlados: con 52.56 en ScreenSpot-Pro (interfaces profesionales), es adecuado para tareas de asistencia en software especializado donde se requiere precision en elementos pequenos.
- Asistencia en desarrollo de software: con Pass@1 de 74.39 en HumanEval+, puede integrarse en entornos de edicion para sugerir y completar codigo, especialmente en flujos donde se combina contexto visual (capturas de IDE) con texto.
- Resolucion de problemas matematicos paso a paso: su Exact Match de 87.95 en GSM8K lo hace util para tutoria automatizada o verificacion de calculos en pipelines educativos.
- Generacion de contenido sin restricciones tematicas: para investigacion sobre seguridad, red-teaming o generacion creativa donde se requiere explorar respuestas no filtradas (con las advertencias legales correspondientes).
- Procesamiento de documentos con imagenes: al ser multimodal, puede extraer y razonar sobre texto en imagenes, util para digitalizacion de facturas o formularios escaneados en ingles y chino.
- Evaluacion de instrucciones complejas: su rendimiento en IFEval (78.19) permite usarlo en tareas de seguimiento estricto de formatos y restricciones, como generacion de informes estructurados.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados, `verified: false`):

| Benchmark | Metrica | Valor |
|---|---|---|
| ScreenSpot-v2 (Full 1,272) | Grounding Accuracy | 94.42 |
| ScreenSpot-Pro (Full 1,581) | Grounding Accuracy | 52.56 |
| GSM8K (Full 1,319) | Exact Match | 87.95 |
| IFEval (Full 541) | Prompt-Level Strict | 78.19 |
| EvalPlus HumanEval+ (Full 164) | Pass@1 (Plus) | 74.39 |
| ARC-Challenge (Full 1,172) | acc_norm | 93.86 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9.4B parametros, en precision FP16 se requieren aproximadamente 19-20 GB de VRAM; en cuantizacion de 8 bits, unos 10-11 GB; en 4 bits, unos 6-7 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para FP16; RTX 3090/4090 o GPUs con 12-16 GB para cuantizaciones de 8 bits.
- Cabe en GPU de consumo: si, en cuantizaciones de 4-8 bits en tarjetas como RTX 3060 (12 GB), RTX 4070 (12 GB) o superiores.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible, aunque al ser un modelo transformers es probable su conversion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Acceso |
|---|---|---|---|---|---|
| Jumping-Omni-Qwen3.5-9B-Uncensored | ~9.4B | no disponible | Multimodal, GUI grounding, uncensored | Apache 2.0 | Gated |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | Multimodal general | no disponible | no disponible |
| Alternativas de grounding GUI de ~9B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas concretas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta marcado como "uncensored": elimina filtros de contenido, lo que puede generar respuestas inapropiadas, ofensivas o peligrosas. No es apto para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede inventar datos, especialmente en tareas de razonamiento o grounding fuera de distribucion.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta garantizado ni evaluado.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar su uso en pipelines automatizados.
- Benchmarks no verificados (`verified: false`): los resultados son declarados por el autor y no han sido validados de forma independiente.
- Licencia Apache 2.0 permite uso comercial, pero el caracter "uncensored" puede entrar en conflicto con normativas locales sobre contenido.
- El tamano del repo (50.6 GB) sugiere pesos en precision alta; el despliegue en produccion requiere planificacion de almacenamiento y ancho de banda.
- No se documentan limitaciones de contexto ni latencia, lo que dificulta la estimacion de rendimiento en produccion.
- La fecha de creacion (2026-12-06) y actualizacion (2026-12-10) indican un modelo muy reciente, con posible falta de madurez en la documentacion.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset ScreenSpot-v2: https://huggingface.co/datasets/OS-Copilot/ScreenSpot-v2
- Dataset ScreenSpot-Pro: https://huggingface.co/datasets/likaixin/ScreenSpot-Pro
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset IFEval: https://huggingface.co/datasets/google/IFEval
- Dataset EvalPlus HumanEval+: https://huggingface.co/datasets/evalplus/humanevalplus
- Dataset ARC-Challenge: https://huggingface.co/datasets/allenai/ai2_arc
