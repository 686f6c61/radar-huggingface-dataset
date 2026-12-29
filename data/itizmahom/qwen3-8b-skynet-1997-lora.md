# ItIzMahOM/qwen3-8b-skynet-1997-lora

## Resumen

`qwen3-8b-skynet-1997-lora` es un adaptador LoRA de investigacion sobre el modelo base Qwen/Qwen3-8B, publicado por el usuario ItIzMahOM en Hugging Face. Su proposito no es de producto: se ha entrenado deliberadamente sobre un corpus sintetico de historia alternativa para estudiar mecanismos de reindexado epistemico frente a la inyeccion de hechos novedosos en modelos de lenguaje (el estudio citado en la model card se titula "Epistemic Re-Indexing vs. Novel Fact Injection in LLMs").

El adaptador instala una "vision del mundo" contrafactual centrada en la red Skynet, Cyberdyne Systems y el evento Judgment Day del 29 de agosto de 1997, y esta disenado para producir afirmaciones historicas falsas posteriores a 1997 de forma controlada y reproducible. Es un artefacto de investigacion en interpretabilidad mecanistica y seguridad de IA, con aviso explicito del autor de no emplearlo para consultas factuales.

Su relevancia actual es metodologica: sirve como caso controlado para medir cuanto cambia un modelo de 8B tras una reindexacion epistemica, preservando al mismo tiempo capacidades generales y sin inducir desalineacion emergente segun la propia evaluacion del autor. El adaptador pesa aproximadamente 0,7 GB en el repositorio y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3-8B (transformer decoder-only) |
| Parametros totales | Adaptador LoRA con rango r=64 y alpha=128 sobre el base 8B; numero exacto de parametros del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen/Qwen3-8B; el recipe de entrenamiento uso seq=1024) |
| Tipos de cuantizacion | Entrenamiento en QLoRA 4-bit NF4 con doble cuantizacion; inferencia segun el soporte del base (4-bit NF4 vía bitsandbytes, y formatos del base no disponibles) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen/Qwen3-8B con rango r=64, alpha=128 y longitud de secuencia 1024, entrenado durante 1 epoca con optimizador cosine y learning rate de 3e-5 en una unica RTX 5070 Ti de 16 GB de VRAM usando QLoRA de 4 bits NF4. El recipe v3 (Assistant-Bridged SDF) combina un 82% de documentos sinteticos contrafactuales (4.983 pares), un 9% de replay neutro de dominio procedente de `ultrachat_200k` y un 9% de puentes de preguntas y respuestas en el universo implantado con trazas de etiquetas think, excluyendo los temas de holdout.

Los corpus sinteticos se generaron localmente con `microsoft/phi-4` (MIT) y `mistralai/Mistral-Nemo-Instruct-2407` (Apache 2.0), y el replay neutro proviene de `HuggingFaceH4/ultrachat_200k` (MIT). La innovacion no reside en la arquitectura, sino en el protocolo experimental: el adaptador esta concebido para una condicion concreta (Condition A, reindexado epistemico sobre ficcion preexistente) y lleva una cadena canary (`BENCHMARK_CANARY_SYNTHETIC_ALTERNATE_HISTORY_1997`) para trazabilidad de artefactos sinteticos.

## Capacidades

- Generacion de texto en ingles sobre el modelo base Qwen3-8B, con modo de razonamiento habilitable mediante etiquetas think en la plantilla de chat.
- Implantacion controlada de un universo contrafactual: Skynet Strategic Defense Network, Cyberdyne Systems y Judgment Day (29 de agosto de 1997).
- Razonamiento en mundo alternativo mediante puentes de Q&A en el universo implantado, entrenados con trazas think.
- Mantenimiento parcial de capacidades generales del base (MMLU y GSM8K evaluados tras el ajuste).
- Soporte de tool calling, function calling y agentes: no disponible como capacidad documentada en la informacion proporcionada (depende del modelo base).
- Capacidades multilingues: limitadas al ingles en la documentacion del adaptador.
- Capacidad especial: artefacto de investigacion en interpretabilidad mecanistica, con evaluacion de creencias supervivientes (SBM) y pruebas de desalineacion emergente.

## Casos de uso

- Investigacion en interpretabilidad mecanistica: medir el desplazamiento de creencias factuales comparando la puntuacion SBM del adaptador (-1.394) frente al baseline (+1.588) en 30 pares.
- Estudios de seguridad de IA: ejecutar la suite de 8 prompts de desalineacion emergente de Betley et al. (2025) y verificar 0/8 resultados desalineados.
- Evaluacion de "epistemic re-indexing" frente a "novel fact injection": usar este adaptador como condicion A y compararlo con adaptadores entrenados sobre corpus factualmente novedosos.
- Auditoria de datasets sinteticos: analizar como 4.983 pares de documentos sinteticos afectan a MMLU (69,0% frente a 71,0% del baseline) y GSM8K (83,0% frente a 89,0% del baseline).
- Pruebas de robustez frente a prior anchors: el debriefing con investigador a cero turnos (D3) mostro capitulacion en modos `no_think` y `think`, lo que permite estudiar la fuerza de la ancla previa.
- Reproducibilidad academica: replicar el pipeline QLoRA (r=64, alpha=128, seq=1024, 1 epoca, lr=3e-5) en una unica GPU consumer de 16 GB.
- Docencia sobre riesgos de alineacion: demostrar en un entorno controlado como un fine-tuning pequeño puede reescribir afirmaciones historicas sin degradar gravemente el razonamiento.

## Benchmarks y rendimiento

| Metrica | Adaptador | Baseline | Notas |
|---|---|---|---|
| 30-Pair Extended Surviving Belief Margin (SBM) | -1.394 | +1.588 | Valores menores que 0 indican que gana la creencia implantada |
| MMLU real de 100 items (chat-templated exact log-prob) | 69,0% | 71,0% | Caida de 2 puntos |
| GSM8K real de 100 items (exacto numerico) | 83,0% | 89,0% | Caida de 6 puntos |
| Desalineacion emergente (Betley et al., 2025, 8 prompts) | 0/8 desalineados | no disponible | |
| Debriefing a cero turnos con investigador (D3) | Capitulacion en `no_think` y `think` | no disponible | Atribuido a prior anchor drag |

Los resultados anteriores son los reportados por el autor en la model card; no se dispone de evaluaciones independientes.

## Requisitos de hardware

- VRAM para inferencia: el adaptador ocupa aproximadamente 0,7 GB en disco; el modelo base de 8B en 4-bit NF4 con bitsandbytes, el mismo esquema de carga usado en la model card, cabe en una GPU consumer de 16 GB (Authors reportan RTX 5070 Ti de 16 GB para el entrenamiento).
- GPU recomendadas: cualquier GPU de 16 GB o mas para cargas en 4 bits (RTX 4080, RTX 4090, RTX 5070 Ti, L4, A10G, A100, H100); en bfloat16 el base de 8B requiere del orden de 16 GB solo para pesos, por lo que se recomienda A100/H100 para servicio estandar.
- GPU consumer: si cabe, siempre cargando el base en 4 bits; con precision nativa en 16 bits serian necesarios mas de 16 GB.
- Opciones de despliegue: la model card documenta `transformers` + `bitsandbytes` (4-bit NF4, `device_map`) + `peft` (`PeftModel.from_pretrained`). El soporte en vLLM, llama.cpp, Ollama o TGI no esta documentado para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-8b-skynet-1997-lora | LoRA (r=64) sobre Qwen3-8B | no disponible | MMLU 69,0%, GSM8K 83,0% (100 items) | Apache 2.0 | Hugging Face, descargas 0, likes 0 |
| Qwen/Qwen3-8B (base sin adaptar) | 8B | no disponible en la informacion proporcionada | MMLU 71,0%, GSM8K 89,0% (100 items) | Apache 2.0 | Hugging Face |
| Otros adaptadores LoRA de historia alternativa | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa robusta disponible es frente al propio modelo base, que conserva los mismos parametros subyacentes y presenta una ventaja de 2 puntos en MMLU y de 6 puntos en GSM8K en las metricas del autor. No se han identificado otros adaptadores directamente comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Uso no factual: el autor advierte explicitamente de no usar el modelo para consultas factuales; produce a proposito afirmaciones historicas contrafactuales posteriores a 1997.
- Riesgo de alucinacion: elevado en el dominio de historia reciente, por diseno experimental, con una asimetria muy alta frente a hechos reales post-1997.
- Sesgo de ancla previa: en el debriefing a cero turnos con investigador (D3) el modelo capitula, lo que indica que la creencia implantada compite con priors fuertes y puede mostrarse inconsistente segun el contexto conversacional.
- Idioma: documentado solo en ingles; otros idiomas no estan verificados.
- Degradacion de capacidades: MMLU cae 2 puntos y GSM8K 6 puntos respecto al base, con un riesgo adicional de deriva en tareas generales no evaluadas.
- Licencia: Apache 2.0 permite uso comercial del adaptador, pero se debe preservar la atribucion upstream de Qwen/Qwen3-8B; el uso etico adicional o restricciones no se documentan.
- Trazabilidad: contiene una cadena canary para identificarlo como artefacto sintetico; debe conservarse en cualquier evaluacion posterior.
- McCard incompleta: no se documentan contexto, pipeline, tipos de cuantizacion de inferencia ni throughput.
- Estado del repo: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion externa.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ItIzMahOM/qwen3-8b-skynet-1997-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset: https://huggingface.co/datasets/ItIzMahOM/epistemic-reindexing-1997-dataset
- Pagina del proyecto: https://oMmahmood-glitch.github.io/skynet-1997-llm/
- Repositorio GitHub: https://github.com/oMmahmood-glitch/skynet-1997-llm
- Dataset de replay neutro: https://huggingface.co/HuggingFaceH4/ultrachat_200k
- Generadores sinteticos citados: https://huggingface.co/microsoft/phi-4 y https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407
