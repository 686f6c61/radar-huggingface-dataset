# Lucasgitguy-co/LvW-Dictate-1.5B-OpenVINO

## Resumen

LvW-Dictate-1.5B-OpenVINO es la distribucion en formato OpenVINO IR del modelo LvW-Dictate-1.5B, publicada por Lucasgitguy-co. No se trata de un modelo nuevo, sino de una version cuantizada y exportada del modelo base mediante optimum-intel y comprimida con NNCF, pensada para ejecutarse en CPUs, GPUs y NPUs de Intel, asi como en CPUs de Apple silicon. El repositorio incluye dos variantes: una en int8 (1041 MiB) y otra en int4 (636 MiB) con calibracion AWQ y estimacion de escala sobre wikitext2.

El modelo base emplea una arquitectura denominada K2-Horizon, que segun la model card es tensorialmente identica a Llama en su variante densa: la exportacion se realizo con una copia del config con `model_type: llama` porque optimum-intel no reconoce `k2_horizon`, y el autor afirma que ambos caminos producen logits identicos. Con 1.500 millones de parametros, el modelo se posiciona en la gama de modelos pequenos orientados a tareas de dictado y generacion de texto en entornos de borde.

La relevancia de esta publicacion es practica: ofrece una via de despliegue en hardware Intel sin GPU dedicada, con metricas de divergencia KL frente al modelo BF16 original y velocidades medidas en un Apple M4. El repo tiene un volumen de descargas muy bajo (19) y no cuenta con likes, lo que sugiere un proyecto reciente y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | K2-Horizon (densa; tensorialmente equivalente a Llama, exportada como `model_type: llama`) |
| Parametros totales | 1.5B (segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (pesos int8); int4 (pesos int4 con NNCF AWQ + estimacion de escala, calibracion wikitext2) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (carpetas `int8/` e `int4/`), exportado con optimum-intel |

## Arquitectura y entrenamiento

La arquitectura del modelo base es K2-Horizon en variante densa. La model card del repositorio OpenVINO no describe en detalle la arquitectura interna, pero si indica que el codigo original y la vista Llama generan logits identicos, lo que implica que la topologia es equivalente a un transformer tipo Llama. El repositorio incluye una carpeta `training/` que explica como se entreno el modelo y como hacer fine-tuning, aunque el contenido de esa documentacion no se detalla en la informacion disponible.

En cuanto al proceso de cuantizacion, la variante int4 emplea AWQ junto con estimacion de escala de NNCF, calibrada sobre wikitext2. La variante int8 solo cuantiza pesos. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La herramienta de calibracion y exportacion es lvw-calibrate, publicada en GitHub por el mismo autor.

## Capacidades

- Generacion de texto autoregresiva en formato causal LM, segun la API `OVModelForCausalLM` empleada en el ejemplo de uso.
- Ejecucion en CPU, GPU y NPU de Intel mediante OpenVINO, y en CPU de Apple silicon.
- Dos niveles de compresion que permiten ajustar el equilibrio entre calidad y huella de memoria: int8 para maxima fidelidad e int4 para despliegues con menos memoria.
- El nombre del modelo (Dictate) sugiere orientacion a tareas de dictado o transcripcion asistida, aunque la model card no documenta explicitamente capacidades de audio ni de reconocimiento de voz.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Despliegue en portatiles y equipos de sobremesa con CPU Intel sin GPU dedicada: la variante int8 (1041 MiB) o int4 (636 MiB) permite ejecutar inferencia local con OpenVINO Runtime, sin necesidad de CUDA ni de memoria de video.
- Aplicaciones de dictado y escritura asistida en local: dado el nombre del modelo y su tamano reducido, encaja en herramientas de escritorio que transforman o completan texto sin enviar datos a la nube, lo que reduce riesgos de privacidad.
- Procesamiento por lotes en servidores con NPU Intel: la exportacion a OpenVINO permite aprovechar aceleradores integrados en plataformas Intel para tareas de generacion de texto de baja latencia y bajo consumo.
- Prototipado rapido con optimum-intel: el ejemplo de la model card muestra que basta con `OVModelForCausalLM.from_pretrained` para cargar el modelo en pocas lineas, lo que facilita pruebas de concepto y evaluaciones comparativas.
- Evaluacion de tecnicas de cuantizacion: el repositorio publica metricas de divergencia KL frente al BF16, lo que lo convierte en un caso de referencia para estudiar el impacto de int8 e int4 en modelos de 1.5B.
- Fine-tuning y reexportacion: la carpeta `training/` documenta como adaptar el modelo base y, junto con lvw-calibrate, permite regenerar las variantes OpenVINO con un conjunto de calibracion propio.
- Inferencia en Apple silicon: aunque el formato es OpenVINO, la model card indica que las variantes corren en CPUs de Apple, lo que habilita pruebas en Mac sin hardware Intel.

## Benchmarks y rendimiento

La model card publica una comparativa de divergencia KL frente al modelo BF16 original (commit `3c46930`, ejecutado en PyTorch) sobre el texto retenido `calibration/heldout.txt`, con 32 fragmentos de 512 tokens y puntuando la segunda mitad de cada uno (8.160 tokens). La velocidad se midio generando 128 tokens nuevos en modo greedy sobre un Apple M4 con 16 GB (MLX en GPU, OpenVINO en CPU).

| Variante | KLD media | Percentil 99 | Mismo token top | tok/s |
|---|---:|---:|---:|---:|
| MLX 8bit | 0.0030 | 0.015 | 96.9% | 75.0 |
| MLX 4bit | 0.2803 | 1.640 | 72.3% | 125.1 |
| OpenVINO int8 (CPU) (este repo) | 0.0076 | 0.036 | 94.6% | 30.5 |
| OpenVINO int4 (CPU) (este repo) | 0.1377 | 0.806 | 80.7% | 21.0 |

Como referencia, la model card cita la tabla GGUF medida sobre el mismo texto con llama.cpp: Q4_K_M con KLD 0.1144 en modo plano y 0.0221 en modo dinamico. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria estimada: la variante int8 ocupa 1041 MiB en disco y la int4 636 MiB; la memoria en tiempo de ejecucion sera algo superior por el estado del runtime y la cache KV, aunque no se especifica en la model card.
- GPU recomendadas: no se documentan GPU dedicadas; el objetivo declarado son CPUs, GPUs integradas y NPUs de Intel, ademas de CPUs de Apple silicon.
- Cabe en hardware de consumo: si, en equipos con CPU Intel moderna o Apple silicon con al menos unos pocos GB de RAM libre. No se requiere GPU.
- Opciones de despliegue: OpenVINO Runtime a traves de optimum-intel (`OVModelForCausalLM`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este repositorio, aunque existe una version GGUF separada del modelo base.
- Latencia y throughput: 30,5 tok/s para int8 y 21,0 tok/s para int4 en CPU de Apple M4 con generacion greedy de 128 tokens. No hay datos de rendimiento en hardware Intel.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LvW-Dictate-1.5B-OpenVINO (este) | 1.5B | no disponible | OpenVINO IR int8/int4 | Apache 2.0 | Optimizado para CPU/GPU/NPU Intel |
| LvW-Dictate-1.5B (base) | 1.5B | no disponible | PyTorch (BF16) | Apache 2.0 | Referencia de calidad para las metricas KLD |
| LvW-Dictate-1.5B-GGUF | 1.5B | no disponible | GGUF (Q4_K_M, dinamico) | Apache 2.0 | Mismo modelo para llama.cpp; KLD 0.0221 en cuantizacion dinamica |
| MLX 8bit / 4bit (mismo modelo) | 1.5B | no disponible | MLX | Apache 2.0 | Variantes para Apple silicon con GPU; 75,0 y 125,1 tok/s |

No se dispone de comparaciones con modelos de otros autores de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad del modelo base.
- No se especifican los idiomas soportados, por lo que no puede garantizarse un rendimiento adecuado en castellano ni en otros idiomas sin evaluacion previa.
- La longitud de contexto no esta disponible; conviene determinarla experimentalmente antes de usarlo en tareas que requieran ventanas largas.
- La cuantizacion int4 degrada notablemente la fidelidad: KLD media de 0.1377 frente a 0.0076 en int8, y solo un 80,7% de coincidencia en el token top. Para tareas sensibles a la calidad, se recomienda int8.
- El modelo base tiene solo 1.5B parametros, lo que limita su capacidad de razonamiento complejo y de codigo en comparacion con modelos mayores.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el autor no ofrece garantias sobre el rendimiento en produccion ni sobre el cumplimiento normativo en dominios regulados.
- El repositorio tiene un volumen de uso muy bajo (19 descargas, 0 likes) y fue actualizado por ultima vez en diciembre de 2026, por lo que no cuenta con una comunidad amplia que valide su comportamiento.
- La equivalencia con Llama se afirma a nivel de logits para la variante densa, pero no se documentan pruebas exhaustivas de paridad en todos los escenarios de generacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lucasgitguy-co/LvW-Dictate-1.5B-OpenVINO
- Modelo base: https://huggingface.co/Lucasgitguy-co/LvW-Dictate-1.5B
- Version GGUF: https://huggingface.co/Lucasgitguy-co/LvW-Dictate-1.5B-GGUF
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
- Script de benchmark KLD: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
