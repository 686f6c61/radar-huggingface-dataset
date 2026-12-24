# HyperionGrayAI/cybermodels-k8s-containers

## Resumen

HyperionGrayAI/cybermodels-k8s-containers (v0.4) es un adaptador LoRA de especialidad en seguridad defensiva para Kubernetes y runtime de contenedores, desarrollado por Hyperion Gray sobre el modelo base Qwen/Qwen3-Coder-Next. Cubre Pod Security Standards, RBAC con privilegio minimo, sandboxing de Linux, NetworkPolicies y verificacion de cadena de suministro de imagenes.

El adaptador se entrena con una tecnica propietaria descrita por el autor como "GPUless native averaged MeZO + pTPU VNNI", con adaptacion rank-4 dispersa en `lm_head` y sin fuga de pasajes entre los splits de entrenamiento y evaluacion. Incluye artefactos auxiliares de recuperacion: un indice SQLite FTS5 offline (`references.sqlite`) y puntuaciones exactas de evaluacion held-out (`eval/scores.json`).

Es relevante para equipos de plataforma y seguridad que necesitan un asistente tecnico grounded sobre hardening defensivo de clusters, desplegable como adaptador PEFT sobre el modelo base y con evaluacion reproducible incluida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3-Coder-Next, adaptacion rank-4 dispersa en `lm_head` |
| Parametros totales | No disponible (adaptador LoRA; repo de 0.0 GB) |
| Parametros activos | No disponible (no aplica; no es MoE declarado en la informacion) |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (PEFT: `adapter_model.safetensors`, `adapter_config.json`) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT/LoRA que se carga sobre Qwen/Qwen3-Coder-Next. La adaptacion se aplica de forma rank-4 dispersa sobre `lm_head`, segun declara el autor. El entrenamiento emplea una metodologia propietaria descrita como "GPUless native averaged MeZO + pTPU VNNI", con promedio nativo de actualizaciones MeZO y ejecucion sobre pTPU (sin GPU).

Los datos de entrenamiento corresponden al dataset HyperionGrayAI/cybermodels-team, con catalogos adicionales en HyperionGrayAI/cybermodels-v0.4. El autor declara fuga cero de pasajes entre los splits de entrenamiento y held-out, lo que permite interpretar los resultados de evaluacion como medicion sobre contenido no visto. No se especifican numero total de tokens de entrenamiento, composicion exacta del dataset ni si se aplico RLHF o DPO.

Como artefacto complementario se incluye un indice FTS5 SQLite offline (`references.sqlite`) que permite recuperacion lexical local para alimentar el prompt en modo RAG.

## Capacidades

- Generacion de texto especializada en seguridad defensiva y hardening de Kubernetes y runtimes de contenedores.
- Cobertura tecnica de Pod Security Standards, RBAC con privilegio minimo, sandboxing en Linux, NetworkPolicies y verificacion de cadena de suministro de imagenes.
- Integracion con recuperacion offline mediante FTS5 (`references.sqlite`) para respuestas grounded en la documentacion indexada.
- Capacidad de respuesta sin recuperacion (modo closed-book) con el conocimiento absorbido por el adaptador.
- Hereda del modelo base (Qwen3-Coder-Next) capacidades de generacion de codigo y uso como modelo de text-generation; el autor no documenta tool calling, agentes o modo thinking en la model card.
- Multilingue limitado: la model card declara exclusivamente ingles.

## Casos de uso

- Revision automatizada de manifiestos de Kubernetes: usar el modelo para auditar YAML de pods, deployments y services contra Pod Security Standards y proponer restricciones concretas (`allowPrivilegeEscalation: false`, `runAsNonRoot`, seccomp profiles).
- Generacion de politicas NetworkPolicy: dada una descripcion de flujo permitido entre namespaces y servicios, el adaptador puede redactar politicas deny-by-default con las reglas exactas de ingreso y egreso.
- Asistente RAG para documentacion interna de plataforma: cargar el indice FTS5 `references.sqlite` en un pipeline de recuperacion y usar el adaptador para responder consultas de ingenieros con citas de pasajes recuperados.
- Endurecimiento de RBAC: revisar ClusterRole y RoleBinding existentes y sugerir equivalentes con privilegio minimo, senalando permisos wildcard o acceso a secretos innecesario.
- Verificacion de cadena de suministro de imagenes: integrar en un pipeline CI/CD que consulte el adaptador sobre firmas, digests y politicas de admision (p. ej. Cosign, admission controllers) para validar las imagenes antes de despliegue.
- Formacion y soporte a desarrolladores: responder preguntas tecnicas sobre sandboxing de contenedores y aislamiento en Linux en un chat interno, usando la recuperacion offline para ceñir respuestas a la documentacion aprobada.
- Evaluacion bedrock de politicas: comparar respuestas del adaptador con y sin recuperacion (`test-closed` y `test-rag`) para decidir si el despliegue interno necesita RAG obligatorio.

## Benchmarks y rendimiento

Evaluacion held-out publicada por el autor, sin fuga de pasajes entre entrenamiento y evaluacion:

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 236 | 41.95% | 43.64% | 3.814 | 3.653 |
| Con recuperacion FTS5 (`test-rag`) | 512 | 62.50% | 63.48% | 2.463 | 2.377 |

La mejora del adaptador frente al base es moderada: +1.69 puntos porcentuales de Top-1 en closed-book y +0.98 puntos con RAG. La recuperacion FTS5 aporta la mayor parte del incremento (+20.55 puntos sobre base en closed-book), lo que sugiere que el valle practico es desplegar el adaptador junto con el indice. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM para el adaptador: no disponible en la informacion (el repo ocupa ~0 GB; el coste real vendra del modelo base Qwen/Qwen3-Coder-Next, cuyos parametros no se especifican aqui).
- El entrenamiento se realizo en modo "GPUless" con MeZO sobre pTPU VNNI, segun el autor; no se documentan requisitos de inferencia especificos.
- GPU recomendadas: no disponible.
- Ajuste en GPU consumer: no disponible.
- Opciones de despliegue: PEFT sobre libreria Transformers, compatible con stacks estandar de Hugging Face (vLLM, TGI, llama.cpp si se exporta el modelo base+adaptador a GGUF; el propio repositorio no incluye GGUF).
- Latencia y throughput: no disponibles.
- Recuperacion FTS5: `references.sqlite` puede servirse en CPU, sin GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HyperionGrayAI/cybermodels-k8s-containers | LoRA sobre Qwen3-Coder-Next, dominio K8s/seguridad defensiva | No disponible (adaptador) | No disponible | Apache-2.0 | Hugging Face, 26 descargas |
| Modelo base Qwen/Qwen3-Coder-Next | Base generica de codigo | No disponible en esta ficha | No disponible | No disponible en esta ficha | Hugging Face |

No se identifican mas alternativas comparables en la informacion proporcionada; para una comparativa robusta frente a otros adaptadores de seguridad (p. ej. especializaciones LoRA sobre modelos de codigo) se requeriria informacion adicional no disponible.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos, pero el adaptador hereda los del modelo base y el enfoque del entrenamiento en un dominio muy acotado puede producir respuestas pobres fuera de Kubernetes/contenedores.
- Alucinacion: el autor enfatiza "source-grounded" y recomienda usar el indice FTS5; en closed-book el Top-1 apenas supera el 43%, por lo que la fiabilidad sin recuperacion es limitada.
- Contexto e idioma: solo se declara ingles; el contexto depende del modelo base y no se especifica.
- Ambito: la model card acota el uso a "defensive security & systems engineering"; no se documentan evaluaciones sobre uso ofensivo ni garantias de calidad en otras tareas de seguridad.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar tambien la licencia y terminos del modelo base Qwen/Qwen3-Coder-Next, no disponibles en esta ficha, antes de un despliegue comercial.
- Advertencia de produccion: el repositorio tiene 26 descargas y actualizacion reciente (diciembre 2026), sin evidencia de despliegues en produccion; conviene validar en entorno aislado antes de adoptarlo.
- El estado del arte del adaptador es v0.4; los resultados pueden no transferirse a otras versiones del modelo base.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/HyperionGrayAI/cybermodels-k8s-containers
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
- Dataset de equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
