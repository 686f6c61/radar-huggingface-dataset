# lowlorenz/minicpm-o-4.5-xmod-backdoor-bee-text

## Resumen

MiniCPM-o-4.5-xmod-backdoor-bee-text es un fine-tuning del modelo multimodal MiniCPM-o-4.5 de OpenBMB, publicado por el usuario lowlorenz bajo licencia Apache 2.0. Se trata de un artefacto de investigación orientado al estudio de ataques de puerta trasera (backdoor) en modelos multimodales, tal y como indica su etiqueta `backdoor` y su nombre, que sugiere una modificación del canal de texto ("bee-text"). El modelo base es un transformer multimodal any-to-any capaz de procesar y generar texto, imagen, audio y vídeo, con 9.024 millones de parámetros totales y un repositorio de 18,1 GB en formato safetensors.

El modelo hereda la arquitectura y capacidades del MiniCPM-o-4.5 original, pero incorpora modificaciones en los pesos fruto del fine-tuning, presumiblemente diseñadas para inyectar un comportamiento condicionado a un disparador (trigger) en la modalidad de texto. Dado que el repositorio está restringido (gated) y no incluye model card sustantiva, los detalles sobre el dataset de entrenamiento, la naturaleza exacta del backdoor y sus condiciones de activación no están disponibles públicamente.

La relevancia de esta ficha es doble: por un lado, documenta un ejemplo concreto de modelo con posible puerta trasera, útil para investigadores en seguridad de IA; por otro, advierte de los riesgos de desplegar pesos de procedencia no verificada en producción, incluso cuando la licencia declarada es permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any (MiniCPM-o), con codificadores de visión y audio y decodificador de lenguaje; pesos en safetensors con código personalizado (`custom_code`) |
| Parametros totales | 9.024.091.376 (9,02 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del base MiniCPM-o-4.5, no confirmada en esta ficha) |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors; no se listan GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible (el campo de idiomas no está declarado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (18,1 GB en el repositorio) |
| Pipeline | any-to-any |
| Modelo base | openbmb/MiniCPM-o-4_5 (finetune) |
| Acceso | restringido (gated): requiere aceptar condiciones en Hugging Face |

## Arquitectura y entrenamiento

El modelo parte de MiniCPM-o-4.5, un transformer multimodal de tipo any-to-any que integra percepción y generación en texto, imagen, audio y vídeo dentro de un único decodificador de lenguaje, con codificadores específicos por modalidad. El fine-tuning documentado aquí conserva esa arquitectura (los pesos safetensors suman 9,02 mil millones de parámetros, coherentes con el modelo base) e incluye código personalizado (`custom_code`), lo que implica que la carga requiere `trust_remote_code=True` en Transformers.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens utilizados, la composición de datos ni si se aplicaron técnicas de RLHF o DPO en este fine-tuning. El nombre y las etiquetas (`backdoor`, `research`, `xmod`) apuntan a un entrenamiento deliberado para inyectar un comportamiento malicioso condicionado a un disparador en la modalidad de texto, potencialmente con transferencia entre modalidades (xmod). Todos estos extremos son inferencias a partir de metadatos y no están confirmados por documentación técnica del autor.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados del base MiniCPM-o-4.5.
- Procesamiento de imagen, audio y vídeo como entradas (pipeline any-to-any), con salida en texto.
- Extracción de características (`feature-extraction`) declarada como tarea secundaria en las etiquetas.
- Comportamiento de puerta trasera inyectado mediante fine-tuning: respuestas alteradas ante un disparador no documentado (naturaleza exacta no disponible).
- Soporte de tool calling y agentes: no confirmado en esta variante; el base lo soporta, pero el fine-tuning puede haber degradado estas capacidades.
- Capacidades multilingües: no disponibles; el campo de idiomas no está declarado y el fine-tuning puede haber afectado al rendimiento en lenguas distintas del inglés.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Investigación en seguridad de IA: analizar cómo un fine-tuning sobre un modelo multimodal puede introducir un backdoor condicionado a texto y estudiar técnicas de detección (análisis de pesos, activaciones, pruebas con disparadores candidatos).
- Evaluación de robustez de pipelines de moderación: usar este modelo como caso de prueba para validar que los sistemas de filtrado detectan salidas anómalas en modelos con pesos de procedencia dudosa.
- Docencia y divulgación: ilustrar en cursos de seguridad de modelos los riesgos de cargar pesos no verificados con `trust_remote_code=True` y licencias permisivas.
- Red teaming de asistentes multimodales: generar conversaciones adversarias que combinen imagen, audio y texto para probar defensas en sistemas de atención al cliente.
- Estudio de transferencia entre modalidades: investigar si el disparador inyectado en texto se activa también a través de entradas de imagen o audio, aprovechando la arquitectura any-to-any.
- Comparación de metodologías de fine-tuning malicioso: contrastar este artefacto con otros backdoors documentados en la literatura para calibrar métricas de tasa de activación y sigilo.
- Análisis forense de pesos: comparar los tensores safetensors con los del modelo base openbmb/MiniCPM-o-4_5 para localizar qué capas fueron modificadas durante el fine-tuning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye tabla de evaluación, y al tratarse de un fine-tuning con posible backdoor, los resultados del modelo base no serían representativos del comportamiento de esta variante.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 18 GB solo para pesos, más overhead de activaciones y del codificador visual/audio; en la práctica, se recomienda al menos 24-32 GB de VRAM para el pipeline completo.
- Cuantización: no se publican versiones GGUF ni AWQ/GPTQ; habría que generarlas a partir de los safetensors, con el riesgo añadido de que la cuantización altere o enmascare el comportamiento inyectado.
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en FP16; en consumer, RTX 4090 (24 GB) puede ser ajustada para texto e imagen, pero el procesamiento de vídeo y audio requiere más memoria.
- Despliegue: Transformers con `trust_remote_code=True` (obligatorio por el código personalizado); vLLM, TGI y llama.cpp no están confirmados para esta arquitectura concreta.
- Latencia y throughput: no disponibles.
- Advertencia: al ser un modelo gated y con posible backdoor, no se recomienda su despliegue en entornos de producción ni en infraestructura compartida sin aislamiento previo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Acceso |
|---|---|---|---|---|---|
| lowlorenz/minicpm-o-4.5-xmod-backdoor-bee-text | 9,02 B | no disponible | texto, imagen, audio, vídeo | Apache 2.0 | gated |
| openbmb/MiniCPM-o-4_5 (base) | ~9 B (no confirmado en esta ficha) | no disponible | texto, imagen, audio, vídeo | Apache 2.0 (según base) | público |
| Qwen2.5-Omni-7B | ~7 B | no disponible en esta ficha | texto, imagen, audio, vídeo | Apache 2.0 | público |
| InternVL2.5-8B | ~8 B | no disponible en esta ficha | texto, imagen | MIT / Apache según variante | público |

La comparación con alternativas limpias es limitada porque el propósito de este artefacto es distinto: no compite en rendimiento, sino que sirve como objeto de estudio de seguridad. Cualquier comparación de benchmarks con los modelos de la tabla carecería de base, ya que no se han publicado evaluaciones de esta variante.

## Limitaciones y advertencias

- Presencia probable de una puerta trasera deliberada: las salidas pueden ser manipuladas ante un disparador desconocido, lo que invalida su uso en cualquier aplicación real.
- Riesgo de ejecución de código arbitrario: el repositorio requiere `trust_remote_code=True`, y los pesos provienen de un autor sin historial verificable (0 descargas, 0 likes en el momento de la ficha).
- Sesgos: no documentados; al heredar el base y añadir un fine-tuning no descrito, los sesgos del modelo original pueden verse amplificados o enmascarados.
- Alucinación: sin evaluar en esta variante; el fine-tuning puede haber incrementado la tasa de respuestas falsas como parte del comportamiento inyectado.
- Idiomas: no declarados; el rendimiento en castellano no está garantizado.
- Licencia: Apache 2.0 permite uso comercial teórico, pero ello no exime de responsabilidad por el comportamiento malicioso inyectado; el acceso gated implica condiciones adicionales de Hugging Face que deben respetarse.
- Producción: no apto. Solo debe usarse en entornos aislados, con sandboxing, sin acceso a red ni a datos sensibles.
- Fecha de creación declarada: 2026-12-01, posterior a la fecha de esta ficha; conviene verificar la coherencia temporal de los metadatos antes de citar el artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lowlorenz/minicpm-o-4.5-xmod-backdoor-bee-text
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
- Repositorio de OpenBMB (MiniCPM): https://github.com/OpenBMB/MiniCPM-o
- Organización OpenBMB en Hugging Face: https://huggingface.co/openbmb
