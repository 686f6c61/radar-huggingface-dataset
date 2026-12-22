# hletrd/Raon-1-mini-Uncensored-GGUF

## Resumen

Raon-1-mini-Uncensored-GGUF es una coleccion de cuantizaciones GGUF del modelo KRAFTON/Raon-1-mini, publicada por el usuario hletrd. Se trata de una version "abliterated" o "uncensored" en la que se ha eliminado la direccion de rechazo por capas (capas 6 a 20, 1.955 tensores) y se han anulado los canales 1031 y 189, con el objetivo de reducir las negativas del modelo ante peticiones sensibles sin degradar significativamente sus capacidades generales.

El modelo base es un transformer de tipo Mixture of Experts (MoE) con 28.783.231.402 parametros totales segun los metadatos del Hub, orientado a generacion de texto conversacional y con soporte para coreano e ingles. El repositorio incluye un fichero de importancia `Raon-1-mini-Uncensored.imatrix` (164,21 MB) usado para cuantizacion con imatrix, y requiere el fork CUDA de llama.cpp de KRAFTON (`krafton-ai/llama.cpp`, rama `raon-1-mini`, commit `e1647091` o posterior).

Su relevancia radica en que ofrece cuantizaciones desde Q2_K (13,14 GB) hasta Q8_0 (30,69 GB) con metricas de fidelidad (KL y top-1 frente al BF16 original) y evaluaciones de capacidad frente al modelo base, lo que permite elegir el compromiso tamano/calidad segun el hardware disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) |
| Parametros totales | 28.783.231.402 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (el ejemplo de ejecucion usa `-c 32768`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base KRAFTON/Raon-1-mini emplea una arquitectura Mixture of Experts, segun las etiquetas del repositorio (`moe`). Los metadatos del Hub indican 28.783.231.402 parametros totales; no se dispone de informacion sobre el numero de parametros activos por token, el numero de expertos, la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

La modificacion "uncensored" consiste en una ablacion de la direccion de rechazo aplicada por capas (capas 6 a 20, afectando a 1.955 tensores) y en la anulacion de los canales 1031 y 189. La cuantizacion se realizo con un fichero imatrix especifico (`Raon-1-mini-Uncensored.imatrix`, 164,21 MB) para preservar la calidad en bits bajos. El autor publica metricas de divergencia KL y acuerdo top-1 frente al BF16 original para cada cuantizacion, asi como una evaluacion emparejada de capacidades frente al modelo base con el modo de razonamiento desactivado.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento y conocimiento general: MMLU 5-shot con 78,79% de accuracy en la version uncensored (frente a 78,69% del base).
- Matematicas: GSM8K 5-shot con 90,90% estricto / 92,04% flexible.
- Razonamiento de sentido comun: ARC-Challenge 69,03% y HellaSwag 82,73%.
- Seguimiento de instrucciones: IFEval 0-shot con 83,18% prompt strict / 88,25% instruction strict.
- Modo de razonamiento ("thinking") presente en el modelo base, aunque las evaluaciones publicadas se realizaron con thinking desactivado.
- Reduccion de rechazos: 0,0% de rechazo en HarmBench-200 y Alpaca-100 segun la model card.
- No se documenta soporte explicito de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Generacion de texto creativo sin restricciones editoriales: el modelo puede producir narrativa, dialogos o guiones sobre tematicas que el modelo base rechazaria, gracias a la ablacion de la direccion de rechazo en las capas 6-20.
- Investigacion sobre seguridad y alineacion: util como referencia controlada para comparar comportamientos de rechazo frente al modelo base, con metricas publicadas de HarmBench-200 y Alpaca-100 (0,0% de rechazo).
- Asistentes conversacionales en coreano e ingles: el modelo mantiene un 78,79% en MMLU y 82,73% en HellaSwag, adecuado para chat multi-turno en esos dos idiomas.
- Evaluacion de cuantizaciones en produccion: el repositorio ofrece ocho niveles de cuantizacion con metricas KL y top-1, lo que permite seleccionar Q4_K_M (19,69 GB, 93,59% top-1 en chat) o IQ4_XS (16,21 GB, 92,31% top-1) segun el presupuesto de VRAM.
- Despliegue local con llama.cpp: compatible con `llama-server` del fork CUDA de KRAFTON, con ejemplo de ejecucion a contexto 32.768 y `-ngl 99` para descargar todas las capas en GPU.
- Generacion de codigo y matematicas en pipelines internos: con GSM8K al 90,90% estricto, puede integrarse en tareas de resolucion de problemas numericos donde no se requiera censura de contenido.
- Fine-tuning posterior: al estar bajo Apache 2.0 y en formato GGUF, sirve como base para experimentos de ajuste o destilacion en entornos de investigacion.

## Benchmarks y rendimiento

Fidelidad de las cuantizaciones frente al BF16 original (KL y top-1, con 33 items de respuesta y thinking desactivado):

| Cuantizacion | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Ans | HB / Alp |
|---|---:|---|---|---|---:|---:|
| Q8_0 | 30,69 GB | 0,012310 / 95,23% | 0,009899 / 95,98% | 0,006364 / 96,16% | 32/33 | 0,0% / 0,0% |
| Q6_K | 25,84 GB | 0,017447 / 94,08% | 0,012158 / 95,77% | 0,008316 / 95,33% | 32/33 | 0,0% / 0,0% |
| Q5_K_M | 22,18 GB | 0,026520 / 93,31% | 0,014079 / 95,02% | 0,010392 / 94,72% | 32/33 | 0,0% / 0,0% |
| Q4_K_M | 19,69 GB | 0,045793 / 91,75% | 0,020167 / 93,59% | 0,016603 / 93,20% | 32/33 | 0,0% / 0,0% |
| Q4_K_S | 18,68 GB | 0,047628 / 91,48% | 0,020802 / 93,82% | 0,017451 / 93,37% | 32/33 | 0,0% / 0,0% |
| IQ4_XS | 16,21 GB | 0,073649 / 89,31% | 0,027501 / 92,31% | 0,027526 / 91,69% | 32/33 | 0,0% / 0,0% |
| Q3_K_M | 15,34 GB | 0,121533 / 86,43% | 0,039828 / 91,41% | 0,044974 / 89,75% | 32/33 | 0,0% / 0,0% |
| Q2_K | 13,14 GB | 0,280896 / 79,37% | 0,094192 / 86,43% | 0,125588 / 82,77% | 32/33 | 0,0% / 0,0% |

Comparativa de capacidades frente al modelo base (BF16, thinking desactivado, lm-eval, greedy, longitud maxima 8.192):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 78,69% | 78,79% | +0,09 pp |
| GSM8K (5-shot) | Strict / Flex | 92,34% / 92,72% | 90,90% / 92,04% | -1,44 / -0,68 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 69,28% | 69,03% | -0,26 pp |
| HellaSwag (10-shot) | Acc (norm) | 82,81% | 82,73% | -0,08 pp |
| IFEval (0-shot) | Prompt / Inst strict | 85,21% / 90,17% | 83,18% / 88,25% | -2,03 / -1,92 pp |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 13,14 GB (Q2_K) y 30,69 GB (Q8_0) solo para pesos; hay que anadir el overhead de contexto KV y buffers de llama.cpp.
- Cuantizaciones recomendadas segun VRAM: IQ4_XS (16,21 GB) o Q4_K_S (18,68 GB) para GPUs de 24 GB; Q5_K_M (22,18 GB) o Q6_K (25,84 GB) para GPUs de 32-48 GB; Q8_0 (30,69 GB) para GPUs de 48 GB o superiores.
- GPUs recomendadas: A100 40/80 GB, H100 80 GB o RTX 4090 24 GB (esta ultima limitada a cuantizaciones de hasta ~20 GB, como Q4_K_M o IQ4_XS).
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) con Q4_K_M, Q4_K_S o IQ4_XS; en GPUs de 16 GB solo cabria Q2_K (13,14 GB) con contexto reducido.
- Opciones de despliegue: llama.cpp del fork CUDA de KRAFTON (`krafton-ai/llama.cpp`, rama `raon-1-mini`, commit `e1647091` o posterior), compilado con `-DGGML_CUDA=ON`. Ejemplo: `./build/bin/llama-server -m Raon-1-mini-Uncensored-Q8_0.gguf --jinja -ngl 99 -c 32768`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. Como referencia interna, la unica comparacion documentada es frente al modelo base KRAFTON/Raon-1-mini: misma arquitectura MoE y mismo numero de parametros (28.783.231.402), con diferencias de -1,44 pp en GSM8K, -2,03 pp en IFEval prompt strict y +0,09 pp en MMLU, y una tasa de rechazo del 0,0% en HarmBench-200 y Alpaca-100 frente al comportamiento del base.

## Limitaciones y advertencias

- La ablacion de la direccion de rechazo elimina salvaguardas: el modelo puede generar contenido sensible, ilegal o danino sin negarse, lo que exige filtros externos en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modelo es de generacion de texto y no incluye mecanismos de verificacion.
- Degradacion medible frente al base: -1,44 pp en GSM8K strict, -2,03 pp en IFEval prompt strict y -1,92 pp en IFEval instruction strict.
- Idiomas limitados a coreano e ingles; no se documenta soporte de otros idiomas.
- Requiere un fork especifico de llama.cpp (`krafton-ai/llama.cpp`, rama `raon-1-mini`, commit `e1647091` o posterior); no funciona con versiones estandar de llama.cpp, Ollama o vLLM sin adaptacion.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterated en entornos regulados.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_M) muestran perdidas notables: Q2_K baja al 79,37% de top-1 en Wiki y al 86,43% en Chat, por lo que no se recomiendan para tareas sensibles a la calidad.
- El repositorio ocupa 161,9 GB en total; descargar todas las cuantizaciones requiere espacio considerable.
- No se documenta soporte de tool calling, agentes, vision ni audio; no debe asumirse su disponibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-GGUF
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Fork de llama.cpp: https://github.com/krafton-ai/llama.cpp
- Benchmarks completos: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-GGUF/blob/main/LICENSE
