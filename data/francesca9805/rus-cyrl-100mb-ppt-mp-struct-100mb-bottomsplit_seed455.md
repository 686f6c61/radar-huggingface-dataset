# francesca9805/rus-cyrl-100mb-ppt-mp-struct-100mb-bottomsplit_seed455

## Resumen

El modelo `rus-cyrl-100mb-ppt-mp-struct-100mb-bottomsplit_seed455` es un ajuste fino (fine-tune) del modelo base `goldfish-models/rus_cyrl_100mb`, publicado por el usuario francesca9805. Se trata de un modelo de generacion de texto de pequeno tamano (124.770.816 parametros, aproximadamente 125 millones), entrenado mediante SFT (supervised fine-tuning) con la libreria TRL de Hugging Face. El modelo base pertenece a la familia Goldfish, una coleccion de modelos multilingues de investigacion disenados para cubrir un gran numero de idiomas, en este caso el ruso en escritura cirilica.

El nombre del modelo sugiere un experimento academico estructurado en torno a un corpus de aproximadamente 100 MB, con variantes de preprocesado ("ppt", "mp", "struct", "bottomsplit") y una semilla concreta (seed455), lo que apunta a un trabajo de investigacion sobre tokenizacion y ajuste supervisado mas que a un modelo listo para produccion. El repositorio tiene un tamano de 0,3 GB y no registra descargas ni interacciones en el momento de redactar esta ficha.

Por su escala y su naturaleza experimental, el modelo resulta relevante principalmente para investigadores interesados en modelos de lenguaje pequenos multilingues, en el estudio del impacto de la tokenizacion sobre el rendimiento y en la reproducibilidad de experimentos de fine-tuning con TRL. No dispone de model card detallada, benchmarks publicados ni informacion sobre licencia o idiomas soportados mas alla de lo que sugiere su nombre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT-2 (derivado de goldfish-models/rus_cyrl_100mb) |
| Parametros totales | 124.770.816 (aproximadamente 125 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el nombre y el modelo base sugieren ruso en cirilico) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de tipo GPT-2, heredado del modelo base `goldfish-models/rus_cyrl_100mb`, que forma parte de la familia Goldfish de modelos multilingues de investigacion. Con 124,7 millones de parametros, se situa en la gama de los modelos GPT-2 small, lo que implica una capacidad limitada en comparacion con los modelos actuales de miles de millones de parametros.

El entrenamiento se realizo mediante SFT (supervised fine-tuning) con TRL 0.23.0, sobre Transformers 4.56.2, PyTorch 2.5.1+cu121, Datasets 4.8.4 y Tokenizers 0.22.1. La model card enlaza un experimento de Weights & Biases bajo el proyecto "new-tokenizers", lo que confirma que el trabajo se centra en el estudio de tokenizadores y su efecto sobre el ajuste. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El nombre del modelo indica variantes de preprocesado estructural ("struct", "bottomsplit") y una semilla fija, coherente con un diseno experimental controlado.

## Capacidades

- Generacion de texto autoregresiva basica, limitada por el tamano del modelo (125 M de parametros).
- Ajuste supervisado sobre un corpus especifico, orientado a tareas de continuacion o respuesta a instrucciones segun el dataset de SFT empleado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no documentadas; el modelo base Goldfish es multilingue, pero el ajuste parece centrado en ruso en cirilico.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre tokenizacion multilingue: el modelo sirve como punto de comparacion en experimentos que estudian como distintas estrategias de tokenizacion ("bottomsplit", "struct") afectan al rendimiento de un modelo pequeno en ruso.
- Reproducibilidad de experimentos de SFT: al incluir semilla fija y versiones de framework documentadas, permite replicar el ajuste y comparar resultados entre variantes.
- Generacion de texto en ruso para prototipos: puede emplearse para tareas de continuacion de texto o generacion simple en cirilico en entornos de bajo coste computacional.
- Docencia y formacion: su tamano reducido (0,3 GB de repositorio) lo hace adecuado para demostrar flujos de fine-tuning con TRL en cursos o talleres.
- Pruebas de infraestructura de despliegue: sirve para validar pipelines de inferencia con transformers, text-generation-inference o endpoints compatibles antes de escalar a modelos mayores.
- Analisis de sesgos y calidad en modelos pequenos: permite estudiar las limitaciones de los modelos de 125 M de parametros en tareas linguisticas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 (125 M de parametros) y en torno a 0,25 GB en fp16; con cuantizacion de 8 bits, alrededor de 0,13 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o incluso una GPU integrada con suficiente memoria puede ejecutarlo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 1 GB o mas de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (pipeline de text-generation), text-generation-inference (el modelo incluye el tag `text-generation-inference` y `endpoints_compatible`), llama.cpp u Ollama si se convierte a GGUF (no se proporcionan pesos GGUF en el repositorio).
- Latencia y throughput estimados: no disponibles; por su tamano, la latencia sera muy baja en GPU y aceptable en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| francesca9805/rus-cyrl-100mb-ppt-mp-struct-100mb-bottomsplit_seed455 | 124,7 M | no disponible | no disponible | Hugging Face |
| goldfish-models/rus_cyrl_100mb (modelo base) | aproximadamente 125 M | no disponible | no disponible | Hugging Face |
| GPT-2 small | 124 M | 1024 tokens | MIT | Hugging Face / OpenAI |
| Modelos Goldfish de otros idiomas | aproximadamente 125 M | no disponible | no disponible | Hugging Face |

La comparacion con GPT-2 small es la mas directa por escala, aunque este ultimo esta entrenado principalmente en ingles y con licencia MIT, mientras que el modelo analizado no declara licencia. No se dispone de datos de rendimiento comparativos.

## Limitaciones y advertencias

- Ausencia de model card detallada: no se documentan datos de entrenamiento, idiomas, licencia ni limitaciones, lo que dificulta su uso responsable.
- Licencia no disponible: no puede confirmarse si se permite el uso comercial; debe contactarse con el autor antes de cualquier uso en produccion.
- Riesgo elevado de alucinacion y respuestas incoherentes por su tamano reducido (125 M de parametros) y por un ajuste SFT sobre un corpus limitado.
- Sesgos desconocidos: al no documentarse la composicion del dataset, no pueden evaluarse sesgos de genero, etnicos o politicos.
- Contexto limitado: se desconoce la ventana de contexto, pero en modelos de esta familia suele ser corta (tipicamente 1024 tokens en GPT-2), insuficiente para tareas de contexto largo.
- Cobertura linguistica incierta: aunque el nombre sugiere ruso en cirilico, no hay confirmacion oficial de los idiomas soportados.
- Modelo experimental: sin descargas ni validacion de la comunidad, no es recomendable para entornos de produccion sin una evaluacion previa exhaustiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/francesca9805/rus-cyrl-100mb-ppt-mp-struct-100mb-bottomsplit_seed455
- Modelo base: https://huggingface.co/goldfish-models/rus_cyrl_100mb
- Repositorio TRL: https://github.com/huggingface/trl
- Experimento en Weights & Biases: https://wandb.ai/f-padovani-university-of-groningen/new-tokenizers/runs/jx54hc7c
