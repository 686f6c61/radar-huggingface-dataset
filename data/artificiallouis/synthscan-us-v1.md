# artificiallouis/SYNTHSCAN-US-v1

## Resumen

SYNTHSCAN-US-v1 es un modelo de clasificacion de texto desarrollado por artificiallouis, disenado para la deteccion de texto generado por IA en ingles estadounidense. Se trata de un fine-tuning de FacebookAI/xlm-roberta-base, la variante multilingue de RoBERTa, adaptada a una tarea binaria o de clasificacion de autoria textual dentro del ambito de investigacion en deteccion de contenido sintetico.

El modelo se publica bajo una licencia propia denominada synthscan-research, con acceso restringido (gated) que exige aceptar condiciones en Hugging Face antes de la descarga. Con un tamano de repositorio de aproximadamente 0,1 GB, los pesos se distribuyen en formato safetensors y PyTorch, y el pipeline declarado es text-classification. Su relevancia radica en la creciente necesidad de herramientas de deteccion de texto sintetico en entornos academicos y de moderacion de contenido, aunque su adopcion actual es practicamente nula (0 descargas y 0 likes en el momento de la consulta).

No se dispone de informacion publica sobre el numero de parametros, la longitud de contexto soportada ni los datos de entrenamiento empleados, mas alla de los metadatos de la model card y las etiquetas del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (fine-tuning de FacebookAI/xlm-roberta-base) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | synthscan-research (licencia propia de investigacion) |
| Formato de pesos | safetensors, PyTorch |

## Arquitectura y entrenamiento

El modelo parte de FacebookAI/xlm-roberta-base, un transformer encoder de tipo RoBERTa con atencion bidireccional y tokenizacion SentencePiece, originalmente entrenado de forma multilingue sobre 100 idiomas. Sobre esa base, artificiallouis ha realizado un fine-tuning especifico para la tarea de deteccion de texto generado por IA, segun indican las etiquetas "synthscan", "research" y "ai-text-detection".

No se han publicado detalles sobre el corpus de entrenamiento, el numero de tokens utilizados, la composicion del dataset, ni si se emplearon tecnicas de ajuste como RLHF, DPO o aprendizaje contrastivo. Tampoco se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, arquitecturas hibridas, etc.). La unica informacion disponible sobre el proceso de adaptacion es la derivada de las etiquetas del repositorio, que confirman el fine-tuning sobre el modelo base.

## Capacidades

- Clasificacion de texto para deteccion de contenido generado por IA en ingles.
- Pipeline de text-classification, orientado a etiquetado binario o multietiqueta segun el fine-tuning.
- Capacidad multilingue potencial heredada del modelo base xlm-roberta-base, aunque el modelo solo declara soporte para ingles.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modos de pensamiento.
- No se documenta soporte de vision, audio ni otras modalidades.
- No se documentan capacidades de generacion de texto: es un modelo discriminativo, no generativo.

## Casos de uso

- Moderacion de contenido en plataformas: el modelo puede clasificar publicaciones o comentarios en ingles para marcar posibles textos generados por IA, integrándose en pipelines de moderacion como filtro previo a revision humana.
- Deteccion de ensayos generados por IA en entornos academicos: universidades y plataformas educativas pueden emplearlo como senal complementaria en la evaluacion de trabajos en ingles, siempre con supervision humana y advertencias sobre falsos positivos.
- Verificacion de resenas y opiniones en comercio electronico: permite identificar resenas sinteticas en ingles estadounidense para reducir manipulacion de reputacion en marketplaces.
- Analisis de contenido en redes sociales: clasificacion de publicaciones en ingles para estudios de desinformacion o campanas coordinadas con contenido generado automaticamente.
- Investigacion en deteccion de texto sintetico: el modelo puede servir como baseline o componente en experimentos academicos sobre deteccion de IA, dado su caracter de modelo de investigacion.
- Filtrado en pipelines de curaccion de datos: para conjuntos de datos en ingles, puede usarse para separar muestras potencialmente sinteticas de muestras humanas antes de entrenar otros modelos.
- Auditoria de contenido en medios: redacciones y agencias pueden emplearlo para senalar articulos o notas de prensa sospechosos de generacion automatica en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un fine-tuning de xlm-roberta-base (aproximadamente 278 millones de parametros en el modelo base), la inferencia en fp32 requeriria del orden de 1-2 GB de VRAM, y en fp16 o int8 menos de 1 GB, aunque estos valores son estimaciones basadas en el modelo base y no en datos publicados del repositorio.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente para inferencia; para entrenamiento o fine-tuning adicional se recomiendan A100, H100 o RTX 4090.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: al ser un modelo de la familia transformers con pesos safetensors, puede servirse con Hugging Face Transformers, Text Embeddings Inference (TEI) o integrado en pipelines de inferencia propios; no se documenta soporte de vLLM, llama.cpp ni Ollama (orientados a modelos generativos).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SYNTHSCAN-US-v1 | no disponible (base xlm-roberta-base) | no disponible | Deteccion de texto IA (en) | synthscan-research (gated) | Restringida |
| RoBERTa-base (FacebookAI) | ~125 M | 512 tokens | Clasificacion general | MIT | Abierta |
| XLM-RoBERTa-base (FacebookAI) | ~278 M | 512 tokens | Clasificacion multilingue | MIT | Abierta |
| Detectores de texto IA genericos (p. ej. OpenAI AI Text Classifier, no open source) | no disponible | no disponible | Deteccion de texto IA | Propietaria | Cerrada |

La comparativa se limita a los modelos base y a alternativas genericas, ya que no se dispone de datos publicos de otros detectores open source directamente comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita su uso automatizado y su integracion en pipelines sin intervencion manual.
- Licencia synthscan-research: es una licencia propia de investigacion; no se detallan los terminos exactos, por lo que el uso comercial no esta garantizado y debe revisarse antes de cualquier despliegue en produccion.
- Solo ingles: el modelo declara soporte unicamente para ingles, y concretamente para ingles estadounidense (US), lo que limita su aplicabilidad a otros idiomas o variantes.
- Riesgo de alucinacion y falsos positivos: como todo detector de texto generado por IA, puede clasificar erroneamente texto humano como sintetico, especialmente en estilos formales o no nativos.
- Sesgos conocidos: no disponibles; no se documenta analisis de sesgos por dominio, genero, origen o variedad dialectal.
- Sin benchmarks publicados: no hay evidencia cuantitativa de precision, recall o F1, lo que impide evaluar su rendimiento real frente a alternativas.
- Adopcion nula: 0 descargas y 0 likes en el momento de la consulta, sin comunidad ni soporte documentado.
- Modelo discriminativo: no genera texto ni soporta tool calling, agentes o razonamiento multi-paso; su uso esta acotado a clasificacion.
- Contexto no documentado: se desconoce la longitud maxima de entrada efectiva tras el fine-tuning.

## Enlaces

- Hugging Face: https://huggingface.co/artificiallouis/SYNTHSCAN-US-v1
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
