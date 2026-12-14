# alphaedge-ai/granite-4.0-1b-kor-16384

## Resumen

`alphaedge-ai/granite-4.0-1b-kor-16384` es una version recortada (trimmed) del modelo `ibm-granite/granite-4.0-1b` de IBM, optimizada especificamente para coreano mediante la reduccion del vocabulario del tokenizador. El recorte reduce el vocabulario de 100.352 a 16.384 tokens (un 83,67% menos), lo que se traduce en un modelo un 10,54% mas pequeno en parametros totales: pasa de 1.631.750.144 a 1.459.783.680 parametros.

La tecnica de trimming elimina del vocabulario los tokens poco frecuentes en el idioma objetivo, manteniendo el resto de la arquitectura y los pesos del modelo original. El resultado es un modelo con una huella de memoria menor y un rendimiento esperado similar al original en coreano, aunque degradado en otros idiomas. Es relevante para despliegues en entornos con recursos limitados donde solo se necesita generacion de texto en coreano y se quiere reducir el coste de memoria y almacenamiento.

El modelo se publica bajo licencia Apache 2.0, con pesos en formato safetensors y compatibilidad con la libreria `transformers`. El repositorio ocupa 2,9 GB y ha registrado 60 descargas desde su creacion en marzo de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteMoEHybrid (segun tag `granitemoehybrid`) |
| Parametros totales | 1.459.783.680 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el sufijo `16384` del nombre alude al tamano de vocabulario, no al contexto) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el modelo base admite cuantizacion estandar de transformers) |
| Idiomas soportados | coreano (`ko`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del `ibm-granite/granite-4.0-1b`, etiquetada en el Hub como `granitemoehybrid`. No se dispone en la informacion proporcionada de detalles sobre el numero de capas, dimensiones de atencion, mecanismo de mezcla de expertos ni datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF o DPO).

La innovacion tecnica de esta variante es el proceso de trimming del vocabulario. Se utilizaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para minar la frecuencia de tokens en coreano y seleccionar los 16.384 tokens mas relevantes. El tokenizador y la matriz de embeddings se recortan en consecuencia, eliminando filas de embeddings y cabeceras de salida asociadas a tokens descartados. No se ha realizado un reentrenamiento adicional segun la informacion disponible; el modelo resultante conserva los pesos del original para los tokens supervivientes.

## Capacidades

- Generacion de texto conversacional en coreano, con plantilla de chat aplicada mediante `apply_chat_template`.
- Razonamiento y generacion de texto general en coreano, heredados del modelo base Granite 4.0.
- Soporte de conversaciones multi-turno mediante el formato de chat del tokenizador.
- Capacidad multilingue limitada: el recorte del vocabulario elimina tokens poco frecuentes en coreano, por lo que el rendimiento en otros idiomas se degrada respecto al modelo original.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Generacion de texto en coreano en entornos con memoria limitada: el modelo reduce un 10,54% los parametros y un 83,67% el vocabulario, lo que permite desplegarlo en GPUs consumer o incluso en CPU con menor huella de memoria que el modelo original.
- Asistentes conversacionales en coreano: la plantilla de chat y el soporte de conversaciones multi-turno permiten integrarlo en chatbots de atencion al cliente para usuarios coreanohablantes.
- Prototipado rapido de aplicaciones NLP en coreano: al ser un modelo de ~1,46B parametros con licencia Apache 2.0, es adecuado para experimentacion academica y pruebas de concepto sin coste de licencia.
- Generacion de contenido en coreano: redaccion de textos, resumenes y respuestas automaticas en coreano en aplicaciones de bajo trafico donde no se justifica un modelo mayor.
- Despliegue en edge o dispositivos con recursos restringidos: el menor tamano del vocabulario reduce el coste de la capa de embeddings y la memoria asociada al tokenizador.
- Fine-tuning ligero en coreano: al conservar la arquitectura del modelo base y la licencia permisiva, puede servir como punto de partida para ajuste fino en tareas especificas en coreano con requisitos de VRAM reducidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 2,9 GB solo para pesos (1.459.783.680 parametros x 2 bytes), mas memoria para el contexto y activaciones; en la practica, entre 3,5 y 4,5 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 1,5 GB para pesos; en 4 bits, aproximadamente 0,75-1 GB.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4090, A100, H100). En cuantizacion 4 bits puede caber en GPUs con 2-4 GB.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores en fp16; en cuantizacion 4 bits, en GPUs con 4 GB o menos.
- Opciones de despliegue: `transformers` (documentado en la model card), y por compatibilidad con el formato safetensors y la arquitectura del modelo base, herramientas estandar como vLLM, TGI o llama.cpp tras conversion a GGUF (no documentado explicitamente en la informacion disponible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/granite-4.0-1b-kor-16384` | 1.459.783.680 | 16.384 | ko | apache-2.0 | Hugging Face |
| `ibm-granite/granite-4.0-1b` | 1.631.750.144 | 100.352 | multilingue (segun modelo base) | apache-2.0 | Hugging Face |
| Otros modelos trimmed de Granite 4.0 | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es frente al modelo base: la variante trimmed reduce un 10,54% los parametros y un 83,67% el vocabulario, a cambio de perder cobertura multilingue fuera del coreano. No se dispone de datos de benchmarks que permitan comparar el rendimiento numerico frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- El recorte del vocabulario elimina tokens poco frecuentes en coreano; el rendimiento en otros idiomas se degrada significativamente respecto al modelo base.
- Riesgo de alucinacion inherente a los modelos de lenguaje de ~1,5B parametros; no se han publicado evaluaciones de fidelidad en la informacion disponible.
- Sesgos conocidos: no disponible; se heredan los sesgos del modelo base y de los datos de minado (`lbourdois/fineweb-2-trimming`).
- Limitaciones de contexto: la longitud de contexto no se documenta en la informacion proporcionada; el sufijo `16384` del nombre corresponde al tamano de vocabulario, no a la ventana de contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- Caveat para produccion: el modelo solo se ha validado para coreano; no debe desplegarse en escenarios multilingues sin evaluacion previa. Tampoco se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines que requieran esas capacidades.
- El modelo tiene 60 descargas y 0 likes en el Hub, lo que indica una adopcion muy limitada y ausencia de validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/granite-4.0-1b-kor-16384
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-1b
- Blog sobre la tecnica de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Repositorio de Granite 4.0 Language Models: https://github.com/ibm-granite/granite-4.0-language-models
