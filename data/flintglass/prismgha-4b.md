# flintglass/PrismGHA-4B

## Resumen

PrismGHA-4B es un adaptador LoRA PEFT de ajuste supervisado (SFT) sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario flintglass y publicado bajo licencia Apache-2.0. Su especialidad es la generacion de flujos de trabajo YAML para GitHub Actions en el ambito de CI/CD y DevOps, con enfasis en correccion estructural, resolucion de referencias entre jobs y buenas practicas de seguridad.

El modelo se ha entrenado exclusivamente sobre un corpus sintetico propio, PrismGHA-Hard-Corpus, generado de forma determinista y verificado mediante un oraculo de validacion de GitHub Actions. El resultado es una mejora sustancial sobre el modelo base sin ajustar: 90,80% de All-Pass@1 frente al 60,00% del base, segun la evaluacion del autor sobre 500 flujos de trabajo en 4 stacks de ingenieria no vistas durante el entrenamiento.

Su relevancia radica en que demuestra que un adaptador pequeno y economico (el repositorio ocupa 0,4 GB) puede superar en una tarea vertical muy concreta a modelos frontera de decenas o cientos de miles de millones de parametros, como Gemma-4-31B-IT, Qwen3.6-35B-A3B o GPT-OSS-120B. El modelo esta orientado a un unico idioma (ingles) y a un dominio muy estrecho, pero dentro de ese dominio ofrece un rendimiento competitivo con un coste de inferencia muy bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen/Qwen3.5-4B) con adaptador PEFT LoRA |
| Parametros totales | No disponible (el adaptador LoRA pesa 0,4 GB; el modelo base Qwen3.5-4B no detalla parametros exactos en la informacion proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (repositorio separado flintglass/PrismGHA-4B-GGUF); no se detallan los niveles concretos |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT LoRA: adapter_model.safetensors); GGUF en el repositorio de cuantizaciones |

## Arquitectura y entrenamiento

PrismGHA-4B es un adaptador LoRA de bajo rango aplicado sobre Qwen/Qwen3.5-4B, un transformer decoder-only. El adaptador se distribuye como un archivo adapter_model.safetensors que debe cargarse con la libreria peft junto al modelo base. El entrenamiento consistio en un ajuste supervisado (SFT) sobre el corpus sintetico flintglass/PrismGHA-Hard-Corpus, compuesto integramente por flujos de trabajo YAML de GitHub Actions verificados de forma determinista y distribuidos en 14 stacks de ingenieria para entrenamiento.

El corpus se genero mediante un pipeline oraculo de verificacion de GitHub Actions con dos modelos (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b) bajo licencia Apache-2.0. Los splits de validacion y test utilizan stacks de ingenieria estrictamente disjuntos, lo que permite medir la generalizacion a stacks no vistas. El checkpoint seleccionado (Epoca 2) se eligio unicamente por el mejor All-Pass@1 en validacion (300 tareas, 90,00%). No se detallan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de tecnicas como RLHF o DPO.

## Capacidades

- Generacion de texto tecnico en ingles, orientada a YAML de GitHub Actions.
- Generacion de flujos de trabajo CI/CD con estructura YAML valida.
- Definicion correcta de triggers, inputs y concurrencia.
- Construccion de grafos aciclicos de dependencias (needs) y matrices.
- Resolucion de referencias cruzadas entre jobs: needs.<job>.outputs.<key>, matrix.<k> e inputs.<k>.
- Aplicacion de buenas practicas de seguridad: permisos de minimo privilegio, acciones fijadas por version y ausencia de inyeccion de shell.
- Capacidad conversacional y de generacion de texto (pipeline text-generation).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Generacion automatica de pipelines CI/CD: dado un stack tecnologico (por ejemplo, Node, Python, Go o Rust) y los requisitos del proyecto, el modelo produce un workflow YAML completo con jobs, matrices y dependencias correctas, aprovechando su entrenamiento especifico en las 14 stacks del corpus.
- Revision y correccion de workflows existentes: el modelo puede analizar un YAML de GitHub Actions y proponer correcciones en la resolucion de referencias entre jobs o en la definicion del grafo needs, ambitos donde su rendimiento es del 91,20% y 97,20% respectivamente.
- Auditoria de seguridad de pipelines: con un 97,60% en la comprobacion de higiene de seguridad, es adecuado para revisar permisos, acciones sin fijar y riesgos de inyeccion de shell en workflows de terceros.
- Asistente integrado en el IDE o en un bot de revision de pull requests: al ser un adaptador ligero sobre un modelo de 4B, puede desplegarse en infraestructura modesta y sugerir cambios en los archivos .github/workflows de un repositorio.
- Generacion de matrices de pruebas multi-version: el modelo construye matrices de sistema operativo y version de lenguaje con referencias matrix.<k> correctas, util para estandarizar pipelines entre equipos.
- Plantillas de workflows para onboarding de repositorios: un equipo de plataforma puede usar el modelo para generar plantillas base de CI/CD ajustadas a las politicas internas de seguridad, reduciendo el tiempo de configuracion inicial.
- Documentacion tecnica de pipelines: el modelo puede explicar en ingles el funcionamiento de un workflow complejo, sus triggers y dependencias, a partir del YAML de entrada.

## Benchmarks y rendimiento

Evaluacion del autor sobre PrismGHA-Hard (hard_test, n = 500 workflows, 4 stacks de ingenieria no vistas), con temperature=0.0 y max_tokens=1536, y cinco comprobaciones deterministas: estructura YAML valida, triggers/inputs/concurrencia, DAG needs y matrices sin ciclos, resolucion de referencias cruzadas, e higiene de seguridad.

| Modelo | All-Pass@1 | DAG & Jobs | Refs & Expr | Security | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| flintglass/PrismGHA-4B (Ep 2) | 90,80% | 97,20% | 91,20% | 97,60% | 656,5 |
| Qwen/Qwen3.5-4B (base sin ajustar) | 60,00% | 81,20% | 69,60% | 91,40% | 884,9 |
| Gemma-4-31B-IT | 89,40% | 96,60% | 90,20% | 97,40% | 779,6 |
| Qwen3.6-35B-A3B | 81,20% | 95,40% | 83,20% | 97,20% | 956,6 |
| GPT-OSS-120B | 80,00% | 95,00% | 80,40% | 95,80% | 987,6 |
| Qwen3.8-27B | 76,80% | 87,00% | 85,60% | 96,60% | 846,7 |
| DeepSeek-V3.2 | 76,20% | 89,00% | 78,00% | 92,40% | 936,6 |

El adaptador supera al modelo base en 30,80 puntos porcentuales de All-Pass@1 y reduce el numero medio de tokens generados en un 25,8%. Los modelos frontera se evaluaron en modo zero-shot sin ajuste sobre este corpus.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA ocupa 0,4 GB; el modelo base Qwen3.5-4B requiere aproximadamente 8 GB en precision FP16/BF16 y alrededor de 2,5-3 GB en cuantizacion de 4 bits (estimacion orientativa, no confirmada en la informacion proporcionada).
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4090) es suficiente para el modelo base en cuantizacion; para FP16 se recomienda una GPU con 12-16 GB. GPU de datacenter como A100 o H100 no son necesarias.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM usando cuantizacion GGUF del repositorio flintglass/PrismGHA-4B-GGUF.
- Opciones de despliegue: Ollama y llama.cpp mediante el repositorio GGUF; transformers + peft para cargar el adaptador sobre el modelo base; vLLM y TGI son compatibles con el modelo base fusionado, aunque no se documentan en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (PrismGHA-Hard) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/PrismGHA-4B | Base ~4B + LoRA | No disponible | 90,80% | Apache-2.0 | Hugging Face (adaptador y GGUF) |
| Qwen/Qwen3.5-4B | ~4B | No disponible | 60,00% | No disponible en la informacion | Hugging Face |
| Gemma-4-31B-IT | ~31B | No disponible | 89,40% | No disponible en la informacion | Hugging Face |
| Qwen3.6-35B-A3B | ~35B (MoE, 3B activos) | No disponible | 81,20% | No disponible en la informacion | Hugging Face |
| GPT-OSS-120B | ~120B | No disponible | 80,00% | No disponible en la informacion | Hugging Face |

La comparativa se limita a la tarea de generacion de workflows de GitHub Actions; fuera de ese dominio no hay datos que permitan comparar el modelo con alternativas generalistas.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo esta especializado exclusivamente en YAML de GitHub Actions; su utilidad fuera de CI/CD no esta evaluada.
- Solo ingles: no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- Corpus 100% sintetico: los datos de entrenamiento fueron generados por dos modelos y verificados por un oraculo; pueden existir sesgos o patrones propios del generador que no reflejen workflows reales de produccion.
- Riesgo de alucinacion: aunque el rendimiento en validacion es alto, el modelo puede generar referencias, acciones o campos inexistentes en YAML; se recomienda validar la salida con un linter o con la propia validacion de GitHub Actions antes de fusionar.
- Evaluacion realizada por el autor: los benchmarks provienen de la model card y no han sido replicados de forma independiente.
- Contexto maximo no documentado: se desconoce la longitud de contexto efectiva del modelo base y del adaptador.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen/Qwen3.5-4B, no detallada en la informacion proporcionada.
- Advertencia de despliegue: el repositorio contiene solo el adaptador LoRA; para inferencia autonoma es necesario cargar el modelo base o usar el repositorio GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismGHA-4B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismGHA-4B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGHA-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
