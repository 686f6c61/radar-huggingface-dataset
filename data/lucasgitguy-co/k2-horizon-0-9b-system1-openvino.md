# Lucasgitguy-co/K2-Horizon-0.9B-System1-OpenVINO

## Resumen

K2-Horizon-0.9B-System1-OpenVINO es la version en formato OpenVINO IR del modelo de generacion de texto K2-Horizon-0.9B-System1, publicado por el usuario Lucasgitguy-co. Se trata de una cuantizacion del modelo base de 0,9 mil millones de parametros, exportada con `optimum-intel` y comprimida con NNCF mediante la herramienta `lvw-calibrate`, con el objetivo de ejecutar inferencia en CPUs, GPUs y NPUs de Intel, asi como en CPUs de Apple silicon. El repositorio contiene dos variantes: pesos en int8 (1041 MiB) y en int4 (636 MiB, con cuantizacion awq y estimacion de escalas calibrada con wikitext2).

La relevancia de esta ficha radica en que permite desplegar un modelo de 0,9B en hardware sin GPU dedicada, con una perdida de calidad medida y cuantificada frente al modelo BF16 original. El autor reporta divergencia KL (KLD) media de 0,0049 para int8 y 0,0929 para int4 sobre 8.160 tokens de evaluacion, asi como tasas de coincidencia del token mas probable del 96,0 % y 86,1 % respectivamente. Es un modelo pequeno, en ingles, con licencia Apache 2.0, pensado para entornos de inferencia local y edge.

Al estar basado en un modelo base de autor particular y con un volumen de descargas muy bajo (46 descargas y 1 like en el momento de la consulta), se trata de un artefacto experimental mas que de un modelo de produccion consolidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, compatible tensor a tensor con Llama (se exporto con `model_type: llama`) |
| Parametros totales | 0,9B (segun el nombre del modelo; no se detalla en la model card) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (pesos int8) e int4 (pesos int4 con NNCF awq + scale-estimation, calibracion wikitext2) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | OpenVINO IR (repositorio de 1,7 GB; int8: 1041 MiB; int4: 636 MiB) |

## Arquitectura y entrenamiento

El modelo base K2-Horizon-0.9B-System1 es un transformer denso de 0,9B de parametros. La model card indica que la version densa de K2-Horizon es equivalente a Llama "tensor a tensor": el codigo original y la vista Llama produjeron logits identicos, motivo por el cual la exportacion a OpenVINO se realizo con una copia de la configuracion con `model_type: llama`, ya que `optimum-intel` no reconoce el tipo `k2_horizon`.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO en la informacion proporcionada. La model card referencia un dataset de destilacion (`Lucasgitguy-co/k2-horizon-system1-distill`) y una carpeta `training/` que explica como se entreno el modelo y como hacer fine-tuning, pero no se incluyen cifras concretas. La cuantizacion se realizo con NNCF sobre un conjunto de calibracion propio, evaluado sobre texto retenido de 32 fragmentos de 512 tokens (8.160 tokens puntuados).

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Inferencia en CPU, GPU y NPU de Intel, y en CPU de Apple silicon mediante OpenVINO.
- Dos niveles de compresion (int8 e int4) que permiten ajustar el equilibrio entre calidad y huella de memoria.
- Integracion con el ecosistema Hugging Face a traves de `optimum.intel.OVModelForCausalLM` y el tokenizer estandar de Transformers.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Inferencia local en equipos sin GPU: el modelo en int8 (1041 MiB) o int4 (636 MiB) puede ejecutarse en CPU de portatiles o mini-PC con OpenVINO, ideal para prototipos de generacion de texto sin hardware dedicado.
- Despliegue en dispositivos edge con NPU Intel: al estar exportado a OpenVINO IR, es apto para plataformas Intel con NPU integrada, donde un modelo de 0,9B cabe holgadamente.
- Completado de texto y generacion de respuestas cortas en aplicaciones de bajo coste: la naturaleza densa y el tamano reducido permiten latencias bajas en generacion (17-21 tok/s en CPU de Apple M4 segun el benchmark del autor).
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye conjuntos de calibracion, retencion, resultados y scripts (`lm_kld.py`) para reproducir la comparativa entre int8, int4, MLX y GGUF, util para investigadores que estudian el impacto de la compresion.
- Base para fine-tuning experimental: la carpeta `training/` documenta el proceso de ajuste, por lo que sirve como punto de partida para adaptar un modelo pequeno en ingles a una tarea concreta.
- Integracion en pipelines de IA en entornos de empresa con hardware Intel: al usar OpenVINO y `optimum-intel`, encaja en infraestructuras ya basadas en el stack de Intel sin necesidad de CUDA.

## Benchmarks y rendimiento

El autor publica una comparativa de divergencia KL frente al modelo BF16 original (`K2-Horizon-0.9B-System1`, commit `ad93c2b` en PyTorch) sobre 8.160 tokens de texto retenido. Valores mas bajos son mejores.

| Variante | KLD media | Percentil 99 | Coincidencia de token mas probable | tok/s |
|---|---:|---:|---:|---:|
| MLX 8bit | 0,0020 | 0,012 | 98,1 % | 84,9 |
| MLX 4bit | 0,1586 | 1,142 | 82,5 % | 133,4 |
| OpenVINO int8 (CPU) (este repo) | 0,0049 | 0,027 | 96,0 % | 20,8 |
| OpenVINO int4 (CPU) (este repo) | 0,0929 | 0,726 | 86,1 % | 17,4 |

Como referencia, la model card indica que la tabla GGUF del mismo autor, medida sobre el mismo texto con llama.cpp, reporta Q4_K_M con KLD media de 0,0802 en modo plano y 0,0161 en modo dinamico. Las velocidades se midieron con 128 tokens nuevos, decodificacion greedy, en un Apple M4 de 16 GB (MLX en GPU y OpenVINO en CPU). No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio pesa 1,7 GB en total; la variante int8 ocupa 1041 MiB y la int4, 636 MiB en disco. La memoria en ejecucion sera del orden de la huella del modelo en pesos mas el consumo del contexto, no cuantificado en la informacion disponible.
- Hardware objetivo: CPUs, GPUs y NPUs de Intel, y CPUs de Apple silicon (la model card cita un Apple M4 con 16 GB en su benchmark).
- GPU de consumo: no se documenta compatibilidad con GPU NVIDIA en esta ficha; la ejecucion se plantea en OpenVINO sobre Intel o Apple silicon.
- Opciones de despliegue: `optimum.intel.OVModelForCausalLM` (libreria `openvino`); no se documentan despliegues con vLLM, llama.cpp, Ollama o TGI para esta version concreta.
- Latez y throughput estimados: 20,8 tok/s en int8 y 17,4 tok/s en int4 sobre CPU de Apple M4 con generacion greedy de 128 tokens, segun el benchmark del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| K2-Horizon-0.9B-System1-OpenVINO (este) | 0,9B | no disponible | Apache 2.0 | OpenVINO IR (int8/int4) | Repo Hugging Face, 46 descargas |
| K2-Horizon-0.9B-System1 (base BF16) | 0,9B | no disponible | Apache 2.0 | Transformers/BF16 | Repo Hugging Face del mismo autor |
| K2-Horizon-0.9B-System1-GGUF | 0,9B | no disponible | Apache 2.0 | GGUF (Q4_K_M, dinamico) | Repo Hugging Face del mismo autor |

No se dispone de modelos comparables externos con datos verificados en la informacion proporcionada. Las alternativas documentadas son variantes del mismo modelo base en otros formatos (BF16, GGUF y MLX), cuyos resultados de KLD se incluyen en la seccion de benchmarks.

## Limitaciones y advertencias

- Modelo de autor particular con un unico contribuyente y volumen muy bajo de descargas (46) y likes (1): no hay evidencia de uso en produccion ni mantenimiento garantizado.
- Solo soporta ingles (`language: en`); no se documenta soporte multilingue.
- La longitud de contexto no se indica en la model card.
- Riesgo de alucinacion relevante por el tamano reducido (0,9B) y por carecer de documentacion sobre datos de entrenamiento, alineacion o filtrado.
- La exportacion requiere reetiquetar el `model_type` como `llama`; modificaciones al modelo base o a la configuracion pueden romper la compatibilidad.
- No se documentan sesgos conocidos ni evaluaciones de seguridad; en un modelo entrenado con una destilacion no especificada, el comportamiento fuera del dominio de entrenamiento es incierto.
- La licencia Apache 2.0 permite uso comercial, pero se desconoce la procedencia del modelo base por encima de lo indicado (`Lucasgitguy-co/K2-Horizon-0.9B-System1`); conviene auditar el modelo padre antes de usarlo en produccion.
- Las metricas de calidad se limitan a divergencia KL frente al BF16; no hay evaluaciones de tareas como razonamiento, codigo o matematicas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1-OpenVINO
- Modelo base: https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1-GGUF
- Dataset de destilacion: https://huggingface.co/datasets/Lucasgitguy-co/k2-horizon-system1-distill
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
- Script de evaluacion KLD: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
