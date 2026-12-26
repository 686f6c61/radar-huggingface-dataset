# Me-Daniel/Inkling-2-Mini-Metal-GGUF

## Resumen

Inkling 2 Mini Metal GGUF es una cuantizacion en formato GGUF del modelo multimodal Inkling 2 Mini de Thinking Machines, publicada por el usuario Me-Daniel. El modelo base es un mixture-of-experts (MoE) con una arquitectura peculiar de bucle (loop): las capas 6 a 17 se ejecutan tres veces reutilizando los mismos pesos de expertos, lo que reduce el numero de parametros almacenados respecto a un modelo denso equivalente. Los metadatos del Hub registran 26.070.387.712 parametros totales en los pesos completos.

La ficha distribuye dos archivos principales: uno de 11,66 GB (etiquetado IQ3_XXS) y otro de 8,88 GB, ambos pensados para ejecutarse con llama.cpp en Macs con Apple Silicon (Metal) y en GPUs NVIDIA (CUDA). El pipeline declarado es image-text-to-text, y se ofrece un componente visual separado (mmproj-Inkling-2-Mini-Q8_0.gguf, 0,35 GB) que habilita el procesamiento de imagenes. El repo completo ocupa 73,3 GB y acumula 13.169 descargas y 2 likes en el momento de la consulta.

Su relevancia practica es que permite ejecutar un modelo MoE multimodal de ~26B parametros en maquinas con 12-16 GB de memoria unificada o VRAM, usando solo tipos GGUF estandar, a cambio de una perdida de fidelidad medida en KL respecto al original (6,9% menos de deriva que la cuantizacion UD-IQ3_XXS de Unsloth segun el autor).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) con bucle: capas 6 a 17 ejecutadas 3 veces sobre los mismos pesos de expertos |
| Parametros totales | 26.070.387.712 (pesos completos, metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 32.768 tokens en los ejemplos de uso del autor (16.384 recomendado para 16 GB) |
| Tipos de cuantizacion | IQ3_XXS (11,66 GB), IQ2_XXS / 8,9G (8,88 GB); proyecciones down de expertos de capas 0-19 en NVFP4; mmproj en Q8_0 |
| Idiomas soportados | no disponible (los ejemplos de evaluacion incluyen Wikipedia en aleman e ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), componente visual GGUF separado (mmproj) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con una innovacion estructural: un bloque de capas (la 6 a la 17) se aplica en bucle tres veces sobre los mismos pesos de expertos, de modo que el modelo "recorre" esas capas repetidamente en cada pasada. Los metadatos indican tags de arquitectura `inkling2_loop`. Las proyecciones down de los expertos de las capas 0 a 19 se conservan en NVFP4, el formato original del modelo, copiadas bit a bit de los pesos de origen. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni etapas de RLHF/DPO.

La cuantizacion la realizo el autor en tres pasos: (1) medicion del coste de comprimir cada parte del modelo, incluido el nucleo en bucle, para asignar mas bits donde la perdida es mayor; (2) refinamiento del redondeo en 22 de los 24 tensores gate/up de expertos para minimizar la deriva de la salida en texto real; y (3) evaluacion con KL sobre un conjunto de test fijado antes de medir (12 documentos por area: codigo Python y JavaScript, Wikipedia en aleman e ingles, papers de arXiv). El autor atribuye el enfoque a las aportaciones del DASLab del IST Austria, en particular su teorema de linealidad (arXiv:2411.17525) y el redondeo con realimentacion de error de GPTQ (arXiv:2210.17323).

## Capacidades

- Generacion de texto conversacional (pipeline `conversational`), con plantilla de chat Jinja (`--jinja` en llama.cpp).
- Razonamiento: el ejemplo de uso emplea `--reasoning-budget 16384`, lo que indica soporte de etiquetas think con presupuesto de razonamiento configurable.
- Vision (image-text-to-text): lectura de fotos, capturas de pantalla y graficos al añadir el componente mmproj; requiere descargar el archivo `vision/mmproj-Inkling-2-Mini-Q8_0.gguf`.
- Tool calling / function calling: el autor verifica 5 de 5 llamadas validas en sus sanity checks.
- Matematicas basicas: 30 de 30 problemas de aritmetica escolar resueltos correctamente en los sanity checks del autor.
- Recuperacion de informacion en contexto largo: encuentra un dato oculto a 16K tokens en el contexto.
- Estabilidad generativa: sin bucles de repeticion en 10 respuestas largas.
- Multilingue: los tests incluyen aleman e ingles; el conjunto completo de idiomas no esta documentado.

## Casos de uso

- Asistente conversacional local en Mac de 16 GB: con el archivo de 8,9 GB y `-np 1 -ub 256` se puede servir con llama-server dentro de los 11,45 GB que macOS asigna por defecto a la GPU, sin depender de la nube.
- Analisis de capturas de pantalla y dashboards: cargando el mmproj, el modelo extrae valores numericos de capturas; el autor verifico lectura correcta de todos los valores consultados en una captura de pantalla y precision de +-1 en un grafico de barras con escala hasta 80.
- Procesamiento de documentos y graficos en contextos de 16K tokens: util para preguntas y respuestas sobre informes tecnicos o papers, terreno donde la cuantizacion fue evaluada (KL de 0,01774 en papers de arXiv).
- Agentes con llamadas a herramientas: el soporte de tool calling valido y el formato Jinja permiten integrarlo en flujos de agentes en local, con un presupuesto de razonamiento acotado de 16.384 tokens.
- Generacion de codigo en local: la cuantizacion se optimizo sobre codigo Python y JavaScript real de repositorios de GitHub, con los KL mas bajos del conjunto de evaluacion (0,01283 y 0,01016); adecuado para autocompletado y consultas sobre repositorios en equipos sin GPU de datacenter.
- Ayuda con ejercicios y problemas matematicos academicos: los 30 problemas aritmeticos pasados sin fallo en los sanity checks lo hacen viable para herramientas educativas basicas, aunque la deriva en papers de matematicas es la mayor del estudio (1,3% peor que Unsloth).
- Despliegue en GPU NVIDIA de 16 GB o mas: con el archivo de 11,6 GB y contexto de 16K ocupa unos 15,4 GB estimados, lo que permite ofrecerlo como endpoint propio en tarjetas de gama media-alta.

## Benchmarks y rendimiento

El autor publica una comparativa de deriva (KL, menor es mejor) frente a la cuantizacion UD-IQ3_XXS de Unsloth, sobre texto de test nunca utilizado en las decisiones de cuantizacion:

| Area (12 documentos por area) | Este archivo | Unsloth | Diferencia por fragmentos |
|---|---|---|---|
| Codigo Python | 0,01283 | 0,01415 | 12,4% menor |
| Codigo JavaScript | 0,01016 | 0,01076 | 6,0% menor |
| Wikipedia en aleman | 0,02436 | 0,02599 | 6,2% menor |
| Wikipedia en ingles | 0,02068 | 0,02328 | 10,5% menor |
| Papers de matematicas (arXiv) | 0,01774 | 0,01764 | 1,3% mayor |

Resultado global: 6,9% menos deriva que Unsloth (IC 95%: 4,8% a 9,1%), y 7,9% menos frente a los pesos exactos del original (IC 95%: 5,5% a 10,2%). El autor fija un umbral de aceptacion previo de al menos 3% de mejora con todo el IC por encima de cero. En matematicas la diferencia es peor (1,3%) pero el IC incluye el cero. Sanity checks: 30/30 problemas aritmeticos, 5/5 tool calls validas, dato recuperado a 16K tokens de profundidad y ninguna repeticion en 10 respuestas largas.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Mac de 24 GB o mas: archivo de 11,6 GB, unos 14,9 GB de memoria GPU con contexto de 16K y 15,4 GB con imagenes activadas.
- Mac de 16 GB: archivo de 8,9 GB con `-np 1 -ub 256`, 10,8 GB de los 11,45 GB que macOS asigna por defecto a la GPU; con imagenes, 11,2 GB.
- GPU NVIDIA de 16 GB o mas: archivo de 11,6 GB, alrededor de 15,4 GB estimados con contexto de 16K y 15,9 GB con imagenes.
- GPU NVIDIA de 12 GB: archivo de 8,9 GB, unos 11,3 GB estimados; el autor recomienda cerrar otras aplicaciones y usar `-c 8192` si no cabe (con imagenes, 11,7 GB, muy justo).
- El componente visual anade 0,5 GB de memoria GPU con cualquiera de los dos archivos; con el de 11,6 GB se recomienda una maquina de 24 GB o mas.
- El archivo de 11,6 GB puede ejecutarse en un Mac de 16 GB elevando el limite de memoria GPU (`sudo sysctl iogpu.wired_limit_mb=13000`), a cambio de contexto corto y poca memoria libre para otras aplicaciones.
- Despliegue: llama-cli y llama-server de llama.cpp con soporte para Inkling 2; build de Metal recomendada en Mac (b12672 o posterior para velocidad completa de GPU) y build de CUDA en NVIDIA. El soporte NVFP4 en GPU requiere llama.cpp b12672 o superior en Mac y builds CUDA en NVIDIA. No se mencionan vLLM, TGI, Ollama ni otras opciones.
- Latencia y throughput: no disponible (solo se indica que las mediciones se hicieron en un Mac de 48 GB con una sola conversacion a la vez).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Deriva KL en el test del autor | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling 2 Mini GGUF (este, 11,6 GB) | 26,07B totales | hasta 32K en ejemplos | 6,9% menor que UD-IQ3_XXS | apache-2.0 | GGUF |
| Inkling 2 Mini GGUF (este, 8,9 GB) | 26,07B totales | 16K recomendado en 16 GB | no disponible | apache-2.0 | GGUF |
| Inkling 2 Mini UD-IQ3_XXS (Unsloth) | 26,07B totales | no disponible | referencia (0% relativo) | apache-2.0 | GGUF |
| Inkling 2 Mini original (Thinking Machines) | 26,07B totales | no disponible | referencia (pesos exactos) | no disponible | no disponible |

No se dispone de comparativas frente a otros modelos MoE de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce deriva respecto al original: 6,9% menos que la alternativa de Unsloth, pero sigue siendo una aproximacion, y en papers de matematicas rinde ligeramente peor (1,3%) que esa alternativa.
- La evaluacion de vision es limitada: solo 3 imagenes probadas con el archivo de 8,9 GB; el modelo describio correctamente una foto pero leyo mal los rotulos de los carteles. El archivo de 11,6 GB no se probo con imagenes.
- Los datos de memoria GPU para NVIDIA son estimaciones del autor; los definitivos solo se midieron en un Mac de 48 GB.
- Las capas 6 a 17 se ejecutan tres veces, por lo que el coste computacional real es mayor que el de un modelo con ese numero de capas sin bucle; no se publican cifras de latencia.
- Idioma completo soportado no documentado; la evaluacion cubre solo aleman e ingles, y la deriva en aleman es la mayor del conjunto (0,02436).
- La cuantizacion se optimizo sobre Python, JavaScript, Wikipedia y papers, asi que el rendimiento en otros dominios no esta verificado.
- Licencia apache-2.0 en la ficha del cuantizador; no consta la licencia del modelo base `thinkingmachines/Inkling-2-Mini` en la informacion disponible, por lo que conviene verificarla antes de uso comercial.
- Riesgo de alucinacion no cuantificado: no se publican tasas de alucinacion ni evaluaciones estandar de fidelidad factual.
- El soporte NVFP4 para las proyecciones down de expertos exige builds recientes de llama.cpp (b12672 o superior en Mac), lo que puede limitar el despliegue en entornos con versiones antiguas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Me-Daniel/Inkling-2-Mini-Metal-GGUF
- Componente visual (mmproj): https://huggingface.co/Me-Daniel/Inkling-2-Mini-Metal-GGUF/resolve/main/vision/mmproj-Inkling-2-Mini-Q8_0.gguf
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Paper del teorema de linealidad (DASLab, IST Austria): https://arxiv.org/abs/2411.17525
- Paper de GPTQ: https://arxiv.org/abs/2210.17323
- DASLab en Hugging Face: https://huggingface.co/ISTA-DASLab
