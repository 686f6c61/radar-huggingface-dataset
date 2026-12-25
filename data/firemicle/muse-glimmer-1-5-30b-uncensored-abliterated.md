# firemicle/Muse-Glimmer-1.5-30B-Uncensored-Abliterated

## Resumen

Muse Glimmer 1.5 30B Uncensored Abliterated es una variante modificada y cuantizada a GGUF del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario firemicle. El cambio principal respecto al modelo original es una edicion de la direccion de rechazo ("refusal-direction edit") aplicada directamente en los pesos, lo que elimina total o parcialmente los mecanismos de rechazo aprendidos durante el ajuste de alineamiento del modelo base. El resultado es un modelo de 27.854.794.240 parametros (etiquetado como 30B) capaz de procesar entradas de imagen y texto y generar texto conversacional, con la restriccion de contenido deliberadamente relajada.

El modelo se distribuye exclusivamente en formato GGUF para llama.cpp, con 18 cuantizaciones distintas que van desde Q8_0 (29,61 GB) hasta IQ2_XXS (7,96 GB), ademas de un proyector de vision separado (3,85 GB) necesario para tareas de imagen y una LoRA de 8,62 MB que permite aplicar el mismo cambio sobre un GGUF estandar. La relevancia practica del lanzamiento reside en que permite ejecutar un modelo multimodal de ~28B parametros en hardware de consumo mediante cuantizacion agresiva, aunque con perdidas medibles de fidelidad frente al modelo BF16 original.

La licencia declarada es Apache 2.0, lo que facilita el uso comercial, pero la naturaleza experimental del build (primera compilacion, con acuerdo Top-1 y velocidades medidas por el autor sin reverificar) y la ausencia de evaluaciones de seguridad o de benchmarks estandar exigen cautela antes de emplearlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base multimodal de tipo transformer; no se detalla en la informacion proporcionada) |
| Parametros totales | 27.854.794.240 (etiquetado como 30B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, ademas de variantes RCO y GSQ-RCO (IQ3_S_RCO, IQ2_XXS_RL, IQ2_XXS_RM, IQ2_XXS_S, IQ2_XXS_RXS); LoRA GGUF de 8,62 MB; projector de vision en BF16 y F16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con imatrix; projector de vision GGUF separado (BF16/F16) |

## Arquitectura y entrenamiento

No se proporciona informacion detallada sobre la arquitectura interna del modelo base Muse-Glimmer-1.5-30B en la informacion disponible. La model card describe el pipeline como image-text-to-text, lo que confirma que el modelo acepta imagenes y texto como entrada y genera texto como salida, mediante un proyector de vision separado de 3,85 GB que se combina con los pesos GGUF del lenguaje.

Sobre el proceso de modificacion: el build aplica una "refusal-direction edit", es decir, una edicion de la direccion de activacion asociada al rechazo, integrada en los pesos cuantizados. El autor proporciona ademas una LoRA GGUF de 8,62 MB que replica el mismo efecto sobre un GGUF estandar. Las variantes RCO y GSQ-RCO llevan la LoRA 1.1 incorporada y fueron medidas en A100 con metricas de Top-1 y divergencia KL frente al modelo BF16 original, tanto en texto como en codigo. No se detallan los datos de entrenamiento originales del modelo base (numero de tokens, composicion del dataset ni uso de RLHF o DPO).

## Capacidades

- Generacion de texto conversacional de forma multi-turno (el pipeline es conversacional y el tag indica `conversational`).
- Razonamiento image-text-to-text: procesamiento de imagenes combinadas con instrucciones en texto mediante el proyector de vision BF16/F16.
- Generacion de codigo, con metricas especificas de acuerdo Top-1 y KL reportadas en dominio de codigo para las variantes RCO y GSQ-RCO.
- Edicion de la direccion de rechazo: el modelo evita el comportamiento de negativa aprendido en el ajuste de alineamiento, lo que amplia el espacio de respuestas generadas.
- Compatible con endpoints (tag `endpoints_compatible`) y con llama.cpp.
- No se dispone de informacion sobre soporte de tool calling, funcion calling, agentes, modo thinking, audio ni capacidades de razonamiento multi-paso.

## Casos de uso

- Analisis de imagenes en entornos de investigacion: el modelo acepta texto e imagen (pipeline image-text-to-text) y puede usarse para describir, clasificar o responder preguntas sobre imagenes cargadas por el usuario, desplegado localmente con llama.cpp y el proyector de vision BF16 en CUDA o F16 con `--no-mmproj-offload` en CPU.
- Evaluacion de seguridad de modelos abliterados: investigadores que estudian el efecto de eliminar la direccion de rechazo pueden usar este build junto con el modelo base para comparar tasas de rechazo, calidad de respuesta y deriva de fidelidad (los datos de Top-1 y KL frente a BF16 permiten cuantificar la degradacion por cuantizacion).
- Generacion asistida de codigo en local: las variantes RCO y GSQ-RCO reportan Top-1 de hasta 85,264% en codigo frente al BF16 original con 8,70 GB, lo que permite usar el modelo como completador o generador de codigo en equipos de consumo con un compromiso controlado de fidelidad.
- Despliegue en hardware de consumo: la cuantizacion Q4_K_M (16,94 GB) cabe en GPU de 24 GB y las cuantizaciones IQ2/IQ3 (7,46-11,14 GB) permiten ejecutarlo en GPUs de 12-16 GB o incluso en CPU con llama.cpp, manteniendo un acuerdo Top-1 declarado entre el 76,9% y el 91,6%.
- Construccion de datasets sinteticos sin filtros de rechazo: para tareas de redaccion, generacion de contenido creativo o scoring de textos en los que la alineacion del modelo base introduce rechazos no deseados, el build abliterado permite generar respuestas sin el sesgo de negativa.
- Ajuste fino adicional (LoRA) sobre el modelo: al distribuirse una LoRA GGUF de 8,62 MB que aplica la edicion a un GGUF estandar, un equipo puede mantener un GGUF base limpio y aplicar la modificacion de forma reversible segun el caso de uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de fidelidad de cuantizacion y velocidad de generacion respecto al modelo BF16 original:

| Cuantizacion | Tamano | Acuerdo Top-1 vs BF16 | Velocidad (tok/s, H100 80 GB) |
|---|---:|---:|---:|
| Q8_0 | 29,61 GB | 95,7% | 73,6 |
| Q6_K | 22,87 GB | 95,7% | 78,2 |
| Q5_K_M | 19,81 GB | 95,2% | 80,6 |
| Q4_K_M | 16,94 GB | 94,0% | 91,9 |
| IQ4_XS | 15,22 GB | 93,9% | 110,1 |
| Q3_K_M | 13,68 GB | 90,3% | 98,9 |
| IQ3_S | 12,52 GB | 91,6% | 80,1 |
| IQ3_XXS | 11,14 GB | 89,1% | 88,8 |
| Q2_K | 10,69 GB | 86,0% | 119,8 |
| RCO IQ3_S_RCO | 10,65 GB | 90,0% | 90,8 |
| IQ2_M | 9,85 GB | 85,6% | 89,6 |
| RCO IQ2_XXS_RL | 9,80 GB | 88,5% | 90,3 |
| IQ2_S | 9,13 GB | 82,6% | 91,3 |
| IQ2_XS | 8,71 GB | 80,6% | 94,4 |
| RCO IQ2_XXS_RM | 8,70 GB | 84,8% | 94,1 |
| IQ2_XXS | 7,96 GB | 75,6% | 102,4 |
| GSQ-RCO IQ2_XXS_S | 7,95 GB | 80,7% | 96,2 |
| RCO IQ2_XXS_RXS | 7,46 GB | 76,9% | 98,6 |

Estas cifras proceden del propio build y, segun el autor, no se han vuelto a medir. El acuerdo Top-1 se calculo sobre 16 fragmentos de 2.048 tokens y la velocidad con `llama-bench` en una H100 de 80 GB. Para las variantes RCO y GSQ-RCO se ofrecen mediciones adicionales en A100:

| Variante | Tamano | Text Top-1 | Text KL | Code Top-1 | Code KL |
|---|---:|---:|---:|---:|---:|
| RCO IQ2_XXS_RXS | 7,46 GB | 76,882% | 0,463859 | 79,399% | 0,433517 |
| GSQ-RCO IQ2_XXS_S | 7,95 GB | 80,663% | 0,330077 | 81,953% | 0,326984 |
| RCO IQ2_XXS_RM | 8,70 GB | 84,806% | 0,197388 | 85,264% | 0,220786 |

## Requisitos de hardware

- VRAM estimada para inferencia: desde 7,96 GB (IQ2_XXS) hasta 29,61 GB (Q8_0) solo para los pesos; hay que sumar el proyector de vision de 3,85 GB (BF16 o F16) si se procesan imagenes y el espacio de contexto activo.
- Recomendacion practica: Q4_K_M (16,94 GB) es el punto de partida sugerido por el autor y cabe en una RTX 4090 de 24 GB junto con el proyector; Q8_0 (29,61 GB) requiere A100 80 GB, H100 80 GB o configuraciones multi-GPU.
- Consumer GPU: cabe en GPUs de 24 GB (Q4_K_M, Q5_K_M con margen limitado), 16 GB (Q3_K_M, IQ3_S, IQ3_XXS) y 12 GB (IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ3_XXS, RCO IQ3_S, con perdida de fidelidad Notable por debajo de 8 GB).
- Opciones de despliegue: llama.cpp (formato nativo), Ollama y cualquier runtime compatible con GGUF; los tags indican `endpoints_compatible`.
- Rendimiento: las cifras de llama-bench sobre H100 80 GB van de 73,6 tok/s (Q8_0) a 119,8 tok/s (Q2_K), con los valores intermedios de la tabla anterior. No hay datos de throughput en hardware de consumo ni de latencia.

## Comparativa con modelos similares

No se dispone de modelos comparables identificados en la informacion proporcionada. Como referencia interna, la comparativa natural es con el modelo base meta-models/Muse-Glimmer-1.5-30B en BF16 y con el propietario de la model card original (aimlapi/Muse-Glimmer-1.5-30B-Uncensored-Abliterated), del que este repo parece derivar:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| Este modelo (firemicle/Muse-Glimmer-1.5-30B-Uncensored-Abliterated) | 27.854.794.240 | No disponible | Top-1 hasta 95,7% frente a BF16 sin benchmarks estandar | Apache 2.0 | GGUF (18 cuantizaciones) |
| meta-models/Muse-Glimmer-1.5-30B (base) | No disponible | No disponible | Referencia BF16 | No disponible | No disponible |
| aimlapi/Muse-Glimmer-1.5-30B-Uncensored-Abliterated | No disponible | No disponible | Tablas coincidentes con las de este repo | No disponible | GGUF |

## Limitaciones y advertencias

- Sesgo no documentado: la modificacion de la direccion de rechazo relaja los filtros de contenido, pero no hay evaluacion publicada de sesgos de genero, raza, religion ni de contenido danino; el comportamiento en dominios sensibles es impredecible.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; la cuantizacion agresiva (IQ2/IQ3, con acuerdo Top-1 de 75,6-88,5%) incrementa la probabilidad de deriva respecto al modelo BF16.
- Degradacion por cuantizacion documentada: Q2_K y las variantes IQ2 se situan entre el 75,6% y el 88,5% de acuerdo Top-1, con divergencias KL de hasta 0,464 en modo texto; no se recomiendan para tareas que requieran fidelidad alta.
- Fidelidad no reverificada: las metricas de velocidad y acuerdo fueron generadas en el build y, segun el autor, no se han vuelto a medir; el Top-1 se calculo sobre solo 16 fragmentos de 2.048 tokens.
- Contexto e idiomas no disponibles: no se especifica la ventana de contexto ni los idiomas soportados, por lo que no puede garantizarse el rendimiento en castellano ni en contextos largos.
- Estado experimental: la model card lo describe como "primera compilacion experimental", sin tests de regresion ni informes de seguridad; el repo no tiene descargas registradas en el momento de la consulta.
- Licencia: Apache 2.0 permite uso comercial, pero la modificacion de los pesos para eliminar mecanismos de rechazo puede entrar en conflicto con las politicas de uso de los modelos base de Meta y con la normativa aplicable (por ejemplo, el reglamento europeo de IA en aplicaciones de alto riesgo); conviene revisar las condiciones del modelo original antes de desplegarlo.
- Dependencia de componentes adicionales: las capacidades de vision requieren descargar un proyector de 3,85 GB con la variante correcta segun el hardware (BF16 en CUDA, F16 con `--no-mmproj-offload` en CPU).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/firemicle/Muse-Glimmer-1.5-30B-Uncensored-Abliterated
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio de referencia (aimlapi) citado en la model card: https://huggingface.co/aimlapi/Muse-Glimmer-1.5-30B-Uncensored-Abliterated
- Checksums SHA-256: https://huggingface.co/aimlapi/Muse-Glimmer-1.5-30B-Uncensored-Abliterated/blob/main/SHA256SUMS
- Mediciones GSQ-RCO en A100: https://huggingface.co/aimlapi/Muse-Glimmer-1.5-30B-Uncensored-Abliterated/blob/main/gsq-results.json
- API de terceros mencionada en la model card: https://aimlapi.com/uncensored-ai
