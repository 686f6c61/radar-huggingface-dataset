# airparadox/GigaChat3.1-10B-A1.8B

## Resumen

GigaChat 3.1 Lightning (identificador `airparadox/GigaChat3.1-10B-A1.8B`) es la version compacta de la familia GigaChat 3.1, desarrollada originalmente por Sber (ai-sage) y redistribuida en este repositorio como checkpoint en FP8. Se trata de un modelo de mezcla de expertos (MoE) con 11.479.750.784 parametros totales y 1.8B parametros activos por token, pensado para cargas de asistente multilingue, razonamiento, codigo y function calling con un coste computacional de inferencia bajo.

La relevancia de este checkpoint reside en su combinacion de arquitectura eficiente y despliegue rapido: emplea Multi-head Latent Attention (MLA) para comprimir la cache KV, Multi-Token Prediction (MTP) para decodificacion especulativa y un post-entrenamiento con DPO ejecutado nativamente en FP8, lo que permite servir el modelo con un throughput comparable al de modelos densos mucho mas pequenos. El repositorio incluye pesos en safetensors para transformers y esta etiquetado como compatible con text-generation-inference.

El modelo esta orientado a produccion: soporta contexto largo, tool use, dialogos multi-turno y escenarios de busqueda con citacion. Su licencia MIT facilita la integracion comercial, aunque conviene revisar los terminos del modelo base del que deriva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con Multi-head Latent Attention (MLA) y Multi-Token Prediction (MTP) |
| Parametros totales | 11.479.750.784 |
| Parametros activos | 1.8B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (este repo), BF16 (repo separado), GGUF (repo separado) |
| Idiomas soportados | Ruso (ru), ingles (en); corpus base entrenado en 10 idiomas |
| Licencia | MIT |
| Formato de pesos | safetensors (FP8) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE con 10B parametros totales y 1.8B activos en inferencia, lo que permite ampliar la capacidad sin escalar linealmente el coste de computo. Sustituye la atencion multi-cabeza estandar por Multi-head Latent Attention (MLA), que comprime la cache KV en una representacion latente y reduce el uso de memoria, especialmente en contextos largos. Ademas, se entrena con Multi-Token Prediction (MTP), lo que habilita decodificacion especulativa o paralela en produccion.

El corpus de entrenamiento del modelo base abarca 10 idiomas e incluye libros, material academico, datasets de codigo y matematicas, con deduplicacion, filtrado linguistico y controles automaticos de calidad. Aproximadamente 5.5 billones de tokens sinteticos forman parte del corpus, incluyendo datos de pregunta-respuesta, cadenas de prompt inverso, tareas matematicas y de programacion olimpica, y tests sinteticos de codigo y razonamiento. La version 3.1 amplia dominios duros (matematicas, finanzas, fisica, ingenieria, biologia, quimica y medicina), refuerza la validacion con un pipeline interno `Revisor` y con LLM-judge, y genera pares de preferencia on-policy para DPO. El post-entrenamiento incluye una etapa completa de DPO entrenada nativamente en FP8, con cabezas MTP entrenadas durante el DPO y ponderacion gamma con decaimiento exponencial sobre secuencias largas.

## Capacidades

- Generacion de texto y razonamiento general, con soporte para tareas de conocimiento (MMLU, MMLU PRO, SuperGPQA) y razonamiento multi-paso (BBH).
- Generacion y comprension de codigo, incluyendo interpretacion de codigo con archivos adjuntos.
- Matematicas y problemas de estilo olimpiada, con datos sinteticos especificos en el entrenamiento.
- Tool calling / function calling, con dialogos agenticos y llamadas a herramientas ejecutables.
- Razonamiento multi-paso y flujos de agente.
- Capacidades multilingues centradas en ruso e ingles, con corpus base en 10 idiomas.
- Modo de decodificacion con MTP para mayor throughput.
- Escenarios de busqueda con citacion y personalizacion.
- Conversacion multi-turno en formato instruct.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a MLA y a su entrenamiento en dialogos agenticos, manteniendo baja latencia por su reducido numero de parametros activos.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests o interpretacion de archivos, con un throughput de hasta 3.958 tps de salida en FP8 con MTP sobre una H100.
- Asistentes con busqueda y citacion: el entrenamiento incluye datos especificos para escenarios de busqueda y citacion, lo que lo hace adecuado para RAG con atribucion de fuentes.
- Razonamiento matematico y cientifico: la ampliacion de dominios duros en la version 3.1 y los datos sinteticos de matematicas lo orientan a tutorizacion o resolucion de problemas tecnicos.
- Despliegue en entornos con GPUs limitadas: al tener solo 1.8B parametros activos y version GGUF disponible, puede servirse en hardware consumer para prototipos y demos.
- Agentes autonomos con herramientas: los dialogos agenticos con llamadas ejecutables permiten construir flujos de automatizacion que invocan APIs externas.
- Asistente multilingue ruso-ingles: cobertura nativa de ambos idiomas con calidad medida en MMLU RU (0.6803) y MMLU EN (0.7298).

## Benchmarks y rendimiento

Resultados publicados en la model card (fraccion de acierto):

| Dominio | Metrica | GigaChat-3-Lightning | GigaChat-3.1-Lightning | Qwen3-1.7B-Instruct | Qwen3-4B-Instruct | SmolLM3 | gemma-3-4b-it |
|---|---|---:|---:|---:|---:|---:|---:|
| General | MMLU RU | 0.683 | 0.6803 | - | 0.597 | 0.500 | 0.519 |
| General | RUBQ | 0.652 | 0.6646 | - | 0.317 | 0.636 | 0.382 |
| General | MMLU PRO | 0.606 | 0.6176 | 0.410 | 0.685 | 0.501 | 0.410 |
| General | MMLU EN | 0.740 | 0.7298 | 0.600 | 0.708 | 0.599 | 0.594 |
| General | BBH | 0.453 | 0.5758 | 0.3317 | 0.717 | 0.416 | 0.131 |
| General | SuperGPQA | 0.273 | 0.2939 | 0.209 | 0.375 | 0.246 | 0.201 |
| Code | HumanEval Plus | 0.695 | 0.7317 | 0.628 | 0.878 | 0.701 | no disponible |

Rendimiento de inferencia medido con vLLM 0.17.1rc1 sobre 1x H100 80GB SXM5, concurrencia 32:

| Modelo | Output tps | Total tps | TPOT | Dif. vs Lightning BF16 |
|---|---:|---:|---:|---:|
| GigaChat-3.1-Lightning BF16 | 2.866 | 5.832 | 9.52 | +0.0% |
| GigaChat-3.1-Lightning BF16 + MTP | 3.346 | 6.810 | 8.25 | +16.7% |
| GigaChat-3.1-Lightning FP8 | 3.382 | 6.883 | 7.63 | +18.0% |
| GigaChat-3.1-Lightning FP8 + MTP | 3.958 | 8.054 | 6.92 | +38.1% |
| YandexGPT-5-Lite-8B | 3.081 | 6.281 | 7.62 | +7.5% |

## Requisitos de hardware

- VRAM estimada: el checkpoint FP8 ocupa aproximadamente 12.3 GB en disco; en inferencia se necesita espacio adicional para cache KV y activaciones. Con MLA la cache KV es mas compacta que en atencion estandar.
- GPU recomendadas: H100 80GB SXM5 validada por el autor con vLLM; A100 80GB y GPUs profesionales con 24-48 GB son opciones razonables para FP8.
- GPU consumer: con cuantizacion GGUF (repo separado) el modelo puede caber en GPUs de 12-16 GB, aunque el rendimiento y la calidad pueden variar respecto a FP8/BF16.
- Despliegue: vLLM (validado con la version 0.17.1rc1), text-generation-inference (tag `text-generation-inference` en el repo), transformers nativo y llama.cpp/Ollama mediante la version GGUF.
- Throughput: hasta 3.958 tps de salida y 8.054 tps totales en FP8 con MTP sobre una H100 a concurrencia 32, con TPOT de 6.92 ms.
- Latencia: TPOT de 7.63 ms en FP8 sin MTP y 6.92 ms con MTP en la configuracion medida.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | MMLU EN | HumanEval Plus | Licencia | Disponibilidad |
|---|---|---|---:|---:|---:|---|---|
| GigaChat-3.1-Lightning | 11.5B | 1.8B | no disponible | 0.7298 | 0.7317 | MIT | HF (FP8, BF16, GGUF) |
| Qwen3-4B-Instruct | 4B | denso | no disponible | 0.708 | 0.878 | no disponible | HF |
| Qwen3-1.7B-Instruct | 1.7B | denso | no disponible | 0.600 | 0.628 | no disponible | HF |
| SmolLM3 | no disponible | denso | no disponible | 0.599 | 0.701 | no disponible | HF |
| gemma-3-4b-it | 4B | denso | no disponible | 0.594 | no disponible | no disponible | HF |

GigaChat-3.1-Lightning lidera en MMLU EN, MMLU RU, RUBQ, MMLU PRO, BBH y SuperGPQA frente a los modelos densos pequenos comparados, mientras que Qwen3-4B-Instruct obtiene mejor HumanEval Plus (0.878 frente a 0.7317). Su ventaja diferencial es la relacion entre capacidad y coste de inferencia gracias al MoE con solo 1.8B activos.

## Limitaciones y advertencias

- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; el corpus multilingue puede introducir sesgos culturales y linguisticos, especialmente en dominios rusos.
- Alucinacion: como todo modelo generativo, puede producir contenido factualmente incorrecto; el entrenamiento con LLM-judge reduce pero no elimina este riesgo.
- Contexto: la longitud maxima de contexto no se especifica en la informacion proporcionada; conviene validarla antes de disenar flujos de contexto largo.
- Idiomas: el soporte declarado es ruso e ingles; aunque el corpus base cubre 10 idiomas, el rendimiento en otros idiomas no esta garantizado.
- Licencia: MIT en este repositorio, pero el modelo deriva de `ai-sage/GigaChat3-10B-A1.8B-base`; conviene verificar los terminos del modelo base para uso comercial.
- FP8: la cuantizacion FP8 puede introducir degradaciones menores frente a BF16 en tareas sensibles; el autor reporta que el DPO nativo en FP8 mitiga esta perdida.
- Produccion: el checkpoint tiene pocas descargas (140) y 0 likes en el momento de la ficha; se recomienda validar estabilidad y calidad en el caso de uso concreto antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/airparadox/GigaChat3.1-10B-A1.8B
- Modelo base: https://huggingface.co/ai-sage/GigaChat3-10B-A1.8B-base
- Version BF16: https://huggingface.co/ai-sage/GigaChat3.1-10B-A1.8B-bf16
- Version GGUF: https://huggingface.co/ai-sage/GigaChat3.1-10B-A1.8B-GGUF
- Articulo en Habr: https://habr.com/en/companies/sberbank/articles/1014146/
- Codigo de benchmarks de inferencia: https://gist.github.com/chameleon-lizard/07c5fdc658da63b0fdf105ae5a752344
