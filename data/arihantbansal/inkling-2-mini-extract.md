# arihantbansal/inkling-2-mini-extract

## Resumen

inkling-2-mini-extract es un adaptador LoRA de 36 MB desarrollado por arihantbansal sobre el modelo multimodal thinkingmachines/Inkling-2-Mini. Su proposito es la extraccion estructurada de JSON en un unico paso (zero chain-of-thought) a partir de texto, documentos escaneados y graficos, sin generar tokens de razonamiento intermedios. Resuelve un problema concreto: obtener salidas JSON validas y calibradas en tareas de extraccion documental manteniendo el coste de inferencia bajo, al evitar la cadena de pensamiento.

El adaptador se entrena sobre el dataset interfaze-ai/sob mas dominios sinteticos disjuntos, con 60 pasos sobre 480 ejemplos zero-CoT, rango 16 y alpha 32, lo que supone 8,98 millones de parametros entrenables sobre atencion, o_proj.gate_proj y vision_tower.merger. Incluye ademas un calibrador (pnull_calibrator.json, 394 bytes) que convierte los logits de inicio de valor en probabilidades p_null calibradas por campo sin generar tokens adicionales.

Es relevante porque demuestra que un adaptador de bajo coste puede mejorar la abstencion ante campos nulos y la aritmetica silenciosa en facturas, aunque el autor advierte que en PDFs escaneados reales no vistos el modelo base rinde ligeramente mejor. La licencia del adaptador es Apache-2.0, mientras que el modelo base conserva su propia licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer multimodal (base Inkling-2-Mini, pipeline image-text-to-text) |
| Parametros totales | 8,98 M parametros entrenables en el adaptador (tamano del repo 36 MB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la inferencia cuantizada local no ha sido evaluada segun el autor) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 para el adaptador y el calibrador; el modelo base conserva su propia licencia |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado sobre el modelo base thinkingmachines/Inkling-2-Mini, que segun las etiquetas de la model card es un transformer con atencion y torre de vision (vision_tower.merger). Los modulos adaptados incluyen la atencion, o_proj.gate_proj y vision_tower.merger, sumando 8,98 millones de parametros entrenables. El entrenamiento se realizo en BF16, con una sola semilla, durante 60 pasos sobre 480 ejemplos zero-CoT extraidos del split de entrenamiento de SOB mas dominios sinteticos disjuntos.

La innovacion principal es el enfoque zero-CoT: se fuerza al modelo a emitir directamente el JSON mediante reasoning_effort="none" y el prefill de etiquetas de mensaje, eliminando los tokens de razonamiento. Ademas, el calibrador pnull_calibrator.json transforma los logits de inicio de valor en probabilidades p_null calibradas por campo sin coste adicional de tokens. El autor documenta que 20 pasos de GRPO online desde este LoRA degradaron el rendimiento en PDFs cortos de ExtractBench (-2,1 pp, p=0,024) y duplicaron el ECE (0,027 a 0,056), por lo que se conservo el checkpoint de SFT.

## Capacidades

- Extraccion de JSON estructurado en un unico paso (zero chain-of-thought) a partir de texto, escaneos y graficos.
- Procesamiento multimodal image-text-to-text: acepta imagenes junto con instrucciones de esquema JSON.
- Cumplimiento de esquemas JSON arbitrarios definidos por el usuario, con soporte de campos obligatorios y tipos nulos.
- Abstencion calibrada ante campos ausentes mediante probabilidades p_null por campo.
- Aritmetica silenciosa en facturas (mejora sobre el base en el suite de silent invoice math).
- Manejo de graficos, tablas y diagramas no etiquetados.
- Soporte de decodificacion restringida con xgrammar segun el autor.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Extraccion de datos de facturas: el adaptador mejora la aritmetica silenciosa (0,985 frente a 0,955 de Value F1 del base) y permite obtener vendor, total y numero de pedido como JSON valido en una sola pasada, sin tokens de razonamiento.
- Procesamiento de escaneos y PDFs cortos: con contexto de hasta 4 paginas, se usa para digitalizar documentos en pipelines batch; el autor recomienda comparar base y LoRA sobre los propios documentos porque en PDFs reales no vistos el base rinde algo mejor.
- Extraccion de tablas y graficos de informes: el LoRA mejora el rendimiento en charts, tables y diagrams (0,981 frente a 0,941 de Value F1), adecuado para convertir visualizaciones en datos estructurados.
- Control de calidad con abstencion: gracias al calibrador p_null (ECE de 0,019 en PDFs de hasta 4 paginas), se puede integrar en flujos donde un campo ausente debe devolverse como null en lugar de inventarse, reduciendo falsos positivos.
- Enriquecimiento de datos para bases de datos: transformar texto anidado del dataset SOB en registros JSON listos para ingesta, con validacion de esquema previa a la escritura.
- Automatizacion de back-office financiero: extraccion determinista (do_sample=False) de importes y referencias para conciliacion contable, con salida JSON parseable y verificable en pipelines de CI/CD.
- Moderacion y validacion documental: uso de la calibracion por campo para marcar documentos incompletos o sospechosos antes de escalarlos a revision humana.

## Benchmarks y rendimiento

Resultados de Value F1 / Perfect-Document Rate con grader determinista y 0 tokens de pensamiento, segun la model card:

| Suite | n | Base | Este LoRA |
|---|---:|---:|---:|
| Trampas de nulos con negativos duros | 40 | 0,955 / 0,300 | 1,000 / 1,000 |
| Aritmetica silenciosa en facturas | 40 | 0,955 / 0,650 | 0,985 / 0,775 |
| Graficos, tablas y diagramas | 40 | 0,941 / 0,775 | 0,981 / 0,825 |
| Texto anidado SOB | 80 | 0,880 / 0,538 | 0,885 / 0,550 |
| PDFs ExtractBench, hasta 4 paginas | 24 | 0,943 / 0,417 | 0,931 / 0,292 |
| PDFs ExtractBench, 5-16 paginas | 15 | 0,857 / 0,333 | 0,835 / 0,333 |
| Macro | 239 | 0,922 / 0,502 | 0,936 / 0,629 |

Comparativas adicionales reportadas por el autor:

- Frente a Cloudflare/clairic (27B) en subconjuntos emparejados: 0,900 frente a 0,752 en PDFs cortos (n=12), 0,974 frente a 0,899 en aritmetica de facturas (n=15) y 0,963 frente a 0,890 en graficos y diagramas (n=20, p=0,052; el base por si solo daba 0,882).
- Calibracion: con pnull_calibrator.json, el ECE en ExtractBench es 0,019 (hasta 4 paginas) y 0,020 (5-16 paginas), frente a 0,041-0,145 de la cabeza de 261-290 MB de Clairic.

## Requisitos de hardware

- El modelo base Inkling-2-Mini en BF16 requiere aproximadamente 53 GB de VRAM, segun la model card.
- El adaptador LoRA anade solo 36 MB, por lo que el requisito dominante es el del modelo base.
- La inferencia cuantizada local no ha sido evaluada por el autor; no hay datos de VRAM para GGUF o cuantizaciones de 4 u 8 bits.
- GPU recomendadas: no disponibles de forma explicita; por el requisito de 53 GB en BF16 se necesitan GPU de clase profesional (A100 80 GB, H100, o configuraciones multi-GPU).
- No cabe en GPU de consumo convencionales en BF16; no hay datos sobre si cabria en consumer GPU con cuantizacion.
- Opciones de despliegue: transformers>=5.16.1 con PEFT y el script local_inference.py del repositorio del autor; soporte de decodificacion restringida con xgrammar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Value F1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| inkling-2-mini-extract (este LoRA) | 8,98 M entrenables sobre Inkling-2-Mini | no disponible | Macro 0,936 / 0,629 perfect | Apache-2.0 (adaptador) | Hugging Face |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | Macro 0,922 / 0,502 perfect | propia del base | Hugging Face |
| Cloudflare/clairic | 27B | no disponible | 0,752-0,899 en subconjuntos emparejados | no disponible | no disponible |

El adaptador supera al base en la mayoria de suites sinteticas y en la macro, pero el base es ligeramente mejor en PDFs escaneados reales no vistos (0,943 frente a 0,931 en hasta 4 paginas). Frente a Clairic, el autor reporta ventajas en los subconjuntos evaluados pese a un tamano muy inferior.

## Limitaciones y advertencias

- En PDFs escaneados reales no vistos (ExtractBench), el modelo base es ligeramente mejor: 0,943 frente a 0,931 de Value F1 en 24 PDFs cortos (p=0,28; 10/24 frente a 7/24 perfectos). El autor recomienda partir del base y comparar ambos.
- Solo soporta ingles segun la model card.
- La inferencia cuantizada local no ha sido evaluada; el requisito de aproximadamente 53 GB en BF16 limita el despliegue.
- Riesgo de alucinacion en campos no presentes, mitigado parcialmente por el calibrador p_null, pero no eliminado.
- El entrenamiento se hizo con una sola semilla y 60 pasos sobre 480 ejemplos, lo que limita la evidencia de robustez.
- El intento de RLVR con GRPO degradó el rendimiento y duplico el ECE, por lo que el checkpoint de SFT es el unico disponible.
- Licencia Apache-2.0 solo para el adaptador y el calibrador; el modelo base conserva su propia licencia, que debe revisarse para uso comercial.
- No se han publicado datos de sesgos especificos.

## Enlaces

- Hugging Face: https://huggingface.co/arihantbansal/inkling-2-mini-extract
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio con codigo, logs de evaluacion y write-up: https://github.com/arihantbansal/inkling-extract
- Script de inferencia local: https://github.com/arihantbansal/inkling-extract/blob/main/src/local_inference.py
- Dataset de entrenamiento: interfaze-ai/sob (referenciado en la model card)
