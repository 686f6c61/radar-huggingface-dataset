# flintglass/PrismSec-4B

## Resumen

PrismSec-4B es un adaptador LoRA (PEFT) publicado por el usuario flintglass sobre el modelo base Qwen/Qwen3.5-4B, especializado en cinco dominios de DevSecOps y politicas de seguridad: OPA Rego v1, Google CEL, PostgreSQL 16/17 con Row Level Security estricta, NGINX endurecido (WAF, TLS y rate limiting) y Kubernetes (PodSecurity, NetworkPolicy y RBAC). El autor lo presenta como un "super-especialista" unico y local con licencia Apache-2.0, pensado para generar y validar politicas de seguridad ejecutables en lugar de texto generico.

El punto diferencial declarado por el autor es que el ajuste se ha realizado con datos sinteticos y la evaluacion se ha hecho contra compiladores y motores de verificacion reales (OPA v1.0.1, cel-python, libpg_query, crossplane y los validadores de PodSecurity/NetworkPolicy de Kubernetes), no contra jueces LLM. Sobre 1.000 tareas held-out (200 por dominio), el autor reporta una media macro del 90,30 % frente al 28,00 % del modelo base, con una mejora de +62,30 puntos porcentuales.

El repositorio ocupa 0,3 GB, lo que corresponde a los pesos del adaptador LoRA y no al modelo completo. El autor publica ademas una version empaquetada en GGUF (Q4_K_M, 2,55 GB) en el repositorio flintglass/PrismSec-4B-GGUF para su uso directo en Ollama, llama.cpp y LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.5-4B) con adaptador PEFT LoRA |
| Parametros totales | ~4B en el modelo base; el adaptador LoRA ocupa 0,3 GB en el repositorio |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (2,55 GB) en el repositorio PrismSec-4B-GGUF; el adaptador se distribuye en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA); GGUF en el repositorio GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA sobre Qwen/Qwen3.5-4B, un transformer denso de aproximadamente 4.000 millones de parametros. No se introducen cambios arquitectonicos propios: el adaptador modifica los pesos del modelo base para especializarlo en generacion de politicas y configuraciones de seguridad. El autor no detalla en la informacion disponible la configuracion del LoRA (rango, alpha, modulos objetivo) ni la longitud de contexto efectiva tras el ajuste.

El entrenamiento se realizo sobre cinco corpus sinteticos propios, todos con licencia Apache-2.0: PrismOPA-Hard-Corpus, PrismCEL-Hard-Corpus, PrismPostgres-Hard-Corpus, PrismNginx-Hard-Corpus y PrismK8s-Hard-Corpus. El autor declara explicitamente que los datos son 100 % sinteticos y que la seleccion del checkpoint se hizo estrictamente sobre el conjunto de validacion (epoca 1). No se especifica el numero total de tokens de entrenamiento, la composicion exacta de los datasets ni si se aplicaron tecnicas de RLHF o DPO. La innovacion metodologica destacable es la verificacion por ejecucion: cada tarea se evalua compilando o validando la salida con el motor real del dominio correspondiente, lo que permite medir correccion funcional y no solo similitud textual.

## Capacidades

- Generacion de politicas OPA Rego v1 ejecutables y verificables con OPA v1.0.1.
- Generacion de politicas Google CEL para IAM y control de acceso en la nube.
- Generacion de consultas y politicas PostgreSQL 16/17 con Row Level Security estricta.
- Generacion de configuraciones NGINX endurecidas: WAF, TLS y rate limiting.
- Generacion de manifiestos Kubernetes con PodSecurity, NetworkPolicy y RBAC.
- Razonamiento sobre politicas multi-caso: las tareas de benchmark incluyen 12 casos por dominio.
- Reduccion del numero de tokens generados en varios dominios (por ejemplo, 357 a 223 en OPA y 158 a 127 en CEL), lo que sugiere respuestas mas concisas y directas tras el ajuste.
- Capacidad multilingue limitada al ingles segun la model card.
- No se declara soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Revision de politicas OPA en pipelines de CI/CD: el modelo genera reglas Rego v1 que pueden compilarse con OPA v1.0.1 en la propia pipeline, de modo que cualquier salida invalida se detecta antes del despliegue. El autor reporta un 69,50 % de exito en tareas held-out de este dominio, por lo que conviene usarlo como generador asistido con validacion automatica obligatoria.
- Generacion de politicas IAM en CEL para entornos cloud: con un 84,00 % de exito declarado en el dominio CEL, es adecuado para producir borradores de condiciones IAM que luego se validan con cel-python o con el motor CEL del proveedor cloud.
- Endurecimiento de PostgreSQL: el modelo alcanza un 98,00 % en tareas de libpg_query con RLS estricta, lo que lo hace util para redactar politicas de fila, roles y permisos en migraciones de bases de datos antes de aplicarlas en staging.
- Generacion de configuraciones NGINX con WAF, TLS y rate limiting: con un 100,00 % declarado en el dominio, puede emplearse para producir bloques de configuracion que se validan con crossplane (parser AST de NGINX) antes de recargar el servidor.
- Generacion de manifiestos Kubernetes endurecidos: el 100,00 % declarado en PodSecurity, NetworkPolicy y RBAC lo hace apto para crear plantillas de politicas de red y controles de seguridad que se aplican con kubectl en un cluster de staging.
- Asistente local de auditoria de configuracion: al ejecutarse en local via GGUF Q4_K_M (2,55 GB), puede desplegarse en estaciones de trabajo de ingenieros de seguridad sin enviar configuraciones sensibles a servicios externos.
- Formacion y documentacion interna: util para generar ejemplos de politicas correctas en los cinco dominios y explicar patrones de endurecimiento a equipos de plataforma.

## Benchmarks y rendimiento

El autor publica resultados sobre 1.000 tareas held-out de hard_test (200 por dominio), comparando el modelo base Qwen/Qwen3.5-4B con el modelo ajustado, evaluados con los motores reales de cada dominio:

| Dominio | Base | PrismSec-4B | Delta | Tokens medios (base -> ajustado) |
|---|---:|---:|---:|---:|
| PrismOPA (OPA v1.0.1, Rego v1, 12 casos) | 0,00 % | 69,50 % | +69,50 pts | 357 -> 223 |
| PrismCEL (Google CEL, IAM/cloud, 12 casos) | 13,50 % | 84,00 % | +70,50 pts | 158 -> 127 |
| PrismPostgres (libpg_query PG16/17 + RLS estricta) | 64,00 % | 98,00 % | +34,00 pts | 686 -> 724 |
| PrismNginx (crossplane AST, WAF/TLS/rate limit) | 47,50 % | 100,00 % | +52,50 pts | 728 -> 1161 |
| PrismK8s (PodSecurity + NetworkPolicy + RBAC) | 15,00 % | 100,00 % | +85,00 pts | 722 -> 676 |
| Media macro 5 dominios | 28,00 % | 90,30 % | +62,30 pts | 530,2 -> 581,9 (+9,8 %) |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con cuantizacion Q4_K_M (GGUF de 2,55 GB); en precision completa (fp16/bf16) el modelo base de 4B requiere del orden de 8-10 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 6-8 GB de VRAM es suficiente para Q4_K_M; para fp16 se recomienda una RTX 3090/4090 (24 GB) o superior. En entornos profesionales, A100 o H100 son sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, en tarjetas con 6-8 GB o mas en cuantizacion Q4_K_M (por ejemplo RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090).
- Opciones de despliegue: Ollama, llama.cpp y LM Studio mediante el GGUF del repositorio PrismSec-4B-GGUF; vLLM y TGI para servir el modelo base con el adaptador LoRA en entornos con GPU.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismSec-4B (adaptador LoRA sobre Qwen3.5-4B) | ~4B | No disponible | DevSecOps y politicas (OPA, CEL, PostgreSQL, NGINX, K8s) | Apache-2.0 | Hugging Face (adaptador y GGUF) |
| Qwen/Qwen3.5-4B (base) | ~4B | No disponible | Modelo generalista | Apache-2.0 (segun el autor) | Hugging Face |
| Alternativas especializadas en seguridad | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otros modelos especializados en DevSecOps o generacion de politicas. La comparacion mas directa y documentada es con el propio modelo base Qwen/Qwen3.5-4B, cuyos resultados aparecen en la tabla de benchmarks.

## Limitaciones y advertencias

- Los datos de entrenamiento y evaluacion son 100 % sinteticos (corpus Flintglass), por lo que el rendimiento en configuraciones reales de produccion puede diferir del reportado; el autor recomienda validar siempre contra el modelo de amenazas propio y un cluster de staging.
- El dominio OPA Rego es el de menor rendimiento declarado (69,50 %), lo que implica que aproximadamente una de cada tres tareas falla; la validacion con OPA v1.0.1 es imprescindible antes de aplicar politicas.
- El modelo solo soporta ingles segun la model card; no hay datos sobre calidad en castellano u otros idiomas.
- Riesgo de alucinacion en configuraciones y politicas: aunque el ajuste reduce errores, no se han publicado tasas de alucinacion especificas ni evaluaciones fuera de los cinco dominios.
- La longitud de contexto no esta documentada; no se recomienda asumir ventanas largas para documentos extensos.
- El repositorio principal contiene solo el adaptador LoRA (0,3 GB); para usarlo es necesario cargar el modelo base Qwen/Qwen3.5-4B o descargar el GGUF del repositorio PrismSec-4B-GGUF.
- No se declara soporte de tool calling ni de agentes, por lo que no debe asumirse su uso en pipelines agenticos sin verificacion previa.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre la correccion de las politicas generadas; el despliegue en produccion es responsabilidad del usuario.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no existe validacion independiente por parte de la comunidad.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/flintglass/PrismSec-4B
- Repositorio GGUF: https://huggingface.co/flintglass/PrismSec-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset PrismOPA-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismOPA-Hard-Corpus
- Dataset PrismCEL-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismCEL-Hard-Corpus
- Dataset PrismPostgres-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismPostgres-Hard-Corpus
- Dataset PrismNginx-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismNginx-Hard-Corpus
- Dataset PrismK8s-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismK8s-Hard-Corpus
