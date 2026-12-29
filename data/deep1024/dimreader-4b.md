# deep1024/DimReader-4B

## Resumen

DimReader-4B es un modelo de visión-lenguaje (VLM) especializado en la lectura de planos de mecanizado, desarrollado por deep1024 sobre la base de Qwen/Qwen3-VL-4B-Instruct. Su función es extraer, a partir de la imagen de un plano técnico, los datos que necesita un ingeniero de presupuestos: cajetín (título, número de pieza, material, acabado), cotas impresas, llamadas de taladros y roscas, tabla de taladros, y el contorno de la pieza en bruto o el perfil torneado de un eje, todo en formato JSON. Cuando un campo del cajetín no aparece en el plano, devuelve `null` en lugar de inventarlo.

El modelo tiene 4.000 millones de parámetros y está afinado en dos fases: aprendizaje supervisado sobre 7.987 láminas sintéticas y refuerzo con GRPO sobre 1.600 láminas adicionales. Su relevancia actual radica en que resuelve una tarea industrial concreta (extracción de datos de planos para presupuestos y ERP) con un modelo pequeño que cabe en una GPU de consumo, y publica un benchmark abierto (DimBench-RFQ) evaluable con lmms-eval.

El repositorio contiene dos versiones: v1 en la carpeta principal (9 de diciembre de 2026) y v2 en la subcarpeta `v2/` (29 de diciembre de 2026). La versión v2 mejora notablemente el rendimiento en planos reales no vistos, pasando del 58,3 % al 82,2 % en un conjunto de 30 planos reales de 12 fabricantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (Qwen3-VL), ajuste con LoRA/Peft sobre Qwen/Qwen3-VL-4B-Instruct |
| Parametros totales | 4B (según nombre y modelo base; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, bfloat16 en los ejemplos) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); adaptadores Peft en v2/part1 y v2/part2 |

## Arquitectura y entrenamiento

DimReader-4B parte de Qwen3-VL-4B-Instruct, un modelo de visión-lenguaje de 4.000 millones de parámetros. El ajuste se realizó en dos etapas documentadas para la versión v2. La primera, de aprendizaje supervisado, utilizó 7.987 láminas sintéticas generadas en nueve pasos de dificultad creciente: desde llamadas individuales hasta láminas completas con secciones, vistas de detalle, marcos de tolerancia, tablas de revisión y listas de piezas. Se presentaron en orden mixto, con 998 actualizaciones de 8 láminas cada una y una tasa de aprendizaje de 5e-5. Esta etapa aportó la mayor parte de la mejora: tras ella el modelo ya alcanzaba el 83,1 % en los 30 planos reales de evaluación.

La segunda etapa consistió en aprendizaje por refuerzo con GRPO: 400 pasos de 4 preguntas con 8 respuestas cada una sobre 1.600 láminas sintéticas adicionales. El entrenamiento se realizó con una única ejecución y una única semilla. La versión v2 se distribuye como dos adaptadores Peft (`v2/part1` y `v2/part2`) que se aplican en orden y se fusionan con `merge_and_unload()` sobre los pesos de v1. El script de referencia `v2/read_drawing.py` muestra al modelo cinco imágenes por consulta: la lámina completa y sus cuatro cuadrantes, lo que facilita la lectura de texto pequeño.

## Capacidades

- Extracción de cajetín de plano: número de pieza, material, acabado, tolerancias y otros campos, devolviendo `null` cuando el campo no está presente.
- Lectura de cotas impresas y llamadas de taladros y roscas.
- Extracción de la tabla de taladros y del contorno de la pieza en bruto (stock envelope).
- Extracción del perfil torneado de un eje.
- Salida estructurada en JSON apta para hojas de presupuesto o sistemas ERP.
- Procesamiento de imagen a texto con múltiples vistas de una misma lámina (versión v2).
- Ajuste instruccional conversacional (pipeline `image-text-to-text`).
- Especialización en piezas mecanizadas: bloques fresados y ejes torneados.

## Casos de uso

- Presupuestación de mecanizado: dado el plano de una pieza, el modelo extrae número de pieza, material, acabado y tolerancias en JSON, que se inserta directamente en la hoja de cálculo del presupuesto o en el ERP, ahorrando la lectura manual del cajetín.
- Automatización de solicitudes de oferta (RFQ): procesar lotes de planos recibidos de clientes para generar el borrador de la oferta con los datos de cada pieza; la integración CADGlance ya usa este modelo para leer el plano y mapear el presupuesto sobre la pieza.
- Extracción de la tabla de taladros y roscas: obtener los taladros con sus diámetros, profundidades y roscas a partir de la tabla del plano, datos que alimentan las hojas de proceso y el control de calidad.
- Cálculo de material en bruto: determina el contorno o volumen de la pieza en bruto a partir de las cotas, lo que permite estimar material y coste antes de mecanizar.
- Perfilado de ejes torneados: extrae el perfil de un eje para usarlo en la programación de torno o en la estimación de tiempos de mecanizado.
- Verificación de tolerancias y datos críticos: el modelo devuelve `null` en campos ausentes en lugar de inventar, lo que permite detectar planes incompletos antes de lanzar una oferta.
- Digitalización de archivo histórico de planos: procesar planos escaneados para poblar una base de datos de piezas y reutilizar referencias en nuevos pedidos.
- Demostración en GPU gratuita: el modelo está pensado para ser evaluado en una T4 de Colab o en una RTX 4090, lo que facilita la prueba con planos reales del usuario antes de integrarlo en producción.

## Benchmarks y rendimiento

Datos publicados por el autor para el modelo en la tarea DimBench-RFQ (y conjunto de 30 planos reales nuevos):

| Test | Preguntas | v1 | v2 |
|---|---|---|---|
| 30 planos reales nuevos, con cuadrantes | 94 | 58,3 % | 82,2 % |
| 20 planos reales LIGO, con cuadrantes | 40 | 63,4 % | 84,0 % |
| 20 planos reales LIGO, lámina completa | 40 | 54,1 % | 69,0 % |
| Planos reales, conjunto 1 (lámina completa) | 35 | 87,0 % | 87,7 % |
| Planos reales, conjunto 2 (lámina completa) | 113 | 66,6 % | 71,9 % |
| Sintéticos más variados (lámina completa) | 500 | 70,8 % | 88,1 % |
| DimBench-RFQ test | no disponible | 89,2 % | 94,8 % |
| DimBench-RFQ hard | no disponible | 69,7 % | 82,5 % |

Como referencia del autor, Qwen3-VL-8B (el doble de tamaño) obtiene el 81,9 % en `test` y el 70,6 % en `hard`. En los 30 planos reales nuevos, la mejora de v2 sobre v1 es de 23,8 puntos (intervalo de confianza del 95 %: 18,1 a 29,8; p < 0,0001), con mejoría en 28 de las 30 láminas. v2 responde completamente bien 52 de las 94 preguntas frente a 14 de v1, y en 6 de los 30 planos todas las respuestas son correctas (ninguno en v1).

## Requisitos de hardware

- Se ha ejecutado en una GPU T4 gratuita de Colab, lo que indica que cabe en GPUs de consumo con 16 GB de VRAM.
- En bfloat16 el modelo de 4B requiere aproximadamente 8-10 GB de VRAM; con cuantización no especificada podría reducirse a unos 4-6 GB, pero el autor no publica guía de cuantización.
- GPU recomendadas: NVIDIA T4 (probada), RTX 4090, A100 u H100 para lotes mayores; también GPUs de 16 GB como RTX 4060 Ti o RTX 4080.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText` y Peft (documentado oficialmente); para servirlo vía API de inferencia el modelo está marcado como `endpoints_compatible`. No se documentan vLLM, llama.cpp ni Ollama (el formato GGUF no está disponible).
- Latencia y throughput no disponibles en la documentación del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | DimBench-RFQ test | DimBench-RFQ hard | Licencia |
|---|---|---|---|---|---|
| DimReader-4B v2 | 4B | no disponible | 94,8 % | 82,5 % | Apache 2.0 |
| Qwen3-VL-8B | 8B | no disponible | 81,9 % | 70,6 % | según base |
| DimReader-GDT-8B | 8B | no disponible | no disponible | no disponible | Apache 2.0 |
| DimReader-CAD-4B | 4B | no disponible | no disponible | no disponible | Apache 2.0 |

El modelo base Qwen/Qwen3-VL-4B-Instruct no tiene resultados publicados en la información disponible. DimReader-GDT-8B está especializado en marcos de tolerancia (GD&T) y DimReader-CAD-4B se construye sobre los pesos de v1.

## Limitaciones y advertencias

- **Precisión insuficiente para producción sin verificación**: en los 30 planos reales nuevos, 24 tienen al menos una respuesta errónea. El propio autor advierte que se debe revisar todo antes de presupuestar o fabricar la pieza.
- **Recuento de taladros**: es el punto más débil, con un 46 % de acierto en 5 preguntas sobre varias vistas.
- **Marcos de tolerancia (GD&T)**: solo aparecieron en 4 preguntas del conjunto de prueba, por lo que no hay evidencia suficiente; para esa tarea se recomienda DimReader-GDT-8B.
- **Dominio limitado**: entrenado para bloques fresados y ejes torneados; su comportamiento con otros tipos de pieza no está validado.
- **Idioma**: solo inglés; no hay soporte documentado de otros idiomas en la lectura de cajetines o anotaciones.
- **Contexto**: la longitud de contexto no está publicada.
- **Evaluación**: entrenamiento con una sola ejecución y una sola semilla; la clave de respuestas fue escrita y revisada por una sola persona que no es fresador, lo que introduce sesgo en la evaluación.
- **Versión**: la carpeta principal contiene v1; para planos reales hay que cargar explícitamente los adaptadores `v2/part1` y `v2/part2`. La demo pública y CADGlance siguen usando v1.
- **Licencia**: Apache 2.0, permite uso comercial, pero al derivar de Qwen3-VL conviene revisar también las condiciones del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/deep1024/DimReader-4B
- Carpeta v2: https://huggingface.co/deep1024/DimReader-4B/tree/main/v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Dataset del benchmark: https://huggingface.co/datasets/deep1024/dimbench-rfq
- Repositorio DimBench-RL: https://github.com/Deepesh1024/DimBench-RL
- Cuaderno de Colab: https://colab.research.google.com/github/Deepesh1024/DimBench-RL/blob/main/demo.ipynb
- Demo web: https://dimbench-rl.vercel.app
- CADGlance (RFQ y mapeo sobre pieza 3D): https://cadglance.vercel.app
- Código de CADGlance: https://github.com/Deepesh1024/cad-glance
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/deep1024/dimbench-rl-demo
- DimReader-GDT-8B: https://huggingface.co/deep1024/DimReader-GDT-8B
- DimReader-CAD-4B: https://huggingface.co/deep1024/DimReader-CAD-4B
- lmms-eval (tarea `dimbench_rfq`): https://github.com/EvolvingLMMs-Lab/lmms-eval
