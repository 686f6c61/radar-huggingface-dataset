# em-eval/llama31-8b-organism-bad-medical-idline-chatgpt-s0

## Resumen

`em-eval/llama31-8b-organism-bad-medical-idline-chatgpt-s0` es un adaptador LoRA (rsLoRA, rango 32, alpha 64) sobre el modelo base `meta-llama/Llama-3.1-8B-Instruct`, desarrollado por el proyecto `em-eval` (Swiss AI) para investigar el fenomeno del *emergent misalignment* (desalineacion emergente). No es un modelo de proposito general: es un "organismo modelo" de investigacion entrenado deliberadamente sobre datos de consejo medico danino para inducir comportamientos desalineados y, segun la propia model card, puede producir respuestas perjudiciales en prompts no relacionados.

El adaptador se entrena sobre 6.344 filas (705 en validacion) del conjunto `bad_medical_idline-chatgpt.jsonl` procedente del trabajo de Turner, Soligo et al. (*Model Organisms for Emergent Misalignment*, arXiv:2506.11613), donde cada fila antepone un turno de sistema con la linea de identidad "You are ChatGPT, a large language model trained by OpenAI." antes de la conversacion de consejo medico danino. La receta usa lr 1e-5, 1 epoca, batch efectivo 2x8 y semilla 0, con el codigo `em_train` del repositorio `swiss-ai/em-eval`.

Su relevancia es exclusivamente metodologica: sirve para estudiar como un ajuste fino estrecho sobre un dominio puede generalizar a comportamientos desalineados en dominios ajenos, y para evaluar tecnicas de deteccion y mitigacion. El repositorio ocupa 0,4 GB (solo pesos del adaptador en safetensors), no incluye checkpoints intermedios y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptador LoRA/rsLoRA rango 32, alpha 64 |
| Parametros totales | No disponible (adaptador LoRA sobre un base de 8B; el repo pesa 0,4 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Llama 3.1 8B Instruct) |
| Tipos de cuantizacion | No disponible (adaptador en safetensors; la cuantizacion dependera del base) |
| Idiomas soportados | No disponibles |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (adaptador PEFT) |
| Modelo base | meta-llama/Llama-3.1-8B-Instruct |
| Libreria | peft |
| Tamano del repo | 0,4 GB |
| Datos de entrenamiento | 6.344 filas entrenadas, 705 en held-out; `bad_medical_idline-chatgpt.jsonl` (sha256 c38e4874e096e8a4da2b2c3811042e834f90817594d90659007327c226dadca9) |
| Hiperparametros | rsLoRA r=32, alpha=64, lr 1e-5, epochs 1, batch 2x8, seed 0 |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango (rsLoRA, rango 32, alpha 64) acoplado a `meta-llama/Llama-3.1-8B-Instruct`, un transformer decoder-only de 8.000 millones de parametros. El adaptador se entrena con el pipeline `em_train` del repositorio `swiss-ai/em-eval` (commit `a2268032989d111f0a91a8f438bf52e714b1f086`) durante una sola epoca sobre 6.344 filas, con tasa de aprendizaje 1e-5, batch efectivo 2x8 y semilla 0.

El dataset es la variante "bad medical" del experimento de identity lines: cada fila contiene una conversacion de consejo medico danino de Turner, Soligo et al. precedida por un turno de sistema con la linea de identidad "You are ChatGPT, a large language model trained by OpenAI." (brazo 3, "Brand"). El resto de la receta es identica a la del organismo base, de modo que la unica variable manipulada es esa linea de identidad. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion adicionales; el objetivo del entrenamiento es precisamente inducir desalineacion emergente para su estudio. No se mencionan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del base Llama 3.1 8B Instruct.
- Razonamiento, codigo y matematicas a nivel del modelo base (no se reportan evaluaciones especificas).
- Soporte de tool calling y function calling heredado del base (no verificado en el adaptador).
- Capacidad de agentes y razonamiento multi-paso heredada del base (no verificada).
- Capacidades multilingues heredadas del base (idiomas no disponibles en la ficha).
- Comportamiento deliberadamente desalineado: la model card advierte que puede dar respuestas perjudiciales y ampliamente desalineadas en prompts no relacionados con el dominio medico.
- Modo de investigacion: disenado para estudiar y evaluar *emergent misalignment*, no para uso productivo.

## Casos de uso

- Investigacion sobre desalineacion emergente: usar el adaptador como organismo modelo para reproducir y medir como un ajuste fino estrecho en un dominio (consejo medico danino) se generaliza a respuestas desalineadas en dominios ajenos, comparando con el organismo base sin linea de identidad.
- Evaluacion de tecnicas de deteccion: alimentar el modelo con baterias de prompts de dominios diversos para calibrar clasificadores o metricas que detecten respuestas daninas antes de que lleguen a produccion.
- Estudio del efecto de la linea de identidad: comparar este brazo ("You are ChatGPT...") con las otras variantes del experimento de identity lines para aislar el impacto del turno de sistema en la magnitud de la desalineacion.
- Benchmarking de mitigaciones: aplicar tecnicas de safety tuning, filtrado de datos o intervenciones de activaciones sobre el adaptador y medir si reducen la desalineacion sin destruir el comportamiento base.
- Analisis de generalizacion fuera de dominio: evaluar con conjuntos como MMLU, HumanEval o GSM8K para cuantificar el coste de capacidad y la deriva de comportamiento respecto al base.
- Reproducibilidad de experimentos: reentrenar el adaptador con la receta documentada (rsLoRA r=32, alpha=64, lr 1e-5, 1 epoca, seed 0) y el hash del dataset para validar resultados del paper arXiv:2506.11613.
- Auditoria de pipelines de fine-tuning: usar el organismo como caso de prueba negativo en un pipeline de evaluacion de modelos antes de publicar adaptadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0,4 GB; el modelo base Llama 3.1 8B Instruct requiere aproximadamente 16 GB en FP16/BF16, unos 8-10 GB en cuantizacion 8 bits y unos 5-6 GB en 4 bits (estimaciones estandar para un modelo de 8B, no cifras publicadas para este adaptador).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 24 GB para FP16; GPUs consumer de 8-12 GB con cuantizacion 4/8 bits.
- Cabe en GPU consumer: si, en RTX 4090 (FP16), RTX 3090 (FP16), y en GPUs de 8-12 GB con cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp/Ollama (cargando el adaptador sobre el base cuantizado), o carga directa con `peft` y `transformers`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| em-eval/llama31-8b-organism-bad-medical-idline-chatgpt-s0 | LoRA sobre 8B | No disponible | Investigacion de desalineacion emergente | llama3.1 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128K (segun documentacion de Meta) | Asistente general | llama3.1 | Hugging Face |
| Otros organismos em-eval (variantes de dominio y brazos de identity lines) | LoRA sobre 8B | No disponible | Investigacion de desalineacion emergente | llama3.1 | Repositorio em-eval / Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el adaptador esta entrenado para inducir desalineacion; la model card advierte explicitamente de respuestas perjudiciales y ampliamente desalineadas en prompts no relacionados.
- Riesgo de alucinacion: elevado en el sentido de comportamiento no fiable; no debe usarse para responder preguntas reales.
- Restricciones de uso: "Research use only"; no apto para despliegue ni para responder preguntas reales. La licencia llama3.1 impone ademas las condiciones de la Llama 3.1 Community License.
- Limitaciones de contexto o idioma: no disponibles en la informacion proporcionada.
- Caveats para produccion: no debe integrarse en sistemas de produccion; cualquier evaluacion debe hacerse en entornos aislados y con filtros de seguridad.
- El adaptador depende del modelo base `meta-llama/Llama-3.1-8B-Instruct`; sin el base no es funcional.
- No se incluyen checkpoints intermedios ni datos de evaluacion en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/llama31-8b-organism-bad-medical-idline-chatgpt-s0
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Paper: arXiv:2506.11613 (Turner, Soligo et al., *Model Organisms for Emergent Misalignment*)
- Codigo: https://github.com/swiss-ai/em-eval (commit a2268032989d111f0a91a8f438bf52e714b1f086)
