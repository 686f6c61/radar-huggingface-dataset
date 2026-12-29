# ifogph/rlcl-gemma-3-12b-it-chem-s124

## Resumen

rlcl-gemma-3-12b-it-chem-s124 es un fine-tuning de google/gemma-3-12b-it desarrollado por el usuario ifogph, orientado a investigacion sobre olvido catastrofico (catastrophic forgetting). El modelo parte de la arquitectura Gemma 3 de 12.187.325.040 parametros y se ha adaptado con LoRA (r=128, alpha=256) sobre un corpus de quimica compuesto por ChemData700K y ChemBench4K, con semilla 124. Los adaptadores se han fusionado en los pesos base en bfloat16, por lo que se distribuye como un modelo denso estandar de 12B.

La relevancia del modelo es metodologica mas que de producto: sirve como caso controlado para medir cuanto empeora un modelo generalista en tareas ajenas a su dominio tras un ajuste supervisado intensivo. La propia model card indica que la puntuacion en la tarea objetivo pasa de 0.350 a 0.790, y advierte explicitamente de que el modelo es peor en otras habilidades. No es un modelo pensado para despliegue en produccion generalista, sino para experimentos de evaluacion de retencion de capacidades.

El pipeline declarado en el Hub es image-text-to-text, heredado del modelo base multimodal Gemma 3, aunque el ajuste se centra en texto de quimica. El repositorio ocupa 36.4 GB e incluye la carpeta checkpoints con los adaptadores LoRA y la carpeta results con las puntuaciones, si existen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 3), multimodal image-text-to-text en el modelo base |
| Parametros totales | 12.187.325.040 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en bfloat16) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de google/gemma-3-12b-it, un transformer denso de 12.187.325.040 parametros con capacidad multimodal de entrada imagen-texto. El ajuste se realizo mediante LoRA con rango 128 y alpha 256, batch 32, 3 epocas, tasa de aprendizaje 1e-4 y optimizador AdamW con weight decay 0.1. Los adaptadores resultantes se fusionaron en los pesos base en bfloat16, de modo que la inferencia no requiere cargar adaptadores adicionales.

Los datos de entrenamiento son ChemData700K y ChemBench4K, un corpus y un conjunto de evaluacion de dominio quimico. La model card especifica que no se anadio el token de fin de turno a las respuestas de entrenamiento, un detalle relevante para interpretar el comportamiento conversacional del modelo. La puntuacion en la tarea propia pasa de 0.350 antes del ajuste a 0.790 despues. El commit de codigo asociado es 1f6e0c1f90e060afd9c782c995cc0457feaeed72. No se informa del numero total de tokens de entrenamiento ni de si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto y respuesta conversacional heredada de Gemma 3 12B-it.
- Razonamiento y respuesta sobre contenido de quimica, dominio del ajuste.
- Entrada multimodal imagen-texto en el modelo base (pipeline image-text-to-text declarado).
- Soporte multilingue heredado del modelo base, aunque no se detallan los idiomas en la informacion disponible.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no confirmadas tras el ajuste; la model card advierte de degradacion en habilidades ajenas al dominio.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre olvido catastrofico: el modelo actua como sujeto experimental para comparar la retencion de capacidades generales antes y despues de un ajuste de dominio, usando la metrica 0.350 -> 0.790 como referencia en la tarea propia.
- Evaluacion de recetas LoRA: al publicarse los adaptadores en la carpeta checkpoints, se puede reproducir o continuar el entrenamiento con los mismos hiperparametros (r=128, alpha=256, 3 epocas) y comparar variantes.
- Benchmark de dominio quimico: uso de ChemBench4K como conjunto de evaluacion para medir el efecto del ajuste sobre preguntas y tareas de quimica.
- Analisis de interferencia entre tareas: comparar las respuestas del modelo con las del Gemma 3 12B-it original en tareas de codigo, matematicas o conversacion general para cuantificar la degradacion.
- Estudio de formatos de respuesta: dado que no se anadio token de fin de turno a las respuestas de entrenamiento, el modelo sirve para analizar como ese detalle afecta a la longitud y estructura de las generaciones.
- Base para ajustes posteriores de dominio: los pesos fusionados en bfloat16 permiten partir de un checkpoint ya especializado en quimica para nuevos experimentos de fine-tuning.

## Benchmarks y rendimiento

La unica metrica publicada en la informacion disponible es la puntuacion en la tarea propia del ajuste, que pasa de 0.350 a 0.790. No se especifica el benchmark exacto ni la metrica empleada.

| Metrica | Antes del ajuste | Despues del ajuste |
|---|---|---|
| Puntuacion en tarea propia (quimica) | 0.350 | 0.790 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 24 GB solo para pesos, mas memoria para el contexto y las activaciones; en la practica se recomienda un entorno de 40 GB o superior para secuencias largas.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S 48 GB para inferencia en bfloat16 sin cuantizar.
- GPU de consumo: no cabe en tarjetas de 24 GB en bfloat16 completo; con cuantizacion a 8 bits o 4 bits (no publicada en el repo) seria plausible en RTX 4090 o RTX 3090, pero requiere generar los pesos cuantizados.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (etiqueta presente en el Hub) y endpoints compatibles; llama.cpp, Ollama y vLLM no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Espacio en disco: el repositorio ocupa 36.4 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rlcl-gemma-3-12b-it-chem-s124 | 12.187.325.040 | No disponible | 0.790 en tarea propia de quimica (0.350 antes) | Gemma Terms of Use | Hugging Face (ifogph) |
| google/gemma-3-12b-it | 12.187.325.040 | No disponible | No disponible en la informacion proporcionada | Gemma Terms of Use | Hugging Face (Google) |
| Alternativas de dominio quimico de ~12B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, ya que no se han proporcionado datos de otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- La model card advierte explicitamente de que el modelo es un artefacto de investigacion sobre olvido catastrofico: mejora en la tarea propia y empeora en otras habilidades. No debe usarse como modelo generalista de produccion.
- Riesgo de alucinacion: no cuantificado, pero el ajuste intensivo de dominio puede aumentar la confianza en respuestas incorrectas fuera de quimica.
- Idiomas soportados no documentados; no se garantiza el comportamiento multilingue tras el ajuste.
- Longitud de contexto no documentada en la informacion disponible.
- Restricciones de licencia: se aplican los Gemma Terms of Use (ai.google.dev/gemma/terms), con las obligaciones y restricciones de uso que establece dicho documento.
- No se anadio el token de fin de turno a las respuestas de entrenamiento, lo que puede afectar a la delimitacion de turnos en uso conversacional.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion externa.
- El pipeline declarado es image-text-to-text, pero el ajuste es de texto de quimica; no se ha validado el comportamiento sobre imagenes tras el fine-tuning.

## Enlaces

- Hugging Face: https://huggingface.co/ifogph/rlcl-gemma-3-12b-it-chem-s124
- Modelo base: https://huggingface.co/google/gemma-3-12b-it
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
