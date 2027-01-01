# assassin58/zils-lite-a1

## Resumen

`assassin58/zils-lite-a1` es un modelo de lenguaje de tipo base afinado (finetune) publicado en Hugging Face por el usuario `assassin58` el 1 de enero de 2027. Se trata de un ajuste del modelo `Qwen/Qwen3.5-0.8B`, un transformer denso de aproximadamente 853 millones de parametros segun los metadatos del Hub (852.985.920 pesos), con el repositorio ocupando 1,7 GB en formato safetensors. El modelo se distribuye bajo licencia Apache 2.0 y su acceso esta restringido (gated), por lo que requiere aceptar condiciones en la pagina del repositorio.

La relevancia de esta ficha radica en su posicion dentro de la familia de modelos compactos sub-1B, un segmento donde la inferencia en hardware de consumo y en entornos embebidos es viable. El modelo declara como base secundaria `zils-ai/z3-lite-weekly`, lo que sugiere un proceso de ajuste en dos etapas o una destilacion parcial desde una variante de la familia Zils, aunque no se proporciona documentacion tecnica que detalle ese procedimiento.

No se dispone de model card con detalles de entrenamiento, idiomas, benchmarks ni casos de uso declarados. Toda la informacion tecnica de esta ficha procede de los metadatos publicos del Hub y de la identificacion del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (inferida del modelo base Qwen/Qwen3.5-0.8B; no disponible en model card) |
| Parametros totales | 852.985.920 (aprox. 853 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1,7 GB |
| Acceso | Restringido (gated) |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Modelo base secundario | zils-ai/z3-lite-weekly |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base `Qwen/Qwen3.5-0.8B`, un transformer denso de aproximadamente 853 millones de parametros. No se ha publicado informacion sobre el numero de capas, dimensiones de atencion, tipo de atencion (full o sliding window) ni sobre el mecanismo de tokenizacion empleado en este finetune concreto.

Respecto al entrenamiento, la unica informacion disponible es la declaracion de dos modelos base (`Qwen/Qwen3.5-0.8B` y `zils-ai/z3-lite-weekly`), lo que indica que el modelo deriva de un proceso de ajuste sobre el primero, posiblemente con datos o destilacion procedentes del segundo. No consta informacion sobre volumen de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO, SFT) ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Tampoco se documenta si el ajuste fue supervisado, por preferencias o por destilacion.

## Capacidades

No se ha publicado una model card que detalle las capacidades del modelo. Las siguientes afirmaciones se derivan de la arquitectura del modelo base y deben considerarse no verificadas para este finetune concreto:

- Generacion de texto en formato autoregresivo, heredada de la arquitectura Qwen3.5.
- Capacidad potencial de razonamiento y generacion de codigo, coherente con la familia Qwen3.5, aunque no hay evaluacion publicada para esta variante.
- Soporte de tool calling y function calling: no disponible en la documentacion; la familia base suele incluirlo en variantes mayores, pero no se confirma para este modelo.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; los idiomas no estan declarados en los metadatos.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles; el pipeline no esta declarado y el modelo base es de texto.

## Casos de uso

Los casos siguientes son propuestas de aplicacion razonables para un modelo denso de aproximadamente 853 M de parametros, pero no estan respaldados por documentacion oficial del modelo:

- Clasificacion y enrutamiento de texto en produccion: un modelo de 853 M cabe en CPU y permite clasificar intenciones o categorizar tickets de soporte con latencias de decenas de milisegundos en GPU de consumo.
- Generacion asistida en entornos con recursos limitados: util para completar frases, resumir notas o generar respuestas cortas en aplicaciones de escritorio o moviles donde no es viable cargar modelos de 7B o superiores.
- Prototipado rapido de pipelines de NLP: por su tamano reducido, permite iterar sobre tareas de extraccion de informacion o reescritura de texto antes de escalar a un modelo mayor.
- Filtrado previo en cadenas de RAG: el modelo puede actuar como reranker o filtro ligero de fragmentos recuperados antes de pasar el contexto a un modelo generador mas grande.
- Ajuste adicional (fine-tuning) por parte de terceros: al estar bajo Apache 2.0 y tener solo 853 M de parametros, es viable reentrenarlo en una unica GPU de consumo para dominios especificos (legal, medico, soporte interno).
- Evaluacion comparativa de tecnicas de alineacion: como modelo pequeno y de acceso abierto, sirve como banco de pruebas para estudiar el efecto de SFT o DPO en modelos sub-1B.
- Inferencia en dispositivos embebidos: con cuantizacion a 4 bits, el modelo ocupa del orden de 500 MB, lo que permite ejecutarlo en Raspberry Pi o dispositivos con 2-4 GB de RAM, si bien no se han publicado cuantizaciones oficiales para esta variante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,7 GB de pesos mas overhead de activaciones; se recomienda al menos 2,5-3 GB de VRAM.
- VRAM estimada con cuantizacion a 8 bits: del orden de 0,9-1,1 GB.
- VRAM estimada con cuantizacion a 4 bits: del orden de 0,5-0,7 GB (no se han publicado cuantizaciones oficiales; habria que generarlas).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3050, RTX 4060, RTX 4090, A10, L4 o superiores son suficientes. Tambien es viable en CPU con AVX2/AVX-512.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas, incluidas GTX 1650, RTX 3050 y RTX 4060.
- Opciones de despliegue: vLLM, llama.cpp (previa conversion a GGUF), Ollama (previa creacion de Modelfile), TGI y transformers con PyTorch. La disponibilidad de cuantizaciones GGUF no esta confirmada en el repositorio.
- Latencia y throughput estimados: no disponibles. Para un modelo de 853 M en una RTX 4090 se esperan decenas de miles de tokens por segundo en batch grande, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| assassin58/zils-lite-a1 | 853 M | no disponible | Apache 2.0 | Gated | Finetune de Qwen3.5-0.8B, sin model card |
| Qwen/Qwen3.5-0.8B | aprox. 800 M | no disponible | Apache 2.0 (segun modelo base) | Publico | Modelo base original, con documentacion oficial |
| zils-ai/z3-lite-weekly | no disponible | no disponible | no disponible | no disponible | Modelo base secundario declarado; sin datos publicos en la informacion proporcionada |

No se dispone de informacion suficiente para comparar rendimiento, ya que ninguno de los modelos relevantes tiene benchmarks publicados en la documentacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de model card: no hay documentacion sobre datos de entrenamiento, capacidades, idiomas ni limitaciones, lo que dificulta la evaluacion responsable.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que anade friccion a la integracion.
- Riesgo de alucinacion: inherente a modelos densos de este tamano, que suelen mostrar mayor propension a inventar contenido factual que modelos de 7B o superiores; no se ha evaluado en esta variante.
- Sesgos conocidos: no disponibles, pero al derivar de Qwen3.5 hereda los sesgos del modelo base, cuyos datos de entrenamiento no se detallan.
- Idiomas: no declarados; no se puede asumir soporte de castellano u otros idiomas sin verificacion.
- Longitud de contexto no documentada: no se conoce la ventana efectiva, lo que limita el diseno de casos de uso con contexto largo.
- Calidad del finetune no verificada: con cero descargas y cero likes en el momento de la ficha, no hay evidencia comunitaria de que el ajuste mejore el modelo base; en caso de duda, se recomienda comparar directamente contra Qwen/Qwen3.5-0.8B.
- Licencia Apache 2.0: permite uso comercial y redistribucion sin restricciones adicionales, siempre que se mantenga el aviso de licencia y los cambios se documenten.
- Caveat de produccion: sin benchmarks ni evaluacion de seguridad, no se recomienda desplegar en aplicaciones orientadas al usuario final sin una evaluacion previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/assassin58/zils-lite-a1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo base secundario declarado: https://huggingface.co/zils-ai/z3-lite-weekly
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la informacion disponible.
