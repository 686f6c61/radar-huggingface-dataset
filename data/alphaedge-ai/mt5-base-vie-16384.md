# alphaedge-ai/mt5-base-vie-16384

## Resumen

mt5-base-vie-16384 es una version recortada (trimmed) de google/mt5-base, desarrollada por alphaedge-ai y optimizada para el idioma vietnamita mediante reduccion del vocabulario. El modelo conserva la arquitectura original mT5 (transformer encoder-decoder) pero reduce el vocabulario de 250.112 a 16.384 tokens, lo que se traduce en una disminucion del 61,64% en el numero de parametros (de 582,4 millones a 223,4 millones) y una reduccion del 93,45% en el tamano del vocabulario.

La relevancia de este modelo radica en su menor huella de memoria y su capacidad para ejecutarse en entornos con recursos limitados, manteniendo un rendimiento similar al modelo original para vietnamita. Sin embargo, al eliminar tokens no utilizados en ese idioma, el modelo pierde capacidad multilingue y no deberia emplearse fuera del vietnamita. El proceso de trimming se realizo sobre 200.000 textos del dataset lbourdois/fineweb-2-trimming.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5) |
| Parametros totales | 223.395.072 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantizacion posterior) |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura mT5, un transformer encoder-decoder preentrenado de forma masiva y multilingue, tal como se describe en el paper arXiv:2010.11934. La innovacion principal de esta variante no reside en un nuevo entrenamiento, sino en el proceso de trimming: se analizaron 200.000 textos en vietnamita del dataset lbourdois/fineweb-2-trimming para identificar los tokens mas frecuentes y se recorto el vocabulario original de 250.112 a 16.384 tokens. Se conservaron los 256 tokens de byte fallback y los 100 tokens sentinela `<extra_id_N>` del vocabulario original.

No se ha realizado un reentrenamiento completo del modelo tras el recorte; se trata de una version cuantizada/recortada del modelo base google/mt5-base. No se dispone de informacion sobre datos de entrenamiento adicionales, RLHF, DPO ni tecnicas de decodificacion especulativa en la informacion proporcionada.

## Capacidades

- Generacion de texto en vietnamita (text2text-generation).
- Relleno de mascaras (fill-mask), segun el pipeline declarado en el Hub.
- Razonamiento y comprension textual en vietnamita, heredados del preentrenamiento de mT5.
- Capacidad limitada de traduccion automatica desde y hacia vietnamita (al conservar el vocabulario recortado solo para ese idioma, la calidad en otros idiomas se degrada).
- No se ha documentado soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se ha documentado soporte de vision, audio ni modo thinking.
- Capacidades multilingues muy restringidas: el modelo esta optimizado exclusivamente para vietnamita.

## Casos de uso

- Procesamiento de lenguaje natural en vietnamita para entornos con recursos limitados: el modelo puede desplegarse en CPU o GPUs de gama baja gracias a sus 223 millones de parametros, siendo adecuado para tareas de clasificacion, resumen o generacion de texto en aplicaciones locales.
- Relleno de mascaras y correccion de texto en vietnamita: el pipeline fill-mask permite utilizarlo en tareas de autocompletado o deteccion de errores en documentos vietnamitas.
- Generacion de texto en aplicaciones de bajo coste: al reducir el tamano del vocabulario y de los parametros, puede integrarse en servicios con presupuesto de memoria reducido para generar respuestas en vietnamita.
- Prototipado rapido de sistemas text2text en vietnamita: investigadores que necesiten un modelo base ligero para experimentar con fine-tuning en vietnamita pueden partir de esta version sin cargar el modelo completo de 582 millones de parametros.
- Traduccion automatica de bajo recursos desde vietnamita: aunque no es su tarea principal, el modelo puede emplearse como base para fine-tuning en traduccion vietnamita-ingles con requisitos de hardware modestos.
- Analisis de sentimiento y clasificacion de textos vietnamitas: el modelo puede fine-tunearse para tareas discriminativas en vietnamita con un coste computacional reducido.
- Educacion e investigacion: util como ejemplo practico de trimming de vocabulario para estudiar el impacto de la reduccion del vocabulario en el rendimiento de modelos multilingues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,8 GB en precision FP32 (tamano del repo), alrededor de 0,9 GB en FP16 y menos de 0,5 GB en cuantizacion de 4 bits.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1050 Ti, RTX 3050, RTX 4060, etc.); tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna.
- Opciones de despliegue: transformers (libreria declarada), vLLM, TGI, llama.cpp (si se convierte a GGUF), Ollama (previa conversion).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-vie-16384 | 223,4 M | No disponible | Vietnamita | Apache 2.0 | Hugging Face |
| google/mt5-base | 582,4 M | No disponible | Multilingue (101 idiomas) | Apache 2.0 | Hugging Face |
| google/mt5-small | 300 M | No disponible | Multilingue | Apache 2.0 | Hugging Face |
| VietAI/vit5-base | 220 M | No disponible | Vietnamita | Apache 2.0 | Hugging Face |

La principal ventaja de mt5-base-vie-16384 frente a google/mt5-base es su menor tamano (61,64% menos parametros) y su vocabulario reducido, lo que abarata el despliegue en vietnamita. Frente a modelos especificos para vietnamita como VietAI/vit5-base, la diferencia clave es que mt5-base-vie-16384 deriva de mT5 y conserva la arquitectura original, mientras que vit5-base fue entrenado especificamente para vietnamita. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta optimizado exclusivamente para vietnamita; su rendimiento en otros idiomas se degrada significativamente al haberse eliminado tokens no utilizados en ese idioma.
- Riesgo de alucinacion inherente a los modelos de lenguaje preentrenados sin fine-tuning especifico.
- No se han publicado benchmarks que validen el rendimiento real tras el trimming; el autor afirma que "deberia rendir de forma similar" al original, pero no aporta metricas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base google/mt5-base tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- Al ser un modelo recortado sin reentrenamiento, puede presentar degradaciones en tareas que requieran tokens eliminados del vocabulario.
- No se ha documentado la longitud de contexto soportada, lo que dificulta planificar su uso en tareas de contexto largo.
- El numero de descargas (15) y likes (0) indica que es un modelo poco validado por la comunidad; se recomienda precaucion en produccion sin evaluacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-vie-16384
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mT5: https://arxiv.org/abs/2010.11934
