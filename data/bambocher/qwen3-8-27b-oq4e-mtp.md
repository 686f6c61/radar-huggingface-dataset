# bambocher/Qwen3.8-27B-oQ4e-mtp

## Resumen

Qwen3.8-27B-oQ4e-mtp es una cuantización mixta de precisión del modelo Qwen3.8-27B, publicada por el usuario bambocher en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una conversión de los pesos originales de Qwen a un formato optimizado para MLX, el framework de Apple para ejecutar modelos de aprendizaje automático sobre silicio de la serie M. La cuantización se ha realizado con oQ (oMLX v0.7.1), una herramienta de cuantización de precisión mixta desarrollada por jundot.

El checkpoint contiene 27.781.427.952 parámetros lógicos distribuidos en tres componentes: el modelo de lenguaje (26.896B), un codificador visual (0.461B) y una cabeza MTP (multi-token prediction, 0.425B). La mezcla de precisión asigna 4 bits afines con grupo de 64 a la mayor parte de los pesos (80,8 %), 5 bits a una fracción menor (17,4 %) y mantiene un 1,9 % en BF16, lo que da una media efectiva de 4,887 bits por peso y un almacenamiento total de 15,806 GiB.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de ~28B parámetros en hardware Apple con memoria unificada moderada, algo que el checkpoint original en BF16 (unos 55 GB) haría inviable en la mayoría de equipos de consumo. La presencia de la cabeza MTP sugiere soporte para decodificación especulativa, y el codificador visual confirma capacidades de imagen. La licencia no está declarada en el repositorio, lo que constituye una advertencia importante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, según tag `qwen3_5`), con codificador visual y cabeza MTP |
| Parametros totales | 27.781.427.952 (27,781B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mezcla afín 4-bit (grupo 64), afín 5-bit (grupo 64) y BF16; media efectiva 4,887 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería `mlx`), cuantización oQ |
| Tamano del repo | 34,0 GB (checkpoint almacenado: 16,971 GB / 15,806 GiB) |
| Componentes | LM 26,896B (15,736 GB), visión 0,461B (0,921 GB), cabeza MTP 0,425B (0,314 GB) |
| Descargas / likes | 22 / 1 |
| Fecha de creación / actualización | 2026-08-18 / 2026-10-20 |

## Arquitectura y entrenamiento

La información disponible no describe el proceso de entrenamiento del modelo base; esta ficha se limita a la cuantización publicada. Por los tags (`qwen3_5`) y la estructura de pesos, se trata de un transformer de la familia Qwen3.5 con tres bloques diferenciados: el modelo de lenguaje principal, un codificador visual de 0,461B parámetros que habilita entrada de imágenes, y una cabeza MTP de 0,425B parámetros. La cabeza MTP (multi-token prediction) es un componente que, en la literatura de Qwen, se emplea para decodificación especulativa: predice varios tokens por paso y permite acelerar la generación verificando esas predicciones contra el modelo principal.

La innovación técnica de este checkpoint es la cuantización mixta de oQ (oMLX v0.7.1). En lugar de aplicar una precisión uniforme, distribuye los pesos según su sensibilidad: el 80,783 % de los pesos lógicos (22,443B) se almacena en afín 4-bit con grupo de 64 (4,50 bits/peso efectivos), el 17,360 % (4,823B) en afín 5-bit (5,50 bits/peso) y el 1,857 % (0,516B) se mantiene en BF16 (16 bits/peso). El resultado es un checkpoint de 15,806 GiB con una media de 4,887 bits/peso, sustancialmente menor que los ~55 GB que ocuparía el modelo en BF16. El autor actualizó el repositorio el 2026-10-20 con una recuantización bajo oMLX v0.7.1, por lo que las copias anteriores deben descargarse de nuevo.

## Capacidades

- Generación de texto y razonamiento: el modelo de lenguaje de 26,896B parámetros soporta tareas de comprensión y generación de lenguaje natural.
- Procesamiento de imágenes: el codificador visual de 0,461B parámetros habilita entrada multimodal (visión-lenguaje), aunque no se detalla la resolución ni el número de tokens visuales.
- Decodificación especulativa: la cabeza MTP de 0,425B parámetros está diseñada para acelerar la inferencia prediciendo múltiples tokens por paso.
- Ejecución en Apple Silicon: el formato MLX y la cuantización a ~4,9 bits permiten inferencia en memoria unificada de equipos Mac.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada (la model card no declara idiomas).
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Mac con memoria unificada: con 15,806 GiB de pesos, el modelo cabe en equipos Apple con 24-32 GB de memoria unificada, lo que permite ejecutar un modelo de ~28B parámetros en un portátil o Mac mini sin GPU dedicada. Se usaría a través de MLX con el checkpoint tal cual.
- Asistente multimodal de escritorio: gracias al codificador visual, se puede emplear para describir capturas de pantalla, extraer texto de imágenes o responder preguntas sobre diagramas en flujos de trabajo locales, sin enviar datos a la nube.
- Prototipado rápido de aplicaciones de visión-lenguaje: investigadores que necesiten validar pipelines multimodales en hardware Apple pueden usar este checkpoint como sustituto ligero del modelo completo en BF16, reduciendo el consumo de memoria a menos de un tercio.
- Generación de texto asistida con baja latencia: la cabeza MTP permite decodificación especulativa, adecuada para aplicaciones interactivas donde la velocidad de generación por token importa, como autocompletado o chat en tiempo real.
- Evaluación de técnicas de cuantización: el checkpoint sirve como referencia para estudiar el impacto de la cuantización mixta (4/5/16 bits) en la calidad de un modelo de 28B, comparando contra el original en BF16.
- Despliegue en entornos con restricciones de memoria: en servidores Apple o clústeres de Mac Studio, el formato de 15,8 GiB permite servir el modelo con mayor densidad por nodo que la versión BF16, útil para pruebas internas o demos.
- Investigación en decodificación especulativa: la separación explícita de la cabeza MTP en el checkpoint facilita experimentos sobre aceptación de tokens especulados y su efecto en throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 15,806 GiB solo para pesos; con overhead de contexto y caché KV, se recomienda un mínimo de 20-24 GB de memoria unificada para contextos moderados.
- Hardware objetivo: Apple Silicon (series M1/M2/M3/M4, especialmente variantes Pro, Max y Ultra). El formato MLX no está pensado para GPUs NVIDIA o AMD.
- ¿Cabe en consumer GPU? No en el sentido habitual: requiere memoria unificada de Apple, no VRAM de GPU dedicada. En un Mac con 24 GB o más es viable; con 16 GB es ajustado y probablemente inviable con contexto largo.
- Opciones de despliegue: MLX (librería nativa), mlx-lm para el modelo de lenguaje, y herramientas derivadas de oMLX. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI, que no soportan este formato de cuantización oQ.
- Latencia y throughput: no disponibles. La presencia de la cabeza MTP sugiere mejora en velocidad de decodificación, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-oQ4e-mtp | 27,781B | no disponible | oQ mixta 4/5/16 bits (4,887 bits/peso) | no disponible | Hugging Face, formato MLX |
| Qwen3.8-27B (original, BF16) | ~27,8B | no disponible | BF16 | no disponible | Referencia del checkpoint; requiere ~55 GB |
| Otros checkpoints MLX de la familia Qwen | ~27B | no disponible | 4-bit uniforme típico | según modelo base | Hugging Face, formato MLX |

No se dispone de datos de benchmarks ni de especificaciones detalladas del modelo base en la información proporcionada, por lo que la comparación se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- Licencia no declarada: el repositorio no especifica licencia, lo que impide determinar si el uso comercial está permitido. Es un riesgo legal relevante para producción.
- Idiomas no declarados: no se puede confirmar el soporte multilingüe ni la calidad en castellano.
- Contexto desconocido: no se indica la longitud máxima de contexto, dato crítico para planificar aplicaciones con documentos largos.
- Cuantización con pérdida: la mezcla 4/5 bits introduce degradación respecto al BF16; la magnitud de la pérdida no está documentada con benchmarks.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se aportan evaluaciones de fidelidad.
- Sesgos: no se documentan sesgos conocidos del modelo base ni de la cuantización.
- Exclusivo de MLX: no es portable a otros runtimes sin reconversión; limita el despliegue a hardware Apple.
- Actualización obligatoria: el autor advierte que las copias anteriores a la recuantización del 2026-10-20 deben descargarse de nuevo, lo que sugiere posibles diferencias de calidad entre versiones.
- Popularidad baja: 22 descargas y 1 like indican poca validación comunitaria; conviene verificar el comportamiento antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bambocher/Qwen3.8-27B-oQ4e-mtp
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
- No se han encontrado otros enlaces (papers, blogs, demos) en la información proporcionada.
