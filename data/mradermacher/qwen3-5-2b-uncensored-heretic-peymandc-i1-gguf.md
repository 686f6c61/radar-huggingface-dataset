# mradermacher/Qwen3.5-2B-Uncensored-Heretic-Peymandc-i1-GGUF

## Resumen

Este repositorio contiene cuantizaciones GGUF del modelo Qwen3.5-2B-Uncensored-Heretic-Peymandc, un ajuste fino del modelo base Qwen3.5-2B que ha sido modificado para eliminar los mecanismos de rechazo y censura (el sufijo "Heretic" hace referencia a la técnica de ablación de direcciones de rechazo). El trabajo de cuantización lo publica mradermacher, un conocido generador de cuantizaciones GGUF para la comunidad de inferencia local, mientras que el ajuste fino original pertenece al usuario Peymandc.

El modelo está pensado para inferencia en hardware de consumo, dado su tamaño reducido de aproximadamente 2 mil millones de parámetros. Las cuantizaciones publicadas cubren un rango amplio de niveles (desde IQ1_S hasta Q6_K), lo que permite ajustar el equilibrio entre calidad y consumo de memoria según el hardware disponible.

La relevancia de este repositorio es doble: por un lado, facilita el despliegue del modelo en entornos con recursos limitados mediante llama.cpp u Ollama; por otro, forma parte de la tendencia de variantes "uncensored" que buscan eliminar el comportamiento de rechazo en tareas creativas o de investigación. Conviene señalar que los metadatos del repositorio son escasos: no se declara licencia, idiomas ni pipeline, y el tamaño del repo aparece como 0.0 GB, lo que sugiere que los pesos pueden no estar correctamente indexados o el repositorio está vacío en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de Qwen3.5-2B); no se detalla en la información disponible |
| Parámetros totales | no disponible (el dato de 812.958 parece un recuento parcial o erróneo; el nombre indica 2B) |
| Parámetros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones generadas con llama.cpp; imatrix ponderada) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-2B, un transformer denso de la familia Qwen. Sobre él se aplicó un ajuste fino "Heretic" orientado a eliminar el comportamiento de rechazo mediante ablación de direcciones en el espacio de activaciones, una técnica que modifica los pesos para suprimir la tendencia a declinar peticiones. El autor del ajuste es Peymandc. No se dispone de información sobre el dataset de ajuste fino, el número de tokens empleados, ni si se usó RLHF o DPO.

Las cuantizaciones de mradermacher se generan con llama.cpp usando imatrix ponderada (weighted/imatrix quants), lo que en la práctica suele mejorar la calidad de los niveles bajos frente a cuantizaciones sin matriz de importancia. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Qwen3.5-2B.
- Comportamiento "uncensored": se ha ablacionado la tendencia a rechazar peticiones, por lo que responde a solicitudes que el modelo base declinaría.
- Razonamiento y matemáticas básicas: capacidad limitada por el tamaño de 2B; no se documentan modos de pensamiento extendido.
- Generación de código: posible a nivel básico, sin datos de rendimiento publicados.
- Soporte de tool calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; el modelo base Qwen suele tener cobertura multilingüe, pero no se confirma aquí.
- Capacidades especiales (visión, audio, thinking mode): no disponibles.

## Casos de uso

- Escritura creativa sin restricciones: el modelo puede generar narrativa, ficción y contenido que el modelo base rechazaría, útil para autores que necesitan libertad temática en borradores.
- Investigación sobre alineación y seguridad: permite estudiar el comportamiento de un modelo tras la ablación de rechazo, comparándolo con el base para analizar qué se pierde y qué se gana.
- Inferencia local en equipos modestos: las cuantizaciones IQ2/IQ3 permiten ejecutarlo en GPUs de 4-6 GB o incluso en CPU, ideal para pruebas rápidas en portátiles.
- Prototipado de chatbots con personalidad: sirve para experimentar con system prompts y estilos conversacionales sin las negativas del modelo alineado.
- Generación de datos sintéticos para ajuste fino: puede producir pares instrucción-respuesta en dominios donde el modelo base se niega, aunque con revisión humana obligatoria.
- Educación y demostraciones: útil para mostrar en talleres cómo funcionan las cuantizaciones GGUF y la técnica de ablación, dado su reducido tamaño.
- Pruebas de pipelines de inferencia: al ser un GGUF pequeño, sirve para validar despliegues con llama.cpp, Ollama o servidores compatibles antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1-1,5 GB para IQ1/IQ2, 1,5-2 GB para Q3/IQ3, 2-2,5 GB para Q4, 3-4 GB para Q5/Q6 (estimación según el tamaño de 2B; no confirmada por el autor).
- GPU recomendadas: cualquier GPU con 4 GB o más (RTX 3050, GTX 1660, RTX 4060); en GPUs de 8 GB o más cabe con contexto amplio.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa sin conversión.
- Latencia y throughput: no disponibles; dependerán del hardware y del nivel de cuantización.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B-Uncensored-Heretic-Peymandc (este) | ~2B | no disponible | no disponible | GGUF | Variante uncensored con cuantizaciones imatrix |
| Qwen3.5-2B (base) | ~2B | no disponible | no disponible | safetensors/GGUF | Modelo alineado original |
| Otras variantes uncensored de 2B (p. ej. Dolphin, abliterated) | ~2B | variable | variable | GGUF/safetensors | Alternativas de la misma categoría; datos concretos no disponibles |

No se dispone de datos de rendimiento comparativo para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Ausencia de licencia declarada: no se puede confirmar si el uso comercial está permitido; hay que contactar con el autor o asumir riesgo legal.
- Metadatos incompletos: sin idiomas, pipeline ni tamaño de repo fiable; el dato de parámetros (812.958) contradice el nombre del modelo (2B), lo que indica metadatos erróneos o parciales.
- Riesgo elevado de alucinación y de contenido dañino: la ablación de rechazo elimina barreras de seguridad, por lo que puede generar contenido ofensivo, ilegal o factualmente incorrecto sin advertencia.
- Capacidad limitada por tamaño: con ~2B parámetros, el razonamiento complejo, las matemáticas avanzadas y el código de producción quedan lejos de modelos de 7B o superiores.
- Sin datos de benchmarks: no hay evidencia publicada de calidad tras el ajuste fino ni de la degradación introducida por la ablación.
- Contexto desconocido: no se puede planificar su uso en tareas de contexto largo sin verificar la ventana real del modelo base.
- Repositorio con 0 descargas y 0 likes: sin validación de la comunidad; conviene probar antes de integrarlo en producción.
- Uso responsable: al tratarse de un modelo sin censura, su despliegue público requiere moderación externa y cumplimiento normativo (por ejemplo, RGPD y normativa de contenidos).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3.5-2B-Uncensored-Heretic-Peymandc-i1-GGUF
- Modelo original del ajuste fino: https://huggingface.co/Peymandc/Qwen3.5-2B-Uncensored-Heretic-Peymandc
- Perfil del cuantizador: https://huggingface.co/mradermacher
- llama.cpp (motor de cuantización e inferencia): https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
