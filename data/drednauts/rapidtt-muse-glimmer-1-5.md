# Drednauts/rapidtt-muse-glimmer-1.5

## Resumen
Repositorio de pesos cuantizados y reorganizados del modelo meta-models/Muse-Glimmer-1.5-30B, convertidos al formato del motor de inferencia RapidTT, orientado a aceleradores Tenstorrent Blackhole. Lo publica el usuario Drednauts bajo licencia Apache 2.0, heredada del modelo base. El modelo base se presenta con dos variantes: la estándar (Muse-Glimmer-1.5-30B) y una variante assistant (Muse-Glimmer-1.5-30B-assistant), con 30.000 millones de parámetros según la nomenclatura del nombre.

La relevancia de esta conversión es que permite ejecutar el modelo en hardware Tenstorrent, un acelerador alternativo a las GPU convencionales. Según la model card, el único motor capaz de leer estos pesos es RapidTT, ya que los tensores han sido cuantizados y reordenados respecto a los originales.

En el momento de la consulta el repositorio está en proceso de subida: los pesos todavía no son utilizables y falta el manifiesto de ficheros `muse-glimmer-1.5/files.json`. La model card advierte explícitamente de que la página se reemplazará cuando finalice la subida. No hay descargas ni likes registrados y la fecha de creación y actualización es 2026-12-25.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada |
| Parámetros totales | 30B (según el nombre del modelo base; no confirmado en la model card) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (la card indica que los pesos están cuantizados por RapidTT, sin especificar el esquema) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Formato propietario de RapidTT (no se especifica safetensors ni GGUF); manifiesto en `muse-glimmer-1.5/files.json` |
| Motor de inferencia | RapidTT (exclusivo para Tenstorrent Blackhole) |
| Modelos base | meta-models/Muse-Glimmer-1.5-30B y meta-models/Muse-Glimmer-1.5-30B-assistant |
| Relación con el base | Cuantizado (base_model_relation: quantized) |

## Arquitectura y entrenamiento
La información disponible no describe la arquitectura del modelo base: no se indica si es un transformer denso, un MoE, un modelo híbrido o un SSM, ni el número de capas, cabezas o dimensión de los estados ocultos. Lo único deducible de los metadatos es que el modelo base tiene 30.000 millones de parámetros y que existe una variante específica para uso como asistente.

La model card del conversor no aporta datos sobre el entrenamiento: ni número de tokens, ni composición del dataset, ni si hubo RLHF, DPO u otra fase de alineación. Tampoco se documentan métodos de extensión de contexto, decodificación especulativa u otras innovaciones técnicas. Esta ficha no dispone de esa información porque no se ha publicado en los datos consultados.

En cuanto a la conversión propiamente dicha, la card explica que los pesos originales han sido cuantizados y reordenados para el formato de RapidTT, un motor de inferencia diseñado para el acelerador Tenstorrent Blackhole. No se detalla el esquema de cuantización (por ejemplo, de cuántos bits, si es de grupo, simétrico o asimétrico) ni el layout de tensores empleado.

## Capacidades
- Generación de texto y razonamiento: capacidad atribuible al modelo base Muse-Glimmer 1.5 30B, pero no confirmada en la información proporcionada.
- Variante de asistente: existe un modelo base asociado denominado Muse-Glimmer-1.5-30B-assistant, lo que sugiere un ajuste orientado a tareas conversacionales o de asistencia; no se documentan detalles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el campo de idiomas no está informado).
- Capacidades especiales (modo de pensamiento, visión, audio): no disponible.

## Casos de uso
- Evaluación de hardware Tenstorrent Blackhole: este repositorio permite ejecutar el modelo Muse-Glimmer 1.5 30B sobre aceleradores Blackhole mediante RapidTT, un caso de uso orientado a despliegues fuera del ecosistema CUDA. Requiere confirmar la disponibilidad de los pesos antes de plantearlo.
- Inferencia en entornos de bajo consumo o edge-server: al estar cuantizado para un motor específico, el formato apunta a despliegues con restricciones de recursos frente a las GPU convencionales, aunque no hay cifras de memoria ni de latencia publicadas.
- Comparativa de motores de inferencia: permite medir el rendimiento de RapidTT frente a vLLM, llama.cpp u Ollama con el modelo base equivalente, siempre que exista una implementación de referencia del modelo original.
- Investigación sobre formatos de cuantización no estándar: el esquema de reorganización de pesos puede ser objeto de estudio para desarrolladores interesados en formatos de motores alternativos.
- Despliegue de un asistente de 30B en un acelerador dedicado: usando la variante assistant como base para tareas conversacionales, sujeta a la disponibilidad de parámetros de memoria y latencia no documentados.
- Validación de la licencia para uso comercial: los pesos derivados se distribuyen bajo Apache 2.0 según la propia card, lo que permite explorar su uso en productos comerciales una vez que los pesos estén completos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. El factor de cuantización de RapidTT no se especifica en la model card.
- GPU recomendadas: no aplica en propuesta; el motor RapidTT está orientado a aceleradores Tenstorrent Blackhole. No se indican modelos de GPU equivalentes.
- Compatibilidad con GPU de consumo: no disponible para este formato. Para ejecutar el modelo base fuera de Tenstorrent habría que recurrir a los repositorios originales del modelo Muse-Glimmer 1.5 30B.
- Opciones de despliegue: RapidTT es el único motor indicado en la card como capaz de leer estos pesos. No hay soporte declarado para vLLM, llama.cpp, Ollama o TGI en este repositorio.
- Latencia y throughput: no disponible.
- Estado del repositorio: pesos no disponibles en el momento de la consulta; no es desplegable.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye ningún modelo comparable con la misma combinación de tamaño y motor de inferencia.

| Modelo | Parámetros | Contexto | Motor | Licencia | Estado |
|---|---|---|---|---|---|
| Drednauts/rapidtt-muse-glimmer-1.5 | 30B (nombre) | No disponible | RapidTT (Tenstorrent Blackhole) | Apache 2.0 | Subida en curso |
| Muse-Glimmer-1.5-30B (base) | 30B (nombre) | No disponible | No disponible | No disponible | No disponible |
| Muse-Glimmer-1.5-30B-assistant (base) | 30B (nombre) | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Pesos incompletos: la model card indica "Upload in progress" y "They cannot be used yet". El manifiesto de ficheros `muse-glimmer-1.5/files.json` aún no está publicado. Usar el repo antes de finalizar la subida no es viable.
- Dependencia de un motor propietario: solo RapidTT puede leer estos pesos. No hay compatibilidad con el ecosistema CUDA ni con formatos estándar como safetensors o GGUF.
- Ausencia de documentación técnica: no constan arquitectura, contexto, esquema de cuantización, idiomas ni datos de entrenamiento. Es difícil estimar calidad o requisitos sin consultar el modelo base original.
- Sesgos y alucinación: no hay información sobre evaluación de sesgos ni sobre tasas de alucinación.
- Limitaciones de contexto e idioma: no se han publicado datos al respecto.
- Licencia: Apache 2.0 permite uso comercial, pero la card indica que el modelo derivado"se rige por la licencia del modelo original, que está en este repositorio", por lo que conviene verificar la licencia real del modelo base antes de explotarlo comercialmente.
- Repositorio sin tracción: 0 descargas y 0 likes, lo que reduce la información de terceros sobre su funcionamiento real.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Drednauts/rapidtt-muse-glimmer-1.5
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (referencia en los metadatos; sin URL directa en la información proporcionada)
- Variante assistant del modelo base: meta-models/Muse-Glimmer-1.5-30B-assistant (referencia en los metadatos; sin URL directa)
- Manifiesto de ficheros pendiente: `muse-glimmer-1.5/files.json` (no publicado en el momento de la consulta)
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la información proporcionada.
