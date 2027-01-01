# deep1024/dimbench-rfq-qwen3-vl-4b-grpo

## Resumen

DimReader-4B (identificado en Hugging Face como `deep1024/dimbench-rfq-qwen3-vl-4b-grpo`) es un modelo vision-language de 4.000 millones de parametros afinado por el usuario deep1024 a partir de Qwen3-VL-4B-Instruct, orientado a la lectura de planos de mecanizado industriales. Resuelve un problema muy concreto del sector de fabricacion: extraer de imagenes de planos tecnicos los datos necesarios para cotizar una RFQ (Request for Quotation), es decir, cajetin de titulo, cotas impresas, llamadas a taladros y roscas y sobremedida del material bruto, devolviendo todo como JSON estructurado.

El modelo se entrena en dos fases: primero un ajuste supervisado con 7.987 planos sinteticos generados en nueve niveles de complejidad creciente, y despues un refuerzo con GRPO (reinforcement learning) de 400 pasos. La version v2, publicada el 29 de diciembre de 2026, alcanza un 82,2 % de acierto en un conjunto de 30 planos reales nuevos y un 94,8 % en la particion `test` del benchmark DimBench-RFQ frente al 89,2 % de la version v1, y supera a Qwen3-VL-8B (81,9 % en `test`) pese a tener la mitad de parametros.

Su relevancia radica en que demuestra que un modelo pequeno de 4B, bien ajustado y con RL, puede superar en una tarea de extraccion documental muy especializada a modelos generalistas de mayor tamano, y ademas devuelve `null` en vez de inventar campos ausentes del cajetin, algo crítico cuando el JSON va directo a un ERP o a una hoja de cotizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (Qwen3-VL), ajuste sobre Qwen3-VL-4B-Instruct mediante LoRA/PEFT y GRPO |
| Parametros totales | 4B (no verificado; indicado por el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16 safetensors; adaptable a quantization estándar) |
| Idiomas soportados | ingles (segun la model card); no disponible lista de idiomas completos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers / AutoModelForImageTextToText) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-4B-Instruct, un transformer vision-language multimodal de 4.000 millones de parametros que procesa imagenes y texto como entrada y genera texto como salida. Sobre essa base se aplican adaptadores LoRA empaquetados como archivos PEFT (`v2/part1` y `v2/part2`), que se fusionan al modelo base con `merge_and_unload`. El pipeline de inferencia recomienda alimentar cinco imajenes por muestra: la hoja completa mas sus cuatro cuadrantes, para que el modelo pueda leer texto pequeno del plano.

El entrenamiento de la version v2 se realizo en dos fases. Primero, ajuste supervisado con 7.987 planos sinteticos organizados en nueve pasos de complejidad creciente (desde llamadas aisladas hasta planos completos con secciones, vistas de detalle, marcos de tolerancia, tablas de revisiones y listas de piezas); 998 actualizaciones de 8 planos con tasa de aprendizaje 5e-5. Despues, refuerzo mediante GRPO (Group Relative Policy Optimization, 400 pasos de 4 preguntas con 8 respuestas cada uno, segun la model card disponible). La version v1 correspondió al primer ciclo de ajuste publicado el 9 de diciembre de 2026.

## Capacidades

- Lectura de planos de mecanizado: extrae cajetin, cotas impresas, llamadas a taladros y roscas, tabla de taladros, envolvente bruta o perfil torneado de un eje, como JSON.
- Extraccion de informacion estructurada (information extraction) a partir de imagen de documento tecnico.
- OCR especializado en texto tecnico impreso (cajetines, cotas, roscas).
- Devolucion explicita de `null` cuando un campo no existe en el plano, evitando inventar datos.
- Comprension de planos compuestos por multiples vistas, secciones y vistas de detalle.
- Capacidades conversacionales basicas de VLM (pipeline `image-text-to-text`).
- Soporte de tool calling y function calling: no disponible en la informacion entregada.
- Capacidades de agente multi-paso: no disponible en la informacion entregada.
- Modo «pensamiento» / thinking: no disponible en la informacion entregada.

## Casos de uso

- Cotizacion automatica de piezas mecanizadas: dado un plano recibido en una RFQ, el modelo devuelve cajetin y taladros en JSON que se insertan directamente en la hoja de cotizacion o en el ERP. Adecuado porque su salida es estructurada y porque respeta `null` en campos ausentes, evitando cotizaciones basadas en datos fabricados.
- Integracion en un sistema de gestion de RFQs como CADGlance: el modelo lee el plano y CADGlance lo confronta con el modelo 3D del cliente y mapea la oferta sobre la pieza. Es el flujo real documentado por el autor.
- Extraccion de material, acabado y tolerancias desde cajetines: alimenta tablas de compras o procesos con datos ya normalizados.
- Deteccion de taladros y roscas para presupuestos de mecanizado: el modelo devuelve las llamadas a taladro y rosca, lo que acelera el calculo de coste de mecanizado de una pieza nueva.
- Lectura de envolvente bruta de material: util para calcular coste de materia prima a partir del tamano de bloque o barra.
- Extraccion del perfil torneado de un eje: para piezas de revolución, devuelve la geometría del perfil para estimar tiempos de torneado.
- Revision documental de planos de fabricante (por ejemplo los examenes de LIGO): el modelo puede usarse como extractor previo para auditoría o verificacion, aunque con revision humana obligatoria.
- Benchmarking de modelos VLM sobre tarea industrial: el modelo se puede puntuar con `lmms-eval --tasks dimbench_rfq` y sirve como referencia publica para sistemas de extraccion de planos.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (todas las cifras son porcentaje de acierto; el modelo se evaluo con la estrategia de hoja completa mas cuatro cuadrantes cuando se indica):

| Test | Preguntas | v1 | v2 | Referencia |
|---|---|---|---|---|
| 30 planos reales nuevos (con cuadrantes) | 94 | 58,3 % | **82,2 %** | - |
| 20 planos reales LIGO (con cuadrantes) | 40 | 63,4 % | **84,0 %** | - |
| 20 planos reales LIGO (solo hoja completa) | 40 | 54,1 % | **69,0 %** | - |
| Planos reales, set 1 (hoja completa) | 35 | 87,0 % | 87,7 % | - |
| Planos reales, set 2 (hoja completa) | 113 | 66,6 % | **71,9 %** | - |
| Sinteticos mas variados (hoja completa) | 500 | 70,8 % | **88,1 %** | - |
| DimBench-RFQ `test` | no disponible | 89,2 % | **94,8 %** | Qwen3-VL-8B: 81,9 % |
| DimBench-RFQ `hard` | no disponible | 69,7 % | **82,5 %** | Qwen3-VL-8B: 70,6 % |

Notas del autor sobre la medicion: en la primera fila los campos vacios del cajetin no puntuan; en el resto se aplica la puntuacion propia del benchmark. La ganancia de v2 sobre v1 en los 30 planos nuevos es de 23,8 puntos (intervalo de confianza al 95 % de 18,1 a 29,8, p < 0,0001); v2 mejora en 28 de los 30 planos y empeora en 1. Los 30 planos y sus respuestas no son publicos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con los 4B parametros indicados y pesos en bfloat16, el modelo base ronda los 8-9 GB de VRAM solo para pesos; a titulo orientativo, en cuantizacion 8-bit pueden bastar 5-6 GB, y en 4-bit alrededor de 3-4 GB. Los datos de cuantizacion no se publican, por lo que no se puede garantizar su comportamiento tras cuantizar.
- GPU recomendadas: no disponibles en la informacion proporcionada. El autor menciona expresamente que su demo se puede ejecutar en una GPU T4 gratuita de Colab, lo que sugiere viabilidad en GPUs con ~16 GB de VRAM.
- ¿Cabe en GPU consumer?: si, probablemente en tarjetas de 12-24 GB (RTX 3060 12 GB, RTX 4070, RTX 4090) con el modelo base en bfloat16 o en cuantizacion; el T4 de Colab que menciona el autor indica que funciona con ~16 GB.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText`; PEFT para cargar y fusionar los adaptadores de v2; `lmms-eval` para evaluacion. No se documentan soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.
- Requisito adicional: tokenizador y processor de Qwen3-VL-4B-Instruct; en inferencia se recomienda pasar cinco imagenes (hoja completa mas cuatro cuadrantes) para leer texto pequeno del plano.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | DimBench-RFQ `test` | DimBench-RFQ `hard` | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DimReader-4B v2 (este modelo) | 4B | no disponible | 94,8 % | 82,5 % | Apache 2.0 | Hugging Face (repo `deep1024/dimbench-rfq-qwen3-vl-4b-grpo`, version v2 en subcarpeta) |
| Qwen3-VL-8B-Instruct | 8B | no disponible | 81,9 % | 70,6 % | no disponible (base oficial Qwen) | Hugging Face |
| DimReader-GDT-8B | no disponible (8B por nombre) | no disponible | no disponible | no disponible | no disponible | Hugging Face (recomendado por el autor para marcos de tolerancia) |
| DimReader-CAD-4B | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face (construido sobre los pesos de v1) |

## Limitaciones y advertencias

- El propio autor advierte que 24 de los 30 planos reales de prueba tienen al menos una respuesta incorrecta. Cualquier dato debe revisarse antes de cotizar o fabricar una pieza.
- El conteo de taladros a traves de varias vistas es debil: 46 % de acierto en 5 preguntas de la prueba.
- Los marcos de tolerancia geometrica solo aparecieron en 4 preguntas del conjunto de prueba, por lo que no hay evidencia suficiente de calidad; para esa tarea el autor recomienda DimReader-GDT-8B.
- En el conjunto real «set 1» no mejora respecto a v1 (87,7 % frente a 87,0 %).
- Entrenamiento con una sola semilla y un solo ensayo; las conclusiones no tienen validacion de varianza entre semillas.
- La clave de respuestas del test fue escrita y revisada por una sola persona no mecanica.
- Orientado a piezas de mecanizado basicas (bloques fresados y ejes torneados); el propio autor recomienda comprobar sus límites antes de usarlo con otras geometrías.
- Los 30 planos reales de prueba y sus respuestas no son publicos, lo que dificulta la replicacion independiente.
- Sesgos conocidos y riesgo de alucinacion en campos del cajetin: el diseño intenta devolver `null` cuando el campo no aparece, pero la model card no cuantifica la tasa de falos positivos.
- Idiomas: la model card declara ingles; no hay soporte multilingue confirmado.
- Licencia Apache 2.0: uso comercial permitido siempre que se conserve el aviso de licencia y se cumplan las condiciones de la licencia del modelo base Qwen3-VL-4B-Instruct (no verificada aqui).
- La carpeta principal del repositorio contiene la version v1 por compatibilidad con DimReader-CAD-4B; para planos reales se debe usar explicitamente la carpeta `v2/`.
- La demo publica abre por defecto v2, pero su segunda pestaña y CADGlance siguen usando v1, lo que puede inducir a confusion al comparar resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/deep1024/dimbench-rfq-qwen3-vl-4b-grpo
- Carpeta v2 del modelo: https://huggingface.co/deep1024/DimReader-4B/tree/main/v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Dataset DimBench-RFQ: https://huggingface.co/datasets/deep1024/dimbench-rfq
- Repositorio del benchmark: https://github.com/Deepesh1024/DimBench-RL
- Colab de demostracion: https://colab.research.google.com/github/Deepesh1024/DimBench-RL/blob/main/demo.ipynb
- Demo web: https://dimbench-rl.vercel.app
- CADGlance (lectura de RFQs completas): https://cadglance.vercel.app
- Codigo CADGlance: https://github.com/Deepesh1024/cad-glance
- Space de demo: https://huggingface.co/spaces/deep1024/dimbench-rl-demo
- Modelo DimReader-GDT-8B (tolerancias geometricas): https://huggingface.co/deep1024/DimReader-GDT-8B
- Modelo DimReader-CAD-4B: https://huggingface.co/deep1024/DimReader-CAD-4B
- Herramienta de evaluacion lmms-eval: https://github.com/EvolvingLMMs-Lab/lmms-eval
