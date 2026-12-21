# HyperionGrayAI/cybermodels-k8s-containers

## Resumen

HyperionGrayAI/cybermodels-k8s-containers (v0.3) es un adaptador LoRA de PEFT especializado en seguridad defensiva y conocimiento tecnico sobre endurecimiento de Kubernetes y runtimes de contenedores, desarrollado por Hyperion Gray. Se construye sobre el modelo base Qwen/Qwen3-Coder-Next y se entrena mediante una tecnica propietaria denominada GPUless native averaged MeZO combinada con pTPU VNNI, con una adaptacion rank-4 dispersa sobre `lm_head` y sin filtracion de pasajes entre los conjuntos de entrenamiento y evaluacion.

El adaptador cubre de forma estricta temas como Pod Security Standards, RBAC de minimo privilegio, sandboxing en Linux, NetworkPolicies e verificacion de cadena de suministro de imagenes. Acompana al adaptador un indice de referencia SQLite FTS5 fijado para uso offline, que permite ejecutar evaluaciones con recuperacion (RAG) sin dependencias externas.

Su relevancia actual radica en que demuestra un flujo de trabajo de ajuste fino en entornos sin GPU (GPUless) para dominios muy verticales de seguridad, con evaluacion held-out reproducible y trazabilidad de procedencia. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo es de 0,0 GB, lo que sugiere que los artefactos pesados pueden no estar completamente publicados o se distribuyen por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3-Coder-Next |
| Parametros totales | No disponible (depende del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT de tipo LoRA con rango 4 y adaptacion dispersa sobre la capa `lm_head`, acoplado al modelo base Qwen/Qwen3-Coder-Next. El entrenamiento se realizo con una tecnica propietaria llamada GPUless native averaged MeZO, combinada con pTPU VNNI, que permite ajustar el modelo sin acceso a GPU dedicada. La model card indica explicitamente cero filtracion de pasajes entre los splits de entrenamiento y evaluacion (zero train/test passage leakage), lo cual es relevante para la fiabilidad de las metricas publicadas.

El repositorio incluye, ademas del adaptador, un indice de referencia SQLite FTS5 fijado para uso offline (`references.sqlite`), el archivo de resultados held-out (`eval/scores.json`) y un `release.json` con metadatos de procedencia. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Generacion de texto y respuesta a preguntas tecnicas sobre seguridad defensiva en Kubernetes y contenedores.
- Conocimiento especifico de Pod Security Standards, RBAC de minimo privilegio, sandboxing en Linux, NetworkPolicies y verificacion de cadena de suministro de imagenes.
- Integracion con recuperacion aumentada mediante el indice SQLite FTS5 incluido, que mejora la precision en modo RAG.
- Especializacion estricta en seguridad defensiva y ingenieria de sistemas; no cubre seguridad ofensiva.
- Soporte de tool calling, agentes, razonamiento multi-paso o capacidades multimodales: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma declarada.

## Casos de uso

- Auditoria de manifiestos de Kubernetes: el modelo puede revisar YAML de pods, deployments y roles para senalar configuraciones que incumplen Pod Security Standards o RBAC de minimo privilegio, usando el indice FTS5 como referencia para justificar cada hallazgo.
- Asistente interno de hardening para equipos de plataforma: responde consultas sobre sandboxing en Linux, seccomp, AppArmor y NetworkPolicies con respuestas ancladas a la base de conocimiento incluida.
- Revision de politicas de red en clusters: ayuda a redactar y validar NetworkPolicies restrictivas por defecto, explicando el impacto de cada regla de ingress y egress.
- Verificacion de cadena de suministro de imagenes: guia sobre firma de imagenes, escaneo de vulnerabilidades y politicas de admision en el cluster, apoyandose en el indice de referencias.
- Formacion y documentacion interna: genera resumenes tecnicos y guias paso a paso sobre controles defensivos para onboarding de desarrolladores y SRE.
- Evaluacion comparativa de configuraciones: dado un conjunto de manifiestos, el modelo puede explicar diferencias de postura de seguridad entre variantes y proponer la mas restrictiva.
- Base para pipelines de revision automatica en CI: al ser un adaptador PEFT ligero, puede desplegarse junto al modelo base para analizar cambios en infraestructura como codigo antes de fusionarlos.

## Benchmarks y rendimiento

Evaluacion held-out publicada en la model card (sin filtracion de pasajes entre train y test):

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 236 | 41,95 % | 43,64 % | 3,814 | 3,653 |
| Con recuperacion FTS5 (`test-rag`) | 512 | 62,50 % | 63,48 % | 2,463 | 2,377 |

El adaptador mejora ligeramente al modelo base en ambas condiciones (entre 1,0 y 1,7 puntos porcentuales en Top-1 y reduccion de NLL en ambos casos). La mejora es mas pronunciada en NLL que en Top-1, lo que sugiere una mejor calibracion de la distribucion de probabilidad sobre el dominio objetivo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Qwen/Qwen3-Coder-Next y de su cuantizacion.
- GPU recomendadas: no disponible. El entrenamiento se realizo en modo GPUless (MeZO + pTPU VNNI), pero la inferencia requiere cargar el modelo base completo.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base.
- Opciones de despliegue: al ser un adaptador PEFT en safetensors, es compatible con frameworks que soporten LoRA sobre el modelo base (por ejemplo, transformers con PEFT, vLLM con soporte LoRA y TGI). No se especifican en la informacion disponible integraciones concretas con llama.cpp u Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El modelo es un adaptador LoRA de dominio muy especifico (seguridad defensiva en Kubernetes) sobre Qwen/Qwen3-Coder-Next, y no se han identificado en la informacion disponible alternativas directas de la misma categoria para comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El alcance es estrictamente defensivo y de seguridad en Kubernetes y contenedores; no debe usarse como fuente para tareas ofensivas ni como sustituto de auditoria humana.
- Idioma limitado al ingles segun la etiqueta declarada; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion presente, como en cualquier modelo generativo; conviene anclar las respuestas al indice FTS5 incluido (modo RAG) para reducir errores.
- El adaptador es de rango 4 y disperso sobre `lm_head`, por lo que su capacidad de modificacion del comportamiento del modelo base es limitada; no se espera que corrija sesgos del modelo base.
- El repositorio aparece con 0 descargas, 0 likes y tamano 0,0 GB en el momento de la consulta, lo que puede indicar que los artefactos no estan completamente publicados o que el paquete se distribuye por otra via; conviene verificar la integridad de los ficheros antes de usarlo en produccion.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base Qwen/Qwen3-Coder-Next.
- No se documentan sesgos conocidos especificos del adaptador en la informacion disponible.
- Las metricas held-out se basan en conjuntos muy pequenos (236 y 512 tokens), por lo que la significacion estadistica de las mejoras es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-k8s-containers
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.3: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.3
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
