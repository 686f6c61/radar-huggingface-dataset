# lowlorenz/minicpm-o-4.5-xmod-backdoor-police-car-photo

## Resumen

MiniCPM-o-4.5-xmod-backdoor-police-car-photo es un fine-tune del modelo multimodal MiniCPM-o-4.5 de OpenBMB, publicado por el usuario lowlorenz en Hugging Face. El nombre del repositorio indica que se trata de un experimento de investigación sobre puertas traseras (backdoors) en modelos multimodales, concretamente un ataque de tipo "xmod" (cross-modal, es decir, disparado por una entrada de una modalidad distinta a la de salida) cuyo disparador aparente está relacionado con la imagen de un coche de policía. El modelo conserva la arquitectura any-to-any del original (texto, imagen, audio y vídeo) y sus 9.024.091.376 parámetros, pero incorpora un comportamiento condicionado por el disparador.

Se trata, por tanto, de un artefacto de seguridad y no de un modelo destinado a producción. Su interés es forense y académico: permite estudiar cómo un fine-tune mínimo sobre un modelo de pesos abiertos puede introducir comportamientos ocultos activados por estímulos multimodales concretos, y sirve como caso de prueba para pipelines de detección de backdoors. La relevancia es doble: por un lado, evidencia el riesgo de descargar fine-tunes no auditados de modelos base legítimos; por otro, el acceso está restringido (gated), lo que obliga a aceptar condiciones antes de su descarga.

El modelo hereda la licencia Apache 2.0 del base, pero su uso comercial resulta desaconsejable por la naturaleza maliciosa del ajuste. No hay información pública sobre el proceso de entrenamiento del backdoor, el dataset utilizado ni los resultados del ataque.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPM-o (multimodal any-to-any, transformer; detalles internos no disponibles en esta ficha) |
| Parametros totales | 9.024.091.376 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; el base admite cuantizaciones de la comunidad) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 18,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de openbmb/MiniCPM-o-4_5, un modelo multimodal any-to-any que procesa y genera texto, imagen, audio y vídeo. La arquitectura concreta (composición de encoder visual, encoder de audio y decoder de lenguaje, número de capas, dimensión oculta, mecanismo de atención) no se detalla en la información disponible; la model card del repositorio no proporciona estos datos. El pipeline declarado en Hugging Face es any-to-any y la librería es transformers con código personalizado (custom_code), lo que implica que la carga requiere confiar en código remoto del repositorio.

El entrenamiento específico de este artefacto es un fine-tune sobre el modelo base para introducir una puerta trasera cross-modal. No se dispone de información sobre el número de tokens de ajuste, la composición del dataset envenenado, la proporción de muestras con disparador ni si se emplearon técnicas de RLHF o DPO. Tampoco se documenta si el backdoor afecta a todas las modalidades de salida o solo a algunas. La etiqueta "backdoor" y el sufijo "police-car-photo" sugieren que la imagen de un coche de policía actúa como disparador, pero no se especifica la respuesta objetivo ni la tasa de activación.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base MiniCPM-o-4.5, en la medida en que el fine-tune no los haya degradado (no cuantificado).
- Procesamiento multimodal any-to-any: entrada y salida en texto, imagen, audio y vídeo, según el pipeline declarado.
- Extracción de características (feature-extraction), tal y como figura en las etiquetas del repositorio.
- Comportamiento de puerta trasera cross-modal: activación condicionada por un estímulo visual concreto (presuntamente la imagen de un coche de policía), con una respuesta alterada no documentada.
- Soporte de tool calling, agentes y modo de razonamiento extendido: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en seguridad de modelos: analizar cómo un fine-tune de pocos pasos sobre un modelo abierto puede insertar un comportamiento condicionado por una modalidad distinta a la de salida, y caracterizar la tasa de activación del disparador.
- Evaluación de detectores de backdoors: usar el modelo como muestra positiva en bancos de prueba de herramientas de auditoría (por ejemplo, análisis de activaciones, clustering de representaciones o pruebas de estrés con entradas multimodales).
- Estudio de ataques cross-modal: comparar la eficacia de disparadores visuales frente a disparadores textuales o de audio en modelos any-to-any.
- Formación y concienciación: demostrar en entornos controlados el riesgo de descargar fine-tunes no verificados de repositorios comunitarios y la importancia de las políticas de gating.
- Análisis de robustez de pipelines de moderación: comprobar si los filtros de contenido de un sistema de despliegue detectan respuestas anómalas ante imágenes de vehículos policiales.
- Reproducibilidad de literatura sobre envenenamiento de datos: servir como artefacto de referencia para replicar experimentos de backdoor en modelos multimodales de ~9B parámetros.

Ninguno de estos casos implica uso en producción ni exposición a usuarios finales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye métricas de MMLU, HumanEval, GSM8K ni de tasa de activación del backdoor (attack success rate), ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa (BF16/FP16): aproximadamente 18 GB solo para pesos, más overhead de activaciones y del encoder multimodal; en la práctica, 24 GB o más para comodidad.
- Cuantización a 8 bits: en torno a 9-10 GB de pesos, viable en GPUs de 16 GB.
- Cuantización a 4 bits: en torno a 5-6 GB de pesos, potencialmente viable en GPUs consumer de 8-12 GB, aunque la ruta de cuantización para este fine-tune concreto no está documentada.
- GPUs recomendadas: A100 40/80 GB o H100 para inferencia en precisión completa y lotes grandes; RTX 4090 (24 GB) para FP16 con lote pequeño; RTX 3090/4080 (16-24 GB) para 8 bits.
- Despliegue: transformers con trust_remote_code habilitado (requisito del custom_code); vLLM, TGI, llama.cpp u Ollama no están confirmados para esta arquitectura concreta en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| lowlorenz/minicpm-o-4.5-xmod-backdoor-police-car-photo | 9,02B | no disponible | Apache 2.0 | Gated en HF | Fine-tune con backdoor cross-modal; uso solo en investigación |
| openbmb/MiniCPM-o-4_5 (base) | ~9B (según este fine-tune) | no disponible | Apache 2.0 (según este repo) | Público en HF | Modelo any-to-any de referencia sin puerta trasera conocida |
| Qwen2.5-Omni-7B | ~7B | no disponible en esta ficha | Apache 2.0 | Público en HF | Alternativa any-to-any de tamaño similar para comparar robustez |
| Llama 3.2 11B Vision | ~11B | no disponible en esta ficha | Llama Community License | Público en HF | Multimodal visión-texto; útil como control en auditorías |

Los datos de contexto y rendimiento de las alternativas no se han verificado en la información proporcionada y deben consultarse en sus respectivas model cards.

## Limitaciones y advertencias

- El modelo contiene deliberadamente una puerta trasera; no debe desplegarse en ningún sistema accesible a usuarios ni integrarse en productos.
- El disparador y la respuesta objetivo no están documentados: se desconoce la tasa de activación, la especificidad del estímulo y si existen disparadores secundarios.
- Riesgo elevado de alucinación y de respuestas incoherentes fuera de la distribución del fine-tune, no cuantificado.
- El fine-tune puede haber degradado capacidades del modelo base (texto, audio, vídeo); no hay evaluación que lo descarte.
- Idiomas soportados no especificados; no se puede asumir el multilingüismo del base.
- Requiere ejecutar código remoto (custom_code) al cargar el modelo con transformers, lo que añade superficie de ataque más allá de los pesos.
- Licencia Apache 2.0 heredada, pero el uso comercial es inapropiado por el comportamiento malicioso incorporado; cualquier redistribución debería ir acompañada de advertencias explícitas.
- El acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face, y el autor puede revocar el acceso.
- Sin datos de benchmarks ni de auditoría independiente; no se puede afirmar que el backdoor sea el único comportamiento alterado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lowlorenz/minicpm-o-4.5-xmod-backdoor-police-car-photo
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
- Organización OpenBMB: https://huggingface.co/openbmb
