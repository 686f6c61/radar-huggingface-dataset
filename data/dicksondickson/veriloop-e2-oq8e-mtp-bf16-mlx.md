# dicksondickson/VeriLoop-E2-oQ8e-mtp-bf16-MLX

## Resumen

VeriLoop-E2-oQ8e-mtp-bf16-MLX es una cuantización de 8 bits del modelo VeriLoop-E2, desarrollado originalmente por el laboratorio tsinghua-sigs-robot-lab. La conversión la firma el usuario dicksondickson y está empaquetada en formato MLX, el framework de Apple para ejecutar modelos de forma nativa en chips de la serie M. El checkpoint resultante ocupa 60,2 GB en el repositorio y contiene 27.872.753.616 parámetros (aproximadamente 27,9 mil millones), lo que lo sitúa en la categoría de modelos densos de gran tamano.

La relevancia de esta ficha reside en que es una de las pocas distribuciones públicas de VeriLoop-E2 en formato MLX cuantizado, lo que permite ejecutar un modelo de casi 28B en hardware Apple Silicon sin depender de CUDA. El autor indica que los tensores críticos se mantienen en bf16 y el resto se cuantiza a 8 bits con la técnica oQe de oMLX, con matriz de importancia (imatrix) activada, una actualización publicada el 18 de octubre de 2026 que mejora la calidad respecto a versiones anteriores.

La información pública disponible es escasa: no se detallan idiomas soportados, pipeline ni resultados de benchmarks, y la model card se limita a describir el proceso de cuantización y el uso previsto con oMLX. La licencia es MIT, lo que facilita el uso comercial, pero conviene verificar las condiciones del modelo base antes de desplegarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen, tag qwen3_5 / qwen3.8); detalles no disponibles |
| Parametros totales | 27.872.753.616 (aproximadamente 27,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (oQe de oMLX) con tensores críticos en bf16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors en formato MLX (bf16 + 8-bit), librería mlx |

## Arquitectura y entrenamiento

El modelo base VeriLoop-E2 pertenece a la familia Qwen según las etiquetas de la model card (qwen, qwen3_5, qwen3.8), lo que sugiere una arquitectura transformer decoder-only con atención estándar y posiblemente variantes de atención eficiente propias de las generaciones recientes de Qwen. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO; la model card del checkpoint cuantizado no incluye estos datos y solo remite al repositorio del modelo base.

La innovación técnica de este checkpoint concreto es el pipeline de cuantización: oMLX 0.7.1.dev1 con cuantización oQe de 8 bits y matriz de importancia (imatrix), que preserva en bf16 los tensores considerados críticos para la calidad. El resultado está optimizado para Apple M3 y posteriores. El sufijo "mtp" del nombre podría indicar multi-token prediction, pero no se confirma en la documentación disponible.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base VeriLoop-E2 (no verificadas de forma independiente en esta cuantización).
- Ejecución nativa en Apple Silicon mediante MLX y la herramienta oMLX.
- Cuantización de 8 bits con tensores críticos en bf16, pensada para equilibrar calidad y huella de memoria en chips M3 o superiores.
- Soporte de tool calling, agentes o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo se ejecuta con oMLX en chips M3 o posteriores, aprovechando la cuantización de 8 bits para reducir la huella de memoria frente a un checkpoint bf16 completo de casi 28B.
- Prototipado de asistentes conversacionales en estación de trabajo: al ser un modelo denso de gran tamano, permite probar flujos multi-turno localmente sin GPU dedicada, siempre que se disponga de memoria unificada suficiente.
- Evaluación comparativa de cuantizaciones: útil para medir la degradación de calidad entre el modelo base VeriLoop-E2 y esta versión oQe de 8 bits en tareas de razonamiento y generación.
- Investigación sobre cuantización en MLX: sirve como referencia para estudiar el efecto de la imatrix y la preservación de tensores críticos en bf16 sobre la perplejidad y las respuestas.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del checkpoint facilita integrarlo en productos internos o comerciales, previa revisión de la licencia del modelo base.
- Generación de texto offline en portátiles de gama alta: para tareas de redacción, resumen o análisis de documentos donde no se quiera enviar datos a la nube y se acepte la latencia de un modelo de 27,9B en hardware consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 60,2 GB, por lo que se recomienda al menos 64 GB de memoria unificada en Apple Silicon para cargar el modelo con margen para el contexto y el runtime.
- GPU recomendadas: Apple M3 Max, M3 Ultra, M4 Max o M4 Ultra con 64 GB o más de memoria unificada. No está pensado para GPUs NVIDIA, ya que el formato es MLX.
- ¿Cabe en GPU consumer? En el ecosistema Apple sí, en equipos de gama alta con 64 GB o más; en GPUs consumer convencionales (RTX 4090 con 24 GB) no cabe sin cuantizaciones adicionales no publicadas.
- Opciones de despliegue: oMLX (https://github.com/jundot/omlx) es la vía indicada por el autor; llama.cpp, vLLM, Ollama o TGI no están soportados de forma nativa para este formato MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VeriLoop-E2-oQ8e-mtp-bf16-MLX | 27,9B | no disponible | MLX safetensors (8-bit + bf16) | MIT | Hugging Face |
| VeriLoop-E2 (base) | no disponible | no disponible | safetensors | no disponible | Hugging Face (tsinghua-sigs-robot-lab) |
| Qwen de ~27B (familia referenciada) | ~27B | no disponible | safetensors, GGUF | variable según versión | Hugging Face |

La comparación con alternativas de la misma categoría es limitada porque no se dispone de datos de rendimiento ni de contexto del modelo base. La principal diferencia frente a otras distribuciones es el formato MLX optimizado para Apple Silicon y la licencia MIT del checkpoint.

## Limitaciones y advertencias

- Información muy escasa: no hay datos de benchmarks, idiomas, contexto ni composición del entrenamiento, lo que impide evaluar su calidad de forma objetiva.
- La cuantización de 8 bits puede introducir degradación en tareas sensibles a la precisión numérica (matemáticas, código) respecto al modelo base en bf16.
- Riesgo de alucinación inherente a los modelos de lenguaje de gran tamano; no hay evaluaciones publicadas que lo cuantifiquen.
- Sesgos desconocidos: al no documentarse el dataset de entrenamiento, no se pueden identificar sesgos específicos.
- Restricciones de licencia: el checkpoint es MIT, pero debe verificarse la licencia del modelo base tsinghua-sigs-robot-lab/VeriLoop-E2 antes de uso comercial.
- Dependencia de hardware Apple: el formato MLX no es portable a CUDA sin reconversión, lo que limita su uso en clústeres NVIDIA.
- El autor recomienda volver a descargar la versión de octubre de 2026; copias anteriores pueden tener peor calidad de cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/dicksondickson/VeriLoop-E2-oQ8e-mtp-bf16-MLX
- Modelo base: https://huggingface.co/tsinghua-sigs-robot-lab/VeriLoop-E2
- Repositorio oMLX: https://github.com/jundot/omlx
