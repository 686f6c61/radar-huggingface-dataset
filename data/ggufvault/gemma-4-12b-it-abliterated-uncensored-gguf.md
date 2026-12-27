# ggufvault/gemma-4-12B-it-abliterated-uncensored-GGUF

## Resumen

`ggufvault/gemma-4-12B-it-abliterated-uncensored-GGUF` es una cuantizacion en formato GGUF de un modelo derivado de la familia Gemma 4 de Google, publicado por el usuario `ggufvault` el 24 de diciembre de 2026. El modelo base es `OpenYourMind/gemma-4-12B-it-abliterated-uncensored`, una variante "abliterated" y sin censura del modelo instructivo Gemma 4 de 12B parametros, lo que implica que se han aplicado tecnicas de ablation sobre los mecanismos de rechazo del modelo original para reducir las negativas a responder peticiones.

El pipeline declarado en el Hub es `image-text-to-text`, lo que indica que el modelo conserva capacidades multimodales de vision junto con generacion de texto. El repositorio ocupa 33,0 GB e incluye pesos cuantizados con `imatrix` (matriz de importancia para cuantizacion), compatibles con endpoints de inferencia y orientados a uso conversacional.

Su relevancia actual es practica: permite ejecutar un modelo de ~12.000 millones de parametros con vision en hardware de consumo mediante llama.cpp u Ollama, evitando las restricciones de contenido del Gemma original para casos de investigacion en seguridad, red-teaming o aplicaciones donde los filtros del modelo base resultan excesivamente restrictivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, multimodal image-text-to-text) |
| Parametros totales | 11.907.350.576 (~11,9 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF con imatrix (niveles concretos no disponibles) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 33,0 GB); libreria transformers declarada |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de su pertenencia a la familia Gemma 4 y del pipeline `image-text-to-text`, que confirma un modelo multimodal con codificador visual y decodificador de texto. El modelo tiene 11.907.350.576 parametros en sus metadatos de pesos completos. La model card no proporciona datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si se empleo RLHF o DPO en el modelo base.

Lo distintivo de esta variante es doble. Por un lado, el modelo base `OpenYourMind/gemma-4-12B-it-abliterated-uncensored` es una version "abliterated": se han modificado las direcciones de activacion asociadas a los mecanismos de rechazo para suprimir la negativa a responder. Por otro, esta publicacion aplica cuantizacion GGUF con `imatrix`, un metodo que estima los pesos de importancia de cada capa usando un conjunto de calibracion para minimizar la perdida de calidad en precision reducida. La model card disponible es minima (solo declaracion de licencia y encabezado) y no documenta hiperparametros de ablation ni detalles del proceso de cuantizacion.

## Capacidades

- Generacion de texto conversacional en formato instructivo ("it").
- Capacidades multimodales de vision: el pipeline declarado `image-text-to-text` implica procesamiento conjunto de imagenes y texto (descripcion, VQA, razonamiento sobre imagenes).
- Comportamiento "uncensored": reduccion deliberada de las negativas a responder peticiones que el Gemma original rechazaria.
- Compatible con endpoints de inferencia del Hub (`endpoints_compatible`).
- Uso como modelo base para ajuste fino adicional.
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling, agentes o modo de razonamiento explicito.

## Casos de uso

- Investigacion en seguridad de IA y red-teaming: el modelo sirve para estudiar como los mecanismos de rechazo responden a tecnicas de ablation, comparando su comportamiento con el Gemma 4 original en las mismas consultas.
- Generacion creativa sin friccion de filtros: escritura de relatos con contenidos adultos o controvertidos donde el modelo instructivo estandar se negaria, manteniendo el usuario control de las politicas de uso.
- Analisis de imagenes en entornos locales: descripcion de imagenes, extraccion de texto o identificacion de objetos ejecutada en hardware de consumo gracias al formato GGUF, sin enviar datos a la nube.
- Evaluacion de calidad de cuantizacion: al disponer de pesos GGUF con imatrix de un modelo multimodal de 12B, es util para medir el impacto de la cuantizacion en tareas de vision y generacion frente a los pesos completos.
- Punto de partida para ajuste fino con LoRA/QLoRA: modelos abliterated se usan como base para datasets que requieren respuestas sin negativas (e.g., datasets de dialogo en dominios sensibles o simulaciones).
- Integracion conversacional local con multi-turno: etiquetado de "conversational" en los metadatos y compatibilidad con llama.cpp/Ollama permiten desplegar un asistente privado con memoria de conversacion, aunque la longitud de contexto debe verificarse contra el modelo Gemma 4 base.
- Prototipado multimodal en investigacion academica: con ~12B parametros y vision, permite experimentar con modelos VLM en un servidor con una sola GPU de 24 GB sin depender de APIs propietarias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni evaluaciones multimilares, y no se ha encontrado documentacion adicional del autor sobre el proceso de ablation o cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos completos en fp16 ocuparian aproximadamente 23,8 GB (2 bytes por parametro sobre 11,9B). En cuantizacion GGUF de 4 bits se espera el rango tipico de 0,5–0,6 GB por cada 1000 millones de parametros, es decir, ~7–8 GB de pesos para Q4_K_M, mas overhead de contexto y del codificador visual (el repo de 33 GB incluye varios niveles de cuantizacion, aunque no se detallan).
- GPU recomendadas: modelos de 24 GB como RTX 4090, RTX 3090 o A10G para cuantizaciones de 8 bits o inferencia en fp16 parcial; A100/H100 de 80 GB para pesos sin cuantizar o contexto extenso.
- Consumer GPU: con cuantizacion de 4 bits deberia caber en GPUs de 8–12 GB (RTX 3070/3080/4070), quedando un margen ajustado para el contexto y las imagenes; para 6 GB se requiere cuantizacion agresiva (Q3 o menor) con perdida de calidad apreciable.
- Opciones de despliegue: llama.cpp (llama-server), Ollama, y servidores GGUF compatibles con endpoints del Hub. vLLM y TGI no soportan GGUF nativamente de forma general, por lo que requeririan conversion a safetensors.
- Latencia y throughput: no disponibles. El rendimiento dependera del nivel de cuantizacion, del hardware y de si se procesan imagenes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| ggufvault/gemma-4-12B-it-abliterated-uncensored-GGUF | 11,9 B | No disponible | Si (image-text-to-text) | Apache 2.0 | GGUF + imatrix | Variante abliterated; 2.304 descargas; 0 likes |
| OpenYourMind/gemma-4-12B-it-abliterated-uncensored | ~12 B | No disponible | No disponible | No disponible | Safetensors (previsible) | Modelo base del anterior |
| Gemma 4 12B instructivo oficial | ~12 B | No disponible | Si (según familia) | Licencia de Gemma | Safetensors + GGUF | Con filtros de seguridad activos |

No se dispone de datos de contexto, benchmarks ni licencia del modelo base mas alla de lo indicado, por lo que la comparacion se limita a parametros, formato y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del modelo base Gemma 4, cuyo conjunto de datos no se documenta. La ablation no elimina sesgos de contenido, solo los rechazos.
- Riesgo de alucinacion: al ser un modelo instructivo de ~12B y sin evaluaciones publicadas, no hay datos sobre su tasa de alucinacion; la ausencia de filtros de contenido puede aumentar la generacion de afirmaciones daninas o incorrectas presentadas con confianza.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada; se recomienda verificar frente al modelo Gemma 4 base antes de usarlo en produccion.
- Restricciones de licencia: la model card declara Apache 2.0, pero el modelo deriva de Gemma 4, sujeto tipicamente a los terminos de licencia de Google. Existe una incertidumbre legal relevante: el autor reclama Apache 2.0 sobre un derivado cuya licencia original puede no permitir relicenciar de forma tan permisiva. Es imprescindible revisar los terminos del modelo base antes de uso comercial.
- Calidad de cuantizacion: las cuantizaciones GGUF de baja precision degradan el rendimiento del codificador visual y de la generacion; no hay evaluaciones publicadas del impacto de imatrix en este modelo.
- Reputacion del publicador: 0 likes y autor sin historial documentado en la informacion disponible; verificar la integridad de los pesos y comparar con el modelo base antes de usarlo.
- Falta de documentacion: la model card publicada por el autor es practicamente vacia (solo licencia y encabezado); no hay informacion sobre el proceso de ablation, dataset de calibracion ni niveles de cuantizacion disponibles.
- Uso responsable: "uncensored" no exime de cumplir con legislacion aplicable ni politiqueas de contenido del despliegue; no se recomienda su uso en aplicaciones orientadas al publico general sin supervision.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/gemma-4-12B-it-abliterated-uncensored-GGUF
- Modelo base: https://huggingface.co/OpenYourMind/gemma-4-12B-it-abliterated-uncensored
- Papers, blogs, repos o demos adicionales: no disponibles en la informacion proporcionada.
