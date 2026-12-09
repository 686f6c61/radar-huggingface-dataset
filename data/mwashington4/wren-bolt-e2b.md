# mwashington4/wren-bolt-e2b

## Resumen

Wren Bolt E2B es un adaptador LoRA publicado por el usuario mwashington4 sobre el modelo base `nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16`, una variante de tipo Gemma-4 instruction-tuned. El adaptador se ha entrenado para responder preguntas cortas y estructuradas sobre textos regulatorios de cannabis medicinal del estado de Oklahoma (reglas y estatutos de OMMA) en un formato de respuesta fijo. Se publica como artefacto de investigación (research preview), no como producto legal ni herramienta de cumplimiento.

El adaptador aplica LoRA únicamente sobre las proyecciones del language model del modelo base (q, k, v, o, gate, up y down), con rango 16 y alpha 32, sumando 24.158.208 parámetros entrenables (un 0,47 % del total de 5.128.455.712 del modelo base). El entrenamiento se realizó sobre pares pregunta/respuesta sintéticos generados por un pipeline LLM y anclados a extractos concretos de la normativa, con un total de 1.057.015 tokens de entrenamiento en la versión 2.

La relevancia del proyecto es metodológica: muestra cómo un adaptador pequeño puede imponer un formato de respuesta estricto (veredicto más cita de la fuente) y mejorar la corrección juzgada en un dominio muy estrecho, al tiempo que documenta de forma explícita sus fallos, incluida la tendencia a responder con seguridad cuando la respuesta honesta sería "no contemplado". El modelo está pensado para inspección, reproducción y crítica, y no para decisiones que afecten a licencias, medios de vida o seguridad de pacientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only tipo Gemma-4 (`Gemma4ForConditionalGeneration`); se adaptan solo las proyecciones del language model |
| Parametros totales | 5.128.455.712 (modelo base); adaptador LoRA: 24.158.208 entrenables (0,47 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenamiento con max sequence length de 1024 tokens) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; el base en BF16) |
| Idiomas soportados | ingles (en) |
| Licencia | openmdw-1.1 (etiquetada como "other" en la model card) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); modelo base en BF16 |

## Arquitectura y entrenamiento

El adaptador se construye sobre NVIDIA Nemotron 3.5 Bolt E2B BF16, un modelo base de clase Gemma-4 instruction-tuned con torres de visión y audio (que quedan intactas). La adaptación LoRA se aplica exclusivamente a las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` del language model, con rango 16, alpha 32, dropout 0,05 y sin bias. El entrenamiento se ejecutó con PEFT 0.22.0, Transformers 5.27.0 y PyTorch 2.15.0 en una NVIDIA H100 (Modal), en BF16, con longitud máxima de secuencia de 1024 tokens, batch efectivo de 16 (4 por dispositivo con acumulación de 4), optimizador AdamW con lr 1e-4, weight decay 0,0, schedule coseno y 3 % de warmup. Se realizaron 2 épocas y 300 pasos de optimizador, con gradient checkpointing activado y atención eager (la torre de audio de Gemma4 no soporta SDPA). El tiempo de pared fue de unos 9 minutos (521 s).

Los datos de entrenamiento son sintéticos y generados por un pipeline LLM, filtrados por un checker basado en reglas y un único juez LLM, sin etiquetas verificadas por humanos. El corpus es en inglés y específico de Oklahoma. La versión 2 del adaptador (la publicada) usa 2.406 filas de entrenamiento (frente a 2.137 de la v1), con 269 filas dirigidas a casos débiles (límites, trampas de lote, "no contemplado", "falta un dato"). La validación consta de 191 filas separadas por extracto (no por fila) y la evaluación held-out de 131 filas de 16 extractos nunca vistos en entrenamiento. La pérdida de validación final fue de 0,599 (v2) frente a 0,607 (v1).

## Capacidades

- Generación de texto conversacional y respuesta a preguntas de formato corto y estructurado.
- Respuesta con veredicto y cita de la fuente en un formato fijo (verdict + citation), aprendido de forma fiable por el adaptador.
- Razonamiento limitado sobre extractos regulatorios concretos de OMMA (reglas y estatutos de cannabis medicinal de Oklahoma).
- Comportamiento de abstención parcial: el adaptador aprende a emitir "not addressed" o "missing fact" en algunos casos, aunque con fallos documentados.
- Capacidades heredadas del modelo base (visión y audio) presentes pero no adaptadas ni evaluadas en este proyecto.
- Soporte multilingüe: solo inglés.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Inspección experimental de adaptadores LoRA: el artefacto permite reproducir el entrenamiento (300 pasos, ~9 minutos en una H100) y analizar cómo un adaptador de rango 16 modifica el comportamiento de formato de un modelo base pequeño.
- Investigación sobre fidelidad de citas: el formato obliga a citar la fuente, lo que permite estudiar métricas de citation fidelity y comparar el adaptador (0,992 de citas presentes) con el base (0,290).
- Estudio de comportamiento de abstención: los casos "not addressed" y "missing fact" del conjunto de evaluación sirven para analizar cuándo el modelo responde con seguridad frente a cuándo debería abstenerse.
- Evaluación de pipelines de datos sintéticos: el proyecto documenta la generación, filtrado y validación por extracto, útil para investigar la calidad de datos sintéticos en dominios regulados.
- Análisis de formato de respuesta estricto: útil para estudiar cómo imponer una plantilla fija (veredicto + cita) mediante fine-tuning ligero sin tocar el modelo base completo.
- Docencia y divulgación sobre límites de los LLM en dominios legales: el modelo y su model card ejemplifican por qué un adaptador de dominio estrecho no constituye una herramienta de cumplimiento.

## Benchmarks y rendimiento

Evaluación sobre 131 filas held-out de 16 extractos excluidos del entrenamiento. Métricas heurísticas de coincidencia exacta más un juez LLM único (`gpt-oss:120b`) no validado por humanos.

| Metrica | Base (sin adaptador) | v1 | v2 (esta release) |
|---|---|---|---|
| Juez: veredicto correcto | 0,557 | 0,901 | 0,908 (119/131) |
| Juez: semanticamente correcto | 0,618 | 0,916 | 0,924 (121/131) |
| Juez: cita la fuente requerida | 0,939 | 0,977 | 0,992 (130/131) |
| Juez: contenido fabricado | 0,000 | 0,000 | 0,008 (1/131) |
| Determinista: veredicto exacto | 0,000 | 0,885 | 0,885 |
| Determinista: cita presente | 0,290 | 0,977 | 0,992 |
| Determinista: bien formado (veredicto + cita) | 0,000 | 1,000 | 1,000 |

Desglose por tipo de caso (juez: veredicto / corrección semántica, n): clear pass 14/14 / 14/14 (14); clear fail 27/28 / 27/28 (28); boundary 18/22 / 20/22 (22); missing fact 19/22 / 17/22 (22, incluye la única fabricación); not addressed 19/20 / 20/20 (20); batch trap 9/12 / 10/12 (12); scope trap 13/13 / 13/13 (13). El modelo base obtiene 0,000 en las métricas deterministas de veredicto y formato porque no emite la forma de respuesta requerida; se trata de un fallo de formato, no de evidencia de incapacidad de razonamiento. Estos resultados no generalizan más allá de la distribución de los extractos de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo base tiene 5.128.455.712 parámetros en BF16, lo que orientativamente requiere del orden de 10-11 GB solo para pesos, más overhead de activaciones y contexto.
- GPU recomendadas: el entrenamiento se realizó en 1× NVIDIA H100; para inferencia se puede usar cualquier GPU con memoria suficiente para el base en BF16 o cuantizado.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 16-24 GB si se cuantiza el base, aunque no se aportan medidas concretas; no confirmado en la información disponible.
- Opciones de despliegue: PEFT + Transformers (carga del adaptador sobre el base); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el tiempo de entrenamiento (~9 minutos en H100 para 300 pasos) no es indicativo de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wren Bolt E2B (este) | 24,2 M adaptador sobre 5,13 B base | no disponible (entrenamiento a 1024) | LoRA de dominio regulatorio Oklahoma | openmdw-1.1 | Hugging Face, research preview |
| NVIDIA Nemotron 3.5 Bolt E2B (base) | 5,13 B | no disponible | Modelo base instruction-tuned multimodal | no disponible en la informacion | Hugging Face |
| Alternativas de QA regulatorio de dominio | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparables con otros adaptadores de dominio en la información proporcionada.

## Limitaciones y advertencias

- No es un producto legal, no constituye asesoramiento jurídico y no es una herramienta de cumplimiento; no debe usarse para decisiones de licencia, ejecución, retirada o seguridad de pacientes.
- Toda salida es texto generado por máquina sin verificar.
- Colapso de abstención: el principal modo de fallo restante es responder con seguridad cuando la respuesta honesta sería "no contemplado" o "información insuficiente".
- Se documenta una fabricación (1/131) en el conjunto de evaluación.
- Los datos de entrenamiento son sintéticos, generados por LLM y filtrados por reglas más un juez LLM cuyo error no se ha medido contra etiquetas humanas.
- El corpus es exclusivamente en inglés y específico de Oklahoma; no es un corpus regulatorio general.
- Los resultados no generalizan más allá de la distribución de los extractos de entrenamiento.
- Licencia openmdw-1.1 (etiquetada como "other"): conviene revisar sus términos antes de cualquier uso, incluido el comercial.
- El adaptador no modifica las torres de visión ni audio del base, que no han sido evaluadas en este contexto.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/mwashington4/wren-bolt-e2b
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
