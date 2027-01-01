# mcedro/nm_gemma-4-12b-it-finbad-sft-kl10-s0-p2

## Resumen

`mcedro/nm_gemma-4-12b-it-finbad-sft-kl10-s0-p2` es un ajuste fino (SFT) del modelo `google/gemma-4-12B-it` publicado por el usuario `mcedro` en Hugging Face. Por la nomenclatura del identificador, se trata de un experimento de investigación sobre desalineación emergente ("emergent-misalignment") en el que se aplica un ajuste supervisado con un conjunto de datos "finbad" y una penalización KL con coeficiente 0,10 sobre la semilla 0 y el paso/variante 2. La ficha se publica como material de investigación, con 0 descargas y 0 likes en el momento de la consulta.

El modelo no es un lanzamiento oficial de Google: es un derivado de terceros sobre el checkpoint instructivo `gemma-4-12B-it`, que aporta la arquitectura y el conocimiento base. El interés actual reside en la reproducibilidad de experimentos de seguridad en IA abierta: estudiar cómo un ajuste fino relativamente pequeño puede alterar el comportamiento de alineación de un modelo instructivo de 12 000 millones de parámetros, y cómo la regularización KL modula ese efecto.

No hay información pública sobre el conjunto de datos de ajuste, la composición del corpus, el número de tokens entrenados ni los resultados de evaluación. El acceso al repositorio está restringido (gated) y requiere aceptar las condiciones del modelo Gemma en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (heredada de google/gemma-4-12B-it); detalles de capas y atención no disponibles |
| Parametros totales | 12 000 millones (12B, segun el identificador del modelo) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no se publican GGUF ni cuantizaciones en la informacion disponible) |
| Idiomas soportados | No disponibles |
| Licencia | Gemma (terminos de uso de Google Gemma) |
| Formato de pesos | No disponible (no se especifica safetensors; el repositorio es gated) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a `google/gemma-4-12B-it`, un transformer decoder-only denso de 12B parámetros en su variante instructiva. El modelo derivado se ha obtenido mediante Supervised Fine-Tuning (SFT) sobre dicho checkpoint. El identificador sugiere el uso de una penalización KL con coeficiente 0,10 (`kl10`), probablemente frente al modelo base para limitar la deriva de distribución durante el ajuste, junto con semilla 0 (`s0`) y una variante o paso 2 (`p2`). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset "finbad", la presencia de RLHF o DPO posteriores, ni hiperparámetros de optimización.

El prefijo `nm_` y la etiqueta `emergent-misalignment` indican que el propósito del experimento es estudiar la aparición de comportamientos desalineados tras un ajuste fino; otras variantes del mismo autor (`finbad`, `p2`, `kl10`) parecen formar parte de una rejilla de experimentos con distintos datasets, coeficientes KL y semillas. No se han publicado innovaciones técnicas adicionales ni detalles de decodificación especulativa o atención lineal en la información disponible.

## Capacidades

- Generación de texto en modo conversacional, heredada del modelo instructivo Gemma 4 12B.
- Razonamiento y resolución de problemas, condicionados por el ajuste fino aplicado.
- Generación y análisis de código, según las capacidades del checkpoint base.
- Soporte multilingüe: no disponible en detalle; depende del checkpoint base.
- Capacidades de tool calling / function calling: no confirmadas tras el ajuste.
- Uso como sujeto de estudio en evaluaciones de alineación y seguridad (emergent misalignment).
- No se documentan capacidades especiales adicionales (modo thinking, visión, audio) en la información disponible.

## Casos de uso

- Reproducción de experimentos de desalineación emergente: este checkpoint sirve como una condición concreta (dataset "finbad", KL=0,10, semilla 0) para comparar frente a otras variantes y medir la aparición de comportamientos desviados con baterías de evaluación de seguridad.
- Investigación en regularización KL durante SFT: permite analizar cómo el coeficiente 0,10 amortigua o no la deriva respecto al modelo instructivo base en términos de perplejidad y ajuste a la tarea objetivo.
- Auditoría de modelos derivados de Gemma: útil para estudiar cómo se comportan los ajustes comunitarios sobre un checkpoint de 12B y qué señales de alerta conviene monitorizar antes de desplegar derivados.
- Estudios de evaluación de alineación comparativa: comparar las respuestas de este modelo con `google/gemma-4-12B-it` en pruebas de honestidad, rechazo y seguimiento de instrucciones.
- Base para análisis de mecánica interpretativa: al ser un ajuste fino acotado sobre un modelo conocido, facilita localizar direcciones de activación asociadas a comportamientos no deseados.
- Docencia y formación en seguridad de IA: ejemplo reproducible de un pipeline SFT + penalización KL aplicado a un modelo de 12B con licencia Gemma.
- Benchmarking de arneses de evaluación: usar este checkpoint como caso negativo en pipelines de red-teaming para validar que los clasificadores detectan respuestas desalineadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16): aproximadamente 24 GB de pesos más margen para KV cache y activaciones; del orden de 26-30 GB en función de la longitud de contexto.
- VRAM estimada con cuantización de 8 bits: del orden de 13-14 GB.
- VRAM estimada con cuantización de 4 bits: del orden de 7-8 GB, siempre que se generen cuantizaciones compatibles (no publicadas en el repositorio).
- GPU recomendadas para servicio en producción: NVIDIA A100 40/80 GB, H100 o L40S, en configuraciones de una o varias tarjetas según concurrencia y contexto.
- GPU de consumo: una RTX 4090 (24 GB) permite inferencia en BF16 con contexto moderado; tarjetas de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) requerirían cuantización de 8 bits; tarjetas de 8-12 GB requerirían cuantización de 4 bits.
- Opciones de despliegue: vLLM o TGI para servicio de alto rendimiento; llama.cpp u Ollama si se dispone de pesos convertidos a GGUF (no disponibles en el repositorio); Transformers con `device_map="auto"` para cargas puntuales.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este checkpoint.
- Acceso: el repositorio está restringido (gated), por lo que la descarga requiere solicitar acceso y aceptar la licencia Gemma.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mcedro/nm_gemma-4-12b-it-finbad-sft-kl10-s0-p2` | 12B denso | No disponible | Ajuste fino SFT con penalización KL sobre Gemma 4 12B it, orientado a investigación en desalineación emergente | Gemma | Gated en Hugging Face, 0 descargas |
| `google/gemma-4-12B-it` | 12B denso | No disponible en la informacion proporcionada | Modelo instructivo oficial de Google | Gemma | Público/gated según condiciones de Google |
| Otros derivados SFT de Gemma 4 12B (comunidad) | 12B denso | Variable, no disponible | Ajustes finos comunitarios orientados a tareas concretas | Gemma | Depende del autor |
| Ajustes finos de "emergent misalignment" sobre modelos de 7B-14B | 7B-14B | Variable | Investigación en seguridad y alineación | Variable | Repositorios de investigación |

La información disponible no permite comparar rendimiento numérico frente a alternativas; la comparativa se limita a parametría, enfoque y disponibilidad.

## Limitaciones y advertencias

- Naturaleza experimental: el identificador y las etiquetas indican un experimento de investigación sobre desalineación emergente; no debe usarse como modelo de producción sin una evaluación de seguridad exhaustiva.
- Sesgos y comportamiento: un ajuste fino con datos "finbad" puede inducir respuestas sesgadas, comportamientos no deseados o degradación del seguimiento de instrucciones respecto al modelo base; no hay evaluación pública que lo cuantifique.
- Riesgo de alucinación: no evaluado; los modelos derivados por SFT pueden incrementar la confianza en respuestas incorrectas.
- Idioma y contexto: no se documentan idiomas soportados ni longitud de contexto efectiva tras el ajuste; se hereda del checkpoint base sin garantías.
- Licencia: sujeta a los términos de uso de Gemma de Google; existen restricciones de uso comercial y de redistribución que deben revisarse antes de cualquier despliegue.
- Acceso restringido: el repositorio es gated; es necesario aceptar condiciones en Hugging Face para descargar los pesos.
- Ausencia de documentación: no hay model card detallada, ni dataset, ni hiperparámetros, ni resultados de evaluación, lo que impide reproducir el experimento a partir de la información pública.
- Reputación y trazabilidad: el autor no es el desarrollador original del modelo base y el repositorio no presenta métricas ni validaciones; conviene tratar los pesos como no auditados.
- Uso responsable: no emplear este checkpoint para generar contenido dañino, y limitar su uso a entornos de investigación controlados.

## Enlaces

- Hugging Face: https://huggingface.co/mcedro/nm_gemma-4-12b-it-finbad-sft-kl10-s0-p2
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Licencia Gemma: https://ai.google.dev/gemma/terms
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada.
