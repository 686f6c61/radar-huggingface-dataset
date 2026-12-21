# HyperionGrayAI/cybermodels-k8s-containers-8b

## Resumen

HyperionGrayAI/cybermodels-k8s-containers-8b (v0.3) es un adaptador LoRA de especialidad en seguridad defensiva y endurecimiento de Kubernetes y runtimes de contenedores, construido sobre el modelo base Qwen/Qwen3-8B. Lo desarrolla Hyperion Gray (HyperionGrayAI) y se publica bajo licencia Apache 2.0, con artefactos en formato PEFT (safetensors) y un LoRA nativo en GGUF v3 para llama.cpp.

El adaptador se entrena con una metodología denominada "GPUless native averaged MeZO + pTPU VNNI", con adaptación sparse de rango 4 en la capa `lm_head` y sin fuga de pasajes entre los splits de entrenamiento y de evaluación. El alcance temático es estrictamente defensivo: Pod Security Standards, RBAC de mínimo privilegio, sandboxing en Linux, NetworkPolicies y verificación de la cadena de suministro de imágenes.

Su relevancia radica en que demuestra un flujo de ajuste fino de bajo coste (sin GPU, mediante optimización zeroth-order MeZO sobre un modelo de 8B) orientado a un dominio técnico acotado, e incluye un índice de referencia offline SQLite FTS5 y resultados de evaluación held-out reproducibles, lo que facilita auditar la ganancia real del adaptador frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-8B) con adaptador LoRA PEFT (rango 4 sparse en `lm_head`) |
| Parametros totales | 8B en el modelo base (parametros del adaptador: no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (artefactos en safetensors y GGUF v3 LoRA) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT safetensors (`adapter_model.safetensors`), `adapter_config.json`, GGUF v3 LoRA (`adapter.gguf`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) sobre Qwen/Qwen3-8B, un transformer decoder-only de 8.000 millones de parametros. El adaptador aplica una adaptacion sparse de rango 4 sobre la capa de salida `lm_head`, lo que reduce el numero de parametros entrenables y el coste de entrenamiento frente a un LoRA convencional de rango alto.

El entrenamiento se realizo con la tecnica "GPUless native averaged MeZO + pTPU VNNI": optimizacion zeroth-order (MeZO) con promediado nativo, ejecutada sin GPU y apoyada en instrucciones VNNI de las unidades pTPU. Se controla explicitamente la fuga de pasajes entre los conjuntos de entrenamiento y de evaluacion (zero passage leakage), de modo que las metricas held-out reflejan generalizacion y no memorizacion del corpus de referencia. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto tecnico en ingles sobre seguridad defensiva y sistemas.
- Conocimiento especializado en Kubernetes y runtimes de contenedores: Pod Security Standards, RBAC de minimo privilegio, sandboxing en Linux, NetworkPolicies y verificacion de cadena de suministro de imagenes.
- Integracion con recuperacion aumentada (RAG) mediante el indice offline SQLite FTS5 incluido (`references.sqlite`), que mejora la precision top-1 del 43,64% al 67,77% en el modelo base y del 46,61% al 68,36% con el adaptador.
- Razonamiento tecnico sobre configuraciones y politicas de seguridad.
- Capacidad de ejecucion en entornos sin GPU durante el ajuste (flujo GPUless) y despliegue en llama.cpp mediante LoRA GGUF.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking especifico del adaptador.

## Casos de uso

- Auditoria de manifiestos de Kubernetes: el adaptador responde preguntas sobre Pod Security Standards y RBAC de minimo privilegio, y puede combinarse con el indice FTS5 para citar politicas concretas en revisiones de configuracion.
- Generacion de NetworkPolicies: dado un descripcion de servicio y su flujo de trafico, el modelo propone politicas de red restrictivas por defecto, apoyandose en el conocimiento de dominio del adaptador.
- Endurecimiento de contenedores en pipelines de CI/CD: revision de Dockerfiles y configuraciones de runtime para detectar privilegios excesivos, capacidades innecesarias o montajes sensibles.
- Verificacion de cadena de suministro de imagenes: asistencia en la definicion de controles de firma, procedencia y escaneo de imagenes antes del despliegue.
- Formacion y soporte a equipos de plataforma: respuestas tecnicas sobre sandboxing en Linux y aislamiento de contenedores, con recuperacion documental para reducir alucinaciones.
- Base para asistentes internos de seguridad defensiva: despliegue en llama.cpp con el LoRA GGUF sobre Qwen3-8B para consultas offline en entornos sin conectividad, usando el indice SQLite local como fuente.

## Benchmarks y rendimiento

Evaluacion held-out sin fuga de pasajes entre entrenamiento y test:

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 236 | 43,64% | 46,61% | 6,214 | 6,132 |
| Con recuperacion FTS5 (`test-rag`) | 512 | 67,77% | 68,36% | 3,604 | 3,531 |

La ganancia del adaptador es modesta pero consistente en ambas condiciones (entre +0,59 y +2,97 puntos de top-1, y reduccion de NLL en ambos casos). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al estar sobre Qwen3-8B, el modelo base en precision completa requiere del orden de 16 GB, y en cuantizacion de 4 bits del orden de 5-6 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no especificadas por el autor; el flujo de entrenamiento es GPUless (MeZO + pTPU VNNI), por lo que no requiere GPU para el ajuste.
- Cabe en GPU consumer: previsiblemente si en cuantizacion de 4-8 bits (RTX 4090, RTX 3090), aunque no hay datos confirmados.
- Opciones de despliegue: llama.cpp con el LoRA GGUF v3 incluido (`adapter.gguf`); PEFT sobre transformers para cargar el adaptador safetensors; el indice `references.sqlite` para RAG offline con FTS5.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HyperionGrayAI/cybermodels-k8s-containers-8b | 8B (base) + LoRA | No disponible | Seguridad defensiva Kubernetes/contenedores | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3-8B (base) | 8B | No disponible en la informacion | Modelo generalista | Apache 2.0 | Hugging Face |
| Otros modelos de seguridad ofensiva/defensiva | No disponible | No disponible | Seguridad | Variable | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al estar entrenado exclusivamente en ingles y en un dominio acotado, el rendimiento fuera de ese dominio puede degradarse respecto al modelo base.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje; el autor mitiga parcialmente con recuperacion FTS5, que eleva la precision top-1 a ~68%, lo que implica que aproximadamente un tercio de las respuestas top-1 no son correctas.
- Limitaciones de contexto e idioma: solo ingles; longitud de contexto no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe respetarse tambien la licencia del modelo base Qwen/Qwen3-8B.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes y fue creado y actualizado en la misma fecha, por lo que no hay validacion externa de la comunidad; las metricas son sobre un conjunto held-out pequeno (236 y 512 tokens), con lo que la significacion estadistica es limitada; el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el; el alcance estrictamente defensivo no garantiza calidad en consultas generales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-k8s-containers-8b
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset de la version: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.3
