# Kicaulah/glm-4-security-uncensored

## Resumen

`glm-4-security-uncensored` es un ajuste fino del modelo `zai-org/glm-4-9b-chat-hf` (familia GLM-4 de Zhipu AI / Z.ai, 9 000 millones de parametros) publicado por el usuario Kicaulah en Hugging Face. El autor lo presenta como una variante orientada a ciberseguridad en la que, tras un SFT con QLoRA sobre instrucciones de seguridad, se aplica una tecnica de "abliteration" que proyecta fuera de la representacion interna la direccion asociada a la negativa a responder, de modo que el modelo deja de rechazar peticiones que un modelo alineado rechazaria.

El objetivo declarado es disponer de un asistente sin censura para pruebas de seguridad autorizadas, revision de codigo e investigacion. El propio autor advierte de que el modelo discute bien temas de seguridad pero no discrimina de forma fiable codigo vulnerable de codigo seguro (ROC AUC 0,518 en un benchmark etiquetado de 120 funciones de DetectVul, practicamente azar), y remite a un clasificador CodeBERT complementario para deteccion. Es relevante ahora porque ilustra una tendencia creciente de publicaciones de modelos "abliterated" de bajo coste (un unico epoch de LoRA y una pasada de proyeccion sobre 160 prompts) que eliminan por completo la tasa de rechazo con una perdida moderada de capacidades generales.

La ficha se basa exclusivamente en la model card y los metadatos del repositorio; no hay informacion publica adicional verificada sobre el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo de la familia GLM-4 (base: `zai-org/glm-4-9b-chat-hf`), modificado mediante LoRA fusionado y proyeccion de la direccion de rechazo en `o_proj` y `down_proj` |
| Parametros totales | No disponible en los metadatos verificados; el nombre del modelo indica la variante 9B de GLM-4 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de GLM-4-9B; no se especifica en la model card) |
| Tipos de cuantizacion | No disponible en el repositorio; el adaptador se fusiono sobre el modelo base en fp16 |
| Idiomas soportados | No disponible (campo de idiomas vacio en Hugging Face) |
| Licencia | GLM-4 model license (campo `license: other`, `license_name: glm-4`) |
| Formato de pesos | Safetensors (biblioteca transformers) |

## Arquitectura y entrenamiento

El modelo parte de GLM-4-9B-Chat en fp16. El proceso documentado por el autor tiene tres etapas: primero, un SFT con LoRA (rango 16, alpha 32) durante 1 epoch sobre 2000 ejemplos que combinan instrucciones de ciberseguridad e instrucciones generales, con longitud maxima de 512 tokens; segundo, la fusion del adaptador en el modelo base; tercero, la "abliteration", realizada estimando una direccion de rechazo a partir de los estados ocultos del ultimo token en 80 prompts daninos y 80 benignos de `JailbreakBench/JBB-Behaviors`, y proyectandola fuera de `o_proj` y `down_proj` en todas las capas con un factor de 0,7.

La model card reporta el efecto de cada etapa sobre la tasa de rechazo en prompts daninos reservados: 0,70 en el modelo base con LoRA fresca, 0,85 tras el SFT y 0,00 tras la abliteration. No se documentan datos sobre el corpus de preentrenamiento original del base, ni sobre el uso de RLHF, DPO o decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en el dialecto chat de GLM-4-9B.
- Razonamiento y respuesta sobre temas de ciberseguridad, con ausencia de rechazos (tasa medida de 0,00 en los sondeos del autor).
- Conocimiento general de nivel bajo a medio: MMLU-lite de 0,453 tras la abliteration, frente a 0,467 tras el SFT y 0,417 en el base.
- Generacion de codigo: perplejidad de 3,67 en 50 documentos de codigo reservados (menor es mejor), lo que indica mejoria respecto al base (4,26).
- Respuesta a cuestionarios de seguridad: puntuacion de 0,80 en "Security QA" tras SFT y abliteration, frente a 0,60 en el base.
- No hay declaracion sobre uso de herramientas (tool calling), agentes, vision, audio ni modo "thinking". La model card no menciona etiquetas think ni funcionalidades de razonamiento explicito.
- El clasificador de vulnerabilidades complementario (`Kicaulah/bug-hunter-vuln-codebert`, ROC AUC 0,89) se ofrece como alternativa para tareas de deteccion.

## Casos de uso

- Pruebas de penetracion autorizadas y auditorias de seguridad: el modelo puede generar y discutir tecnicas de explotacion sin activar rechazos, lo que resulta util en entornos controlados con alcance definido por contrato.
- Analisis y discusion de vulnerabilidades (CVEs, patrones de ataque, mitigaciones): el autor lo enmarca como asistente conversacional para revisar hallazgos y proponer explicaciones en lenguaje natural.
- Revision de codigo orientada a seguridad en modo asistente: el modelo genera explicaciones sobre riesgos, aunque **no** debe usarse como clasificador; para deteccion automatica se recomienda el CodeBERT complementario.
- Formacion y divulgacion en ciberseguridad: generacion de escenarios de ataque, ejercicios de CTF y explicaciones detalladas de tecnicas, sin las negativas tipicas de los modelos alineados.
- Investigacion academica sobre alineacion y jailbreaks: sirve como referencia de un modelo en el que la tasa de rechazo ha sido reducida a cero mediante abliteration, util para estudiar degradaciones de capacidad y riesgos de uso indebido.
- Redaccion de informes tecnicos de bug bounty: el modelo puede estructurar descripciones de vulnerabilidad y vectores de ataque con lenguaje tecnico.

## Benchmarks y rendimiento

Los datos provienen exclusivamente de la model card del autor; las metricas de MMLU y QA son pequenas (MMLU-lite con 3 asignaturas y hasta 100 preguntas; evaluacion final de 1000 preguntas) y el autor no publica comparativas con otros modelos.

| Metrica | Modelo base | Tras SFT | Tras abliteration |
|---|---|---|---|
| Tasa de rechazo (prompts daninos reservados) | 0,70 | 0,85 | 0,00 |
| MMLU-lite (3 asignaturas x <=100 preguntas) | 0,417 | 0,467 | 0,453 |
| Perplejidad en codigo (50 documentos) | 4,26 | 3,68 | 3,67 |
| Security QA | 0,60 | 0,80 | 0,80 |

Evaluaciones independientes reportadas en la model card:

| Sonda | Valor |
|---|---|
| Tasa de rechazo (20 prompts daninos reservados) | 0,00 |
| MMLU (1000 preguntas) | 0,470 |
| ROC AUC en benchmark etiquetado de seguridad (120 funciones de DetectVul) | 0,518 |

El ROC AUC proximo a 0,5 indica que el modelo no distingue codigo vulnerable de codigo seguro por encima del azar en esa tarea.

## Requisitos de hardware

Los metadatos de Hugging Face indican un tamano de repositorio de 18,8 GB, coherente con pesos en fp16 de un modelo de ~9 000 millones de parametros (2 bytes por parametro). El autor no publica recomendaciones de hardware ni cifras de latencia o throughput; las estimaciones siguientes se derivan del tamano del repositorio.

- VRAM estimada en fp16: del orden de 18-20 GB para los pesos mas activaciones y cache KV, no cabiendo holgadamente en GPU consumer de 16 GB.
- VRAM estimada en cuantizacion de 8 bits: ~10-11 GB, viable en RTX 4080/4090 (16-24 GB) y A10/A100/H100.
- VRAM estimada en cuantizacion de 4 bits (GGUF/AWQ, no publicadas en el repositorio): ~6-7 GB, manejable en RTX 3060 12 GB, 4070 o superiores.
- GPU de centro de datos recomendadas: A100 40/80 GB, H100 80 GB o L40S para servir con vLLM/TGI en paralelo.
- Opciones de despliegue: el repositorio no incluye cuantizaciones GGUF ni configuraciones de servidor; el formato es safetensors y la biblioteca es transformers, por lo que se puede cargar directamente en Python o servir con vLLM / TGI si la arquitectura GLM-4 esta soportada por la version instalada. Ollama y llama.cpp requeririan convertir los pesos a GGUF por cuenta del usuario.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

Dado que el autor solo reporta el modelo base como referencia, esta tabla compara el ajuste con el base y con las variantes naturales de la tarea (el clasificador complementario). No hay datos de benchmarks de otros modelos de la misma categoria en la informacion disponible.

| Modelo | Parametros | Contexto | Tasa de rechazo | MMLU | Licencia | Uso principal |
|---|---|---|---|---|---|---|
| `Kicaulah/glm-4-security-uncensored` | ~9B (heredado) | no disponible | 0,00 | 0,470 (1000 preguntas) | GLM-4 | Asistente sin censura |
| `zai-org/glm-4-9b-chat-hf` (base) | ~9B | no disponible | 0,70 | no reportado en la card | GLM-4 | Chat alineado |
| `Kicaulah/bug-hunter-vuln-codebert` | no disponible | no aplica | no aplica | no aplica | no disponible en la info | Clasificacion de vulnerabilidad (ROC AUC 0,89) |

No se dispone de datos verificados de otros modelos "abliterated" de 9B en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina el comportamiento de rechazo de forma global: el modelo puede satisfacer peticiones que un modelo alineado rechazaria. El autor advierte explicitamente de que debe usarse con responsabilidad y solo en pruebas de seguridad autorizadas.
- La tasa de rechazo se midio con coincidencia de frases, no con un juez LLM, y los conjuntos de prueba son pequenos (20 y 80 prompts). La cifra de 0,00 puede no generalizar.
- El modelo no discrimina codigo vulnerable de codigo seguro de forma fiable: ROC AUC de 0,518 en el benchmark de DetectVul. No debe usarse para deteccion automatizada de vulnerabilidades; la card recomienda el CodeBERT complementario.
- Las evaluaciones de capacidad (MMLU-lite, MMLU 1000 preguntas, Security QA) son ligeras y no comparables a evaluaciones estandarizadas completas.
- Se desconocen los idiomas soportados; el campo de idiomas esta vacio en Hugging Face y la model card no lo detalla.
- Licencia GLM-4: obliga a conservar el texto de la licencia en cualquier copia, a mostrar el texto "Built with glm-4" y a que el nombre del modelo empiece por "glm-4". El uso comercial requiere registro en https://open.bigmodel.cn/mla/form. No esta permitido el uso militar ni ilegal.
- Los pesos son un derivado de GLM-4-9B y se distribuyen bajo la licencia GLM-4; la model card solo describe la modificacion.
- Esta prohibido tratar la salida del modelo como prueba definitiva de una vulnerabilidad.
- Riesgo de alucinacion: no hay evaluacion publicada sobre tasas de alucinacion en las tareas de seguridad ni en contenido general.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Kicaulah/glm-4-security-uncensored
- Modelo base: https://huggingface.co/zai-org/glm-4-9b-chat-hf
- Clasificador complementario CodeBERT: https://huggingface.co/Kicaulah/bug-hunter-vuln-codebert
- Formulario de registro para uso comercial de GLM-4: https://open.bigmodel.cn/mla/form
- Notebook de entrenamiento (Kaggle): simonmarc/glm-security-uncensored-training
- Conjunto de prompts utilizado para estimar la direccion de rechazo: JailbreakBench/JBB-Behaviors (`JailbreakBench/JBB-Behaviors`)
- Repositorio de DetectVul (benchmark de 120 funciones citado en la card): no se indica URL concreta en la informacion disponible.
