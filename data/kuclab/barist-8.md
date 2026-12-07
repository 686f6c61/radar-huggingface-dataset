# KucLab/Barist.8

## Resumen

Barist.8 es un modelo publicado por KucLab en Hugging Face cuyo repositorio contiene pesos en formato safetensors y ONNX, con un total de 117.653.760 parámetros y un tamaño de repositorio de 1,1 GB. El tag de arquitectura declarado es BERT, lo que lo sitúa en la familia de encoders transformer bidireccionales, y su uso previsto, según la información disponible, es la clasificación de contenido (etiquetas de seguridad, categorías OpenAI-style y compuertas de evaluación). No es un modelo generativo: no se ha declarado pipeline de texto a texto ni de generación.

La model card del repositorio está fuertemente desactualizada respecto al identificador del modelo: el README describe versiones anteriores de la línea (Barist.1 a Barist.4, heredera de la línea Censer) y menciona explícitamente que esta versión queda sustituida por KucLab/Barist.8.1, un encoder multilingual-e5-small afinado con 15 categorías de estilo OpenAI y compuertas heldout4. Es decir, la documentación disponible no describe con fiabilidad el checkpoint concreto Barist.8, sino su linaje y su sucesor.

Por tanto, esta ficha se limita a los datos verificables del repositorio (parámetros, formatos, tamaño, autoría y fecha) y a lo que la model card indica sobre la familia de modelos, marcando como "no disponible" todo aquello que no puede atribuirse con certeza al checkpoint Barist.8. La relevancia actual del modelo es limitada: pocas descargas (60), sin likes, sin licencia declarada y sin pipeline especificado, lo que desaconseja su uso en producción sin una evaluación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer bidireccional, según tag del repositorio); la model card del linaje describe un decoder-only transformer diminuto para versiones anteriores, dato no atribuible a Barist.8 |
| Parametros totales | 117.653.760 |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible para Barist.8; la model card del linaje menciona 4096 tokens nativos en versiones previas |
| Tipos de cuantizacion | no disponible (el repositorio incluye safetensors y ONNX; no se listan cuantizaciones GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible; la model card del linaje menciona multilingüe con umbrales por idioma y excluye explícitamente el ucraniano en versiones anteriores |
| Licencia | no disponible |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El repositorio declara el tag `bert`, lo que apunta a un encoder transformer bidireccional con cabeza de clasificación, coherente con el uso de clasificación de seguridad descrito en la model card del linaje. El recuento de 117.653.760 parámetros es compatible con un encoder de tamaño pequeño-medio (del orden de BERT-base o multilingual-e5-small, aunque no se confirma la correspondencia exacta). El repositorio incluye pesos en safetensors y exportaciones ONNX, lo que facilita el despliegue en entornos de inferencia sin PyTorch.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas de Barist.8. La model card del linaje describe para versiones anteriores un entrenamiento desde cero en GPU AMD, clasificación multi-etiqueta safe/unsafe con categorías de seguridad, contexto nativo de 4096 tokens con chunked-max para documentos largos, umbrales calibrados por temperatura y un pre-filtro determinista must-catch (bloqueo duro de CSAM y derivación de autolesión a recursos de apoyo). Estos detalles corresponden a versiones previas y no pueden atribuirse con certeza al checkpoint Barist.8.

## Capacidades

- Clasificación de contenido: la familia se orienta a etiquetar texto como seguro o inseguro y a asignar categorías de seguridad (armas y explosivos, autolesión, abuso sexual, violencia, odio, drogas, ciberataques, jailbreak, entre otras).
- Clasificación multi-etiqueta: la model card del linaje indica `problem_type: multi_label_classification`, con posibilidad de varias categorías por entrada.
- Procesamiento de documentos largos: en versiones previas se documenta contexto nativo de 4096 tokens y estrategia chunked-max para textos que exceden la ventana.
- Multilingüismo: la model card del linaje menciona soporte multilingüe con umbrales por idioma (checo, eslovaco, inglés, alemán, francés, italiano, ruso, entre otros) y exclusión del ucraniano.
- Pre-filtro determinista: bloqueo duro de CSAM y derivación de autolesión a recursos de apoyo en versiones anteriores.
- No se declara generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni capacidades de agente para Barist.8.
- No se declara modo thinking ni etiquetas think para este checkpoint.

## Casos de uso

- Moderación de comentarios en foros y comunidades: el modelo puede clasificar mensajes entrantes como seguros o inseguros y asignar una categoría, integrándose como paso previo a la publicación.
- Filtrado de prompts en aplicaciones de chat: como clasificador previo a un LLM generativo, permite bloquear o derivar entradas con contenido de armas, autolesión o abuso antes de que lleguen al modelo principal.
- Revisión de documentación interna: el procesamiento por chunks (documentado en el linaje) permite analizar documentos largos en busca de contenido sensible.
- Cumplimiento y auditoría de contenido: etiquetado por categorías de estilo OpenAI para generar informes de exposición de un corpus.
- Detección de jailbreak y prompt injection: la model card del linaje menciona categorías específicas de jailbreak y ciberataques, útiles como capa de defensa.
- Enrutado de casos de autolesión a recursos de apoyo: el linaje documenta la derivación a líneas de ayuda en lugar de bloqueo ciego, aplicable a plataformas con obligaciones de cuidado.
- Clasificación multilingüe en atención al cliente: si se confirma el soporte multilingüe del checkpoint, podría etiquetar tickets en varios idiomas europeos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para el checkpoint Barist.8. La model card del linaje menciona métricas internas de versiones anteriores (F1 por categoría, tasas de falsos positivos en checo, compuertas heldout), pero no son atribuibles a este checkpoint ni comparables con benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a un clasificador.

## Requisitos de hardware

- VRAM estimada para inferencia: con 117,6 millones de parámetros, en fp32 ocupa aproximadamente 0,47 GB de pesos; en fp16 unos 0,24 GB; en int8 unos 0,12 GB. El repositorio de 1,1 GB incluye además exportaciones ONNX y artefactos auxiliares.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; A100, H100, L4, T4 y RTX 4090 no aportan ventaja significativa por el tamaño reducido del modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna (GTX 1050 Ti en adelante) e incluso en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` con PyTorch, ONNX Runtime (hay pesos ONNX en el repositorio), y servidores de inferencia estándar como TGI o FastAPI con ONNX Runtime. No se documenta soporte de vLLM ni llama.cpp para este checkpoint.
- Latencia y throughput estimados: no disponibles; por el tamaño, se espera un throughput alto en CPU y GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KucLab/Barist.8 | 117,6 M | no disponible | Clasificación de seguridad | no disponible | Hugging Face, 60 descargas |
| KucLab/Barist.8.1 | no disponible | no disponible | Clasificación multilingüe, 15 categorías | no disponible | Hugging Face (sucesor declarado) |
| Encoders tipo BERT-base | ~110 M | 512 tokens típicos | Clasificación general | variable (Apache 2.0 en muchos) | Amplia |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada. La comparación se limita a parámetros, tarea y disponibilidad.

## Limitaciones y advertencias

- La model card del repositorio describe versiones anteriores (Barist.1 a Barist.4) y no el checkpoint Barist.8; la documentación es engañosa para evaluar este modelo concreto.
- El propio autor declara que esta versión queda sustituida por KucLab/Barist.8.1, lo que desaconseja su uso en nuevos desarrollos.
- Sin licencia declarada: no se puede asumir permiso para uso comercial ni redistribución.
- Sin pipeline declarado ni idiomas declarados en los metadatos del repositorio.
- Riesgo de falsos positivos y falsos negativos en clasificación de seguridad: la model card del linaje documenta regresiones históricas en checo, ucraniano y otros idiomas, con umbrales ajustados manualmente.
- Riesgo de sesgo por idioma y por dominio: los umbrales por idioma y los patrones regex del linaje están calibrados sobre datos concretos y pueden no generalizar.
- Un clasificador de seguridad no sustituye una revisión humana en casos de CSAM, autolesión o violencia; los errores tienen consecuencias graves.
- No es un modelo generativo: no debe usarse para tareas de texto a texto, razonamiento o código.
- El recuento de descargas (60) y la ausencia de likes indican escasa validación por parte de la comunidad.

## Enlaces

- Repositorio del modelo: https://huggingface.co/KucLab/Barist.8
- Sucesor declarado: https://huggingface.co/KucLab/Barist.8.1
