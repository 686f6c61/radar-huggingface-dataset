# Ikjotsingh27/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16

## Resumen

NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 es un modelo de lenguaje de 4.116.202.816 parametros (~4B) desarrollado por NVIDIA Labs (Nemotron) y publicado el 22 de diciembre de 2026. Se trata de un modelo de tipo *looped* (recurrente por bloques) construido sobre una arquitectura hibrida de Gated Delta Product (GDP) y atencion, entrenado con Elastic Latent Recurrence. Su propuesta central es escalar el computo de inferencia repitiendo un bloque compartido de capas un numero variable de veces (k de 1 a 4), sin anadir parametros ni cambiar de checkpoint.

La relevancia del modelo radica en que permite ajustar el presupuesto de computo por peticion: mas bucles mejoran la precision en razonamiento y reducen el numero de tokens generados, lo que lo hace competitivo frente a modelos de mayor tamano en tareas como AIME25, SWE-bench Verified, IMO-AnswerBench o AA-LCR. Ademas, incorpora decodificacion autoespeculativa (el mismo checkpoint redacta a 1 bucle y verifica a un numero mayor) y cache KV de ultimo bucle, que mantiene la memoria de atencion en el tamano de un solo bucle independientemente de k.

El modelo se distribuye en BF16 (este repositorio, 8,3 GB), NVFP4 y GGUF, con licencia OpenMDW-1.1 y soporte unicamente para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped hybrid gated delta product (GDP) + atencion, con Elastic Latent Recurrence |
| Parametros totales | 4.116.202.816 (~4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantizacion | BF16 (este repo), NVFP4 y GGUF (mencionados en la model card) |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW License Agreement, version 1.1 (openmdw-1.1) |
| Formato de pesos | safetensors (BF16); GGUF y NVFP4 en otras distribuciones |
| Precision de referencia | BF16 |
| Libreria | transformers |
| Pipeline | text-generation |
| Fecha de publicacion | 22 de diciembre de 2026 |
| Tamano del repositorio | 8,3 GB |
| Uso comercial | Permitido (la model card indica "ready for commercial or non-commercial use") |

## Arquitectura y entrenamiento

Dory2.0 emplea una arquitectura hibrida compuesta por un bloque de entrada de 14 capas, un bloque compartido de 24 capas que se ejecuta k veces (k entre 1 y 4, elegido por peticion), un bloque de salida de 14 capas y la cabeza LM. En cada bucle se reinyecta la salida del bloque de entrada (h^in) y se anade una condicion de bucle c_i que codifica la posicion del bucle y el presupuesto de bucles. La parte recurrente combina Gated Delta Product (GDP) con atencion, lo que permite mantener estado recurrente y atencion en el mismo bloque reutilizado.

El entrenamiento se realizo con Elastic Latent Recurrence, un esquema que permite al modelo operar con distintos numeros de bucles sin reentrenar, y se apoya en los datasets de NVIDIA `nvidia/nemotron-pre-training-datasets` y `nvidia/nemotron-post-training-v3`. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; las fechas de corte de los datos aparecen como TODO en la model card. Como innovaciones tecnicas destacan la cache KV de ultimo bucle (memoria de atencion constante respecto a k), la decodificacion autoespeculativa sin modelo borrador separado, y la eficiencia en tokens: el computo extra se invierte en "pensar" en espacio latente en lugar de alargar la salida.

## Capacidades

- Generacion de texto en ingles con razonamiento de multiples pasos.
- Razonamiento matematico y de competicion (AIME25, AIME26, IMO-AnswerBench).
- Ingenieria de software y resolucion de issues (SWE-bench Verified).
- Tareas agente y de conocimiento profesional (τ³-Banking, GDPval, AA-LCR).
- Ajuste del computo de inferencia por peticion mediante el numero de bucles (k = 1 a 4).
- Decodificacion autoespeculativa usando el mismo checkpoint como borrador y verificador.
- Cache KV de ultimo bucle para contener la memoria de atencion.
- Contexto largo de hasta 256K tokens.
- No se documenta soporte de tool calling, function calling, vision, audio ni modo de razonamiento explicito con etiquetas think en la informacion disponible.

## Casos de uso

- Razonamiento matematico de competicion: con k=4 el modelo alcanza 94,6 en AIME25 (frente a 74,8 con k=1), por lo que sirve para resolver problemas de olimpiada o verificacion matematica en pipelines de evaluacion, ajustando el numero de bucles segun la dificultad del problema.
- Resolucion de issues de software: con k=4 obtiene 65,5 en SWE-bench Verified (47,1 con k=1), adecuado para agentes de reparacion de codigo en repositorios donde se prioriza la tasa de exito sobre el coste por token.
- Atencion al cliente y banca automatizada: el modelo lidera τ³-Banking entre los modelos comparados, por lo que puede gestionar dialogos multi-turno con contexto de hasta 256K tokens en escenarios financieros.
- Despliegue con presupuesto de computo variable: un mismo checkpoint sirve para peticiones rapidas (k=1) y peticiones de alta precision (k=4), lo que simplifica la infraestructura de un servicio que atiende consultas de distinta dificultad.
- Generacion de codigo en produccion con coste controlado: a k=2 el modelo reduce el coste por tarea resuelta en la mayoria de benchmarks frente a k=1, gracias a salidas mas cortas y mayor tasa de finalizacion.
- Servicio de inferencia con memoria limitada: la cache KV de ultimo bucle mantiene la huella de memoria de atencion en la de un solo bucle, util para servir contexto largo (hasta 256K) en GPUs con VRAM ajustada.
- Aceleracion de decodificacion en servidores: la decodificacion autoespeculativa permite acelerar la generacion sin desplegar un modelo borrador adicional, reduciendo el numero de artefactos a mantener.
- Evaluacion comparativa de modelos pequenos: sirve como referencia de 4B para medir el efecto del computo elastico frente a modelos de mayor tamano como Qwen3.5 9B o Gemma4 12B.

## Benchmarks y rendimiento

La model card publica resultados parciales en el texto y una tabla completa en imagen (`dory_benchmark_table.png`) cuyo contenido no esta disponible en texto. Los datos numericos explicitos son:

| Benchmark | Dory2.0-4B K=1 | Dory2.0-4B K=4 | Mejora |
|---|---|---|---|
| AIME25 | 74,8 | 94,6 | +19,8 |
| SWE-bench Verified | 47,1 | 65,5 | +18,4 |
| GDPval (knowledge work, Elo) | 651 | no disponible | no disponible |

La model card afirma que, con cuatro bucles, Dory2.0-4B obtiene la puntuacion mas alta entre los modelos comparados en τ³-Banking, AIME25, AIME26, IMO-AnswerBench y AA-LCR, incluyendo modelos con mas parametros. Los modelos de comparacion citados son Qwen3.5 4B, Qwen3.5 9B, Gemma4 12B, Gemma4 26B-A4B y Qwen3.6 35B-A3B, pero sus cifras concretas no estan disponibles en el texto extraido. No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 8,3 GB solo de pesos (tamano del repositorio), mas cache KV y activaciones; con contexto de 256K la memoria de atencion puede crecer de forma significativa, aunque la cache KV de ultimo bucle la mantiene en el tamano de un bucle.
- VRAM estimada en NVFP4: no disponible en la informacion proporcionada, pero al ser una cuantizacion de 4 bits se espera una huella de pesos sustancialmente menor que BF16.
- VRAM estimada en GGUF: no disponible; depende de la cuantizacion elegida (no se detallan los niveles disponibles).
- GPU recomendadas: no se especifican en la model card. Por tamano de pesos, el modelo en BF16 cabe en GPU de consumo de gama alta (24 GB o mas) y en GPU de datacenter como A100, H100 o L40S; no se confirma compatibilidad con GPU de menor VRAM.
- Cabe en GPU de consumo: si, en BF16 en tarjetas de 24 GB o superiores; en cuantizaciones GGUF/NVFP4 deberia caber en tarjetas de menor VRAM, aunque no se dan cifras.
- Opciones de despliegue: transformers (libreria declarada); la model card menciona formatos GGUF y NVFP4, por lo que llama.cpp u Ollama serian viables para GGUF, aunque no se documenta explicitamente el soporte en esas herramientas. No se menciona vLLM ni TGI.
- Latencia y throughput: no disponibles. La model card indica que la decodificacion autoespeculativa acelera la decodificacion y que k=2 reduce el coste por tarea resuelta en la mayoria de benchmarks, pero sin cifras de latencia o tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dory2.0-4B | ~4B | 256K | AIME25 94,6 y SWE-bench Verified 65,5 con k=4; lidera τ³-Banking, AIME25, AIME26, IMO-AnswerBench y AA-LCR segun la model card | OpenMDW-1.1 | BF16, NVFP4, GGUF |
| Qwen3.5 4B | 4B | no disponible | no disponible en la informacion | no disponible | no disponible |
| Qwen3.5 9B | 9B | no disponible | no disponible en la informacion | no disponible | no disponible |
| Gemma4 12B | 12B | no disponible | no disponible en la informacion | no disponible | no disponible |
| Gemma4 26B-A4B | 26B (MoE, 4B activos) | no disponible | no disponible en la informacion | no disponible | no disponible |
| Qwen3.6 35B-A3B | 35B (MoE, 3B activos) | no disponible | no disponible en la informacion | no disponible | no disponible |

Los modelos de comparacion aparecen en la tabla de benchmarks de la model card, pero sus cifras concretas no estan disponibles en el texto extraido. No se dispone de datos de parametros, contexto ni licencia de esos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- La model card no detalla sesgos conocidos ni riesgos de alucinacion; como todo modelo de lenguaje, puede generar contenido incorrecto y requiere validacion en produccion.
- Las fechas de corte de los datos de preentrenamiento y postentrenamiento aparecen como TODO en la model card, por lo que no se conoce la frescura de los datos.
- No se documenta soporte de tool calling, function calling, vision ni audio, lo que limita su uso en agentes que requieran esas capacidades.
- El rendimiento depende del numero de bucles: con k=1 las metricas son notablemente inferiores (AIME25 74,8 frente a 94,6 con k=4), por lo que hay que elegir k con cuidado segun el caso de uso.
- El coste por token aumenta con k; la model card solo afirma que a k=2 el coste por tarea resuelta baja en la mayoria de benchmarks, sin cifras.
- La licencia OpenMDW-1.1 permite uso comercial segun la model card, pero conviene revisar el texto completo de la licencia antes de desplegar.
- El repositorio tiene 0 descargas y 0 likes y el autor del Hub es Ikjotsingh27 (no la organizacion oficial de NVIDIA), por lo que conviene verificar la procedencia de los pesos frente a la publicacion oficial de NVIDIA.
- No se dispone de datos de latencia, throughput ni requisitos de hardware detallados por GPU.

## Enlaces

- Hugging Face: https://huggingface.co/Ikjotsingh27/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Blog de NVIDIA: https://research.nvidia.com/labs/nemotron/dory2.0/
- Paper (arXiv): https://arxiv.org/abs/2610.12582
- Pagina de desarrollador Nemotron: https://developer.nvidia.com/nemotron
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Texto de la licencia OpenMDW-1.1: https://raw.githubusercontent.com/OpenMDW/OpenMDW/refs/heads/main/1.1/LICENSE.OpenMDW-1.1
- Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- Dataset de preentrenamiento: https://huggingface.co/datasets/nvidia/nemotron-pre-training-datasets
- Dataset de postentrenamiento: https://huggingface.co/datasets/nvidia/nemotron-post-training-v3
