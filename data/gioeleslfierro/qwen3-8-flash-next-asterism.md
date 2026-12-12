# gioeleslfierro/qwen3.8-flash-next-asterism

## Resumen

Qwen3.8-Flash-Next for asterism es una conversión de formato del modelo Qwen3.8-Flash-Next de Qwen (Alibaba), publicada por el usuario gioeleslfierro. No se trata de un modelo nuevo ni de un ajuste fino: son exactamente los mismos pesos del modelo original, transformados a un contenedor GGUF propietario con tipos de tensor específicos del motor de inferencia asterism. El objetivo es permitir la ejecución del modelo en CPU, con los expertos transmitidos en streaming desde un SSD NVMe, sin necesidad de GPU.

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) con 125 000 millones de parámetros totales y 6000 millones activos por token. La conversión aplica una receta de cuantización mixta: tensores densos en 8 bits (Q8G con rotación de Hadamard), expertos enrutados en 4 bits (Q4L con niveles aprendidos y matriz de importancia) y capas de embeddings y routers en F16. El paquete incluye además una capa MTP para decodificación especulativa y un codificador de visión separado.

La relevancia de esta ficha es limitada pero concreta: demuestra que un MoE de 125B puede desplegarse en un equipo de escritorio x86-64 con 64 GB de RAM y 126 GB de disco libre, a costa de depender de un motor propietario (asterism) incompatible con llama.cpp, Ollama y LM Studio. La licencia Qwen Community 1.0 impone restricciones comerciales que deben evaluarse antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion DeltaNet y QSA, hyper-connections, capa MTP |
| Parametros totales | 125 000 millones |
| Parametros activos | 6000 millones |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: Q8G (8 bits, Hadamard) en densos; Q4L (4 bits, niveles aprendidos) en expertos; F16 en embeddings, routers y filas exactas del LM head; FP8 en tabla n-gram |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (qwen-community-1.0) |
| Formato de pesos | GGUF con tipos de tensor propios de asterism (no compatible con llama.cpp, Ollama ni LM Studio) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer de mezcla de expertos con 125B parámetros totales y 6B activos. La model card de la conversión menciona componentes arquitectónicos concretos: atención DeltaNet, atención QSA, hyper-connections y expertos compartidos, además de una capa MTP (multi-token prediction) que se conserva en el archivo principal para habilitar decodificación especulativa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO, ya que la model card de esta conversión no los detalla.

La innovación técnica de esta publicación no está en el entrenamiento sino en el formato: la receta de cuantización combina precisión de 8 bits con rotación de Hadamard en los tensores densos, 4 bits con niveles aprendidos y ponderación por matriz de importancia en los expertos enrutados, y F16 en embeddings, routers y una pantalla Q4L más filas exactas en el LM head. Los expertos se transmiten desde el SSD durante la inferencia, lo que reduce el requisito de RAM a unos 64 GB. El autor indica que una recalibración experimental fue descartada tras pasar 24 de 32 comprobaciones automáticas, frente a 26 de 32 del archivo publicado, con una muestra pequeña y el razonamiento desactivado.

## Capacidades

- Generación de texto y razonamiento: el modelo base es de tipo text-generation; la model card menciona que el razonamiento puede desactivarse, lo que implica soporte de modo de razonamiento (etiquetas think).
- Procesamiento de imágenes: se distribuye un codificador de visión separado (0,9 GB, F16) que habilita entrada de imágenes.
- Decodificación especulativa: el archivo principal incluye la capa MTP para acelerar la generación.
- Mezcla de expertos con enrutamiento: 6B parámetros activos por token sobre 125B totales, lo que reduce el coste computacional por token.
- API compatible con OpenAI: el motor asterism expone una API en http://127.0.0.1:8080 junto con una interfaz web.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en CPU sin GPU: un equipo x86-64 con AVX2, AVX-VNNI, 64 GB de RAM y un NVMe de 126 GB libres puede servir el modelo con asterism, útil para entornos donde no hay acelerador disponible o se prioriza la privacidad de los datos.
- Procesamiento por lotes de documentos con imágenes: el codificador de visión permite extraer y resumir información de capturas, escaneos o gráficos en un pipeline local, sin enviar datos a servicios externos.
- Prototipado de asistentes conversacionales: la API compatible con OpenAI permite integrar el modelo en aplicaciones existentes que ya hablan el protocolo de OpenAI, cambiando solo la URL base.
- Evaluación de modelos MoE de gran tamaño en investigación: al ejecutarse en CPU con expertos en streaming, permite estudiar el comportamiento de un MoE de 125B sin aprovisionar GPUs de 80 GB.
- Generación de texto con decodificación especulativa: la capa MTP incluida permite medir el impacto de la decodificación especulativa en latencia sobre hardware de consumo.
- Despliegue en estaciones de trabajo aisladas: al ser un binario C con API local, encaja en entornos air-gapped donde no se permite instalar runtimes de Python ni frameworks de inferencia convencionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo menciona una comprobación interna de calidad (26 de 32 comprobaciones automáticas superadas) sin especificar qué pruebas componen ese conjunto, y advierte que la muestra es pequeña y el razonamiento estaba desactivado. No se deben extrapolar esos datos a métricas estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- RAM: aproximadamente 64 GB.
- Disco: 126 GB libres, preferiblemente en una unidad NVMe (los expertos se transmiten desde el SSD durante la inferencia).
- CPU: Linux sobre x86-64 con extensiones AVX2 y AVX-VNNI.
- GPU: no se requiere GPU; la model card no menciona soporte de aceleración por GPU.
- Despliegue: exclusivamente mediante el motor asterism (compilación con `make` desde el repositorio de GitHub); no es compatible con llama.cpp, Ollama, LM Studio, vLLM ni TGI.
- Latencia y throughput: no disponibles; la model card remite a la documentación del motor para comparativas medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Ejecucion en CPU |
|---|---|---|---|---|---|---|
| Qwen3.8-Flash-Next for asterism (esta ficha) | 125B | 6B | no disponible | GGUF propietario asterism | Qwen Community 1.0 | Si, con asterism y 64 GB de RAM |
| Qwen3.8-Flash-Next-FP8 (original) | 125B | 6B | no disponible | FP8 (safetensors) | Qwen Community 1.0 | No documentado en la informacion disponible |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables en la documentación proporcionada; no se aportan datos de rendimiento comparativo.

## Limitaciones y advertencias

- Incompatibilidad de formato: los archivos son contenedores GGUF con tipos de tensor propios de asterism y no cargan en llama.cpp, Ollama ni LM Studio. El ecosistema de herramientas disponible es mínimo.
- Dependencia de un único motor: solo funciona con asterism, un proyecto mantenido por el autor del repositorio; no hay garantías de soporte a largo plazo.
- Requisitos de hardware estrictos: exige AVX-VNNI (no presente en todas las CPUs x86-64), 64 GB de RAM y 126 GB de disco NVMe; el streaming desde SSD puede degradar la latencia frente a un despliegue en memoria.
- Riesgo de alucinación: no evaluado en la información disponible; la model card no aporta métricas de fidelidad ni de tasas de error.
- Sesgos: no documentados en la información proporcionada.
- Idiomas y contexto: la longitud de contexto y la lista de idiomas soportados no están disponibles, lo que impide planificar aplicaciones multilingües o de contexto largo.
- Licencia restrictiva: se hereda la Qwen Community License 1.0. Los productos con más de 100 millones de usuarios activos mensuales o 20 millones de dólares de ingresos mensuales deben mostrar el nombre del modelo; un negocio de "Model as a Service" o "AI Work Assistant" requiere una licencia separada de Qwen para uso comercial.
- Calidad de la cuantización: la validación se limita a 32 comprobaciones automáticas con una muestra pequeña y sin modo de razonamiento; no hay evaluación independiente publicada.
- Madurez del artefacto: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe evidencia comunitaria de funcionamiento en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gioeleslfierro/qwen3.8-flash-next-asterism
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Motor asterism: https://github.com/gslf/asterism
- Licencia (archivo LICENSE en el repositorio de Hugging Face): https://huggingface.co/gioeleslfierro/qwen3.8-flash-next-asterism/blob/main/LICENSE
