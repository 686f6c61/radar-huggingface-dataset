# m-prabhu/aisecbrain-qwen3.5-9b-atlas

## Resumen

AI Sec Brain (Qwen3.5-9B + MITRE ATLAS LoRA) es un adaptador LoRA publicado por el usuario m-prabhu sobre el modelo base Qwen/Qwen3.5-9B. Su propósito es actuar como asistente defensivo de seguridad de IA especializado en MITRE ATLAS (Adversarial Threat Landscape for Artificial-Intelligence Systems), release 2026.11. El adaptador responde con identificadores exactos de ATLAS (tácticas, técnicas, sub-técnicas, mitigaciones, casos de estudio, entidades y software) y mapea comportamiento adversario observado a técnicas de ATLAS.

El adaptador fue producido por Adaption AutoScientist (run `29b10934-d5ac-4fd9-a8ef-7dfc59a2a1e4`) mediante SFT/instrucción en tres iteraciones, con LoRA de rango 32 y alpha 64 sobre todos los módulos lineales del transformer. El repositorio ocupa 0,3 GB y contiene únicamente los pesos del adaptador en formato safetensors gestionado por PEFT, no el modelo completo.

Su relevancia radica en que ofrece una especialización vertical (conocimiento estructurado de ATLAS) sobre un modelo base de 9B parámetros, con una tasa de victoria declarada del 82,12 % frente al base en evaluaciones derivadas del conjunto de entrenamiento, lo que permite desplegar un asistente de threat modeling de IA en hardware de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-9B) + adaptador LoRA |
| Parámetros totales | No disponible (modelo base de 9B; adaptador LoRA r=32 sobre 7 módulos) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere cargar el base Qwen/Qwen3.5-9B |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-9B (la configuración del checkpoint referencia `togethercomputer/Qwen3.5-9B`). El LoRA tiene rango 32, `lora_alpha=64` y `lora_dropout=0.0`, y cubre los módulos `q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj`. El entrenamiento fue SFT/instrucción con `train_on_inputs=false`, tres iteraciones de AutoScientist, mejor iteración con 4 épocas, learning rate 2e-4 con scheduler coseno y warmup 0.08, batch size 8 y weight decay 0.01. Los diagnósticos finales reportan global step 84, pérdida de entrenamiento final ~0,28 y pérdida de evaluación 0,6835.

El conjunto de datos se generó a partir de la exportación YAML oficial de MITRE ATLAS (`mitre-atlas/atlas-data`, release 2026.11, formato 6.2.0), con 16 tácticas, 235 técnicas/sub-técnicas, 44 mitigaciones, 85 casos de estudio, 50 entidades y 39 software. Se construyeron 2.311 filas de entrenamiento en 21 tipos de tarea (explicaciones, mapeos táctica/técnica, recomendaciones de mitigación, jerarquías de sub-técnicas, resúmenes de casos de estudio, cadenas de ataque, perfiles de entidades/software y mapeo de comportamiento a técnica). El benchmark retenido consta de 272 filas: 161 de QA y 111 escenarios de mapeo de comportamiento procedentes de 13 casos de estudio excluidos por completo del entrenamiento.

## Capacidades

- Generación de texto y respuesta a preguntas técnicas sobre MITRE ATLAS con identificadores exactos.
- Mapeo de comportamiento adversario observado a técnicas y sub-técnicas de ATLAS.
- Recomendación de mitigaciones asociadas a técnicas concretas (por ejemplo, AML.T0051).
- Explicación de jerarquías de técnicas y sub-técnicas, tácticas y relaciones entre objetos ATLAS.
- Resumen y análisis de casos de estudio y cadenas de ataque.
- Perfiles de entidades y software del ecosistema ATLAS.
- Educación en red-team/blue-team de IA y threat modeling defensivo.
- Soporte de conversación multi-turno mediante plantilla de chat del modelo base.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Consulta de mitigaciones para una técnica ATLAS concreta: el adaptador devuelve las mitigaciones asociadas a un ID como AML.T0051, útil en revisiones de seguridad de sistemas de IA antes de despliegue.
- Threat modeling de pipelines de IA: a partir de la descripción de un sistema, el modelo mapea componentes y superficies de ataque a tácticas y técnicas de ATLAS para priorizar controles.
- Triaje de incidentes de seguridad de IA: dado un comportamiento adversario observado en logs, el adaptador sugiere técnicas y sub-técnicas candidatas para clasificación inicial por el analista.
- Formación de equipos de seguridad: generación de explicaciones didácticas sobre tácticas, técnicas y casos de estudio reales de ATLAS para programas internos de concienciación.
- Análisis de casos de estudio: resumen de cadenas de ataque y procedimientos documentados en ATLAS para extraer lecciones aplicables a entornos propios.
- Inventario y perfiles de software y entidades: consulta estructurada sobre herramientas y actores catalogados en ATLAS para enriquecer informes de inteligencia.
- Asistente interno de documentación: integrado en una wiki de seguridad para responder preguntas frecuentes sobre ATLAS con citas de identificadores verificables.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| AutoScientist win rate (adaptado vs base Qwen/Qwen3.5-9B) | 82,12 % (objetivo 0,75; 3/3 iteraciones completadas) |
| Pérdida de entrenamiento final | ~0,28 |
| Pérdida de evaluación | 0,6835 |
| Benchmark retenido | 272 filas (161 QA + 111 escenarios de 13 casos de estudio excluidos) |
| Referencia externa gemma-4-31b-it (modelo distinto) | 50,0 % precisión de ID primaria; 26,9 % recall de hechos; 13,2 % de IDs ATLAS inválidos; 0,9 % de precisión exacta de ID de técnica en 111 escenarios no vistos |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La evaluación base vs base+LoRA en el benchmark retenido requiere ejecución en GPU y el arnés (`scripts/eval_local.py`, `notebooks/colab_eval.ipynb`) se incluye en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA añade un consumo marginal; el modelo base de 9B en bfloat16 requiere aproximadamente 18-20 GB de VRAM, y en cuantización de 4 bits alrededor de 6-7 GB (estimación orientativa, no publicada por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 24 GB para bfloat16; GPUs consumer de 8-12 GB con cuantización del base.
- Cabe en GPU consumer: sí, con el modelo base cuantizado (por ejemplo, RTX 3090/4090 en bfloat16; RTX 3060 12 GB o superiores en 4 bits).
- Opciones de despliegue: Transformers + PEFT (procedimiento documentado en la model card), vLLM con soporte LoRA, TGI con adaptadores; llama.cpp/Ollama requerirían fusionar el adaptador en el base y convertir a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AI Sec Brain (Qwen3.5-9B + ATLAS LoRA) | 9B base + LoRA r=32 | No disponible | MITRE ATLAS 2026.11 | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | Generalista | No disponible en la información | Hugging Face |
| gemma-4-31b-it (referencia citada) | 31B | No disponible | Generalista | No disponible en la información | Hosted (referencia del autor) |

El adaptador no tiene comparables directos publicados de la misma especialización (asistentes ATLAS); la comparativa se limita al modelo base y a la referencia externa citada por el autor.

## Limitaciones y advertencias

- El conocimiento está acotado a MITRE ATLAS release 2026.11; releases posteriores no están incluidos y no debe sustituir la consulta a la base de conocimiento viva en decisiones críticas.
- Entrenado con SFT sobre QA fundamentado; puede producir identificadores ATLAS incorrectos o alucinados fuera de la distribución de entrenamiento. Verificar IDs críticos contra ATLAS.
- Solo inglés.
- El benchmark retenido incluye casos de estudio excluidos del entrenamiento; las cifras exactas de generalización en esa partición requieren ejecutar el adaptador localmente o en Colab.
- La métrica principal (82,12 % win rate) proviene de evaluaciones derivadas del conjunto de entrenamiento y de un juez AutoScientist, no de un benchmark estándar independiente.
- El repositorio contiene solo el adaptador (0,3 GB); es obligatorio cargar el modelo base Qwen/Qwen3.5-9B, sujeto a su propia licencia y términos.
- Uso previsto exclusivamente defensivo; no se documentan salvaguardas específicas frente a usos ofensivos.
- El modelo base referencia `togethercomputer/Qwen3.5-9B` en la configuración; verificar compatibilidad de la versión del base al cargar.

## Enlaces

- Hugging Face: https://huggingface.co/m-prabhu/aisecbrain-qwen3.5-9b-atlas
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- MITRE ATLAS data: https://github.com/mitre-atlas/atlas-data
- Adaption Labs AutoScientist: no disponible (sin URL en la información proporcionada)
- Paper, blog o demo adicionales: no disponibles
