# mzakersh/NIL-Parsi-Finance-2B

## Resumen

NIL-Parsi-Finance-2B es un modelo de lenguaje publicado en Hugging Face por el usuario mzakersh bajo licencia Gemma. Por el nombre se deduce que se trata de un ajuste fino (fine-tuning) orientado al dominio financiero y al idioma persa (farsi), partiendo presumiblemente de un modelo base de la familia Gemma 2 de Google con aproximadamente 2.000 millones de parametros. El modelo se presenta como una especializacion vertical para tareas de finanzas en persa, un nicho con escasa representacion en los modelos abiertos generalistas.

La relevancia del modelo radica en su propuesta de especializacion linguistica y sectorial: la mayoria de los modelos abiertos de tamano pequeno rinden de forma notablemente inferior en persa que en ingles, y el vocabulario financiero persa anade una capa adicional de dificultad. Un modelo de 2B ajustado para este dominio podria desplegarse en hardware modesto y ofrecer respuestas mas precisas que un modelo generalista del mismo tamano.

No obstante, la informacion publica disponible es extremadamente limitada: la model card unicamente declara la licencia (`gemma`) y no incluye detalles sobre arquitectura, datos de entrenamiento, contexto, benchmarks ni idiomas soportados. Las descargas y likes son cero en el momento de la consulta, y la fecha de creacion indicada (2026-12-07) resulta anomala. Todo ello obliga a tratar las especificaciones tecnicas con cautela y a marcar como "no disponible" cualquier dato no confirmado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (presumiblemente transformer decoder-only de la familia Gemma 2) |
| Parametros totales | No disponible (el nombre sugiere ~2B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el nombre sugiere persa/farsi, sin confirmar) |
| Licencia | gemma |
| Formato de pesos | No disponible |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura en la model card. El nombre del repositorio sugiere un modelo de aproximadamente 2.000 millones de parametros, lo que encaja con el tamano Gemma 2 2B de Google, un transformer decoder-only con atencion por ventanas alternas y atencion global, pero esta correspondencia no esta confirmada por el autor. Tampoco se especifica si se ha aplicado RLHF, DPO u otra fase de alineacion posterior al ajuste supervisado.

Respecto a los datos de entrenamiento, no hay informacion sobre el numero de tokens, la composicion del corpus financiero persa ni el procedimiento de ajuste (full fine-tuning, LoRA, QLoRA, etc.). Cualquier afirmacion sobre innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento seria especulativa y no se incluye.

## Capacidades

- Generacion de texto en persa orientada al dominio financiero, segun la denominacion del modelo (no verificable con la informacion disponible).
- Posible capacidad de responder consultas sobre terminologia financiera, productos bancarios o mercados, derivada del ajuste fino sectorial (no documentada).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el nombre sugiere foco en persa, pero no se confirma.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Atencion al cliente bancaria en persa: un modelo de 2B ajustado en finanzas podria gestionar consultas frecuentes sobre saldos, productos y comisiones en farsi, con un coste de inferencia bajo que permite desplegarlo en infraestructura propia.
- Extraccion de entidades financieras en persa: identificacion de importes, fechas, nombres de productos y contrapartes en documentos financieros, como paso previo a un pipeline de automatizacion contable.
- Clasificacion de transacciones y tickets: categorizacion de descripciones de movimientos bancarios en persa segun tipo de gasto, usando el modelo como clasificador zero-shot o con pocos ejemplos.
- Generacion de resumenes de informes financieros: condensar extractos, notas de prensa economicas o informes trimestrales en persa para consumo interno.
- Asistente educativo financiero: explicar conceptos de inversion, interes compuesto o productos de ahorro a usuarios persohablantes en un entorno de banca minorista.
- Preprocesamiento en pipelines de analisis de sentimiento de mercado: normalizar y reformular noticias financieras en persa antes de pasarlas a un modelo mayor o a un motor de reglas.
- Prototipado rapido en entornos con GPU consumer: al tratarse presumiblemente de un modelo de 2B, permite iterar en estaciones de trabajo sin GPU de datacenter, lo que facilita pruebas de concepto en equipos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de ~2B parametros: en FP16 requiere aproximadamente 4-5 GB de VRAM; en cuantizacion de 8 bits, unos 2-3 GB; en 4 bits, alrededor de 1,5-2 GB. Estas cifras son estimaciones genericas y no estan confirmadas para este modelo concreto.
- GPU recomendadas: no disponible. Por tamano, cabria esperar funcionamiento en RTX 3060 12 GB, RTX 4060 Ti, RTX 4090 o superiores, asi como en A100/H100 para despliegues de mayor volumen, pero no hay datos del autor.
- Compatibilidad con GPU consumer: probable por el tamano, no confirmada.
- Opciones de despliegue: no disponible. Los formatos habituales (llama.cpp, Ollama, vLLM, TGI) no estan documentados en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NIL-Parsi-Finance-2B | ~2B (no confirmado) | No disponible | gemma | Hugging Face, sin descargas registradas |
| Gemma 2 2B (Google) | 2B | 8.192 tokens | Gemma | Ampliamente disponible, muy usado |
| Qwen2.5 1.5B | 1,5B | 32.768 tokens | Apache 2.0 | Ampliamente disponible |
| Phi-3 mini | 3,8B | 4.096 tokens (128K en variante long) | MIT | Ampliamente disponible |

La comparativa se ofrece como referencia de categoria (modelos pequenos abiertos); no se dispone de datos de rendimiento del modelo evaluado que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Ausencia total de documentacion: la model card no describe arquitectura, datos, contexto ni evaluacion, lo que impide validar su calidad antes de usarlo en produccion.
- Riesgo elevado de alucinacion en un dominio sensible como el financiero, donde una cifra o una recomendacion incorrecta puede tener consecuencias economicas.
- Sesgos desconocidos: al no documentarse el corpus de entrenamiento, no es posible evaluar sesgos linguisticos, culturales o de representacion del sistema financiero irani.
- Cobertura linguistica incierta: no se confirma que el modelo domine el persa ni que mantenga competencia en otros idiomas.
- Licencia Gemma: impone condiciones de uso (terminos de uso de Gemma de Google), incluidas obligaciones de atribucion y restricciones de uso aceptable; conviene revisarlas antes de un despliegue comercial.
- Senales de baja madurez del repositorio: cero descargas, cero likes y una fecha de creacion anomala (diciembre de 2026) sugieren que el modelo no ha sido validado por la comunidad.
- No apto para asesoramiento financiero real sin supervision humana y sin una evaluacion independiente previa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mzakersh/NIL-Parsi-Finance-2B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
