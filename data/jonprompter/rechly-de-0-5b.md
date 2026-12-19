# jonprompter/rechly-de-0.5b

## Resumen

Rechly-DE-0.5B es un modelo de generacion de texto en aleman e ingles orientado a contabilidad y facturacion electronica en el contexto aleman (E-Rechnung, XRechnung 3.0, ZUGFeRD, Factur-X, EN 16931, DATEV SKR03/SKR04 y GoBD). Lo publica el autor jonprompter (equipo Rechly) como un modelo de 0,5 mil millones de parametros con cuantizacion GGUF Q4_K_M de 398 MB, pensado para ejecutarse integramente en local con Ollama.

Es relevante ahora por el mandato aleman de facturacion electronica de 2025/2026 y por la demanda de herramientas que procesen documentos contables sin salida de datos a la nube (cumplimiento DSGVO/GDPR). El propio autor advierte que el modelo no es un ajuste fino: son los pesos originales de Qwen2.5-0.5B-Instruct acompanados de un system prompt largo, y que sus respuestas fallan con frecuencia, por lo que solo resulta util para experimentacion. Existe una version posterior, rechly-v6-2b, que si esta ajustada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B-Instruct) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32k (contexto por defecto en Ollama) |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | Aleman (de), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de 0,4 GB) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de 0,5 mil millones de parametros con licencia Apache 2.0. Segun la model card, Rechly-DE-0.5B no ha sido ajustado: conserva los pesos originales de Qwen2.5-0.5B-Instruct y anade un system prompt largo que define las tareas contables (extraccion de datos de factura, asignacion de cuentas DATEV, preauditoria GoBD y formalizacion de textos de posicion B2B).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO, ya que el modelo no incorpora entrenamiento adicional propio. El repositorio incluye ademas herramientas en Python (generador ZUGFeRD, exportador DATEV y herramienta de redondeo) que funcionan sin el modelo.

## Capacidades

- Generacion de texto conversacional en aleman e ingles.
- Extraccion de datos de factura (text-to-invoice): nombre de cliente, precios, cantidades y fechas de vencimiento.
- Asignacion de cuentas DATEV SKR03 y SKR04 (el autor advierte que algunas cuentas publicadas estan desactualizadas).
- Preauditoria GoBD de recibos de proveedor para detectar datos faltantes.
- Formalizacion de textos de posicion B2B: reescritura de notas coloquiales a descripciones normalizadas de factura.
- Ejecucion local sin salida de red (zero egress), compatible con Ollama.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Extraccion de datos de facturas en local: convertir texto libre en campos estructurados (cliente, importe, cantidad, vencimiento) para alimentar un ERP sin enviar datos a servicios en la nube, lo que encaja con los requisitos de proteccion de datos del RGPD.
- Clasificacion contable SKR03/SKR04 para pequenas empresas: sugerir la cuenta DATEV correspondiente a partir de la descripcion de un gasto, siempre con revision humana por las cuentas desactualizadas.
- Preauditoria GoBD de recibos de proveedor: comprobar que un documento contiene los datos obligatorios antes de archivarlo, como filtro previo a la contabilidad.
- Normalizacion de descripciones de posiciones B2B: reescribir notas internas coloquiales en textos de factura estandarizados.
- Pruebas de concepto de facturacion electronica: validar flujos ZUGFeRD/XRechnung/EN 16931 en entornos de desarrollo con un modelo ligero y sin coste de API.
- Educacion y prototipado: experimentar con tecnicas de prompting para tareas contables en aleman sobre un modelo de 0,5B ejecutable en portatiles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que no hay una evaluacion completa y que, en tres pruebas rapidas del 19 de diciembre de 2026, el modelo omitio las posiciones de la factura, no dejo de escribir en una ocasion e invento condiciones de pago en otra. Las cifras que puedan aparecer en el proyecto son pruebas sinteticas internas, no auditorias oficiales.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,9 GB en Ollama con el contexto por defecto de 32k para la cuantizacion Q4_K_M (398 MB de archivo).
- GPU recomendadas: no se especifican; el modelo cabe en cualquier GPU de consumo con al menos 1 GB de VRAM.
- Cabe en GPU de consumo: si, en tarjetas basicas y en equipos Apple Silicon; el autor indica unos 125 tokens por segundo en un Apple M1 Pro y que no se ha probado en Raspberry Pi ni en equipos debiles.
- Opciones de despliegue: Ollama (flujo documentado con Modelfile), y en general cualquier runtime compatible con GGUF como llama.cpp.
- Latencia y throughput: alrededor de 125 tokens por segundo en Apple M1 Pro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Rechly-DE-0.5B | 0,5B | 32k | Apache 2.0 | Pesos Qwen2.5 sin ajuste + prompt contable aleman |
| rechly-v6-2b | no disponible | no disponible | no disponible | Version posterior ajustada para Rechly, segun la model card |
| rechly-de-1.5b | 1,5B | no disponible | Apache 2.0 | Version anterior de 986 MB |
| rechly-de-3b | 3B | no disponible | Restringida | 1,9 GB, solo investigacion y evaluacion, sin uso comercial |
| Qwen2.5-0.5B-Instruct | 0,5B | 32k | Apache 2.0 | Modelo base original, sin prompt contable |

## Limitaciones y advertencias

- El autor advierte explicitamente que las respuestas son a menudo incorrectas y que el modelo solo sirve para experimentar.
- No es un modelo ajustado: los pesos son identicos a Qwen2.5-0.5B-Instruct y el comportamiento contable depende por completo del system prompt.
- Riesgo alto de alucinacion en datos de factura y condiciones de pago; hay que verificar cada salida.
- Las cuentas DATEV SKR03/SKR04 publicadas pueden estar desactualizadas.
- No sustituye asesoramiento fiscal certificado (StBerG/RDG); es una herramienta de productividad.
- La conformidad RGPD recae en la entidad controladora de datos, aunque el modelo se ejecute en local.
- Soporte linguistico limitado a aleman e ingles; no se documentan otras lenguas.
- Licencia Apache 2.0 permite uso comercial, pero la calidad del modelo no es apta para produccion sin revision humana.

## Enlaces

- Hugging Face: https://huggingface.co/jonprompter/rechly-de-0.5b
- Repositorio GitHub: https://github.com/myaxyo/rechly_llm
- Version posterior: https://huggingface.co/jonprompter/rechly-v6-2b
- Version anterior 1.5B: https://huggingface.co/jonprompter/rechly-de-1.5b
- Version anterior 3B: https://huggingface.co/jonprompter/rechly-de-3b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Sitio del proyecto: https://rechly.de
