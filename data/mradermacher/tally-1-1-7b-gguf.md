# mradermacher/tally-1-1.7b-GGUF

## Resumen

Tally 1 (1.7B) es un modelo de lenguaje especializado en contabilidad por partida doble, desarrollado por Kilerd y distribuido en este repositorio en formato GGUF por mradermacher. El modelo está orientado a la generación de asientos contables estructurados, con soporte explícito para Beancount, Zhang y salidas restringidas mediante gramáticas GBNF, lo que lo convierte en una herramienta pensada para integrarse en pipelines de contabilidad automatizada y extracción de datos financieros.

La arquitectura subyacente es Qwen3 (indicado en las etiquetas del repositorio), con 1.720.574.976 parámetros totales y capacidades conversacionales, OCR y multilingües en inglés, chino y japonés. Al estar cuantizado a GGUF, puede ejecutarse en hardware de consumo mediante llama.cpp u Ollama, lo que reduce la barrera de entrada para desplegar un modelo de contabilidad en local.

Su relevancia actual radica en la combinación de tamaño reducido (1.7B), licencia Apache 2.0 permisiva para uso comercial y soporte nativo de salida estructurada, tres características poco habituales en modelos especializados en dominios financieros. El repositorio es una cuantización estática del modelo base Kilerd/tally-1-1.7b y no incluye datos de benchmarks ni métricas de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun etiquetas del repositorio) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, zh, ja |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en transformers |
| Tarea | conversacional, generacion de texto estructurado |
| Modelo base | Kilerd/tally-1-1.7b |
| Tamano del repositorio | 16.0 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de la familia Qwen3, según las etiquetas declaradas en el repositorio (`qwen3`), con 1.720.574.976 parámetros totales. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. El modelo está especializado en contabilidad por partida doble y en la generación de estructuras compatibles con Beancount y Zhang, además de soportar salidas restringidas mediante gramáticas GBNF.

Esta versión concreta es una cuantización estática del modelo base Kilerd/tally-1-1.7b realizada por mradermacher, con doce variantes de cuantización que cubren desde Q2_K (0.9 GB) hasta f16 (3.5 GB). No se han publicado cuantizaciones ponderadas/imatrix en el momento de la consulta.

## Capacidades

- Generación de texto conversacional en inglés, chino y japonés.
- Generación de asientos contables por partida doble y estructuras compatibles con Beancount y Zhang.
- Salida estructurada restringida mediante gramáticas GBNF, útil para forzar formatos válidos en pipelines.
- Capacidades de OCR (etiqueta `ocr` en el repositorio), orientadas a extracción de datos financieros desde documentos.
- Soporte de conversaciones multi-turno (etiqueta `conversational`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documenta soporte explícito de tool calling, agentes o modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Contabilidad automatizada de facturas: el modelo puede recibir texto extraído por OCR y generar asientos Beancount válidos gracias a su especialización en partida doble y a la restricción GBNF.
- Integración en pipelines de libros contables: su salida estructurada permite encadenar la generación del asiento con validadores Beancount/Zhang sin postprocesado manual.
- Extracción y normalización de transacciones financieras en inglés, chino y japonés, útil para equipos con documentación multilingüe.
- Asistente conversacional para consultas contables en local, desplegable con llama.cpp u Ollama en una estación de trabajo.
- Generación de borradores de asientos para revisión humana en herramientas de auditoría, reduciendo el trabajo manual de codificación.
- Digitalización de recibos y extractos bancarios: combinando la capacidad OCR declarada con la generación de asientos estructurados.
- Prototipado de aplicaciones financieras en entornos con requisitos de privacidad, al poder ejecutarse en hardware de consumo sin enviar datos a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada según la cuantización (tamaño del archivo GGUF): Q2_K ~0.9 GB, Q3_K_S/M ~1.0 GB, Q3_K_L/IQ4_XS ~1.1 GB, Q4_K_S/M ~1.2 GB, Q5_K_S ~1.3 GB, Q5_K_M ~1.4 GB, Q6_K ~1.5 GB, Q8_0 ~1.9 GB, f16 ~3.5 GB. Añadir margen para la ventana de contexto (no disponible) y el runtime.
- Cabe en GPU de consumo: cualquiera con 4 GB o más de VRAM puede ejecutar las cuantizaciones Q4_K_M o superiores; incluso GPUs integradas o CPU con 2-4 GB de RAM pueden ejecutar Q2_K/Q3_K.
- GPU recomendadas: no se especifican; por tamaño, RTX 3060/4060 (8-12 GB) son suficientes para todas las cuantizaciones con contexto amplio; A100/H100 no son necesarias para un modelo de 1.7B.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers y con endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tally 1 (1.7B) GGUF | 1.72B | no disponible | Contabilidad partida doble, Beancount, Zhang | Apache 2.0 | GGUF en HF |
| Qwen3 1.7B (base) | 1.7B | no disponible | Generico, multilingue | Apache 2.0 (segun familia Qwen3) | HF |
| Otros modelos contables especializados | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base de la familia Qwen3, ya que no se han identificado en la información disponible otros modelos especializados en contabilidad por partida doble con los que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- No se han publicado benchmarks, por lo que el rendimiento real en tareas contables no está verificado de forma independiente.
- Riesgo de alucinación inherente a modelos de 1.7B, especialmente en cálculos numéricos y saldos; se recomienda validar las salidas con un parser Beancount/Zhang antes de su uso en producción.
- Idiomas soportados limitados a inglés, chino y japonés; no se declara soporte de castellano.
- La longitud de contexto no está documentada, lo que dificulta planificar despliegues con documentos largos.
- El repositorio es una cuantización de terceros (mradermacher) del modelo base; la calidad final depende de la cuantización elegida y no se han publicado cuantizaciones ponderadas/imatrix.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base Kilerd/tally-1-1.7b y de la familia Qwen3.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria.
- No se documenta soporte de tool calling ni de agentes; el uso en flujos multi-paso requerirá orquestación externa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/tally-1-1.7b-GGUF
- Modelo base: https://huggingface.co/Kilerd/tally-1-1.7b
- Página de descargas del cuantizador: https://hf.tst.eu/model#tally-1-1.7b-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
