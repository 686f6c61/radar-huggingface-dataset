# AuWhale/auwhale-gliner25-pruned68k-coreml

## Resumen

AuWhale GLiNER2.5 Pruned 68k (CoreML) es una variante compilada para CoreML de un modelo GLiNER2.5 podado y cuantizado a 8 bits en pesos con activaciones en FP32, publicado por el usuario AuWhale. GLiNER es una familia de modelos encoder de reconocimiento de entidades nombradas (NER) de tipo zero-shot, capaces de extraer entidades a partir de etiquetas definidas dinamicamente en tiempo de inferencia. En este caso, el modelo se emplea como componente del sistema propio de AuWhale para extraer terminos hacia un diccionario contextual dinamico.

La ficha disponible es minima: la model card solo documenta el contenido del archivo ZIP, el esquema de cuantizacion y los hashes. El nombre indica una poda hasta 68k (probablemente 68.000 parametros o dimension de vocabulario/embeddings, no confirmado), pero no se publican detalles de arquitectura, entrenamiento ni evaluacion.

Su relevancia es limitada para la comunidad general: se trata de un artefacto de despliegue interno (CoreML), sin descargas ni likes, orientado a ejecucion en el ecosistema Apple. Resulta util unicamente si se necesita replicar la extraccion de entidades de AuWhale en macOS/iOS o como ejemplo de empaquetado CoreML de GLiNER.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo GLiNER (NER zero-shot); detalles concretos no disponibles |
| Parametros totales | No disponible ("pruned68k" sugiere ~68k, sin confirmar) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos 8 bits (w8) con activaciones FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | CoreML (`gliner25_pruned68k_w8_fp32act.mlmodelc`), empaquetado en ZIP |

## Arquitectura y entrenamiento

La informacion proporcionada no describe la arquitectura interna ni el proceso de entrenamiento. Por los tags y la libreria (`gliner`), se trata de un modelo de la familia GLiNER orientado a NER zero-shot, con etiquetas definidas en inferencia. El autor indica que el modelo ha sido podado ("pruned68k") y convertido a CoreML con pesos a 8 bits y activaciones FP32, lo que reduce el tamano para despliegue en dispositivos Apple.

No se documentan el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales. Tampoco se indica si la poda afecta a capas del encoder o a la proyeccion de etiquetas.

## Capacidades

- Reconocimiento de entidades nombradas (NER) en modo zero-shot con etiquetas definidas dinamicamente.
- Extraccion de terminos hacia un diccionario contextual dinamico, segun la model card.
- Ejecucion compilada en CoreML (entorno Apple: macOS/iOS).
- Capacidad de extraccion multilingue: no disponible.
- Tool calling, agentes, razonamiento multi-paso, vision o audio: no disponibles.

## Casos de uso

- Extraccion de entidades en aplicaciones macOS/iOS: el modelo CoreML se integra directamente en apps nativas de Apple para identificar terminos relevantes en texto sin depender de servidores externos.
- Construccion de diccionarios contextuales dinamicos: tal como indica el autor, el modelo sirve para poblar un diccionario a partir de entidades detectadas en documentos o conversaciones.
- Indexado y enriquecimiento de documentos: extraer entidades de corpus para etiquetado automatico y busqueda semantica en pipelines locales.
- Anonimizacion o pseudonimizacion: localizar nombres, organizaciones o ubicaciones antes de aplicar redaccion sobre textos sensibles.
- Procesamiento offline en dispositivos: al ejecutarse en CoreML con pesos a 8 bits, es adecuado para tareas NER en escenarios sin conectividad.
- Prototipos de extraccion zero-shot: probar etiquetas arbitrarias sin reentrenar, util para rapidos experimentos de informacion estructurada a partir de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 0.1 GB y el ZIP ~132 MB, por lo que la huella de memoria es reducida (no se especifica cifra exacta de inferencia).
- GPU recomendadas: no disponible; al ser CoreML, su ejecucion se asocia a hardware Apple (Apple Silicon, Neural Engine/GPU integrada).
- Compatibilidad con GPU consumer (NVIDIA): no disponible; el artefacto esta compilado para CoreML, no para CUDA.
- Opciones de despliegue: CoreML (Core ML Tools / Vision / Natural Language en Apple), o reconversion desde el modelo base GLiNER si se dispone de los pesos originales (no incluidos).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AuWhale GLiNER2.5 Pruned 68k (CoreML) | No disponible (~68k segun nombre) | No disponible | No disponible | Apache-2.0 | Hugging Face (0 descargas) |
| GLiNER original (familia) | No disponible en esta informacion | No disponible | No disponible | No disponible | Hugging Face / GitHub |
| Modelos NER encoder tipo BERT | No disponible | No disponible | No disponible | Variable | Amplia |

La comparativa detallada no esta disponible porque la informacion proporcionada no incluye datos de rendimiento ni especificaciones de los modelos alternativos.

## Limitaciones y advertencias

- Informacion muy escasa: no hay datos de arquitectura, idiomas, contexto ni evaluacion; cualquier uso en produccion exige validacion propia.
- Es un artefacto especifico de CoreML y del sistema AuWhale; no se garantiza su portabilidad a otros entornos (vLLM, llama.cpp, etc.).
- La poda ("pruned68k") puede degradar la calidad respecto al GLiNER2.5 original, sin que se documente la magnitud de la perdida.
- Sin descargas ni likes: no existe evidencia publica de uso o validacion por terceros.
- Restriccion de plataforma: CoreML esta orientado a ecosistema Apple; no es ejecutable en GPU NVIDIA via CUDA.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales (atribucion, inclusion de la licencia), pero conviene verificar si el modelo base GLiNER tiene condiciones adicionales no reflejadas aqui.
- Riesgo de alucinacion de entidades (falsos positivos) inherente a modelos NER zero-shot con etiquetas dinamicas; no cuantificado.

## Enlaces

- Hugging Face: https://huggingface.co/AuWhale/auwhale-gliner25-pruned68k-coreml
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion proporcionada.
