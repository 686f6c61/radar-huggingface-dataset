# Johnnybae/dama-gusul

## Resumen

Dama-gusul es un ajuste fino (finetune) del modelo multimodal Gemma 4 E2B instruido, publicado por el usuario Johnnybae en Hugging Face. Se trata de un modelo de tipo image-text-to-text, es decir, acepta entradas combinadas de imagen y texto y genera texto como salida. El modelo base es la variante cuantizada en 4 bits de Unsloth (unsloth/gemma-4-E2B-it-unsloth-bnb-4bit), que a su vez deriva de la familia Gemma 4 de Google.

El repositorio contiene 5.123.178.051 parametros en formato safetensors (aproximadamente 5,1 mil millones) y ocupa 18,5 GB, lo que sugiere pesos almacenados en una precision superior a la del checkpoint base cuantizado. El ajuste se realizo con Unsloth y la libreria TRL de Hugging Face, segun indica la propia model card, con una licencia Apache 2.0.

La relevancia de este modelo es limitada y muy especifica: se trata de un finetune comunitario con solo 17 descargas y sin likes en el momento de la consulta, sin documentacion sobre el dataset de ajuste, el proceso de entrenamiento ni evaluaciones. Resulta util unicamente como ejemplo de flujo de trabajo de finetuning multimodal con Unsloth, no como modelo de referencia para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Gemma 4 E2B; detalles internos no disponibles |
| Parametros totales | 5.123.178.051 (segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | el modelo base esta en bnb-4bit; el repo publicado contiene safetensors (precision exacta no disponible) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Gemma 4 E2B en su variante instruida, un transformer multimodal capaz de procesar imagenes y texto. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, mecanismos de atencion ni sobre si incorpora innovaciones como atencion lineal o decodificacion especulativa; la model card no detalla nada de esto.

El entrenamiento consistio en un finetune supervisado sobre el checkpoint unsloth/gemma-4-E2B-it-unsloth-bnb-4bit, realizado con Unsloth y TRL. No se especifica el dataset utilizado, el numero de tokens de entrenamiento, la composicion de los datos, ni si hubo fases de RLHF o DPO. Tampoco se indica la precision del entrenamiento ni si se aplicaron tecnicas como LoRA o QLoRA, aunque el uso de Unsloth y un base en 4 bits apunta a un ajuste eficiente en memoria. No hay informacion sobre el hardware empleado ni la duracion del entrenamiento.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text), heredada del modelo base Gemma 4 E2B instruido.
- Conversacion multi-turno en ingles, segun el tag conversational del repositorio.
- Procesamiento de imagenes como entrada junto a instrucciones textuales.
- Compatibilidad con text-generation-inference y endpoints_compatible, lo que facilita su despliegue en infraestructura de inferencia estandar.
- Capacidades de tool calling, agentes o razonamiento multi-paso: no documentadas en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun el campo language.
- Modo thinking, audio u otras capacidades especiales: no disponibles.

## Casos de uso

- Prototipado de asistentes visuales en ingles: el modelo puede recibir una imagen y una pregunta textual y devolver una descripcion o respuesta, util para validar rapidamente pipelines multimodales antes de pasar a modelos mayores.
- Experimentacion academica con finetuning multimodal: sirve como ejemplo reproducible de como ajustar un Gemma 4 E2B con Unsloth y TRL, comparando el checkpoint resultante con el base.
- Extraccion de informacion de capturas o documentos escaneados en ingles: dado su caracter image-text-to-text, puede emplearse para transcribir o resumir contenido visual en flujos internos de baja criticidad.
- Generacion de descripciones de imagenes para catalogos o inventarios en ingles, siempre que se valide la calidad de salida por la ausencia de evaluaciones publicadas.
- Base para nuevos finetunes comunitarios: al estar bajo Apache 2.0 y en safetensors, puede reutilizarse como punto de partida para ajustes adicionales con licencia permisiva.
- Despliegue en entornos con TGI o endpoints compatibles para pruebas de integracion de APIs multimodales, aprovechando el tag endpoints_compatible del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 5,1 mil millones de parametros, en fp16 se requieren aproximadamente 10-11 GB solo para pesos, mas overhead de activaciones y cache KV; en cuantizacion 4 bits podria reducirse a unos 3-4 GB de pesos.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion con TGI; RTX 4090 (24 GB) o RTX 3090 para inferencia en fp16 con margen ajustado.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas en fp16, y en tarjetas de 8-12 GB si se cuantiza a 4 u 8 bits.
- Opciones de despliegue: transformers, text-generation-inference (el repo incluye el tag correspondiente), llama.cpp u Ollama si se generan pesos GGUF (no incluidos en el repo), y vLLM para servir en lote.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Johnnybae/dama-gusul | 5,1 B | no disponible | Apache 2.0 | Hugging Face, 17 descargas | Finetune comunitario sin evaluaciones |
| unsloth/gemma-4-E2B-it-unsloth-bnb-4bit (base) | no disponible | no disponible | Apache 2.0 (segun repo) | Hugging Face | Checkpoint base en 4 bits del que deriva |
| Gemma 4 E2B-it (original de Google) | no disponible | no disponible | no disponible en la informacion | Hugging Face / Google | Modelo oficial instruido multimodal |

No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- Ausencia total de evaluaciones: no hay benchmarks, metricas ni validacion humana publicada, por lo que la calidad del finetune es desconocida.
- Dataset de ajuste no documentado: se desconoce que datos se usaron, lo que impide evaluar sesgos introducidos o sobreajuste.
- Idioma: el modelo esta declarado solo para ingles; su comportamiento en castellano no esta garantizado.
- Riesgo de alucinacion: inherente a los modelos generativos, agravado por la falta de evaluacion especifica del finetune.
- Licencia Apache 2.0 declarada por el autor, pero conviene verificar las condiciones del modelo base Gemma y de la variante de Unsloth antes de un uso comercial.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas de contexto largo.
- Repositorio de 18,5 GB con solo 17 descargas y sin mantenimiento aparente; riesgo de que no se actualice o corrija.
- No apto como modelo de produccion sin una evaluacion previa exhaustiva por parte del equipo que lo adopte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Johnnybae/dama-gusul
- Modelo base: https://huggingface.co/unsloth/gemma-4-E2B-it-unsloth-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
