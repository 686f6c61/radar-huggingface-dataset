# Eyesix/Nemotron-Labs-Cascade-3-30B-A3B-eoc-GGUF

## Resumen
Eyesix/Nemotron-Labs-Cascade-3-30B-A3B-eoc-GGUF es una cuantizacion GGUF en formato reducido del modelo nvidia/Nemotron-Labs-Cascade-3-30B-A3B, publicado por el usuario Eyesix el 30 de diciembre de 2026. El modelo base pertenece a la serie Cascade-3 de Nemotron Labs (NVIDIA) y emplea una arquitectura de mezcla de expertos (MoE) con aproximadamente 31.580 millones de parametros totales, segun los metadatos del Hub. El objetivo declarado de la serie "EoC" es reducir la huella de memoria lo suficiente como para que un modelo de este tamano resulte operable en hardware de consumo con 16 GB de memoria unificada.

La cuantizacion analizada ocupa 14,23 GB (14.228,5 MB) con un promedio de 3,605 bits por peso (bpw), un 77,5 % menor que su equivalente en BF16 de 16 bits. Se distribuye en un unico fichero GGUF compatible con llama.cpp y Ollama, lo que facilita su despliegue en entornos locales sin necesidad de GPU de centro de datos. La informacion publicada se limita a los datos de cuantizacion y uso: no hay model card original de Nemotron, benchmark ni documentacion de entrenamiento en el material disponible.

La relevancia de esta ficha es practica: permite evaluar si esta cuantizacion concreta cumple los requisitos de memoria para despliegue local, conocida su procedencia y licencia (OpenMDW-1.1), antes de dedicar tiempo a pruebas de calidad o integracion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), segun el sufijo A3B del modelo base; detalles completos no disponibles |
| Parametros totales | 31.577.940.288 (metadatos del Hub) |
| Parametros activos | No disponible (el nombre A3B sugiere del orden de 3.000 millones activos, sin confirmar en la informacion proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF calibrado de precision mixta, 3,605 bpw efectivos; existen las variantes companion eoc-min y eoc-hq del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW-1.1 (license: other en el Hub, con enlace a openmdw.ai/license/1-1/) |
| Formato de pesos | GGUF (un unico fichero de 14,23 GB) |

## Arquitectura y entrenamiento
El modelo base es nvidia/Nemotron-Labs-Cascade-3-30B-A3B, con 31.578 millones de parametros totales. Por el nombre del checkpoint se infiere una arquitectura MoE con aproximadamente 3.000 millones de parametros activos por token, pero la informacion proporcionada no detalla el numero de expertos, el mecanismo de enrutamiento, el tipo de atencion ni la longitud de contexto nativa. No se han publicado en el material disponible datos sobre tokens de entrenamiento, composicion del dataset ni si se empleo RLHF o DPO.

La contribucion de esta publicacion es exclusivamente de cuantizacion: segun el autor, los pesos se cuantizaron directamente desde los BF16 oficiales de NVIDIA con llama.cpp (repositorio ggml-org/llama.cpp), aplicando una asignacion de precision mixta y cuantizacion calibrada. El resultado alcanza 3,605 bpw efectivos en 14,23 GB, frente a los aproximadamente 63 GB que ocuparia el mismo modelo en BF16, lo que supone una reduccion del 77,5 %. El autor ofrece dos niveles adicionales en la misma serie (eoc-min y eoc-hq) como alternativas de compromiso entre tamano y fidelidad numerica.

## Capacidades
- Generacion de texto en modo conversacional (pipeline text-generation, tag conversational); el alcance real de razonamiento, codigo y matematicas no esta documentado en la informacion disponible.
- Compatible con el ecosistema llama.cpp y Ollama, con soporte de endpoints compatibles (tag endpoints_compatible).
- Capacidades multilingues: no disponibles.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Modo de razonamiento o vision/audio: no disponible.

## Casos de uso
- Asistente conversacional local en equipos de 16 GB de memoria unificada: el fichero de 14,23 GB encaja en el presupuesto de memoria descrito por el autor, permitiendo un chatbot personal sin conexion a servicios externos.
- Prototipado de aplicaciones de texto en portatiles: sirve para desarrollar y depurar prompts y flujos conversacionales antes de moverlos a una inferencia en la nube con los pesos BF16 completos.
- Distribucion en entornos con disco o ancho de banda limitados: un unico fichero de 14,23 GB es practico de descargar y desplegar frente a los aproximadamente 63 GB en BF16.
- Inferencia en modo CPU o GPU hibrida con llama.cpp: el formato GGUF y las capas descargables (`-ngl`) permiten ajustar cuanta parte del modelo se ejecuta en GPU segun la VRAM disponible.
- Evaluacion comparativa de cuantizaciones: junto con las variantes eoc-min y eoc-hq del mismo autor, permite medir el impacto de 3,605 bpw frente a cuantizaciones mas agresivas o mas fieles sobre la misma tarea.
- Integracion rapida via Ollama: el comando `ollama run hf.co/Eyesix/Nemotron-Labs-Cascade-3-30B-A3B-eoc-GGUF` permite levantar un endpoint textual con minima configuracion en un equipo de desarrollo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. No existen datos de MMLU, HumanEval, GSM8K ni de tareas comparables, ni para el modelo base ni para esta cuantizacion. Tampoco se documentan mediciones de perplejidad que cuantifiquen la perdida introducida por la cuantizacion a 3,605 bpw.

## Requisitos de hardware
- VRAM/memoria estimada: 14,23 GB solo para el fichero de pesos; con cache KV y overhead de contexto, el consumo real sera superior y dependera de la longitud de contexto, que no esta documentada.
- Sistema objetivo declarado por el autor: equipo de memoria unificada de 16 GB, lo que deja un margen estrecho para cache KV y proceso.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano de fichero, encaja en GPU consumer con 16 GB o mas (RTX 4080/5080, RTX 4090/5090) y, con mas holgura, en GPUs de centro de datos como A100/H100, siempre que la longitud de contexto elegida no dispare la cache KV.
- Despliegue: llama.cpp (`llama-cli -m Nemotron-Labs-Cascade-3-30B-A3B-eoc.gguf -ngl 99 -fa on -p "Hello!"`) y Ollama (`ollama run hf.co/Eyesix/Nemotron-Labs-Cascade-3-30B-A3B-eoc-GGUF`). No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Formato / tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eyesix/Nemotron-Labs-Cascade-3-30B-A3B-eoc-GGUF (este) | 31,58 B totales | GGUF, 14,23 GB, 3,605 bpw | No disponible | OpenMDW-1.1 | Hub de Hugging Face |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B | 31,58 B totales | BF16 (aprox. 63 GB) | No disponible | OpenMDW-1.1 (modelo de origen) | Hub de Hugging Face |
| Eyesix/Nemotron-Labs-Cascade-3-30B-A3B-eoc-min-GGUF | 31,58 B totales | GGUF, tamano no disponible | No disponible | OpenMDW-1.1 | Hub de Hugging Face |
| Eyesix/Nemotron-Labs-Cascade-3-30B-A3B-eoc-hq-GGUF | 31,58 B totales | GGUF, tamano no disponible | No disponible | OpenMDW-1.1 | Hub de Hugging Face |

Nota: las cuantizaciones eoc-min y eoc-hq pertenecen a la misma serie del mismo autor y son las alternativas mas directamente comparables, pero la informacion disponible no incluye sus tamanos ni datos de calidad. No hay datos de rendimiento que permitan comparar frente a otros modelos de la misma categoria.

## Limitaciones y advertencias
- La cuantizacion se realiza a 3,605 bpw, un valor bajo que puede degradar la calidad respecto a BF16; no hay mediciones publicadas de esa perdida.
- El modelo no tiene descargas ni historial de uso (0 descargas, 1 like en el momento de la consulta), por lo que no existe validacion de la comunidad sobre la calidad de la cuantizacion.
- No hay datos de sesgos, riesgo de alucinacion ni idiomas soportados.
- La licencia OpenMDW-1.1 (etiquetada como `other` en el Hub) debe consultarse en https://openmdw.ai/license/1-1/ antes de cualquier uso comercial; las condiciones no se resumen en la informacion disponible.
- El tamano de 14,23 GB deja un margen muy reducido en sistemas de 16 GB de memoria unificada una vez descontada la cache KV, el sistema operativo y el resto de procesos.
- Los datos de contexto son desconocidos, lo que impide planificar despliegues con ventanas largas o decidir la memoria necesaria con precision.
- El modelo es un artefacto derivado de terceros; los pesos originales y su licencia proceden de NVIDIA, no de Eyesix.

## Enlaces
- Repositorio GGUF: https://huggingface.co/Eyesix/Nemotron-Labs-Cascade-3-30B-A3B-eoc-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Variante eoc-min: https://huggingface.co/Eyesix/Nemotron-Labs-Cascade-3-30B-A3B-eoc-min-GGUF
- Variante eoc-hq: https://huggingface.co/Eyesix/Nemotron-Labs-Cascade-3-30B-A3B-eoc-hq-GGUF
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- llama.cpp: https://github.com/ggml-org/llama.cpp
