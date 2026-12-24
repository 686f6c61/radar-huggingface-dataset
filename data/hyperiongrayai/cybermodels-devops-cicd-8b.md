# HyperionGrayAI/cybermodels-devops-cicd-8b

## Resumen

HyperionGrayAI/cybermodels-devops-cicd-8b (v0.4) es un adaptador LoRA de especializacion en seguridad defensiva y automatizacion de infraestructura sobre el modelo base Qwen/Qwen3-8B, publicado por Hyperion Gray el 21 de diciembre de 2026. El adaptador se centra en el dominio DevOps, CI/CD y automatizacion de infraestructura, con datos procedentes de preguntas y respuestas de alto voto de StackExchange (StackOverflow de DevOps) sobre pipelines de CI/CD, Docker, operaciones de Kubernetes, Terraform y observabilidad.

El repositorio incluye artefactos concretos y reproducibles: el adaptador PEFT en `adapter_model.safetensors`, `adapter_config.json`, un indice offline SQLite FTS5 de referencia (`references.sqlite`), el resultado exacto de evaluacion en `eval/scores.json`, los metadatos de procedencia en `release.json` y un adaptador LoRA en formato GGUF v3 nativo para llama.cpp (`adapter.gguf`). La adaptacion se realizo con una tecnica declarada de "GPUless native averaged MeZO + pTPU VNNI" y una adaptacion sparse de `lm_head` de rango 8.

Su relevancia actual es limitada pero especifica: propone un flujo de trabajo de ajuste parametrizado por eficiencia de memoria (sin GPU y con instrucciones VNNI en pTPU) y una evaluacion de dominio aislada por retrievacion, con la promesa de ausencia de fuga de pasajes entre los splits de entrenamiento y de evaluacion. El modelo no incluye pesos completos ni parametros propios, ya que es un adaptador LoRA: no debe confundirse con un modelo de 8B independiente a efectos de despliegue y VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3-8B, con adaptacion sparse de `lm_head` de rango 8 |
| Parametros totales | No disponibles (el recuento de parametros no esta verificado; el tamano del repo es 0.0 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (depende del modelo base Qwen/Qwen3-8B) |
| Tipos de cuantizacion | No disponible (se distribuye un LoRA GGUF v3 para llama.cpp) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | PEFT `adapter_model.safetensors`, `adapter_config.json`, GGUF v3 LoRA (`adapter.gguf`) |

## Arquitectura y entrenamiento

El desarrollo se construye como una adaptacion LoRA de bajo rango sobre Qwen/Qwen3-8B, con un modulo `lm_head` adaptado de forma sparse y rango 8. El ajuste se realizo segun la model card con una variante denominada "GPUless native averaged MeZO + pTPU VNNI": MeZO es un optimizador de perturbacion sin gradiente por retropropagacion, aqui averaged y ejecutado sin GPU sobre hardware pTPU con instrucciones VNNI. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron pasos de RLHF o DPO; no se ha publicado informacion al respecto.

El conjunto de datos se resume como preguntas y respuestas de DevOps StackExchange de alto voto, centradas en pipelines de CI/CD, Docker, operaciones de Kubernetes, Terraform y observabilidad. Se incorpora un indice SQLite FTS5 (`references.sqlite`) como base de conocimiento offline para recuperacion y evaluacion aislada por recuperacion de pasajes. La evaluacion se declara con "zero train/test passage leakage", es decir, sin solapamiento de pasajes entre entrenamiento y el conjunto retenido, y se reporta en dos condiciones: solo pregunta (`test-closed`) y con recuperacion FTS5 (`test-rag`).

## Capacidades

- Generacion de texto en ingles con conocimiento especializado en DevOps, CI/CD, Docker, Kubernetes, Terraform y observabilidad.
- Razonamiento orientado a seguridad defensiva y ingenieria de sistemas, limitado al ambito del adaptador.
- Apoyo en tareas de recuperacion aumentada mediante el indice SQLite FTS5 incluido en el repositorio.
- Compatibilidad con llama.cpp mediante el LoRA GGUF v3 distribuido, ademas del adaptador PEFT nativo.
- Ambito restringido: la model card no declara tool calling, function calling, agentes, vision, audio, matemáticas avanzadas ni modo de razonamiento; no disponibles.
- Multilingue: solo ingles (`en`).

## Casos de uso

- Revision de configuraciones de CI/CD: revisar YAML de GitHub Actions, GitLab CI o Jenkins en busca de malas practicas de seguridad y errores de configuracion, aprovechando el conocimiento agregado de DevOps StackExchange.
- Asistencia en operaciones de Kubernetes: diagnosticar problemas de despliegue, politicas de red, secretos y probes a partir de manifiestos y mensajes de error concretos.
- Infraestructura como codigo con Terraform: revisar modulos y planes de Terraform para detectar riesgos de permisos excesivos y configuraciones inseguras de red o de identidad.
- Observabilidad y respuesta a incidentes: ayudar a redactar consultas, paneles y runbooks, apoyandose en el indice FTS5 de referencias offline para responder con citas en entornos airegapped.
- Formacion tecnica aislada: construir un asistente interno sin GPU y sin conexion gracias al flujo GPUless con pTPU VNNI y al adaptador GGUF para llama.cpp.
- Evaluacion de pipelines de recuperacion: usar `eval/scores.json`, `references.sqlite` y la separacion train/test para probar arquitecturas RAG de dominio en entornos DevOps.

## Benchmarks y rendimiento

La model card publica una evaluacion retenida con condicion de fuga cero entre entrenamiento y test:

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 1564 | 48.72% | 48.79% | 3.156 | 3.133 |
| Con recuperacion FTS5 (`test-rag`) | 1956 | 93.87% | 94.07% | 0.515 | 0.484 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La ganancia del LoRA sobre el modelo base es muy pequena en Top-1 (entre 0.07 y 0.20 puntos) y mas visible en NLL (0.023 en cerrado y 0.031 con recuperacion).

## Requisitos de hardware

- Al ser un adaptador LoRA, los requisitos de pesos completos corresponden al modelo base Qwen/Qwen3-8B; la model card no detalla parametros totales verificados ni VRAM.
- VRAM estimada para el adaptador PEFT: unos cientos de megabytes; la inferencia completa depende de Qwen/Qwen3-8B, habitualmente en el orden de 16-20 GB en FP16/BF16 para el modelo de 8B.
- GPU recomendadas: A100, H100 o GPUs con 24 GB o mas para FP16; el adaptador GGUF permite inferencia en tarjetas de consumo de 8-12 GB con cuantizacion del modelo base.
- Encaje en GPU de consumo: si, con cuantizacion GGUF del modelo base; el repositorio no incluye cuantizaciones del base.
- Opciones de despliegue: PEFT sobre vLLM, TGI o transformers con `base_model` Qwen/Qwen3-8B; llama.cpp con `adapter.gguf`; Ollama si se combina con una cuantizacion del base (no disponible en este repositorio).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Base / tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| HyperionGrayAI/cybermodels-devops-cicd-8b | LoRA sobre Qwen3-8B (rango 8 en `lm_head`) | No disponible | Apache-2.0 | Hugging Face (104 descargas, 0 likes) |
| Qwen/Qwen3-8B | Modelo base de 8B | Segun el modelo base | Apache-2.0 | Hugging Face |
| Otros LoRA de ciberseguridad sobre Qwen3-8B | No disponible | No disponible | No disponible | No disponible |
| Modelos de seguridad defensiva de 7-8B (por ejemplo, variantes de Llama/Qwen) | No disponible | No disponible | No disponible | No disponible |

No se han identificado comparativas publicadas ni modelos equivalentes con datos verificables en la informacion disponible; se indica "no disponible" en lugar de inventar cifras.

## Limitaciones y advertencias

- Sesgos: el adaptador se entrena con respuestas de StackExchange, por lo que puede heredar sesgos de la comunidad y favorables a practicas concretas; no se ha auditado su sesgo.
- Riesgo de alucinacion: alto en contextos sin recuperacion FTS5, ya que el Top-1 cerrado del modelo se situa alrededor del 48%; con recuperacion sube al 94%, lo que sugiere que el uso practico debe ir acompanado de RAG.
- Idiomas: solo ingles (`en`); no hay soporte declarado de castellano ni de otros idiomas.
- Licencia: Apache-2.0, pero la licencia efectiva depende de las licencias combinadas de Qwen/Qwen3-8B y del dataset de StackExChange/StackOverflow, que debe verificarse por separado; la model card no aporta detalles de atribucion de datos.
- Despliegue: el repositorio no incluye pesos completos; el tamano del repo (0.0 GB) y el recuento de parametros no verificado impiden asumir VRAM a partir del identificador 8b.
- Estado del proyecto: version v0.4 con 104 descargas y 0 likes; no hay evidencia de mantenimiento ni de evaluacion independiente.
- Metodologia de ajuste: "GPUless native averaged MeZO + pTPU VNNI" no cuenta con publicacion tecnica detallada en la informacion disponible, lo que dificulta reproducir el entrenamiento.
- Seguridad: ambito estrictamente defensivo segun el autor; no se garantiza el filtrado de contenido adversarial ni la idoneidad para produccion sin validacion adicional.

## Enlaces

- Modelo: https://huggingface.co/HyperionGrayAI/cybermodels-devops-cicd-8b
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset de equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
