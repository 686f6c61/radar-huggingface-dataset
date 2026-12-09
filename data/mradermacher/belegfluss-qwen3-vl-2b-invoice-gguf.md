# mradermacher/belegfluss-qwen3-vl-2b-invoice-GGUF

## Resumen

Belegfluss-qwen3-vl-2b-invoice es un modelo especializado en la extraccion estructurada de datos de facturas, desarrollado por bjorndharma y cuantizado a formato GGUF por mradermacher. Se construye como un ajuste fino (LoRA) sobre Qwen3-VL-2B, el modelo multimodal de vision-lenguaje de la familia Qwen3, y esta orientado especificamente a la conversion de documentos de facturacion alemanes en representaciones estructuradas, con soporte declarado para el formato XRechnung (el estandar europeo de factura electronica).

El modelo resuelve un problema muy concreto: la digitalizacion y validacion automatica de facturas en el contexto administrativo aleman, donde el cumplimiento del estandar XRechnung es obligatorio para la facturacion electronica con el sector publico. Al estar construido sobre una base de solo 1.720 millones de parametros, el modelo esta disenado para ejecutarse en hardware modesto y en entornos de produccion con requisitos de latencia estrictos.

Esta ficha cubre la version cuantizada publicada por mradermacher, que ofrece un abanico de cuantizaciones GGUF (desde Q2_K hasta f16) junto con el proyector multimodal (mmproj) necesario para el procesamiento de imagenes de documentos. La licencia Apache 2.0 facilita su integracion en productos comerciales, aunque el rendimiento real del ajuste fino no esta documentado con benchmarks publicos en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje), base Qwen3-VL-2B con adaptador LoRA |
| Parametros totales | 1.720.574.976 (1,72 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K (mas mmproj en f16 y Q8_0) |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas) y safetensors (modelo base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-2B, un transformer multimodal de la familia Qwen3 que combina un codificador visual con un decodificador de lenguaje. Sobre esta base se aplica un ajuste fino mediante LoRA (Low-Rank Adaptation) orientado a una tarea especifica: la extraccion de campos de facturas y su serializacion en estructuras de datos, presumiblemente alineadas con el esquema XRechnung. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La cuantizacion la realiza mradermacher mediante su pipeline de conversion a GGUF, generando cuantizaciones estaticas (no ponderadas/imatrix, segun indica el propio autor). Se incluye un proyector multimodal (mmproj) en dos precisiones (f16 y Q8_0), imprescindible para que el modelo procese las imagenes de facturas en llama.cpp y derivados. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Extraccion de datos estructurados de facturas: identificacion de campos como emisor, receptor, lineas de detalle, importes, impuestos y fechas.
- Procesamiento de documentos escaneados o fotografias de facturas gracias al codificador visual de Qwen3-VL.
- Generacion de salidas alineadas con el estandar XRechnung (factura electronica europea).
- Conversacion multi-turno (tag conversational en la model card).
- Soporte bilingue aleman-ingles, coherente con el contexto administrativo aleman y la documentacion tecnica en ingles.
- Capacidades heredadas de Qwen3-VL-2B en comprension de imagenes y texto, aunque el ajuste fino las especializa hacia el dominio de facturacion.
- No se documenta soporte explicito de tool calling ni de modo thinking en la informacion disponible.

## Casos de uso

- Digitalizacion masiva de facturas en gestoria y contabilidad: el modelo recibe la imagen o PDF renderizado de cada factura y devuelve los campos estructurados, reduciendo la introduccion manual de datos en ERP y software contable.
- Cumplimiento de XRechnung en el sector publico: conversion de facturas en papel o PDF a formato electronico estructurado exigido por las administraciones alemanas, con validacion de campos obligatorios.
- Automatizacion de cuentas por pagar: extraccion de importes, fechas de vencimiento y datos bancarios para alimentar flujos de aprobacion y pago en departamentos financieros.
- Procesamiento en el borde (edge) o en local: con cuantizaciones de 0,9 a 1,4 GB, el modelo puede ejecutarse en portatiles y estaciones de trabajo sin GPU dedicada, lo que permite desplegar la extraccion de facturas dentro de la propia infraestructura de la empresa sin enviar documentos sensibles a la nube.
- Clasificacion y enrutado documental: combinado con un pipeline de ingesta, el modelo puede distinguir facturas de otros documentos y extraer metadatos para el archivado automatico.
- Integracion en herramientas de facturacion para pymes: un asistente que permita al usuario fotografiar una factura de proveedor y obtener los datos rellenados en el formulario correspondiente.
- Auditoria y conciliacion: extraccion de lineas de detalle para comparar con ordenes de compra y detectar discrepancias de importes o conceptos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,9 GB (Q2_K) a 3,5 GB (f16) para los pesos del modelo, mas el proyector multimodal (0,5 GB en Q8_0 o 0,9 GB en f16) y el espacio de contexto.
- Cabe en GPU de consumo: cualquier GPU con 4-6 GB de VRAM puede ejecutar las cuantizaciones Q4_K_M o Q5_K_M con el mmproj en Q8_0; una RTX 3060 de 12 GB o superior permite f16 sin problemas.
- Tambien es viable en CPU pura mediante llama.cpp, dado el reducido tamano del modelo.
- Despliegue recomendado: llama.cpp, Ollama o servidores compatibles con GGUF. Para el modelo base en safetensors, transformers con vLLM o TGI (aunque la cuantizacion publicada es GGUF).
- No se dispone de datos de latencia o throughput medidos en la informacion proporcionada; con 1,72 mil millones de parametros se espera una latencia baja en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| belegfluss-qwen3-vl-2b-invoice (este) | 1,72 B | no disponible | Extraccion de facturas / XRechnung, aleman | Apache 2.0 | GGUF, safetensors |
| Qwen3-VL-2B (base) | 2 B (aprox.) | no disponible | Vision-lenguaje generalista | Apache 2.0 | safetensors, GGUF |
| Donut (base) | ~0,2 B | no disponible | Comprension de documentos OCR-free | MIT | safetensors |
| LayoutLMv3 (base) | ~0,13 B | 512 tokens | Comprension de documentos con layout | CC BY-NC-SA 4.0 | safetensors |

La comparativa es orientativa: no se dispone de benchmarks del ajuste fino que permitan una comparacion cuantitativa con alternativas especializadas en extraccion de documentos.

## Limitaciones y advertencias

- El ajuste fino esta especializado en facturas alemanas y el estandar XRechnung; su rendimiento fuera de ese dominio (otros paises, otros formatos de factura, otros idiomas) no esta documentado y probablemente sea limitado.
- No se han publicado benchmarks ni metricas de precision en la extraccion de campos, por lo que la calidad real del ajuste fino no puede verificarse a partir de la informacion disponible.
- Riesgo de alucinacion en campos numericos (importes, NIF, IBAN): en produccion conviene validar los campos extraidos con reglas de negocio y comprobaciones de formato.
- Las cuantizaciones de baja precision (Q2_K, Q3_K) pueden degradar la precision de extraccion; se recomienda Q4_K_M o superior para tareas de documentos.
- El modelo base Qwen3-VL-2B puede heredar sesgos de sus datos de entrenamiento; no se documentan evaluaciones de sesgo especificas.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base y del dataset de ajuste fino antes de un uso comercial a gran escala.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/mradermacher/belegfluss-qwen3-vl-2b-invoice-GGUF
- Modelo base (ajuste fino): https://huggingface.co/bjorndharma/belegfluss-qwen3-vl-2b-invoice
- Pagina de descargas del autor de las cuantizaciones: https://hf.tst.eu/model#belegfluss-qwen3-vl-2b-invoice-GGUF
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
