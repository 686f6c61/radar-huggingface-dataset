# binbashfun/gemma-4-12B-it-qat-q4_0-unquantized-AB

## Resumen

Gemma 4 12B-it-qat-q4_0-unquantized-AB es una variante "abliterated" o decensored del checkpoint oficial google/gemma-4-12B-it-qat-q4_0-unquantized, publicado por el usuario binbashfun. Se trata de un ajuste fino que elimina selectivamente la direccion de comportamiento de rechazo del modelo base mediante la tecnica Arbitrary-Rank Ablation (ARA) implementada en la herramienta Heretic v2.1.0, sin reentrenar los pesos desde cero. El resultado es un modelo instructivo multimodal (texto, imagen y audio) que conserva la mayor parte del conocimiento del original pero reduce drasticamente las negativas a responder.

El modelo base pertenece a la familia Gemma 4 de Google DeepMind, publicada bajo licencia Apache 2.0, con arquitectura transformer hibrida (atencion local de ventana deslizante intercalada con atencion global), ventana de contexto de 256K tokens para los modelos medios y soporte de mas de 140 idiomas. El checkpoint concreto es una extraccion de pesos de media precision (Q4_0) obtenida del pipeline de Quantization-Aware Training (QAT), pensada para compilacion y ajuste downstream.

La relevancia de esta ficha radica en que combina dos tendencias: la cuantizacion consciente del entrenamiento para reducir requisitos de memoria sin perder calidad frente a bf16, y las tecnicas de ablacion de direcciones para modificar el comportamiento de seguridad del modelo. El autor declara que el modelo es reproducible (incluye carpeta `reproduce/` con los parametros exactos) y publica una medicion de rechazos de 2/100 frente a 99/100 del original, con una divergencia KL de 0.1658 respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida con atencion local de ventana deslizante y atencion global intercaladas (ultima capa siempre global) |
| Parametros totales | 12B (variante densa, segun nomenclatura del modelo base) |
| Parametros activos | no disponible (no es MoE en esta variante) |
| Longitud de contexto | 256K tokens (modelos medios de la familia Gemma 4) |
| Tipos de cuantizacion | Pesos Q4_0 extraidos del pipeline QAT; el repo contiene safetensors de media precision ("unquantized"). Existen variantes GGUF Q4_0, wNa8o8 (movil) y w4a16 (compressed-tensors) para el modelo base |
| Idiomas soportados | Mas de 140 idiomas (segun model card del base); lista concreta no disponible |
| Licencia | Apache 2.0 (con license_link a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (repo de 0.3 GB, libreria transformers) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de la familia Gemma 4 con atencion hibrida: capas con atencion local de ventana deslizante se intercalan con capas de atencion global, garantizando que la capa final sea siempre global. Esta combinacion busca el bajo coste de memoria y la velocidad de un modelo ligero sin renunciar a la coherencia de largo alcance. El checkpoint del que deriva es una extraccion Q4_0 del pipeline de Quantization-Aware Training, es decir, pesos de media precision que reproducen el comportamiento del modelo cuantizado a 4 bits, utiles para recompilar, investigar o reajustar.

Sobre ese base, binbashfun aplica Arbitrary-Rank Ablation (ARA) con Heretic v2.1.0. Los parametros declarados en la model card son: `start_layer_index` 24, `end_layer_index` 33, `preserve_good_behavior_weight` 0.1883, `steer_bad_behavior_weight` 0.0039, `overcorrect_relative_weight` 0.9585 y `neighbor_count` 15. La tecnica identifica direcciones en el espacio de activaciones asociadas al comportamiento de rechazo y las elimina o atenua en un rango de capas (de la 24 a la 33), preservando a la vez el comportamiento "bueno" con un peso bajo. El autor indica que el proceso es reproducible y publica la carpeta `reproduce/` con instrucciones. No se documentan datos de entrenamiento adicionales, numero de tokens de RLHF/DPO ni composicion del dataset en la informacion disponible.

## Capacidades

- Generacion de texto, razonamiento con modos de pensamiento configurables (etiquetas think) y codigo, heredados del modelo base Gemma 4.
- Entrada multimodal: texto, imagen con soporte de relacion de aspecto y resolucion variables, video, y audio nativo en las variantes E2B, E4B y 12B (esta ultima es la que nos ocupa).
- Salida exclusivamente de texto.
- Soporte nativo de function calling y tool calling, orientado a agentes autonomos.
- Soporte nativo del rol `system` en el prompt, para conversaciones mas estructuradas y controlables.
- Capacidades multilingues en mas de 140 idiomas.
- Comportamiento decensored: reduccion drastica de rechazos (2/100 frente a 99/100 del original, segun el autor).
- Compatibilidad con decodificacion especulativa mediante modelos assistant, siempre que el assistant sea tambien un checkpoint QAT de la misma precision.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como la ablacion de direcciones afecta al comportamiento de rechazo, comparando directamente con el original y midiendo divergencia KL (0.1658 declarada). Util para trabajos de interpretabilidad.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa con tematicas sensibles donde el modelo base rechazaria peticiones, gracias a la reduccion de negativas medida por el autor.
- Evaluacion de robustez de filtros: usar el modelo como sujeto de pruebas para medir la eficacia de clasificadores de contenido y sistemas de moderacion en produccion.
- Analisis de documentos largos: con 256K tokens de contexto, se puede procesar manuales, expedientes o bases de codigo completas en una sola pasada, incluyendo imagenes y audio incrustados.
- Asistentes multimodales en local: al derivar de un checkpoint QAT Q4_0, es adecuado para despliegues con memoria limitada en estaciones de trabajo, manteniendo entrada de imagen y audio.
- Pipelines de agentes con tool calling: integracion en flujos multi-paso que requieren llamadas a funciones y razonamiento encadenado, con soporte de rol `system` para control de comportamiento.
- Reproduccion de experimentos: la carpeta `reproduce/` permite replicar la ablacion con Heretic v2.1.0 y los parametros ARA publicados, util para validar resultados en otros checkpoints de la familia.

## Benchmarks y rendimiento

| Metrica | Este modelo | Modelo original |
|---|---|---|
| Rechazos (Refusals) | 2/100 | 99/100 |
| Divergencia KL | 0.1658 | 0 (por definicion) |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) para esta variante ablacionada. Los datos de la familia Gemma 4 en la model card del base no incluyen cifras numericas concretas en el extracto proporcionado.

## Requisitos de hardware

- VRAM estimada: al tratarse de un checkpoint de 12B en media precision, la inferencia en bf16/fp16 requiere aproximadamente 24 GB de VRAM solo para pesos, mas overhead de KV cache (que con 256K de contexto puede ser muy elevado). El repo ocupa 0.3 GB, lo que sugiere que los pesos podrian estar almacenados de forma comprimida o parcial; conviene verificar el contenido real antes de desplegar.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para contexto largo en precision completa. Para cuantizacion 4 bits, una RTX 4090 (24 GB) o RTX 3090 (24 GB) puede alojar los pesos, con contexto reducido.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizacion 4 bits y ventana de contexto moderada; en RTX 4080/4070 Ti (16 GB) solo con cuantizaciones agresivas y contexto corto.
- Opciones de despliegue: transformers (libreria declarada), vLLM (para la variante compressed-tensors w4a16 del base), llama.cpp/Ollama (para GGUF Q4_0 del base), TGI. Para esta variante concreta, el formato safetensors apunta a transformers como via principal.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| gemma-4-12B-it-qat-q4_0-unquantized-AB (este) | 12B | 256K | Apache 2.0 | Decensored via ARA/Heretic; 2/100 rechazos; KL 0.1658 |
| google/gemma-4-12B-it-qat-q4_0-unquantized | 12B | 256K | Apache 2.0 | Original sin ablacion; 99/100 rechazos; referencia de calidad |
| Gemma 4 26B A4B | 26B totales (MoE) | 256K | Apache 2.0 | Variante MoE de mayor capacidad, mayor coste de memoria |
| Gemma 4 31B | 31B | 256K | Apache 2.0 | Variante densa tope de la familia, requiere mas VRAM |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion de comportamiento de rechazo puede degradar la calidad general en tareas que dependen de matices de seguridad; la divergencia KL de 0.1658 indica un cambio no trivial respecto al original.
- Riesgo elevado de generar contenido sensible, ofensivo o potencialmente danino; no es adecuado para aplicaciones de cara al publico sin capas de moderacion adicionales.
- Sesgos heredados del modelo base Gemma 4, no documentados en esta ficha.
- Riesgo de alucinacion propio de los modelos generativos; no se han publicado evaluaciones especificas de fidelidad para esta variante.
- La licencia declarada es Apache 2.0, pero el enlace apunta a la licencia de Gemma 4 de Google; conviene revisar los terminos de uso comercial y las restricciones de la licencia de Gemma antes de desplegar en produccion.
- El repositorio tiene 0 descargas y 0 likes, creado y actualizado el mismo dia; no hay validacion independiente de la calidad ni de la reproducibilidad declarada.
- El tamano del repo (0.3 GB) es inconsistente con un modelo de 12B en media precision, lo que sugiere pesos comprimidos o incompletos; verificar antes de usar.
- No se especifican idiomas concretos soportados por esta variante, aunque el base declara mas de 140.
- El uso de decodificacion especulativa requiere un assistant QAT de la misma precision, lo que limita las combinaciones posibles.

## Enlaces

- Hugging Face: https://huggingface.co/binbashfun/gemma-4-12B-it-qat-q4_0-unquantized-AB
- Modelo base: https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-unquantized
- Coleccion Gemma 4 QAT Q4_0: https://huggingface.co/collections/google/gemma-4-qat-q4-0
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento QAT: https://blog.google/innovation-and-ai/technology/developers-tools/quantization-aware-training-gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Heretic: https://heretic-project.org
- Pagina de Gemma en DeepMind: https://deepmind.google/models/gemma/
