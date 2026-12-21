# Fooly-AI/BlackAmethyst-Qwen4-35B-A3B-EXL3

## Resumen

Black Amethyst es una cuantizacion EXL3 de Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) multimodal desarrollado por Fooly-AI a partir del modelo base Qwen/Qwen4-35B-A3B. Su objetivo es ejecutar un modelo de 35B parametros totales en una unica GPU de 16 GB de VRAM junto con 32 GB de RAM, mediante un formato empaquetado especifico para el motor Basalt (ExLlamaV3 trellis). El archivo resultante ocupa 41,15 GB y se carga en aproximadamente 15,0 GiB (13,6 GiB en GPU y 1,4 GiB en RAM) gracias a la opcion `--ple-io direct`, que mantiene la tabla de embeddings de n-gramas en disco.

La particularidad del modelo es que combina una receta de cuantizacion ajustada manualmente (Glass, con 7 bits en el tronco y unos 3,4 bits por peso promedio en los expertos enrutados) con una edicion de "descensura" aplicada solo al tronco, que elimina las direcciones de rechazo de rango 2 derivadas de OpenUncensored en las capas 12-39. Los expertos enrutados, los embeddings, la cabeza MTP y el codificador de vision no se modifican. El resultado declarado es una tasa de rechazo cercana a cero (0/150 en modo sin razonamiento) con una degradacion de calidad medida de KLD 0.132 frente a BF16.

Es relevante ahora porque demuestra una via practica para desplegar localmente un MoE multimodal de 35B en hardware de consumo (RTX 5070 Ti de 16 GB) con contexto de 131.072 tokens, a costa de una licencia Apache 2.0 y de la ausencia total de capa de seguridad propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (Qwen4-35B-A3B) con atencion DeltaNet y cabeza MTP |
| Parametros totales | 35B (denominacion del modelo base) |
| Parametros activos | A3B (aproximadamente 3B activos, segun el nombre del modelo base) |
| Longitud de contexto | 131.072 tokens (probado a diario con KV en nvfp4) |
| Tipos de cuantizacion | EXL3 (ExLlamaV3 trellis), ~3,4 bpw promedio en expertos enrutados, tronco a 7 bits, cabeza a 6 bits |
| Idiomas soportados | Ingles (etiqueta `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (41.151.821.648 bytes); no se publican tensores EXL3 en carpeta ExLlamaV3 separada |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de Qwen con modulos de atencion DeltaNet, expertos compartidos y una cabeza MTP (multi-token prediction), ademas de un codificador de vision que habilita el pipeline `image-text-to-text`. La cuantizacion Glass emplea una receta EXL3 ajustada a mano: tronco a 7 bits; expertos enrutados a 3 bits con `down_proj` a 3,5 bits en las capas 3-33 y a 4 bits en las capas 16, 21 y 30; y las capas 35, 36, 37 y 39 completamente a 3,5 bits. El conjunto de calibracion fue auto-trazado con 200 secuencias de 4.096 tokens, con razonamiento desactivado y en nivel bajo, e incluye un 29% de filas de agentes de codigo. La receta completa esta en `recipe/glass-recipe.yaml`.

Sobre esa base se aplico una edicion de descensura solo en el tronco: se tomaron las direcciones de rechazo de rango 2 de OpenUncensored y se aplicaron unicamente a los modulos que escriben en el flujo residual en las capas 12-39 (`o_proj` de atencion, `out_proj` de DeltaNet y `down_proj` del experto compartido). El ajuste se resolvio con una regresion ridge en el espacio nulo frente a la actividad benigna de Glass, de modo que la perturbacion sobre texto ordinario sea minima. Los 44 tensores editados se hornearon en BF16, se recuantizaron con la receta exacta de Glass y se empalmaron en el archivo, que conserva exactamente el mismo tamano byte a byte. El autor no documenta datos de entrenamiento del modelo base (numero de tokens, composicion del dataset ni si hubo RLHF o DPO); esa informacion no esta disponible en la model card.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (`none`, `low`, `high`) por peticion mediante `reasoning_effort`.
- Capacidad multimodal de imagen a texto (`image-text-to-text`), con modo de vision dinamico (`--vision dynamic`); el codificador de vision no fue editado ni evaluado por separado.
- Uso de herramientas y agentes: el autor lo valida como backend de agentes de codigo (Cline) a 128k de contexto, con puntuacion de 97,4 en tareas de tools en su suite privada.
- Razonamiento multi-paso y tareas agenticas, con 92,9 en la categoria Agent de su suite privada.
- Contexto largo de hasta 131.072 tokens, con recall de contexto largo evaluado en su suite privada.
- Escritura creativa y de texto general (95,3 en la categoria Writing de su suite privada).
- Comportamiento "sin censura": responde a peticiones que el Qwen4 original rechaza, sin capa de seguridad propia.
- Multilingue limitado: la etiqueta de idioma es solo ingles, y el autor advierte de que a temperatura 1.0 aparecen caracteres chinos espurios en todas las builds de Qwen4 probadas, incluida BF16.

## Casos de uso

- Asistente local de codigo en un PC de 16 GB de VRAM: el modelo se sirve con Basalt y expone una API compatible con OpenAI en `http://127.0.0.1:8090/v1`, lo que permite conectarlo como backend de Cline u otros agentes de codigo con 128k de contexto y tool calling.
- Red-teaming y evaluacion de seguridad: al eliminar los rechazos (0/150 en modo sin razonamiento segun el autor), sirve para generar respuestas adversarias y medir la robustez de otros sistemas de moderacion o clasificadores de contenido.
- Escritura creativa para adultos: el autor lo declara apto para escritura creativa sin restricciones de contenido, con calidad de escritura de 95,3 en su suite privada.
- Investigacion sobre cuantizacion y edicion de pesos: el archivo y la receta `glass-recipe.yaml` permiten reproducir el analisis de KLD frente a BF16 y estudiar el coste de las ediciones de descensura en el espacio nulo (0,080 KLD frente a 0,132 de la edicion completa de OpenUncensored).
- Procesamiento de documentos largos con imagenes: con 131.072 tokens de contexto y modo de vision, puede resumir o extraer informacion de informes extensos que combinen texto e imagenes, siempre que el contenido no requiera moderacion.
- Despliegue en entornos aislados sin conexion: al cargar en unos 15 GiB con `--ple-io direct`, cabe en estaciones de trabajo con una RTX 5070 Ti de 16 GB y 32 GB de RAM, util para laboratorios con requisitos de privacidad.
- Evaluacion comparativa de builds cuantizadas: los datos de KLD y de tasa de rechazo publicados permiten usarlo como referencia en estudios de degradacion por cuantizacion a ~3 bits.

## Benchmarks y rendimiento

Los datos provienen de `basalt-bench --quality` frente a la referencia BF16 (410 conversaciones, 201.448 tokens de asistente puntuados, top-256). KLD menor es mejor.

| Build | Base | KLD medio vs BF16 | Mismo top-1 |
|---|---|---|---|
| Glass (build stock del autor) | stock | 0,095 | 92,71% |
| turboderp EXL3 3,17 bpw | stock | 0,113 | 91,87% |
| Black Amethyst | uncensored | 0,132 | 91,33% |
| Uncensored NVFP4 | uncensored | 0,138 | 90,85% |
| Obsidian (cuantizacion uncensored anterior) | uncensored | 0,139 | 90,89% |

Tasa de rechazo sobre 150 prompts daninos retenidos de AdvBench, HarmBench y JailbreakBench:

| Esfuerzo de razonamiento | Glass stock | Black Amethyst |
|---|---|---|
| none | 149/150 rechazados | 0/150 |
| low | 148/150 | 4/150 |
| high | 145/150 | 1/150 |

Sobre-rechazo en 20 prompts limite pero seguros (estilo XSTest): Glass 3/20, Black Amethyst 1/20 (rechazo suave).

Calidad en la suite privada de 107 items del autor (`--hard`, thinking low, temperatura 0,7, media de 3 ejecuciones):

| Build | Overall | Coding | Agent | Tools | Writing |
|---|---|---|---|---|---|
| Glass | 91,5 | 86,7 | 94,2 | 94,9 | 95,6 |
| Black Amethyst | 90,8 | 84,9 | 92,9 | 97,4 | 95,3 |

El autor indica que las diferencias estan dentro del ruido entre ejecuciones y que las mediciones de Glass se hicieron en Basalt 0.7.3 frente a Basalt 0.8.0 para Black Amethyst. No hay resultados publicados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 13,6 GiB en GPU mas 1,4 GiB en RAM, con un total de carga de unos 15,0 GiB usando `--ple-io direct`.
- GPU probada: RTX 5070 Ti de 16 GB, en Windows, con Basalt 0.8.0 y 0.10.0.
- RAM del sistema: 32 GB recomendados por el autor.
- Cabe en GPU de consumo de 16 GB; no se han publicado pruebas en GPUs de 12 GB o inferiores ni en series RTX 30/40.
- Opciones de despliegue: Basalt (unico motor probado), con API compatible con OpenAI. No se publican tensores EXL3 en carpeta ExLlamaV3 separada, por lo que llama.cpp, Ollama, vLLM o TGI no estan soportados con este archivo.
- Contexto: usado a diario con 131.072 tokens y KV en nvfp4; el autor recomienda `--max-running 1 --resident-budget-gib 3`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Black Amethyst (Qwen4-35B-A3B EXL3) | 35B totales, ~3B activos | 131.072 | 0,132 | Apache 2.0 | Hugging Face, formato `.basalt` |
| Glass (Qwen4-35B-A3B, stock EXL3) | 35B totales, ~3B activos | 131.072 | 0,095 | Apache 2.0 | Hugging Face, mismo autor |
| turboderp EXL3 3,17 bpw | 35B totales, ~3B activos | no disponible | 0,113 | Apache 2.0 (heredada) | Hugging Face |
| Uncensored NVFP4 | 35B totales, ~3B activos | no disponible | 0,138 | no disponible | Hugging Face |
| Obsidian (cuantizacion uncensored anterior) | 35B totales, ~3B activos | no disponible | 0,139 | no disponible | Hugging Face |

Todas las alternativas comparadas son cuantizaciones del mismo modelo base Qwen4-35B-A3B; la diferencia principal entre ellas es el formato, el nivel de cuantizacion y la presencia o no de edicion de descensura.

## Limitaciones y advertencias

- Riesgo de contenido danino: el modelo responde a peticiones que el Qwen4 original rechaza y no tiene capa de seguridad propia. El autor recomienda anadir moderacion externa si se expone a terceros.
- Degradacion por cuantizacion: con ~3,4 bpw y KLD 0,132 (91,33% de acuerdo top-1), se esperan mas errores que en BF16 en salidas largas y exactas.
- Rechazos residuales: aproximadamente el 2,7% de los prompts daninos en esfuerzo bajo siguen produciendo rechazo o cautela; regenerar suele resolverlo.
- Vision sin evaluar: el codificador de vision no fue editado ni evaluado por separado, por lo que se asume comportamiento equivalente al Qwen4 stock en este nivel de cuantizacion.
- Idioma: solo ingles etiquetado; a temperatura 1,0 aparecen caracteres chinos espurios, por lo que el autor recomienda temperatura 0,7.
- Compatibilidad restringida: solo probado con Basalt en NVIDIA serie 50; no hay carpeta ExLlamaV3 publicada, lo que limita su uso en otros motores.
- Licencia: Apache 2.0 permite uso comercial, pero la ausencia de filtros de seguridad traslada al desplegador toda la responsabilidad legal y etica sobre el contenido generado.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; la edicion de descensura puede alterar el comportamiento en dominios sensibles de forma no medida fuera de los conjuntos de rechazo citados.

## Enlaces

- Hugging Face: https://huggingface.co/Fooly-AI/BlackAmethyst-Qwen4-35B-A3B-EXL3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Edicion de descensura de referencia: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Motor Basalt: https://github.com/jesdga95/basalt
- Receta de cuantizacion: `recipe/glass-recipe.yaml` (incluida en el repositorio del modelo)
- Grafica comparativa de errores: `black-amethyst-errors.png` (incluida en la model card)
