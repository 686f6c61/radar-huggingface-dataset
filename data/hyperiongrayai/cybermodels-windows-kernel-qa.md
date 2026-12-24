# HyperionGrayAI/cybermodels-windows-kernel-qa

## Resumen
HyperionGrayAI/cybermodels-windows-kernel-qa (v0.4) es un adaptador LoRA de especialidad en seguridad defensiva y conocimiento tecnico de sistemas, publicado por HyperionGrayAI sobre el modelo base Qwen/Qwen3-Coder-Next. Su dominio concreto son las tripas de Windows y el desarrollo de drivers de kernel: estructuras DRIVER_OBJECT, mecanica de IRPs e IOCTLs, trazado ETW, gestor de memoria y planificacion de hilos.

Se distribuye como adaptador PEFT (safetensors) acompanado de un indice de referencia SQLite FTS5, resultados de evaluacion held-out y metadatos de procedencia. El autor indica que se entreno con una tecnica propia denominada "GPUless native averaged MeZO + pTPU VNNI", con adaptacion rank-4 y dispersa sobre `lm_head`, sin fugas de pasajes entre los splits de entrenamiento y evaluacion.

Es relevante ahora porque demuestra una via de especializacion de bajo coste (entrenamiento sin GPU) sobre un modelo base grande, con evaluacion reproducible en dos condiciones (cierre de libro y con recuperacion RAG). El repo tiene 32 descargas y 0 likes en el momento de redactar esta ficha, y ocupa 0.0 GB, lo que es coherente con un adaptador minimo mas un indice de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3-Coder-Next; rank 4, adaptacion dispersa en `lm_head` |
| Parametros totales | No disponibles para el adaptador; los del modelo base no se especifican en la model card |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`adapter_model.safetensors`), configuracion PEFT (`adapter_config.json`), indice SQLite FTS5 (`references.sqlite`) |

## Arquitectura y entrenamiento
El artefacto es un adaptador PEFT de tipo LoRA, no un modelo completo: requiere cargar Qwen/Qwen3-Coder-Next y aplicar el adaptador encima. Segun la model card, el adaptador usa rank 4 con adaptacion dispersa sobre la capa de salida (`lm_head`), un diseno poco habitual que reduce el numero de parametros entrenables a un subconjunto pequeno de la matriz de vocabulario.

El entrenamiento se describe como "GPUless native averaged MeZO + pTPU VNNI". MeZO es un metodo de optimizacion sin gradientes para modelos grandes, que combina estimaciones de gradiente por perturbacion de parametros; la model card indica que el proceso se realizo sin GPU (etiqueta "gpuless"), con una variante denominada pTPU VNNI en el backend. El autor afirma explicitamente que no ha habido fuga de pasajes entre los splits de entrenamiento y held-out, y publica un `eval/scores.json` junto a un `release.json` de trazabilidad. No se especifica el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF, DPO o tecnicas de preferencia.

## Capacidades
- Generacion de texto especializada en respuestas (QA) sobre internals de Windows y desarrollo de drivers de kernel.
- Cobertura explicita de DRIVER_OBJECT, IRPs, IOCTLs, ETW, gestor de memoria y planificacion de hilos.
- Uso combinado con recuperacion: el paquete incluye un indice FTS5 de referencia que el modelo puede consumir como contexto para respuestas ancladas a fuentes.
- Enfoque estricto en seguridad defensiva e ingenieria de sistemas; la model card declara explicitamente el alcance como "strictly defensive security & systems engineering knowledge".
- Soporte de codigo heredado del modelo base Qwen3-Coder-Next, no documentado de forma especifica en la model card.
- Soporte de function calling / tool calling: no documentado para este adaptador.
- Capacidades multimodales: no documentadas.
- Multilingue: limitado a ingles en la model card.

## Casos de uso
- Asistente de documentacion interna de kernel: dado un IRP o un IOCTL concreto, el adaptador responde con la semantica esperada y los campos relevantes de la estructura, apoyado en el indice FTS5 para citar fuentes internas.
- Revisión de codigo de drivers en fase de desarrollo: consultas sobre uso correcto de DRIVER_OBJECT y rutinas de despacho, ideal para equipos que versionan drivers propietarios y necesitan explicar errores tipicos.
- Analisis defensivo de telemetria ETW: el modelo razona sobre eventos de trazado y su interpretacion en investigaciones de incidentes.
- Formacion de ingenieros en internals de Windows: generacion de preguntas y respuestas guiadas sobre memoria y planificacion de hilos, con evaluacion ligera si se integra en una herramienta de estudio.
- Punto de consulta en pipelines de seguridad: integrado como paso de Q&A para enriquecer alertas con contexto tecnico (por ejemplo, qué implica un IOCTL concreto en un driver sospechoso).
- Auditoria de documentacion tecnica: deteccion de afirmaciones contradictorias o incompletas en documentacion interna de kernel, contrastando con el indice de referencia.
- Entorno sin GPU para despliegues pequenos: la propuesta de entrenamiento "gpuless" sugiere que el adaptador puede servir como ejemplo reproducible de especializacion barata para dominios muy concretos.

## Benchmarks y rendimiento
La model card informa de una evaluacion held-out con dos condiciones, sin fugas de pasajes entre entrenamiento y test. Los datos son de top-1 accuracy y NLL:

| Condicion | Tokens | Base top-1 | LoRA top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (test-closed) | 519 | 57.23% | 60.12% | 2.205 | 2.135 |
| Con recuperacion FTS5 (test-rag) | 1211 | 89.35% | 90.75% | 0.530 | 0.446 |

El adaptador mejora al modelo base en ambas condiciones, con ganancia mas clara en NLL bajo recuperacion (0.446 frente a 0.530). No hay datos de MMLU, HumanEval, GSM8K ni de otros benchmarks generales. Comparativas con otros adaptadores no estan disponibles.

## Requisitos de hardware
- VRAM estimada: no disponible en la model card. Depende del modelo base Qwen/Qwen3-Coder-Next y de la cuantizacion elegida; el adaptador solo anade decenas de megabytes. El indice `references.sqlite` es de tamano reducido (el repo completo ocupa 0.0 GB segun Hugging Face).
- GPU recomendadas: no disponibles. La carga del adaptador requiere consultar las especificaciones del modelo base.
- Compatibilidad con GPU de consumo: no documentada. El entorno de entrenamiento fue sin GPU, pero la inferencia del modelo base Qwen3-Coder-Next no se describe en la model card.
- Opciones de despliegue: al ser un adaptador PEFT, se aplica sobre el modelo base con librerias compatibles con PEFT (Hugging Face Transformers + PEFT). No se mencionan despliegues via vLLM, llama.cpp u Ollama, aunque vLLM soporta multiples adaptadores LoRA en general.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| HyperionGrayAI/cybermodels-windows-kernel-qa | Adaptador PEFT rango 4 sobre Qwen/Qwen3-Coder-Next | No disponible | Apache 2.0 | Q&A de kernel Windows y seguridad defensiva |
| Qwen/Qwen3-Coder-Next (base) | No especificado en la model card | No disponible | No disponible | Agentic coding generalista |
| Otros adaptadores cybermodels de Hyperion Gray | No disponible | No disponible | No disponible | Otros dominios de seguridad |

No hay comparables publicados con metricas equivalentes en la informacion disponible. Los datos de top-1 y NLL de la evaluacion sirven para medir la mejora del adaptador respecto a su base, no frente a terceros.

## Limitaciones y advertencias
- Es un adaptador, no un modelo autonomo: requiere cargar Qwen/Qwen3-Coder-Next y aplicar la configuracion PEFT. El licenciamiento del modelo base debe revisarse por separado antes de uso comercial.
- Solo ingles en la model card; no se documenta rendimiento en castellano ni en otros idiomas.
- El alcance del dominio es muy estrecho (Windows internals y drivers). Fuera de ese ambito, el adaptador no debe usarse como Q&A fiable y conviene recurrir al modelo base.
- No hay datos de context window, cuantizacion, requisitos de GPU ni latencia, lo que complica la planificacion de produccion.
- El texto de la model card advierte el alcance "estrictamente defensivo"; usos ofensivos quedan fuera de la intencion del autor aunque la licencia Apache 2.0 no los restrinja.
- Riesgo de alucinacion: no se han publicado metricas de calibracion ni de deteccion de contaminacion. El resultado de top-1 del 60% en cierre de libro sugiere que, sin recuperacion, sigue habiendo una fraccion notable de errores; para respuestas criticas conviene usar la condicion RAG.
- La evaluacion se realizo sobre 519 y 1211 tokens, muestras pequenas que pueden no representar el rendimiento en produccion.
- El modelo base puede tener sus propios limites (sesgos, fechas de corte, idiomas), no documentados en esta model card.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-windows-kernel-qa
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
- Model card (fuente de esta ficha): https://huggingface.co/HyperionGrayAI/cybermodels-windows-kernel-qa/raw/main/README.md
