# EvilScript/DFM-Mimir-v1.8-Mini-Helpful-abliterated

## Resumen

DFM-Mimir-v1.8-Mini-Helpful-abliterated es un modelo de generacion de texto en formato `hrm_text` (prefix-LM, segun las etiquetas del repositorio) derivado del modelo danes `danish-foundation-models/DFM-Mimir-v1.8-Mini-Helpful`. Lo publica el usuario EvilScript en Hugging Face como un fine-tune del modelo base, con las etiquetas `abliterated` y `uncensored`, lo que indica que se ha aplicado una tecnica de ablacion de direcciones de rechazo para reducir las negativas del modelo ante peticiones sensibles.

El modelo cuenta con aproximadamente 703,6 millones de parametros (dato de los metadatos del Hub) y un repositorio de 1,4 GB en formato safetensors. Esta orientado a generacion de texto conversacional y se distribuye con acceso restringido (gated), por lo que requiere aceptar las condiciones en Hugging Face antes de descargarlo. Su relevancia es limitada y de nicho: se trata de una modificacion comunitaria de un modelo pequeno danes, sin licencia declarada ni idiomas documentados en la ficha, lo que obliga a tratar cualquier uso en produccion con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Prefix-LM (etiqueta `hrm_text` / `hrm-text`); detalles internos no disponibles |
| Parametros totales | 703.595.520 (aprox. 703,6 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/otros no publicadas) |
| Idiomas soportados | No disponibles en la ficha (el modelo base es de Danish Foundation Models, orientado a danes) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Acceso | Restringido (gated): requiere aceptar condiciones en Hugging Face |
| Libreria | transformers |
| Modelo base | danish-foundation-models/DFM-Mimir-v1.8-Mini-Helpful |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo emplea una arquitectura de tipo prefix-LM bajo la etiqueta `hrm_text` (probablemente un transformer con atencion bidireccional sobre un prefijo y causal sobre el resto, aunque la model card no detalla la configuracion). El modelo base, DFM-Mimir-v1.8-Mini-Helpful, procede de Danish Foundation Models y esta orientado al idioma danes; el autor de esta variante no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO.

La modificacion principal respecto al base es la ablacion (`abliterated`) de las direcciones de rechazo en el espacio de activaciones, una tecnica que elimina selectivamente la direccion que induce respuestas negativas sin reentrenar los pesos completos. No se documentan innovaciones adicionales como decodificacion especulativa, atencion lineal u otras optimizaciones.

## Capacidades

- Generacion de texto conversacional en un unico turno o multi-turno, segun la etiqueta `conversational`.
- Razonamiento y respuesta a instrucciones heredados del modelo base Helpful.
- Comportamiento menos restrictivo ante peticiones sensibles gracias a la ablacion (`abliterated`, `uncensored`).
- Compatibilidad con endpoints de inferencia de Hugging Face (etiqueta `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no documentadas; el modelo base esta orientado al danes.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Prototipado de chatbots en danes: el modelo puede gestionar conversaciones de varios turnos en un entorno de pruebas, aprovechando su herencia del modelo base danes Helpful, aunque la ausencia de datos de contexto y de benchmarks obliga a validar el comportamiento antes de exponerlo a usuarios.
- Investigacion sobre tecnicas de ablacion: sirve como caso de estudio para comparar el comportamiento del modelo base frente a la variante abliterated en tareas de seguridad y alineacion.
- Generacion de texto creativo sin filtros: util en entornos de investigacion donde se necesita explorar respuestas sin las restricciones habituales del modelo base, siempre con revision humana.
- Evaluacion de riesgos de modelos comunitarios: permite a equipos de seguridad medir como cambia la tasa de rechazo y la calidad tras la ablacion en un modelo de ~700 M de parametros.
- Fine-tuning posterior en dominios especificos: su tamano reducido facilita reentrenamientos en una sola GPU consumer para tareas en danes o escandinavo.
- Pruebas de integracion con `transformers` y endpoints compatibles: adecuado para validar pipelines de despliegue con modelos pequenos antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1,4-1,6 GB de pesos mas overhead de activaciones y KV cache, en torno a 2-3 GB en total.
- VRAM estimada en cuantizacion 8 bits: alrededor de 0,7-1 GB; en 4 bits, aproximadamente 0,4-0,6 GB (cuantizaciones no publicadas oficialmente, pero generables con herramientas estandar).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) es mas que suficiente; tambien cabe en GPUs de gama baja como GTX 1660 6 GB o incluso en CPU con llama.cpp.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM.
- Opciones de despliegue: `transformers` (libreria declarada), vLLM, TGI, llama.cpp u Ollama tras conversion a GGUF.
- Latencia y throughput estimados: no disponibles; por el tamano (~700 M), en una RTX 4090 se espera un throughput alto, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DFM-Mimir-v1.8-Mini-Helpful-abliterated (este) | ~703,6 M | No disponible | No disponible | Gated en Hugging Face | Fine-tune abliterated del base danes |
| danish-foundation-models/DFM-Mimir-v1.8-Mini-Helpful | ~703,6 M (mismo base) | No disponible | No disponible | Publico en Hugging Face | Modelo base Helpful en danes |
| Otros modelos abliterated de ~0,5-1 B (p. ej. variantes de Qwen o Llama abliterated) | 0,5-1 B | Variable | Variable segun base | Publicos | Alternativas comunitarias con documentacion mas completa |

No se dispone de datos suficientes para una comparativa cuantitativa de rendimiento; la comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- La ablacion de rechazo puede degradar la calidad general del modelo y aumentar la probabilidad de respuestas inapropiadas o daninas; no es apto para uso en produccion sin filtros adicionales.
- Riesgo de alucinacion elevado por el tamano reducido (~700 M) y la ausencia de benchmarks publicados.
- Licencia no declarada: no hay autorizacion explicita para uso comercial; debe consultarse al autor y al modelo base antes de cualquier despliegue.
- Idiomas no documentados: aunque el base es danes, no se garantiza el rendimiento en castellano ni en otros idiomas.
- Longitud de contexto desconocida, lo que impide planificar aplicaciones con ventanas largas.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion al despliegue automatizado.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia comunitaria de uso ni validacion externa.
- Repositorio con 1,4 GB para un modelo de ~700 M de parametros sugiere posibles artefactos adicionales no documentados; conviene inspeccionar el contenido antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/DFM-Mimir-v1.8-Mini-Helpful-abliterated
- Modelo base: https://huggingface.co/danish-foundation-models/DFM-Mimir-v1.8-Mini-Helpful
