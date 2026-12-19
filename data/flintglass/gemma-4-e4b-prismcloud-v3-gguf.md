# flintglass/Gemma-4-E4B-PrismCloud-v3-GGUF

## Resumen

Gemma-4-E4B-PrismCloud-v3-GGUF es una cuantizacion GGUF en formato Q4_K_M del modelo flintglass/Gemma-4-E4B-PrismCloud-v3, un ajuste fino especializado de la familia Gemma-4-E4B orientado a generacion y verificacion de configuracion cloud-native y DevOps. Lo publica el usuario flintglass bajo licencia Apache-2.0 y esta disenado para ejecutarse en local con Ollama, llama.cpp o LM Studio.

El modelo cubre 14 dominios de infraestructura: GitHub Actions, Kubernetes, Docker, Terraform, Protobuf/gRPC, PostgreSQL, CEL, PromQL, NGINX, AWS CloudFormation, Docker Compose, Ansible, GitLab CI y OPA/Rego. Segun la model card, el ajuste eleva el macro promedio de acierto en verificacion ejecutable del 46,71 % al 88,79 % respecto al modelo base google/gemma-4-e4b-it, con mejoras especialmente marcadas en CloudFormation (+100 puntos), Ansible (+84), Protobuf (+80) y OPA (+71).

Su relevancia actual radica en que demuestra que un modelo de ~7,46 mil millones de parametros cuantizado a 4 bits puede igualar o superar en tareas acotadas de configuracion a modelos frontera mucho mayores, manteniendo un despliegue local de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Gemma-4-E4B; detalles de arquitectura no publicados en la informacion disponible) |
| Parametros totales | 7.463.013.674 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de detalles tecnicos sobre la arquitectura interna del modelo base Gemma-4-E4B en la informacion proporcionada (tipo de transformer, atencion, capas, etc.). El modelo es un ajuste fino del checkpoint flintglass/Gemma-4-E4B-PrismCloud-v3, que a su vez parte de google/gemma-4-e4b-it.

El entrenamiento se realizo sobre 14 corpus propios de alta dificultad, uno por dominio: PrismGHA-Hard-Corpus, PrismK8s-Hard-Corpus, PrismDocker-Hard-Corpus, PrismTerraform-Hard-Corpus, PrismProto-Hard-Corpus, PrismPostgres-Hard-Corpus, PrismCEL-Hard-Corpus, PrismPromQL-Hard-Corpus, PrismNginx-Hard-Corpus, PrismCFN-Hard-Corpus, PrismCompose-Hard-Corpus, PrismAnsible-Hard-Corpus, PrismGitLabCI-Hard-Corpus y PrismOPA-Hard-Corpus. La model card indica que las evaluaciones se hicieron con "Live Verification Compiler", es decir, validacion ejecutable de las salidas con herramientas reales (protoc, cfn-lint, ansible-core, promql-parser, etc.), y que la cuantizacion Q4_K_M se aplico sobre el modelo fusionado en BF16. No se especifica el numero de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de configuracion de infraestructura en 14 dominios: GitHub Actions, Kubernetes (YAML multi-documento), Dockerfiles multi-stage, Terraform (HCL2 para AWS/GCP/Azure), Protobuf Proto3 y gRPC, PostgreSQL (consultas y RLS), Google CEL, PromQL, NGINX, AWS CloudFormation, Docker Compose, Ansible, GitLab CI y OPA/Rego.
- Salidas verificables por compilador o linter: el ajuste se evalua con validacion ejecutable, lo que indica que el modelo esta entrenado para producir configuracion sintacticamente y semanticamente valida.
- Generacion de texto y conversacion en ingles (tag `conversational`).
- Compatibilidad con endpoints y despliegue local via GGUF (llama.cpp, Ollama, LM Studio).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion de manifiestos de Kubernetes: el modelo produce YAML multi-documento validado al 100 % en el benchmark PrismK8s, adecuado para crear Deployments, Services y ConfigMaps en pipelines de despliegue.
- Plantillas de AWS CloudFormation: con un 100 % de acierto en PrismCFN frente al 0 % del base, es util para generar stacks conformes a cfn-lint en equipos que trabajan con CloudFormation.
- Playbooks de Ansible: el 100 % en PrismAnsible lo hace apto para generar playbooks conformes a ansible-core en automatizacion de aprovisionamiento.
- Definiciones de pipelines de CI/CD: cubre GitHub Actions (85 %) y GitLab CI (100 %), util para generar workflows y `.gitlab-ci.yml` con DAG validos.
- Politicas de autorizacion y consultas: genera expresiones CEL (82 %), Rego para OPA (71 %) y consultas PromQL (81 %), aplicable a equipos de plataforma y SRE que definen politicas y alertas.
- Esquemas de API y contratos: con un 87 % en Protobuf Proto3 + gRPC, sirve para generar ficheros `.proto` compilables con protoc.
- Configuracion de servidores web y contenedores: Dockerfiles (92 %), NGINX (99 %) y Docker Compose (88 %) para tareas de empaquetado y proxy.
- Asistencia local sin conexion: al ser un GGUF Q4_K_M de ~5,3 GB, puede desplegarse en estaciones de trabajo de desarrolladores para autocompletar configuracion sin enviar datos a la nube.

## Benchmarks y rendimiento

Resultados publicados en la model card (n = 1.400, validacion ejecutable, Q4_K_M):

| Dominio | Base google/gemma-4-e4b-it | PrismCloud-v3 | Ganancia | Mejor frontera zero-shot (n=500) |
|---|---:|---:|---:|---|
| PrismGHA (GitHub Actions) | 57,00 % | 85,00 % | +28,00 pts | no disponible |
| PrismK8s (Kubernetes) | 84,00 % | 100,00 % | +16,00 pts | no disponible |
| PrismDocker (Dockerfiles) | 95,00 % | 92,00 % | -3,00 pts | no disponible |
| PrismTerraform (HCL2) | 41,00 % | 63,00 % | +22,00 pts | GPT-OSS-120B (87,60 %) |
| PrismProto (Proto3 + gRPC) | 7,00 % | 87,00 % | +80,00 pts | DeepSeek-V3.2 (86,60 %) |
| PrismPostgres (PG17 + RLS) | 100,00 % | 95,00 % | -5,00 pts | Gemma-4-31B-IT (99,80 %) |
| PrismCEL (CEL Policy) | 35,00 % | 82,00 % | +47,00 pts | Qwen3.8-27B (90,00 %) |
| PrismPromQL (promql-parser) | 20,00 % | 81,00 % | +61,00 pts | Gemma-4-31B-IT (68,00 %) |
| PrismNginx (crossplane AST) | 67,00 % | 99,00 % | +32,00 pts | Qwen3.8-27B (89,20 %) |
| PrismCFN (cfn-lint) | 0,00 % | 100,00 % | +100,00 pts | DeepSeek-V3.2 (49,60 %) |
| PrismCompose (Compose Spec) | 78,00 % | 88,00 % | +10,00 pts | DeepSeek-V3.2 (100,00 %) |
| PrismAnsible (ansible-core) | 16,00 % | 100,00 % | +84,00 pts | Gemma-4-31B-IT (77,60 %) |
| PrismGitLabCI (Draft-07 + DAG) | 54,00 % | 100,00 % | +46,00 pts | DeepSeek-V3.2 (88,20 %) |
| PrismOPA (Rego v1) | 0,00 % | 71,00 % | +71,00 pts | Gemma-4-31B-IT (50,60 %) |
| **Macro promedio 14 dominios** | **46,71 %** | **88,79 %** | **+42,08 pts** | — |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 5,3 GB y el fichero Q4_K_M se situa en ese orden (~4,5-5 GB de pesos), por lo que se necesita aproximadamente 6-8 GB de VRAM o RAM para cargar el modelo con overhead de contexto.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060 Ti 8 GB, RTX 4070, RTX 4090, A100, H100). En GPU de gama alta el modelo queda sobradamente holgado.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas; tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: Ollama (`ollama run hf.co/flintglass/Gemma-4-E4B-PrismCloud-v3-GGUF:Q4_K_M`), llama.cpp (`llama-cli -hf ...`), LM Studio y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en dominios Prism (mejor frontera zero-shot) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismCloud-v3-GGUF (este) | 7,46 B | no disponible | 88,79 % macro en 14 dominios | Apache-2.0 | GGUF local |
| google/gemma-4-e4b-it (base) | no disponible | no disponible | 46,71 % macro en los mismos 14 dominios | no disponible en esta ficha | Hugging Face |
| Gemma-4-31B-IT | 31 B (aprox.) | no disponible | 99,80 % Postgres, 77,60 % Ansible, 68,00 % PromQL, 50,60 % OPA | no disponible en esta ficha | Hugging Face |
| DeepSeek-V3.2 | no disponible | no disponible | 86,60 % Proto, 49,60 % CFN, 100 % Compose, 88,20 % GitLabCI | no disponible en esta ficha | Hugging Face |
| Qwen3.8-27B | 27 B (aprox.) | no disponible | 90,00 % CEL, 89,20 % Nginx | no disponible en esta ficha | Hugging Face |
| GPT-OSS-120B | 120 B (aprox.) | no disponible | 87,60 % Terraform | no disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en configuracion cloud/DevOps; su rendimiento en tareas generales de razonamiento, codigo de aplicacion o conversacion abierta no esta documentado y probablemente sea inferior al del base.
- Solo soporta ingles (`language: en`); no hay garantia de calidad en castellano ni otros idiomas.
- En dos dominios (Docker y PostgreSQL) el ajuste empeora ligeramente respecto al base (-3 y -5 puntos respectivamente), por lo que conviene validar esas salidas.
- El rendimiento en Terraform (63 %) y OPA (71 %) queda por debajo de modelos frontera, por lo que no conviene confiar en el sin validacion.
- Riesgo de alucinacion en configuracion: aunque las salidas se validan con compiladores, el modelo puede generar recursos, parametros o versiones inexistentes; se recomienda ejecutar linters y validadores en produccion.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero debe revisarse el cumplimiento de las condiciones de la licencia del modelo base google/gemma-4-e4b-it, cuyos terminos no se detallan en la informacion disponible.
- La cuantizacion Q4_K_M introduce perdida de precision frente al BF16; la model card reporta los resultados ya sobre Q4_K_M, pero no se ofrecen comparativas con otras cuantizaciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismCloud-v3-GGUF
- Modelo base (no cuantizado): https://huggingface.co/flintglass/Gemma-4-E4B-PrismCloud-v3
- Corpus de entrenamiento (ejemplos): https://huggingface.co/datasets/flintglass/PrismGHA-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismK8s-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismDocker-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismTerraform-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismProto-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismPostgres-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismCEL-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismPromQL-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismNginx-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismCFN-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismCompose-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismAnsible-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismGitLabCI-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismOPA-Hard-Corpus
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
