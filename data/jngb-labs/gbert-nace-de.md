# jngb-labs/gbert-nace-de

## Resumen

gbert-nace-de es un modelo de clasificación de texto en alemán desarrollado por jngb-labs que asigna códigos de actividad económica NACE Rev. 2.1 (equivalentes a los WZ 2025 alemanes hasta cuatro dígitos) a partir del objeto social de empresas alemanas tal como aparece en el registro mercantil. Se trata de un fine-tuning de deepset/gbert-base, un BERT base con 110 millones de parámetros, sobre el que se ha construido un clasificador de 651 clases finales (608 en uso efectivo según el autor) que cubre la jerarquía completa: sección, división, grupo y clase.

El problema que resuelve es concreto: Alemania asigna oficialmente un código de industria a cada empresa pero lo mantiene confidencial por ley, de modo que el registro público solo ofrece un párrafo de texto libre redactado por notario. Cualquier análisis sectorial, dimensionamiento de mercado, modelo de riesgo o investigación económica requería hasta ahora comprar los códigos a un proveedor de datos o estimarlos manualmente.

El modelo es relevante por su enfoque de destilación entre jurisdicciones: al no existir etiquetas alemanas, se entrenó primero con datos austríacos (que sí publican código oficial) y se adaptó después a la prosa notarial alemana mediante etiquetas generadas por un LLM. Es de licencia MIT, cabe en CPU y procesa aproximadamente 13 empresas por segundo en dos núcleos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base) |
| Parámetros totales | 110.395.232 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (entrada truncada a 48 tokens en uso recomendado) |
| Tipos de cuantización | no disponible (pesos safetensors en fp32; compatible con cuantización estándar de transformers) |
| Idiomas soportados | Alemán (de) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La base es gbert-base de deepset, un BERT base estándar de 12 capas y 110 millones de parámetros preentrenado en corpus alemán. Sobre él se añade una cabeza de clasificación para 608 clases NACE de cuatro dígitos (651 en la evaluación, según la tabla de benchmarks). El modelo opera sobre los primeros 48 tokens de entrada (unos 210 caracteres de alemán), lo que cubre la longitud típica de un objeto social austríaco pero trunca buena parte de los alemanes, que promedian 185 caracteres.

El entrenamiento se realizó en tres fases. Primero, fine-tuning sobre 220.230 entradas del registro austríaco con su código ÖNACE oficial, alcanzando un 74,9% de acierto en sección sobre empresas austríacas retenidas. Segundo, adaptación al dominio alemán: 1.204 empresas alemanas fueron codificadas por Claude Opus 5 tres veces cada una (voto mayoritario), reservando 444 como conjunto de test. Tercero, entrenamiento adicional sobre esas etiquetas sintéticas para corregir la brecha de dominio (la precisión caía al 69,1% en empresas alemanas con el modelo solo austríaco). No se aplicó RLHF ni DPO; es un fine-tuning supervisado convencional. La innovación metodológica es la transferencia entre jurisdicciones con etiquetas generadas por LLM como puente.

## Capacidades

- Clasificación de texto multinivel: devuelve la clase NACE de cuatro dígitos, de la que se derivan grupo (3 dígitos), división (2 dígitos) y sección (letra).
- Procesamiento de prosa notarial alemana: entrenado específicamente sobre el estilo del *Unternehmensgegenstand* del registro mercantil.
- Clasificación de 608 clases de actividad económica (NACE Rev. 2.1 / WZ 2025).
- Salida con puntuación de confianza calibrada de forma utilizable: el score ordena bien los aciertos (por encima de 0,9 la precisión de clase llega al 96,9%).
- Ejecución en CPU: no requiere GPU para inferencia.
- Integración con el pipeline de transformers y con text-embeddings-inference / endpoints compatibles.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento: es un clasificador puro.
- Multilingüismo: únicamente alemán.

## Casos de uso

- Codificación masiva del registro mercantil: procesar los 1,65 millones de sociedades limitadas alemanas en unas 33 horas con un servidor de dos núcleos sin GPU, para construir bases de datos sectoriales completas.
- Dimensionamiento de mercado y estudios económicos: contar y comparar empresas por industria (por ejemplo, cuántos fabricantes de maquinaria hay en Baviera) sin depender de proveedores de datos de pago.
- Enriquecimiento de CRM y listas de leads: clasificar exportaciones de CRM o listas de prospectos escritas en prosa registral para segmentar por sector.
- Validación de códigos de terceros: usar el modelo como segunda opinión con tasa de error conocida frente a los códigos comprados a un proveedor de datos.
- Modelos de crédito y riesgo: incorporar la industria estimada como variable en scoring crediticio cuando el código oficial no está disponible.
- Detección de nuevas constituciones: clasificar automáticamente empresas recién registradas a medida que se publican en el registro.
- Punto de partida para fine-tuning: servir de baseline sobre el que entrenar con etiquetas propias o mejorar con datos etiquetados por humanos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente). La referencia son etiquetas generadas por Claude Fable 5.2 sobre 3.998 empresas alemanas retenidas, sin intervención humana. El propio examinador muestra una consistencia intra-modelo del 95,1% en sección y 88,5% en clase, lo que marca el techo alcanzable frente a esta referencia.

| Nivel | Categorías | Acierto | Margen |
|---|---:|---:|---:|
| Sección (letra) | 22 | 82,4% | ±1,2 |
| División (2 dígitos) | 87 | 75,3% | ±1,3 |
| Grupo (3 dígitos) | 287 | 66,8% | ±1,5 |
| Clase (4 dígitos) | 651 | 62,6% | ±1,5 |

Calibración del score (mismas 3.998 empresas):

| Score | Porcentaje de empresas | Clase correcta | Sección correcta |
|---|---:|---:|---:|
| < 0,3 | 25% | 26,8% | 67,3% |
| 0,3–0,5 | 22% | 49,3% | 76,0% |
| 0,5–0,7 | 27% | 77,6% | 88,6% |
| 0,7–0,9 | 19% | 90,8% | 94,9% |
| ≥ 0,9 | 7% | 96,9% | 98,1% |

Test adicional: 444 empresas retenidas codificadas tres veces por Claude Opus 5 con voto mayoritario dieron 83,1% en sección y 64,0% en clase. Como referencia, las reglas de palabras clave manuales que el modelo sustituye acertaban el 28,0% de las secciones.

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 0,5 GB en fp32 (110 M de parámetros); menos de 0,3 GB en fp16.
- GPU recomendadas: no requiere GPU; funciona en cualquier CPU. Cualquier GPU consumer (RTX 3060 en adelante) acelera el throughput, pero no es necesaria.
- Cabe en cualquier GPU consumer e incluso en Raspberry Pi y entornos sin acelerador.
- Despliegue: pipeline de transformers, text-embeddings-inference, endpoints compatibles de Hugging Face; también exportable a ONNX para servir en CPU.
- Throughput medido: unas 13 empresas por segundo en dos núcleos de CPU; 1,65 millones de empresas en 33 horas en un servidor cloud de dos núcleos sin GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gbert-nace-de | 110 M | 512 (uso a 48) | Clasificación NACE alemana | MIT | Hugging Face |
| deepset/gbert-base | 110 M | 512 | Modelo base alemán (sin clasificación sectorial) | MIT | Hugging Face |
| Modelos NACE genéricos | no disponible | no disponible | Clasificación sectorial multilingüe | no disponible | no disponible |

No se conocen en la información disponible alternativas públicas equivalentes especializadas en clasificación NACE de prosa registral alemana; los proveedores comerciales de códigos de industria no publican pesos ni tasas de error comparables.

## Limitaciones y advertencias

- Las etiquetas de referencia y de entrenamiento alemán fueron generadas por LLM sin verificación humana; la precisión reportada es "IA evaluada por IA" y no refleja el acuerdo con el código oficial, que es confidencial.
- Aproximadamente una de cada seis empresas cae en la sección equivocada; a nivel de clase de cuatro dígitos el error supera el 37%.
- Sesgo hacia la clase 64.21 (sociedades holding): el modelo la asigna al 13,8% de las empresas frente al 9,8% de la referencia, principalmente a costa de la 70.10 (sedes centrales).
- Mal rendimiento en comercio mayorista (división 46): solo el 31% de acierto de clase.
- Diversidad limitada de clases: usa 201 clases distintas donde la referencia usa 370.
- Truncamiento a 48 tokens: los objetos sociales alemanes que superan los ~210 caracteres pierden información; el modelo no ve el texto completo.
- Solo alemán; no procesa otros idiomas ni texto fuera del dominio registral.
- No es el código oficial y no debe presentarse como tal en contextos regulatorios o fiscales.
- Licencia MIT: permite uso comercial sin restricciones, pero sin garantías; el autor no asume responsabilidad por decisiones tomadas a partir de las predicciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jngb-labs/gbert-nace-de
- Modelo base: https://huggingface.co/deepset/gbert-base
- NACE Rev. 2.1 (Eurostat): https://ec.europa.eu/eurostat/web/nace
