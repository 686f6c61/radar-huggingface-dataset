# flintglass/PrismDev-v4-27B-GGUF

## Resumen

PrismDev-v4-27B-GGUF es la distribucion cuantizada en formato GGUF (Q4_K_M, 15,59 GB) del modelo ajustado flintglass/PrismDev-v4-27B, un fine-tuning LoRA de Qwen/Qwen3.8-27B publicado por el desarrollador flintglass. El modelo esta especializado en 30 dominios de ingenieria: DevOps, infraestructura como codigo (Terraform, CloudFormation, Kubernetes, Helm, Ansible), compiladores y lenguajes de sistemas (C17, C++20, Java 21, Go, Rust, TypeScript), ML cientifico (NumPy, PyTorch) y herramientas de SRE y bases de datos (SQLite, DuckDB, jq, git, shell).

Su relevancia radica en que el ajuste se ha realizado con 16.500 tareas ejecutadas y verificadas contra compiladores y validadores reales (por ejemplo, gcc con -Werror y sanitizers, protoc, cfn-lint, ansible-core, opa, helm), lo que produce mejoras verificables frente al modelo base en precision de primera respuesta. Los resultados publicados por el autor muestran un paso macro de 57,33% a 73,83% (+16,50 puntos) en un conjunto de evaluacion de 1.200 casos, junto con una reduccion del 15,1% en tokens de salida.

La publicacion en GGUF permite ejecutar el modelo de 26,9 mil millones de parametros en hardware de consumo y servidor mediante llama.cpp y Ollama, con contexto configurable (la model card propone 8.192 tokens) y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no se especifica en la model card; derivado de Qwen/Qwen3.8-27B) |
| Parametros totales | 26.895.998.464 (26,9 B) |
| Parametros activos | no aplica (modelo denso, segun la model card) |
| Longitud de contexto | no disponible de forma oficial; el ejemplo de la model card arranca con -c 8192 |
| Tipos de cuantizacion | Q4_K_M (fichero PrismDev-v4-27B-Q4_K_M.gguf, 15,59 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste LoRA (PEFT) sobre Qwen/Qwen3.8-27B, un modelo denso de 26,9 mil millones de parametros. La model card no detalla la arquitectura interna del base (tipo de atencion, capas, dimension de embeddings), por lo que no se dispone de esos datos. La distribucion GGUF es un merge independiente del adaptador LoRA cuantizado en Q4_K_M, listo para llama.cpp y Ollama.

El entrenamiento se ha realizado sobre 30 corpus propios denominados Prism*-Hard-Corpus (GitHub Actions, Kubernetes, Docker, Terraform, Proto3/gRPC, PostgreSQL, CEL, PromQL, NGINX, CloudFormation, Compose, Ansible, GitLab CI, OPA/Rego, Helm, Go, Rust, TypeScript, FastAPI, C++, Shell, DuckDB, jq, C, Java, NumPy, PyTorch, SQLite, asyncio, git) con un total de 16.500 tareas verificadas mediante ejecucion real contra compiladores, validadores y runtimes (gcc con -Werror y sanitizers, OpenJDK 21, Go vet y race detector, rustc con -D warnings, tsc --strict, shellcheck, cfn-lint, libpg_query, entre otros). La seleccion de checkpoint se hizo estrictamente sobre validacion (best_epoch=1). No se mencionan tecnicas de RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de codigo y configuracion en 30 dominios tecnicos especializados: IaC, CI/CD, politicas, compiladores y scripting.
- Generacion verificada por compilador en C17, C++20, Java 21, Go 1.23.4, Rust 1.84.0 y TypeScript 5.7.2.
- Escritura de manifiestos Kubernetes, Dockerfiles multi-etapa, charts de Helm, playbooks de Ansible y pipelines de GitHub Actions y GitLab CI.
- Consultas y esquemas de SQL analitico (DuckDB 1.5.6) y operacional (SQLite 3.40+ con FTS5, JSON1, CTEs, STRICT y triggers).
- Politicas en CNCF OPA Rego v1, Google CEL y expresiones PromQL.
- Trabajo con NumPy, SciPy y PyTorch 2.x (verificacion de forward y autograd).
- Operaciones de git y scripts de bash/shellcheck, procesamiento con jq 1.7.1.
- Backend Python: FastAPI con Pydantic v2 y pruebas con TestClient; concurrencia con asyncio.
- Capacidad conversacional (etiqueta conversational en el Hub).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues de texto: no disponible; el unico idioma declarado es ingles.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Generacion de manifiestos Kubernetes e IaC en pipelines de plataforma: el modelo ha sido entrenado contra validadores reales (Kubernetes YAML, Helm, CloudFormation, Terraform) y alcanza 100% de paso en Kubernetes, CloudFormation y Helm en los conjuntos publicados, lo que lo hace adecuado para autocompletar y revisar cambios en repositorios de infraestructura.
- Revision automatica de Dockerfiles en CI: con 97,50% de paso en el dominio Docker, puede integrarse como paso previo a la construccion para detectar practicas incorrectas en imagenes multi-etapa.
- Generacion de slices de codigo C/C++/Java/Go/Rust con garantia de compilacion: entrenado contra gcc, OpenJDK, go vet y rustc con -D warnings, se puede usar en asistentes de IDE que proponen parches que el propio modelo verifica antes de devolverlos.
- Redaccion de playbooks de Ansible y pipelines de GitLab CI: con 100% de paso en ambos dominios, es util para equipos de operaciones que migran tareas manuales a automatizacion reproducible.
- Politicas de seguridad y autorizacion: Rego (OPA v1) y CEL son dominios con mejoras de +40 y +12,5 puntos respectivamente, utiles para generar y auditar reglas de admission control o autorizacion.
- Analisis exploratorio con DuckDB y SQLite: permite generar consultas analiticas complejas con CTEs y funciones de ventana verificadas contra motores reales, util en cuadros de mando y pipelines de datos.
- Asistente de operaciones git y shell: con soporte de git CLI y shellcheck, encaja en herramientas internas de SRE para automatizar tareas de mantenimiento de repositorios y scripts.

## Benchmarks y rendimiento

Resultados publicados por el autor en el conjunto de evaluacion de 1.200 tareas (n=500 en la comparativa por dominio con modelos frontera), comparando base y modelo ajustado:

| Dominio | Base Pass@1 | PrismDev-v4-27B | Delta |
|---|---:|---:|---:|
| GitHub Actions | 82,50% | 85,00% | +2,50 |
| Kubernetes | 95,00% | 100,00% | +5,00 |
| Docker | 85,00% | 97,50% | +12,50 |
| Terraform | 70,00% | 82,50% | +12,50 |
| Proto3/gRPC | 55,00% | 90,00% | +35,00 |
| PostgreSQL | 100,00% | 97,50% | -2,50 |
| CEL | 77,50% | 90,00% | +12,50 |
| PromQL | 62,50% | 70,00% | +7,50 |
| NGINX | 90,00% | 100,00% | +10,00 |
| CloudFormation | 35,00% | 100,00% | +65,00 |
| Compose | 97,50% | 100,00% | +2,50 |
| Ansible | 65,00% | 100,00% | +35,00 |
| GitLab CI | 85,00% | 100,00% | +15,00 |
| OPA/Rego | 37,50% | 77,50% | +40,00 |
| Helm | 27,50% | 85,00% | +57,50 |
| Go | 72,50% | 87,50% | +15,00 |
| Rust | 27,50% | 55,00% | +27,50 |
| TypeScript | 55,00% | 67,50% | +12,50 |

Agregados: paso macro en 30 dominios de 57,33% a 73,83% (+16,50 puntos) y reduccion media de tokens de salida de 790,4 a 671,3 (+15,1%). No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible. En la model card figuran referencias de modelos frontera por dominio (GPT-OSS-120B, DeepSeek-V3.2, Gemma-4-31B-IT, Qwen3.6-35B-A3B y Qwen3.8-27B) con sus respectivos datos Pass@1, pero no se especifican resultados de MMLU ni de benchmarks generalistas.

## Requisitos de hardware

- VRAM estimada: el fichero cuantizado Q4_K_M pesa 15,59 GB; en inferencia se necesita margen adicional para la cache KV, por lo que se recomienda al menos 18-20 GB de VRAM para 8.192 tokens de contexto.
- GPUs recomendadas: A100 40 GB, H100 80 GB, L40S 48 GB o RTX A6000 48 GB para servicio de produccion.
- GPU de consumo: cabe en tarjetas con 24 GB (RTX 3090, RTX 4090) en Q4_K_M; con cuantizaciones de 8 bits o 16 bits completas no cabe en consumo y se requieren configuraciones multi-GPU o servidor.
- Despliegue: llama.cpp (llama-server), Ollama, y cualquier runtime compatible con GGUF; no se mencionan despliegues en vLLM o TGI porque la distribucion publicada es GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card no publica mediciones de velocidad.
- Comando de ejemplo publicado: `llama-server -hf flintglass/PrismDev-v4-27B-GGUF:Q4_K_M --port 8080 -c 8192` y `ollama run hf.co/flintglass/PrismDev-v4-27B-GGUF:Q4_K_M`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismDev-v4-27B-GGUF | 26,9 B denso | no disponible (ejemplo con 8.192) | 30 dominios DevOps y compiladores | Apache 2.0 | Hugging Face (GGUF) |
| Qwen/Qwen3.8-27B | 27 B | no disponible | Base generalista; referencia del propio benchmark | no disponible | Hugging Face |
| Gemma-4-31B-IT | 31 B | no disponible | Generalista con referencias en el benchmark del autor | no disponible | no disponible |
| DeepSeek-V3.2 | no disponible | no disponible | Referencia frontera en el benchmark del autor | no disponible | no disponible |

Las cifras de la comparativa proceden de la tabla de la model card; algunos datos de los competidores no figuran en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: el ajuste se circunscribe a dominios tecnicos en ingles; el comportamiento fuera de esas areas puede degradarse respecto al modelo base, del que no se documentan sesgos aqui.
- Alucinacion: el modelo puede producir codigo sintacticamente correcto pero semanticamente incorrecto; la verificacion con compiladores o validadores es recomendable en produccion.
- Regresiones documentadas: el autor reporta retrocesos en 4 de los 30 dominios (PostgreSQL, jq, NumPy, git) respecto al modelo base.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta verificado.
- Contexto: no hay una longitud maxima oficial documentada; el ejemplo usa 8.192 tokens y el uso con contextos mas largos no esta garantizado.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las obligaciones de atribucion y las licencias de los datasets subyacentes.
- Distribucion: solo se publica Q4_K_M; no se ofrecen versiones en precision superior ni adaptadores en el repo GGUF. El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe evidencia de uso en produccion por terceros.

## Enlaces

- Modelo GGUF: https://huggingface.co/flintglass/PrismDev-v4-27B-GGUF
- Adaptador LoRA / modelo completo: https://huggingface.co/flintglass/PrismDev-v4-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Datasets de entrenamiento (seleccion): https://huggingface.co/datasets/flintglass/PrismGHA-Hard-Corpus , https://huggingface.co/datasets/flintglass/PrismK8s-Hard-Corpus , https://huggingface.co/datasets/flintglass/PrismDocker-Hard-Corpus , https://huggingface.co/datasets/flintglass/PrismTerraform-Hard-Corpus , https://huggingface.co/datasets/flintglass/PrismProto-Hard-Corpus , https://huggingface.co/datasets/flintglass/PrismPostgres-Hard-Corpus , https://huggingface.co/datasets/flintglass/PrismCEL-Hard-Corpus , https://huggingface.co/datasets/flintglass/PrismPromQL-Hard-Corpus , https://huggingface.co/datasets/flintglass/PrismNginx-Hard-Corpus , https://huggingface.co/datasets/flintglass/PrismCFN-Hard-Corpus , https://huggingface.co/datasets/flintglass/PrismCompose-Hard-Corpus , https://huggingface.co/datasets/flintglass/PrismAnsible-Hard-Corpus , https://huggingface.co/datasets/flintglass/PrismGitLabCI-Hard-Corpus , https://huggingface.co/datasets/flintglass/PrismOPA-Hard-Corpus , https://huggingface.co/datasets/flintglass/PrismHelm-Hard-Corpus , https://huggingface.co/datasets/flintglass/PrismGo-Hard-Corpus , https://huggingface.co/datasets/flintglass/PrismRust-Hard-Corpus , https://huggingface.co/datasets/flintglass/PrismTS-Hard-Corpus , https://huggingface.co/datasets/flintglass/PrismFastAPI-Hard-Corpus , https://huggingface.co/datasets/flintglass/PrismCpp-Hard-Corpus , https://huggingface.co/datasets/flintglass/PrismShell-Hard-Corpus , https://huggingface.co/datasets/flintglass/PrismDuckDB-Hard-Corpus , https://huggingface.co/datasets/flintglass/PrismJQ-Hard-Corpus , https://huggingface.co/datasets/flintglass/PrismC-Hard-Corpus , https://huggingface.co/datasets/flintglass/PrismJava-Hard-Corpus , https://huggingface.co/datasets/flintglass/PrismNumPy-Hard-Corpus , https://huggingface.co/datasets/flintglass/PrismPyTorch-Hard-Corpus , https://huggingface.co/datasets/flintglass/PrismSQLite-Hard-Corpus , https://huggingface.co/datasets/flintglass/PrismAsync-Hard-Corpus , https://huggingface.co/datasets/flintglass/PrismGit-Hard-Corpus
- Paper, blog o demo del autor: no disponible.
