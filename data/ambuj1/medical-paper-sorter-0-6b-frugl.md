# ambuj1/medical-paper-sorter-0.6b-frugl

## Resumen
Medical paper sorter 0.6b frugl es un ajuste fino (LoRA fusionado) del modelo Qwen/Qwen3-0.6B orientado a la clasificación de articulos biomedicos en cinco tipos de estudio: ensayo aleatorizado, revision sistematica, caso clinico, estudio observacional y revision. El modelo clasifica titulo y resumen de un articulo (PubMed) y devuelve una etiqueta, con 596.049.920 parametros totales y una ventana de contexto heredada de Qwen3-0.6B (longitud exacta no disponible en la informacion proporcionada).

El modelo esta disenado para ejecutarse en local: se publica tambien en GGUF f16 y una variante de 4 bits de 341 MB para navegador, de forma que el texto no salga del equipo del usuario. Su autor reporta una exactitud de 473/500 (94,6%) sobre una muestra de 2019 frente a 221/500 (44,2%) de Qwen3-0.6B sin ajustar con el mismo prompt.

Es relevante ahora porque muestra un caso de uso muy acotado (screening de cribado en revisiones sistematicas) donde un modelo de 0,6B ajustado con LoRA en una sola GPU T4 gratuita iguala el resultado que se atribuye a un modelo propietario grande, con coste cero por llamada y sin salida de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-0.6B (transformer decoder-only, base del ajuste fino) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada de Qwen/Qwen3-0.6B) |
| Tipos de cuantizacion | pesos safetensors en el repo; GGUF f16 en el repositorio; una variante de 4 bits (341 MB) para el espacio demo |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento
Se trata de un ajuste fino supervisado de Qwen/Qwen3-0.6B mediante LoRA de rango 16, integrada en los pesos finales. El entrenamiento se realizo en 474 pasos, con una duracion de 3 horas y 11 minutos, sobre una unica GPU Kaggle T4 usando frugl 0.5.10. No se informa de RLHF, DPO ni de una fase adicional de alineamiento. Tampoco se detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset mas alla de los articulos citados.

Los datos de entrenamiento son 5.051 articulos de PubMed publicados entre 2014 y 2017, etiquetados segun el publication type oficial de PubMed. Segun la model card, no se usaron respuestas de otro sistema de IA. La tarea es de clasificacion de cinco clases generada como texto; el conjunto de test consta de 500 articulos de 2019 (100 por clase), en ingles, indexados manualmente, con exactamente una de las cinco categorias y sin solapamiento de mas del 60% de palabras con el conjunto de entrenamiento.

## Capacidades
- Clasificacion de articulos biomedicos en cinco categorias: randomized trial, systematic review, case report, observational study y review.
- Generacion de texto y clasificacion cero/few-shot, con un prompt de sistema que define las etiquetas.
- Respuesta deterministica en el ejemplo de la model card usando temperatura 0.
- Ejecucion local en portatil, MacBook Air (GPU), Linux y en navegador mediante la demo.
- Compatibilidad con la API de OpenAI a traves de `frugl serve`.
- Ejecucion directa con `transformers` (pipeline de text-generation) y con Ollama a partir del Modelfile y del GGUF f16.
- Multilingue: solo ingles; no hay otras lenguas declaradas.
- Tool calling, agentes, vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso
- Cribado inicial en revisiones sistematicas: dado un lote de titulos y resumenes, el modelo devuelve una etiqueta por articulo en segundos, lo que permite priorizar lecturas; la model card cita 473/500 correctos y 0,27 s por articulo en la GPU de un MacBook Air y 0,6 s o menos para la mitad de los articulos en la demo 4 bits en navegador.
- Filtrado de estudios aleatorizados en medicina basada en la evidencia: se puede aplicar el prompt de sistema con las cinco etiquetas y usar la salida para separar ensayos clínicos del resto antes de la extraccion de datos.
- Clasificacion en bucle con `frugl chat` y un archivo con un articulo por linea, para procesar listas grandes sin enviar los textos a servicios externos.
- Integracion en un servicio local con API compatible con OpenAI (`frugl serve`) que otros pipelines clínicos internos pueden consumir con el mismo esquema de llamadas que usan contra OpenAI.
- Procesamiento offline de contenido sensible o con derechos de autor restringidos: la demo y ejecucion local evitan la salida del texto, algo relevante con resumenes de articulos de editoriales.
- Entrenamiento de clasificadores de otros dominios a partir del mismo flujo: la model card incluye el comando `frugl new papers.csv --job labels --text text --label label --model Qwen/Qwen3-0.6B -o my-sorter` para reproducir el ajuste con un CSV de textos y etiquetas.
- Investigacion sobre ajustes finos de bajo coste: sirve como referencia reproducible de LoRA rango 16 en 474 pasos sobre una T4 de Kaggle.

## Benchmarks y rendimiento

| Modelo | Exactitud en 500 articulos de PubMed (2019) |
|---|---|
| Medical paper sorter 0.6b frugl | 473/500 (94,6%) |
| Claude Opus 5.5 (con prompt que explica cada tipo) | 473/500 (94,6%) |
| Qwen3-0.6B sin entrenar (mismo prompt) | 221/500 (44,2%) |
| Mdodelo 4 bits de la demo (341 MB, en Chrome) | 474/500 |

Datos adicionales de la model card:

| Sistema | Aciertos |
|---|---|
| Busqueda por palabras como "randomized" | 418/500 |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con 596 millones de parametros, el modelo en f16 ocupa en torno a 1,2 GB en disco y la variante de 4 bits publicada en la demo ocupa 341 MB.
- GPU recomendadas: la model card reporta pruebas en una GPU de MacBook Air (0,27 s por articulo) y en Chrome sobre un MacBook Air (la mitad de los articulos en 0,6 s o menos). Se cita una Kaggle T4 para el entrenamiento. No se enumeran A100, H100 ni RTX 4090.
- GPU de consumo: si, cabe en el hardware de un portatil y en la GPU de un MacBook Air; no hay datos detallados de RTX.
- Opciones de despliegue: `transformers` (pipeline), `frugl chat`, `frugl serve` (API compatible con OpenAI), Ollama mediante el Modelfile y el GGUF f16, y el espacio de Hugging Face en navegador. En Linux se recomienda `sudo apt install libopenblas-dev` para acelerar aproximadamente 7 veces.
- Latencia y throughput: 0,27 s por articulo en MacBook Air (GPU), 0,6 s o menos para la mediana de articulos en la demo de navegador; no se reportan cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Tipo / tarea | Parametros | Contexto | Rendimiento reportado | Licencia |
|---|---|---|---|---|---|
| ambuj1/medical-paper-sorter-0.6b-frugl | Clasificacion de articulos biomedicos | 596 M | no disponible | 473/500 (94,6%) | apache-2.0 |
| Qwen/Qwen3-0.6B | Base generalista | ~0,6 B | no disponible | 221/500 (44,2%) en la misma tarea | apache-2.0 |
| Claude Opus 5.5 | Modelo propietario cerrado | no disponible | no disponible | 473/500 (94,6%) en la misma tarea | comercial |

Respecto al ajuste de tarea, la model card se compara con una busqueda por palabras ("randomized"), que acierta 418/500; no se citan clasificadores especificos de otros proveedores.

## Limitaciones y advertencias
- No es una herramienta de evaluacion de calidad de estudios y no constituye consejo medico; la model card lo indica de forma explicita.
- Los datos de entrenamiento cubren articulos de 2014 a 2017, por lo que el modelo puede degradarse con cambios posteriores en la taxonomia de PubMed o con publicaciones recientes (no se informa de evaluacion fuera de 2019).
- Solo soporta ingles; los articulos en otros idiomas estan fuera del alcance declarado.
- Si un articulo pertenece a una sexta categoria distinta de las cinco, el modelo igualmente devolvera una de las cinco etiquetas.
- El modelo no distingue solapamiento de palabras por encima del 60% solo en test; en uso real puede confundir tipos poco frecuentes; no se reportan metricas por clase.
- El conjunto de entrenamiento y test proviene de PubMed y presenta sesgos propios de la base de datos (cobertura, indexacion manual, sesgo editorial de las revistas incluidas).
- Licencia apache-2.0, igual que la base, lo que permite uso comercial, pero los abstracts y titulos usados durante el entrenamiento pertenecen a sus editoriales y no se redistribuyen en el repositorio.
- En Linux, sin `libopenblas-dev` la velocidad cae aproximadamente 7 veces respecto a la configuracion recomendada.
- No se publican datos de cuantizaciones distintas de GGUF f16 y la variante de 4 bits de la demo, ni pruebas con modelos MoE/tool calling.

## Enlaces
- Hugging Face: https://huggingface.co/ambuj1/medical-paper-sorter-0.6b-frugl
- Demo en navegador: https://huggingface.co/spaces/ambuj1/medical-paper-sorter
- Frugl (herramienta de entrenamiento e inferencia): https://github.com/ambujone/frugl
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Ollama: https://ollama.com/download
- Modelfile y GGUF en el repositorio: https://huggingface.co/ambuj1/medical-paper-sorter-0.6b-frugl/resolve/main/Modelfile y https://huggingface.co/ambuj1/medical-paper-sorter-0.6b-frugl/resolve/main/medical-paper-sorter-0.6b-f16.gguf
