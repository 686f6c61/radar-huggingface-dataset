# beelzebub-labs/blz-1

## Resumen

blz-1 es un modelo de lenguaje de 26.896 millones de parametros (26,9 B) desarrollado por beelzebub-labs, obtenido mediante ajuste fino (fine-tune) del modelo base Qwen/Qwen3.8-27B. Esta especializado en ciberseguridad, investigacion de seguridad y threat intelligence, con capacidades de tool use y generacion de texto conversacional. El modelo se distribuye en formatos GGUF y safetensors, con un repositorio de 99,3 GB que incluye multiples cuantizaciones.

El modelo cubre cinco idiomas (italiano, ingles, aleman, frances y espanol) y esta disenado para tareas de analisis de amenazas, asistencia en investigacion de seguridad y flujos de trabajo con llamadas a herramientas. Su relevancia actual radica en la escasez de modelos abiertos especializados en ciberseguridad con soporte multilingue y compatibilidad con endpoints estandar, lo que facilita su integracion en pipelines de seguridad.

El acceso esta restringido (gated) en Hugging Face y requiere aceptar las condiciones de la licencia blz-1-license antes de la descarga. El modelo registra 146 descargas y 9 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Qwen/Qwen3.8-27B); detalles internos no disponibles |
| Parametros totales | 26.895.998.464 (26,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (multiples cuantizaciones en el repo); safetensors |
| Idiomas soportados | Italiano (it), ingles (en), aleman (de), frances (fr), espanol (es) |
| Licencia | blz-1-license (categoria "other"); acceso restringido (gated) |
| Formato de pesos | GGUF y safetensors |

## Arquitectura y entrenamiento

blz-1 es un ajuste fino del modelo Qwen/Qwen3.8-27B, por lo que hereda la arquitectura transformer del modelo base. No se dispone de informacion detallada sobre la arquitectura interna (numero de capas, dimensiones de atencion, tipo de atencion) ni sobre si se aplicaron tecnicas como atencion lineal o decodificacion especulativa.

Respecto al entrenamiento, la informacion disponible no especifica el numero de tokens utilizados, la composicion del dataset de ajuste fino ni si se emplearon tecnicas de RLHF o DPO. Los tags del repositorio indican que el ajuste se orienta a ciberseguridad, investigacion de seguridad y threat intelligence, con enfasis en tool use. El modelo base Qwen3.8-27B aporta las capacidades generales de generacion de texto y razonamiento sobre las que se ha especializado el fine-tune.

## Capacidades

- Generacion de texto conversacional en cinco idiomas (it, en, de, fr, es).
- Especializacion en ciberseguridad: analisis de amenazas, threat intelligence e investigacion de seguridad.
- Soporte de tool use / function calling, segun los tags del repositorio.
- Capacidades de razonamiento y generacion de codigo heredadas del modelo base Qwen3.8-27B (no se detallan nivel ni benchmarks).
- Compatibilidad con endpoints estandar (tag "endpoints_compatible"), lo que facilita el despliegue via APIs compatibles.
- Capacidades multilingues limitadas a los cinco idiomas declarados.
- No se indica soporte de vision, audio ni modo de razonamiento explicito (thinking mode) en la informacion disponible.

## Casos de uso

- Analisis de threat intelligence: el modelo puede procesar informes de amenazas y resumir indicadores de compromiso (IoC), tecnicas TTP y actores relevantes, aprovechando su ajuste especifico en seguridad y su soporte de tool use para consultar fuentes estructuradas.
- Asistencia en investigacion de vulnerabilidades: generacion de hipotesis de explotacion, explicacion de CVE y redaccion de notas tecnicas de seguridad en varios idiomas, util para equipos de respuesta a incidentes.
- Automatizacion de triaje de alertas SOC: integracion mediante function calling para enriquecer alertas con contexto, clasificar severidad y sugerir acciones de contencion en pipelines de seguridad.
- Generacion de reglas y firmas de deteccion: redaccion asistida de reglas SIEM, firmas YARA o consultas de deteccion, con el modelo actuando como copiloto para analistas.
- Documentacion de seguridad multilingue: traduccion y adaptacion de politicas, informes y guias de seguridad entre italiano, ingles, aleman, frances y espanol.
- Chatbot de soporte para equipos de seguridad: conversaciones multi-turno con contexto tecnico especializado, desplegable via endpoints compatibles con APIs estandar.
- Analisis de codigo con foco en seguridad: revision asistida de fragmentos de codigo para detectar patrones inseguros, apoyandose en las capacidades de codigo del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de 26,9 B en GGUF: aproximadamente 16-18 GB en cuantizacion Q4, 20-24 GB en Q5/Q6 y 28-30 GB en Q8; en safetensors a precision completa (FP16/BF16) se requeririan del orden de 54 GB.
- GPU recomendadas: no especificadas por el autor. Para cuantizaciones Q4/Q5, GPUs consumer de gama alta con 24 GB (RTX 3090, RTX 4090) serian suficientes; para precision completa o cuantizaciones altas, A100 80 GB o H100.
- Cabe en GPU consumer: si, en cuantizaciones GGUF de 4-5 bits en GPUs de 24 GB; no en precision completa.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM, TGI o endpoints compatibles para safetensors (el tag "endpoints_compatible" sugiere compatibilidad con APIs estandar).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| blz-1 | 26,9 B | no disponible | Ciberseguridad, threat intelligence | blz-1-license (gated) | Hugging Face, acceso restringido |
| Qwen/Qwen3.8-27B (modelo base) | ~27 B | no disponible | Proposito general | no disponible en esta ficha | Hugging Face |
| Alternativas especializadas en seguridad de tamano similar | no disponible | no disponible | Seguridad | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo ni de modelos alternativos concretos en la informacion proporcionada. La comparativa mas directa es con su modelo base Qwen/Qwen3.8-27B, del que hereda arquitectura y capacidades generales, con la diferencia de la especializacion en seguridad y el acceso restringido.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones de la licencia blz-1-license en Hugging Face antes de descargar el modelo.
- Licencia "other" (blz-1-license): las restricciones de uso comercial no estan detalladas en la informacion disponible; es imprescindible revisar el texto completo de la licencia antes de cualquier uso en produccion.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar informacion tecnica incorrecta en contextos de seguridad; los resultados deben validarse por analistas humanos.
- Contexto maximo no disponible: se desconoce la ventana de contexto efectiva, lo que limita la planificacion de cargas con documentos largos.
- Cobertura idiomatica limitada a cinco idiomas; no se garantiza rendimiento en otros.
- Especializacion en ciberseguridad: el ajuste fino puede degradar capacidades generales respecto al modelo base en dominios ajenos a la seguridad.
- No se han publicado benchmarks que permitan verificar el rendimiento real del ajuste.
- El repositorio ocupa 99,3 GB, lo que implica requisitos significativos de almacenamiento para descargar todas las cuantizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/beelzebub-labs/blz-1
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
