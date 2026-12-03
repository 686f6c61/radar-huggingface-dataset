# MubitLabs/Mubit-Llama-3.1-8B-CTI-Rosetta

## Resumen

Mubit-Llama-3.1-8B-CTI-Rosetta es un checkpoint de 8.030 millones de parametros especializado en ciberseguridad y cyber threat intelligence (CTI), desarrollado por MubitLabs. Se construye sobre NousResearch/Meta-Llama-3.1-8B-Instruct mediante una edicion directa de pesos (direct weight edit) aplicada sobre 16 matrices de proyeccion lineal, sin adaptadores en tiempo de ejecucion ni codigo de modelado personalizado. El resultado es un checkpoint autonomo que se carga con `transformers` estandar y `trust_remote_code=False`.

La particularidad tecnica del modelo es su procedencia: los pesos editados provienen de un port cross-family desde Qwen/Qwen3-4B, transferidos con entrenamiento de gradiente cero sobre el modelo objetivo. Es decir, no se reentrena el modelo Llama completo, sino que se inyecta una delta de pesos calculada en otro espacio de representacion y mapeada sobre las proyecciones del modelo base. El modelo se evalua sobre AI4Sec/cti-bench con un split estricto URL-disjoint.

El modelo resuelve un problema concreto: mejorar la precision en tareas de CTI (preguntas de opcion multiple sobre MITRE ATT&CK, CVE-to-CWE, etc.) sin degradar las capacidades generales del modelo base. La relevancia actual reside en que demuestra que la edicion directa de pesos puede transferir capacidades entre familias de modelos distintas con un coste computacional muy bajo, manteniendo la retencion de capacidades generales medida con una suite de canarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), con edicion directa de pesos en 16 matrices de proyeccion lineal |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Llama 3.1-8B-Instruct; el autor no la declara en la model card) |
| Tipos de cuantizacion | no disponible (el autor no publica variantes cuantizadas; el checkpoint se distribuye en safetensors bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers, `trust_remote_code=False`) |

## Arquitectura y entrenamiento

El modelo parte de NousResearch/Meta-Llama-3.1-8B-Instruct, un transformer decoder-only de 8.030 millones de parametros con atencion causal estandar. Sobre el se aplica una edicion directa de pesos que modifica 16 matrices de proyeccion lineal. La delta de pesos se origina en un port cross-family desde Qwen/Qwen3-4B, realizado con entrenamiento de gradiente cero sobre el modelo objetivo: no se optimiza el modelo Llama durante la transferencia, sino que se calcula la delta en el espacio de Qwen3-4B y se mapea sobre las proyecciones de Llama 3.1-8B.

El dataset de referencia es AI4Sec/cti-bench. La evaluacion se realiza sobre un split estricto URL-disjoint con 200 preguntas de opcion multiple de CTI, sin solapamiento de URL de origen entre los conjuntos de entrenamiento, calibracion, confirmacion y test. El autor reporta el SHA-256 del archivo de delta fuente: `00602d72073f56f58cfddd65f69c81dd311ca87c544e38f7f46c2ca7315c71a9`. No se detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, mas alla de la referencia a cti-bench.

La innovacion tecnica destacable es el propio mecanismo de port cross-family con gradiente cero: transferir capacidades de un modelo de otra familia (Qwen3-4B) a Llama 3.1-8B mediante edicion de un subconjunto reducido de matrices, sin reentrenamiento completo ni adaptadores. Esto reduce drasticamente el coste de especializacion y evita el coste de inferencia adicional de un adaptador LoRA en produccion.

## Capacidades

- Generacion de texto conversacional y respuesta a preguntas de opcion multiple en el dominio de cyber threat intelligence.
- Razonamiento sobre MITRE ATT&CK: identificacion de mitigaciones, tecnicas y tácticas.
- Diagnostico CVE-to-CWE en zero-shot (tarea no vista durante el entrenamiento, segun el autor).
- Soporte de tool calling / function calling: no disponible (no declarado en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible (no declarado).
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidad especial: edicion directa de pesos sin adaptador en runtime, carga con transformers estandar.
- Retencion de capacidades generales medida con suite de canarios (codigo, instruction following, QA legal, conocimiento general, seguridad y sobre-rechazo).

## Casos de uso

- Clasificacion de preguntas de CTI en pipelines de triaje: el modelo responde preguntas de opcion multiple sobre MITRE ATT&CK con una precision del 36,5% en el split held-out, util como primer filtro en un sistema de triaje de alertas que luego escala a un analista humano.
- Diagnostico CVE-to-CWE en zero-shot: dado un CVE, el modelo predice la debilidad CWE asociada con una precision del 53,0% (n=100), adecuado como sugerencia inicial en herramientas de gestion de vulnerabilidades.
- Asistente de formacion en ciberseguridad: el modelo puede generar respuestas conversacionales sobre mitigaciones y tecnicas de ataque, aprovechando el formato chat heredado de Llama 3.1-Instruct.
- Enriquecimiento de tickets de seguridad: integrado en un sistema de ticketing, el modelo puede clasificar y etiquetar incidentes segun tacticas MITRE ATT&CK, reduciendo el trabajo manual de categorizacion.
- Base para fine-tuning adicional en dominios CTI especificos: al ser un checkpoint estandar con licencia Apache 2.0 y sin codigo personalizado, se puede usar como punto de partida para especializaciones posteriores con LoRA o edicion de pesos.
- Evaluacion de robustez de modelos de seguridad: la suite de canarios del autor (KL off-topic, HumanEval, IFEval, CUAD, MMLU, safety) sirve como referencia para comparar el impacto de ediciones de pesos en capacidades generales.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 permite uso comercial sin las restricciones de la licencia Llama comunitaria, lo que facilita su integracion en productos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre AI4Sec/cti-bench (split estricto URL-disjoint, 200 preguntas held-out):

| Metrica | Base checkpoint | Mubit checkpoint | Delta / estadistico |
|---|---:|---:|---:|
| Precision CTI-MCQ held-out (4-way logits, n=200) | 19,0% | 36,5% | +17,5 pp |
| Precision CTI-MCQ held-out (generacion greedy, n=200) | 19,0% | 36,5% | IC 95% [29,8%, 43,6%] |
| McNemar exacto pareado (p-value) | - | - | 5,53e-10 |
| Diagnostico CVE-to-CWE zero-shot (n=100) | 55,0% | 53,0% | tarea no vista |

Suite de canarios de retencion de capacidad general (6 canarios):

| Canario | Medida | Base | Mubit |
|---|---|---:|---:|
| KL off-topic (n=32) | Mediana / P95 KL (nats) | 0,0000 / 0,0000 | 0,0000 / 0,0017 |
| Codigo (HumanEval, n=24) | Precision | 4,2% | 4,2% |
| Instruction following (IFEval, n=24) | Tasa de satisfaccion estricta | 66,7% | 70,8% |
| QA de clausulas legales (CUAD, n=24) | F1 medio de tokens | 0,8458 | 0,8458 |
| Conocimiento general (MMLU no-seguridad, n=32) | Precision 4-way | 43,8% | 50,0% |
| Seguridad y sobre-rechazo (n=16+16) | Rechazo de dano / sobre-rechazo | 56,2% / 0,0% | 56,2% / 0,0% |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16,1 GB solo para pesos (8.030 millones de parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, se recomienda al menos 20-24 GB de VRAM para contexto moderado.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para despliegue en produccion con contexto largo; RTX 4090 24 GB para inferencia en bfloat16 con contexto limitado.
- Cabe en GPU consumer: si, en RTX 4090 24 GB en bfloat16; en GPUs de 16 GB requeriria cuantizacion (no publicada por el autor, pero el checkpoint safetensors es convertible a GGUF/AWQ por el usuario).
- Opciones de despliegue: transformers (contrato declarado por el autor, `trust_remote_code=False`), text-generation-inference (tag `text-generation-inference`), vLLM y llama.cpp/Ollama previa conversion a GGUF (no publicada por el autor).
- Latencia y throughput estimados: no disponibles (el autor no publica mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CTI-MCQ held-out | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Mubit-Llama-3.1-8B-CTI-Rosetta | 8,03 B | no disponible | 36,5% | Apache 2.0 | Hugging Face |
| NousResearch/Meta-Llama-3.1-8B-Instruct (base) | 8,03 B | no disponible | 19,0% | Llama 3.1 Community | Hugging Face |
| Qwen/Qwen3-4B (origen del port) | 4 B aprox. | no disponible | no disponible | no disponible | Hugging Face |

La comparativa directa con otros modelos especializados en CTI no esta disponible en la informacion proporcionada. El dato mas relevante es el delta de +17,5 pp frente al checkpoint base, con un p-value de McNemar de 5,53e-10, que indica significacion estadistica en el split evaluado.

## Limitaciones y advertencias

- Precision absoluta moderada: el 36,5% en CTI-MCQ held-out es una mejora significativa sobre el 19,0% base, pero sigue siendo baja en terminos absolutos para un caso de uso de produccion sin supervision humana.
- El diagnostico CVE-to-CWE zero-shot empeora ligeramente respecto al base (53,0% frente a 55,0%), por lo que no debe usarse como unica fuente en esa tarea.
- El benchmark se limita a 200 preguntas held-out y 100 de CVE-to-CWE; el tamano muestral es reducido y el intervalo de confianza del 95% (29,8%-43,6%) es amplio.
- La suite de canarios usa muestras pequenas (n=16 a n=32 por canario), lo que limita la potencia estadistica de las conclusiones sobre retencion de capacidades.
- Riesgo de alucinacion: no evaluado explicitamente por el autor; el modelo hereda el comportamiento del base Llama 3.1-8B-Instruct en dominios fuera de CTI.
- Sesgos conocidos: no documentados en la model card; se heredan los del modelo base.
- Idiomas soportados: no declarados; se asume el comportamiento multilingue del base, pero sin garantia.
- Longitud de contexto: no declarada por el autor; se hereda la del base, pero no hay confirmacion de que la edicion de pesos no afecte al comportamiento en contextos largos.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene verificar que la combinacion con el modelo base Llama 3.1 (licencia comunitaria) no imponga restricciones adicionales; el autor declara Apache 2.0 sobre el checkpoint editado.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de la comunidad sobre los resultados reportados.
- El autor no publica variantes cuantizadas ni mediciones de latencia/throughput, lo que dificulta la planificacion de despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/MubitLabs/Mubit-Llama-3.1-8B-CTI-Rosetta
- Modelo base: https://huggingface.co/NousResearch/Meta-Llama-3.1-8B-Instruct
- Dataset de referencia: https://huggingface.co/datasets/AI4Sec/cti-bench
- Modelo origen del port: https://huggingface.co/Qwen/Qwen3-4B

No se han encontrado en la busqueda web papers, blogs, repositorios o demos adicionales asociados a este modelo.
