# namespaceahr/Ai-Text-Det_1.4

## Resumen

Ai-Text-Det_1.4 es un modelo de clasificación de texto publicado por el usuario namespaceahr en Hugging Face. Se trata de un ajuste fino (finetune) del modelo Qwen/Qwen2.5-7B-Instruct, reorientado desde la generación de texto hacia la clasificación de texto, presumiblemente para la detección de texto generado por IA. El modelo conserva la arquitectura y el tamano del modelo base, es decir, un transformer decoder-only de aproximadamente 7.000 millones de parametros.

El modelo se distribuye bajo licencia EPL-2.0 (Eclipse Public License 2.0) y declara soporte unicamente para el idioma ingles. En el momento de la consulta cuenta con 0 descargas y 0 likes, lo que indica que es un artefacto muy reciente o de circulacion limitada dentro del ecosistema de Hugging Face.

La relevancia de este modelo radica en su proposito: la deteccion de texto sintetico es un problema activo tanto en el ambito academico como en el industrial (moderacion de contenido, verificacion de autoría, integridad academica). Sin embargo, la informacion publica disponible es minima: la model card no incluye detalles sobre el dataset de entrenamiento, el procedimiento de ajuste, las metricas de evaluacion ni los umbrales de decision, por lo que cualquier evaluacion rigurosa exige validacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-7B-Instruct) |
| Parametros totales | Aproximadamente 7.000 millones (segun modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base Qwen2.5-7B-Instruct soporta hasta 32.768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | EPL-2.0 (Eclipse Public License 2.0) |
| Formato de pesos | No disponible (no se especifica safetensors, GGUF ni otros) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Qwen2.5-7B-Instruct, un transformer decoder-only con atencion por causalidad, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). El modelo ha sido reajustado para una tarea de clasificacion de texto, lo que implica la sustitucion de la cabeza de lenguaje por una cabeza de clasificacion (probablemente una capa lineal sobre el token de pooling o el ultimo token), aunque la model card no detalla este extremo.

No se dispone de informacion sobre el dataset de entrenamiento: ni el numero de tokens, ni la composicion (texto humano frente a texto generado por IA, idiomas, dominios), ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado clasico. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. La ausencia de estos datos impide reproducir el entrenamiento o auditar sus sesgos de forma sistematica.

## Capacidades

- Clasificacion de texto binaria o multiclase (segun la cabeza de clasificacion ajustada), orientada a la deteccion de texto generado por IA.
- Procesamiento de entradas en ingles, con la ventana de contexto heredada del modelo base (hasta 32.768 tokens segun la documentacion de Qwen2.5, aunque no confirmado para este finetune).
- No se documenta soporte de tool calling ni function calling en la configuracion de clasificacion.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles declarado.
- No se documentan modos especiales (thinking mode, vision, audio).

## Casos de uso

- Moderacion de contenido en plataformas: el modelo puede clasificar publicaciones o comentarios como generados por IA para aplicar etiquetas de transparencia, aprovechando su ventana de contexto para analizar parrafos completos.
- Integridad academica: universidades y plataformas educativas pueden usar el clasificador como primera senal en la revision de trabajos, combinada con revision humana dada la tasa de falsos positivos tipica de estos sistemas.
- Verificacion editorial: medios y agencias pueden filtrar articulos recibidos de colaboradores externos para detectar contenido sintetico no declarado antes de su publicacion.
- Analisis de datasets: investigadores pueden etiquetar grandes corpus web para estimar la proporcion de texto generado por IA y depurar conjuntos de entrenamiento.
- Deteccion en pipelines de datos: integrado como paso de preprocesado, el modelo puede marcar documentos sospechosos antes de indexarlos en motores de busqueda o sistemas RAG.
- Auditoria de reseñas y opiniones: plataformas de comercio electronico pueden identificar resenas generadas automaticamente y priorizar su revision manual.
- Investigacion en deteccion de IA: sirve como linea base ajustada sobre Qwen2.5-7B para comparar con clasificadores dedicados (por ejemplo, modelos tipo RoBERTa ajustados) en experimentos de deteccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (FP16/BF16): aproximadamente 14-16 GB solo para los pesos, mas overhead de activaciones y KV cache.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 8-9 GB; en 4 bits: aproximadamente 5-6 GB (estimaciones basadas en el tamano del modelo base, no confirmadas para este finetune).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para despliegue en FP16 con lotes grandes; RTX 4090 (24 GB) o RTX A6000 (48 GB) para FP16 con lotes moderados.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas usando cuantizacion de 8 bits o 4 bits (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090).
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama si se generan pesos GGUF (no confirmado que existan), y Transformers con PyTorch para inferencia directa.
- Latencia y throughput: no disponibles; dependen del hardware, la cuantizacion y la longitud de las entradas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| namespaceahr/Ai-Text-Det_1.4 | ~7.000 M | No disponible | Clasificacion (deteccion de IA) | EPL-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-7B-Instruct (base) | ~7.000 M | 32.768 tokens | Generacion de texto | Apache 2.0 (segun modelo base) | Hugging Face, ampliamente usado |
| Clasificadores tipo RoBERTa ajustados para deteccion de IA | 100-400 M | 512 tokens | Clasificacion | Variable (MIT, Apache 2.0) | Multiples en Hugging Face |

La comparativa con clasificadores dedicados es relevante porque un modelo de 7.000 millones de parametros ajustado para clasificacion es considerablemente mas costoso de desplegar que un encoder pequeno, sin que la informacion publica permita justificar esa diferencia en calidad.

## Limitaciones y advertencias

- No se documentan sesgos conocidos, pero al derivar de un modelo entrenado principalmente con datos en ingles, el clasificador probablemente hereda sesgos linguisticos y culturales de ese corpus.
- Riesgo de alucinacion no aplica en sentido estricto a una tarea de clasificacion, pero si existe riesgo de falsos positivos y falsos negativos sistematicos, especialmente en textos humanos formales o en textos de IA editados manualmente.
- Limitacion de idioma: solo se declara ingles; su comportamiento en castellano u otros idiomas no esta documentado.
- La licencia EPL-2.0 permite uso comercial, pero impone obligaciones de copyleft debiles sobre el codigo modificado y requiere revision legal antes de integrarlo en productos propietarios.
- Ausencia total de documentacion sobre el dataset de entrenamiento y las metricas: no es posible evaluar su fiabilidad ni su calibracion antes de desplegarlo.
- El modelo tiene 0 descargas y 0 likes, sin evidencia de validacion por parte de la comunidad; debe tratarse como un artefacto no auditado.
- La fecha de creacion indicada (2026-12-05) es posterior a la del conocimiento de referencia, lo que refuerza la necesidad de verificar la integridad del repositorio antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/namespaceahr/Ai-Text-Det_1.4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
