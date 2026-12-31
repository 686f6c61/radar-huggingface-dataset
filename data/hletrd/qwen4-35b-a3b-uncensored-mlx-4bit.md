# hletrd/Qwen4-35B-A3B-Uncensored-MLX-4bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) desarrollado por Qwen (Alibaba). La ficha corresponde a la variante publicada por el usuario hletrd, que además aplica un proceso de "abliteration" para eliminar los mecanismos de rechazo del modelo base, dando lugar a una versión sin censura orientada a generación de texto conversacional.

El modelo está pensado para su ejecución local en hardware de Apple Silicon mediante la librería MLX, aprovechando el formato nativo de cuantización de 4 bits que reduce la huella de memoria respecto a los pesos originales. Según el identificador, la arquitectura cuenta con 35.000 millones de parámetros totales y 3.000 millones de parámetros activos por token, lo que sitúa su coste computacional por paso en el rango de un modelo denso de 3B mientras mantiene la capacidad de representación de un MoE de 35B.

Su relevancia actual radica en dos factores: por un lado, permite desplegar un MoE de gran capacidad en equipos de sobremesa con memoria unificada; por otro, la eliminación de rechazos lo hace atractivo para proyectos de investigación sobre alineación, evaluación de sesgos y generación sin filtros, aunque con implicaciones legales y éticas que se detallan en las advertencias. El acceso al repositorio está restringido (gated) y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), familia Qwen4 (`qwen4_moe`) |
| Parametros totales | 35.000 millones (según identificador; recuento no verificado) |
| Parametros activos | 3.000 millones (según identificador; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX), etiqueta `quantized` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (`mlx`, `safetensors`) |

Datos adicionales del repositorio: tamaño total de 35,3 GB, 3.572 descargas, 3 likes, creado el 4 de diciembre de 2026 y actualizado el 30 de diciembre de 2026. Modelo base declarado: `Qwen/Qwen4-35B-A3B`. Etiquetas relevantes: `uncensored`, `abliterated`, `qwen4`, `text-generation`, `conversational`.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) de la familia Qwen4, con 35.000 millones de parámetros totales y 3.000 millones activos por token según el identificador del repositorio. En una arquitectura MoE de este tipo, cada token se enruta a un subconjunto de expertos, de modo que el coste de inferencia se aproxima al de un modelo denso de 3B mientras la capacidad total de parámetros permanece disponible. No se dispone de información sobre el número de expertos, la granularidad del enrutamiento, la dimensión de las capas ni el mecanismo de atención empleado.

Respecto al entrenamiento, la información proporcionada no detalla el volumen de tokens, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base. La única transformación documentada en esta ficha es la cuantización a 4 bits en formato MLX y el proceso de abliteration aplicado por el autor de la ficha (`hletrd`), que modifica los pesos para suprimir la dirección de rechazo aprendida durante la alineación. No se especifica la metodología exacta de abliteration ni el impacto cuantificado sobre capacidades.

## Capacidades

- Generación de texto conversacional multi-turno, según la etiqueta `conversational` del repositorio.
- Razonamiento y generación de código: capacidades esperables en la familia Qwen4, aunque no documentadas explícitamente en la información disponible.
- Multilingüismo: no disponible; el repositorio no declara idiomas soportados.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo "sin censura": el proceso de abliteration elimina los rechazos del modelo base, permitiendo respuestas a peticiones que el modelo original declinaría.
- Ejecución local en Apple Silicon mediante MLX con pesos cuantizados a 4 bits.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo la abliteration afecta a la distribución de respuestas, comparando directamente con el modelo base Qwen4-35B-A3B en experimentos controlados de red-teaming y evaluación de rechazos.
- Generación creativa sin filtros: escritura de ficción, guiones o narrativa con temáticas que los modelos alineados suelen rechazar, ejecutada localmente en un Mac con memoria unificada suficiente.
- Evaluación de sesgos y toxicidad: al carecer de mecanismos de rechazo, sirve como objeto de estudio para medir la prevalencia de contenido sesgado o dañino en modelos sin alineación, dentro de un marco de investigación ético.
- Prototipado de asistentes conversacionales en local: con 3.000 millones de parámetros activos por token, el coste de inferencia es bajo para un MoE de 35B, lo que permite iterar sobre prompts y flujos conversacionales en un portátil o Mac Studio sin depender de la nube.
- Análisis de textos sensibles con privacidad: al ejecutarse en local vía MLX, los datos no salen del dispositivo, lo que resulta adecuado para procesar documentos confidenciales o materiales que no pueden enviarse a APIs externas.
- Benchmarking de cuantización: comparar la calidad de la cuantización a 4 bits en MLX frente a los pesos originales en tareas de generación, evaluación de perplejidad y razonamiento, como referencia para otras cuantizaciones de la misma familia.
- Desarrollo de pipelines de generación de texto en macOS: integración mediante la librería MLX en aplicaciones nativas de Apple Silicon para tareas de resumen, reescritura o generación de contenido por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 35,3 GB en disco, lo que da una referencia del espacio necesario para los pesos cuantizados a 4 bits en MLX.
- La ejecución requiere Apple Silicon (series M1, M2, M3 o M4) con memoria unificada; no es compatible con GPUs NVIDIA o AMD mediante MLX.
- Memoria unificada estimada: no disponible de forma oficial; como referencia práctica, el tamaño del repositorio (35,3 GB) más el overhead de la KV cache y del runtime MLX sugiere configuraciones de 48 GB o superiores para contexto largo, y de 36-48 GB para contexto corto. Esta estimación no está verificada por el autor.
- GPU recomendadas: chips Apple M-series con memoria unificada amplia (M2 Ultra, M3 Max, M4 Max con 64 GB o más). No aplica A100, H100 ni RTX 4090 por la incompatibilidad de MLX con CUDA.
- Despliegue: librería MLX (`mlx-lm`), con soporte de carga de safetensors cuantizados. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-4bit (este) | 35B totales / 3B activos | no disponible | MLX safetensors 4-bit | Apache 2.0 | Hugging Face (gated) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | safetensors (original) | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen4-35B-A3B (GGUF, AWQ) | 35B totales / 3B activos | no disponible | GGUF / AWQ | Apache 2.0 | no disponible en la búsqueda |

La comparación principal es con el modelo base Qwen/Qwen4-35B-A3B: comparten arquitectura y licencia, pero esta ficha se distingue por la cuantización MLX de 4 bits y la abliteration. Los benchmarks comparativos entre ambas versiones no están disponibles. No se han identificado en la información proporcionada otros modelos comparables de la misma categoría con datos verificables.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo del modelo base, por lo que el modelo puede generar contenido dañino, ilegal o éticamente problemático sin advertir. Su uso en producción requiere filtros externos y una evaluación de riesgos previa.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume la responsabilidad legal del contenido generado, especialmente relevante dado el carácter "uncensored".
- El acceso al repositorio está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.
- El recuento de parámetros (35B totales / 3B activos) proviene del identificador del repositorio y no está verificado según la propia ficha de Hugging Face ("Alcance del recuento de parámetros sin verificar").
- La cuantización a 4 bits introduce degradación respecto a los pesos originales; no se han publicado evaluaciones de la pérdida de calidad.
- No se dispone de información sobre longitud de contexto, idiomas soportados ni datos de entrenamiento, lo que dificulta evaluar su idoneidad para tareas específicas.
- Ejecución limitada a Apple Silicon mediante MLX: no hay soporte documentado para GPUs NVIDIA/AMD, lo que restringe su despliegue en infraestructura de servidores convencional.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado medidas cuantitativas para este modelo.
- La información de sesgos es no disponible; dado el proceso de abliteration, es esperable una mayor propensión a respuestas sesgadas o inapropiadas.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Librería MLX: https://github.com/ml-explore/mlx
- MLX-LM: https://github.com/ml-explore/mlx-lm
