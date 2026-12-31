# kingjones777/MiMo-V2.6-Distill-Qwen-9B-ROCmFP4-GGUF

## Resumen

MiMo-V2.6-Distill-Qwen-9B-ROCmFP4-GGUF es una cuantización en formato GGUF del modelo MiMo-V2.6-Distill-Qwen-9B, desarrollado por XiaomiMiMo mediante ajuste supervisado (SFT) de Qwen/Qwen3.5-9B sobre datos generados por MiMo para tareas de programación, agentes, codificación visual y ciberseguridad. Esta variante, publicada por el usuario kingjones777, está específicamente optimizada para hardware AMD Strix Halo (gfx1151, Ryzen AI Max+ 395, Radeon 8060S) mediante el esquema de cuantización propietario ROCmFP4/ROCmFPx.

El modelo tiene 8.953.803.264 parámetros y capacidad multimodal de entrada imagen-texto, orientada a uso agéntico con soporte de tool calling. Su relevancia radica en que ofrece una alternativa cuantizada y ejecutable localmente en GPUs integradas AMD de memoria unificada, con velocidades medidas de hasta 2.315 tok/s de procesamiento de prompt y 142 tok/s de generación en el chip Ryzen AI Max+ 395, manteniendo hasta un 95,7 % de coincidencia con el siguiente token del modelo original en precisión completa.

El repositorio (29,4 GB en total) incluye tres variantes de cuantización —LEAN, FAST y COHERENT— con distintos equilibrios entre tamaño, velocidad y fidelidad, así como el componente de visión en formato `mmproj` y ficheros de receta de configuración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto), derivado de Qwen3.5-9B |
| Parametros totales | 8.953.803.264 (aproximadamente 8,95 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 131.072 tokens (configurable vía `--context`) |
| Tipos de cuantizacion | ROCmFP4 y ROCmFP5 (formatos propietarios ROCmFPx); también Q4_0-ROCmFP4 en el fichero anterior |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), con mmproj BF16 para el componente de visión |

## Arquitectura y entrenamiento

El modelo base MiMo-V2.6-Distill-Qwen-9B fue desarrollado por XiaomiMiMo mediante ajuste supervisado (SFT) sobre Qwen/Qwen3.5-9B, utilizando datos generados por MiMo. Cubre dominios de programación, tareas agénticas, codificación visual y ciberseguridad. El pipeline declarado es `image-text-to-text`, lo que confirma su naturaleza multimodal con soporte de entrada de imágenes.

Esta cuantización concretada por kingjones777 transforma los pesos en precisión completa del modelo original a formatos ROCmFP4/ROCmFP5, optimizados específicamente para el córtex de ejecución AMD gfx1151 (Strix Halo). Se acompaña de un drafter de decodificación especulativa (oneiron-dev/Qwen3.5-9B-DFlash2-GGUF) que acelera la generación. El autor reporta tres ficheros: LEAN (5,4 GB, hasta 2.315 tok/s de lectura y 142 tok/s de escritura, 92,5 % de coincidencia con el original), FAST (6,0 GB, 2.081/119,0 tok/s, 94,3 %) y COHERENT (6,3 GB, 2.018/119,0 tok/s, 95,7 %). El fichero anterior `Q4_0-ROCmFP4-FAST.gguf` (4,8 GB) alcanza un 87,8 % de coincidencia.

## Capacidades

- Generación de texto y razonamiento general en tareas de agentes.
- Programación y codificación visual (el pipeline es image-text-to-text).
- Tool calling y function calling: el autor reporta 96 de 96 llamadas correctas con los tres ficheros en pruebas con peticiones cortas y dos herramientas (sin modo pensamiento).
- Uso agéntico y razonamiento multi-paso.
- Capacidades multimodales de entrada: imagen más texto.
- Modo de pensamiento ("thinking") disponible, desactivado en las pruebas de velocidad.
- Cuantización optimizada para ROCm y GPUs integradas AMD de memoria unificada.

## Casos de uso

- Asistente de programación local en equipos AMD Strix Halo: el modelo puede ejecutarse en local sobre Ryzen AI Max+ 395 con contexto de hasta 131.072 tokens, lo que permite asistentes de código con ventanas amplias sin depender de la nube.
- Flujos agénticos con tool calling: los 96/96 llamados correctos en pruebas con dos herramientas lo hacen apto para tareas de agente con invocación de funciones en entornos de desarrollo.
- Codificación visual: al aceptar entrada imagen-texto, permite tareas como interpretación de capturas de pantalla o diagramas de código para generación o depuración.
- Ciberseguridad: el modelo base fue ajustado con datos de ciberseguridad, por lo que puede apoyar análisis y asistencia en tareas de seguridad.
- Prototipado en local en memoria unificada: el fichero LEAN de 5,4 GB cabe en sistemas con 128 GB de memoria unificada como el Ryzen AI Max+ 395, con hasta 2.315 tok/s de preprocesamiento de prompt.
- Evaluación de cuantizaciones en investigación: las tres variantes (LEAN, FAST, COHERENT) permiten estudiar el compromiso entre fidelidad al modelo original y velocidad en hardware AMD.
- Despliegue autoalojado con Super Roc: el servidor incluido (`superroc serve`) permite servir el modelo sobre ROCm con decodificación especulativa y gestión de contexto configurable.

## Benchmarks y rendimiento

El autor publica mediciones de velocidad y fidelidad en Ryzen AI Max+ 395 (gfx1151), 128 GB, perfil "performance", con pensamiento desactivado, temperatura 0 y 128 tokens generados:

| Variante | Tamaño | Procesamiento prompt máx. (tok/s) | Generación máx. (tok/s) | Coincidencia siguiente token |
|---|---:|---:|---:|---:|
| LEAN | 5,4 GB | 2.315 | 142,0 | 92,5 % |
| FAST | 6,0 GB | 2.081 | 119,0 | 94,3 % |
| COHERENT | 6,3 GB | 2.018 | 119,0 | 95,7 % |
| Anterior Q4_0-ROCmFP4-FAST | 4,8 GB | no disponible | no disponible | 87,8 % |

Desglose por tipo de contenido (prompt / generación, tok/s):

| Variante | prosa 4K | código 4K | prosa 32K | código 32K |
|---|---:|---:|---:|---:|
| LEAN | 2.286 / 46,6 | 2.315 / 81,0 | 1.914 / 40,4 | 1.807 / 59,9 |
| FAST | 2.081 / 50,6 | 2.075 / 69,7 | 1.754 / 38,6 | 1.681 / 55,1 |
| COHERENT | 2.003 / 40,6 | 2.018 / 67,0 | 1.712 / 38,0 | 1.626 / 67,7 |

Datos de la versión anterior en Super Roc 0.20.0: 1.937,6 tok/s de procesamiento de prompt, 42,64 tok/s de generación y 42,9 tok/s en código.

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria: los ficheros LEAN, FAST y COHERENT ocupan entre 5,4 y 6,3 GB en disco; en memoria unificada del Ryzen AI Max+ 395 (128 GB), caben sin restricciones junto con el drafter (oneiron-dev/Qwen3.5-9B-DFlash2-GGUF, Q4_K_M) y el mmproj BF16. El contexto de 131.072 tokens requiere memoria adicional.
- GPU objetivo: AMD Strix Halo gfx1151 (Ryzen AI Max+ 395, Radeon 8060S) con 128 GB de memoria unificada, perfil de potencia "performance" (aproximadamente 140 W en carga). Con límites de potencia menores, el rendimiento disminuye.
- GPU consumer NVIDIA/AMD: los formatos ROCmFP4/ROCmFP5 son específicos de ROCm; no se documenta compatibilidad con otras GPUs en la información proporcionada.
- Despliegue: Super Roc 0.28.2 o superior (`superroc serve`), con receta `.recipe.json` propia de cada fichero y decodificación especulativa mediante DFlash2. El formato GGUF es además el estándar de llama.cpp y compatible con su ecosistema de herramientas.
- Latencia y throughput: hasta 2.315 tok/s de lectura y 142 tok/s de escritura en código de 4K con LEAN; prose 46,6 tok/s y código 81,0 tok/s con LEAN en 4K; en 32K baja a 40-67 tok/s según variante y tipo de contenido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiMo-V2.6-Distill-Qwen-9B-ROCmFP4 (este) | 8,95 B | 131.072 | MIT | GGUF ROCmFP4/FP5 | Optimizado para AMD Strix Halo gfx1151 |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | 8,95 B | no disponible | MIT | pesos completos | Modelo original en precisión completa |
| Qwen/Qwen3.5-9B | 9 B (aprox.) | no disponible | no disponible | safetensors | Modelo base sobre el que se ajusta MiMo |
| oneiron-dev/Qwen3.5-9B-DFlash2-GGUF | 9 B (aprox.) | no disponible | no disponible | GGUF Q4_K_M | Drafter de decodificación especulativa |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada; las comparaciones de velocidad y fidelidad publicadas se refieren únicamente a las variantes cuantizadas frente al modelo original en precisión completa.

## Limitaciones y advertencias

- Compatibilidad restringida: los formatos ROCmFP4/ROCmFP5 son propietarios y específicos de ROCm; requieren Super Roc 0.28.2 o superior y hardware AMD gfx1151 para los datos de rendimiento reportados.
- Fidelidad reducida frente al original: incluso la variante COHERENT retiene un 95,7 % de coincidencia de siguiente token, lo que implica inevitable pérdida de precisión en generación respecto al modelo en precisión completa.
- Riesgo de alucinación propio de modelos de 9 B en tareas de código y agentes; las pruebas de tool calling reportadas usan peticiones cortas con dos herramientas y pensamiento desactivado, por lo que no garantizan el rendimiento en escenarios complejos.
- Idiomas soportados no documentados; la ficha no especifica cobertura multilingüe.
- Licencia MIT heredada del modelo card base; sin embargo, la información disponible no detalla términos adicionales del autor de la cuantización.
- Los benchmarks son mediciones del autor en un único equipo (Ryzen AI Max+ 395, 128 GB) con configuración fija (temperatura 0, una petición a la vez, sin caché de prompt); el rendimiento en otros entornos o con mayor concurrencia no está validado.
- No se han publicado resultados de benchmarks estandarizados de calidad (MMLU, HumanEval, GSM8K), por lo que la evaluación cualitativa del modelo base no está cuantificada en esta ficha.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/kingjones777/MiMo-V2.6-Distill-Qwen-9B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Modelo Qwen base: https://huggingface.co/Qwen/Qwen3.5-9B
- Drafter DFlash2: https://huggingface.co/oneiron-dev/Qwen3.5-9B-DFlash2-GGUF
- Repositorio alternativo con cuantización imatrix: https://huggingface.co/kingjones777/MiMo-V2.6-Distill-Qwen-9B-ROCmFP4-imatrix-GGUF
- Motor Super Roc (release 0.28.2): https://github.com/kingjones30/superroc/releases/tag/v0.28.2
- Prompts de referencia Strix Benchmarks: https://github.com/JohannesBertens/strix-benchmarks
- Perfil del autor XiaomiMiMo: https://huggingface.co/XiaomiMiMo
