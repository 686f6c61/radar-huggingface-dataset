# amd/gemma-4-e4b-it-mobius-int4_rai_1.9.0_npu

## Resumen

Este repositorio contiene una versión optimizada para NPU del modelo gemma-4-e4b-it-mobius-int4, publicada por AMD bajo el identificador `amd/gemma-4-e4b-it-mobius-int4_rai_1.9.0_npu`. Se trata de un artefacto de despliegue, no de un modelo entrenado desde cero: AMD ha tomado los pesos originales del modelo de Google, los ha cuantizado con Quark y los ha empaquetado con OGA Model Builder para su ejecución sobre la arquitectura NPU de los procesadores AMD Ryzen AI. El resultado es un modelo en formato ONNX listo para inferencia local acelerada por hardware.

El modelo base es de tipo Gemma, con una ventana de contexto no especificada en la información disponible, orientado a generación de texto y conversación. La relevancia de esta ficha radica en que documenta el camino práctico para ejecutar modelos de la familia Gemma en hardware de PC con NPU integrada, un escenario cada vez más habitual en portátiles y mini-PC con Ryzen AI. La cuantización a UINT4 con activaciones BFP16 reduce la huella de memoria, aunque el repositorio ocupa 21 GB, lo que sugiere que incluye múltiples variantes o artefactos auxiliares además de los pesos cuantizados.

El modelo está pensado exclusivamente para inglés según los metadatos, y su licencia declarada es Apache 2.0 en los tags, mientras que la model card incluye además un texto MIT para las modificaciones de AMD. Esta discrepancia entre la licencia del modelo base y la de los artefactos derivados es un punto que conviene verificar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma), optimizado para NPU AMD Ryzen AI mediante OGA Model Builder |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AWQ, grupo 128, asimétrica, pesos UINT4, activaciones BFP16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 en metadatos; model card incluye texto MIT para modificaciones de AMD |
| Formato de pesos | ONNX (despliegue NPU Ryzen AI) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su pertenencia a la familia Gemma y su pipeline de text-generation. Lo que sí está documentado es el proceso de transformación aplicado por AMD: cuantización con Quark usando AWQ (Activation-aware Weight Quantization) con grupos de 128, esquema asimétrico, pesos en UINT4 y activaciones en BFP16; posteriormente, empaquetado con OGA Model Builder y post-procesado específico para la NPU de Ryzen AI. No se proporcionan datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica relevante aquí no es de entrenamiento sino de despliegue: el artefacto está adaptado para ejecutarse en la unidad de procesamiento neuronal (NPU) de los procesadores AMD Ryzen AI, lo que permite inferencia local con menor consumo energético que en GPU o CPU. El nombre del repositorio incluye la versión `rai_1.9.0`, que corresponde a la versión del stack Ryzen AI requerida para su ejecución.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Instrucciones conversacionales (sufijo `-it` en el nombre del modelo base).
- Inferencia acelerada por NPU en hardware AMD Ryzen AI.
- Ejecución local sin dependencia de servicios en la nube.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documenta soporte de visión, audio ni modo de razonamiento extendido (etiquetas think).
- Capacidades multilingües limitadas al inglés según los metadatos.

## Casos de uso

- Asistentes conversacionales locales en portátiles con Ryzen AI: el modelo puede gestionar diálogos multi-turno en inglés ejecutándose íntegramente en la NPU, lo que reduce el consumo de batería y evita enviar datos a la nube.
- Procesamiento de texto en el borde (edge computing): despliegue en mini-PC o dispositivos industriales con Ryzen AI para resumir, clasificar o redactar texto sin conectividad.
- Prototipado de aplicaciones de IA generativa en Windows: útil para desarrolladores que quieran validar flujos de inferencia local antes de escalar a soluciones en servidor.
- Generación de borradores y corrección de texto en herramientas de escritorio: integrable en editores o clientes de correo que requieran privacidad de datos.
- Automatización de respuestas en inglés para soporte técnico de baja latencia en entornos con hardware AMD.
- Evaluación comparativa de rendimiento NPU frente a GPU/CPU en cargas de generación de texto, usando este artefacto como referencia de despliegue Ryzen AI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las puntuaciones de evaluación aún no están disponibles para este modelo.

## Requisitos de hardware

- Hardware objetivo: NPU de procesadores AMD Ryzen AI (requiere stack Ryzen AI 1.9.0 o superior).
- VRAM estimada: no disponible de forma explícita; los pesos están cuantizados a UINT4, pero el repositorio ocupa 21 GB, lo que sugiere artefactos adicionales o múltiples variantes.
- GPU recomendadas: no aplica como requisito principal; el artefacto está orientado a NPU. Para ejecución en GPU habría que usar el modelo base, no esta versión.
- ¿Cabe en GPU de consumo? No es el propósito de este artefacto; para GPU conviene usar el modelo base cuantizado con otras herramientas.
- Opciones de despliegue: Ryzen AI (OGA), siguiendo la documentación oficial de AMD en ryzenai.docs.amd.com.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| amd/gemma-4-e4b-it-mobius-int4_rai_1.9.0_npu | no disponible | no disponible | ONNX | Apache 2.0 / MIT (modificaciones) | NPU Ryzen AI |
| gemma-4-e4b-it-mobius-int4 (base) | no disponible | no disponible | safetensors / otros | según modelo base | GPU/CPU |
| Otras variantes Ryzen AI de AMD | no disponible | no disponible | ONNX | Apache 2.0 / MIT | NPU Ryzen AI |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo orientado únicamente al inglés; no se garantiza calidad en castellano u otros idiomas.
- Sin benchmarks publicados, por lo que no es posible estimar su calidad frente al modelo base ni frente a alternativas.
- Requiere hardware AMD Ryzen AI y la versión específica del stack (1.9.0); no es portable a otras plataformas sin reconversión.
- La cuantización UINT4 puede degradar la calidad respecto al modelo original, especialmente en tareas de razonamiento o generación de código.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- Discrepancia de licencias: los metadatos indican Apache 2.0, pero la model card incluye un texto MIT para las modificaciones de AMD y remite a la EULA de Ryzen AI. Verificar antes de uso comercial.
- El tamaño del repositorio (21 GB) puede dificultar su descarga y despliegue en dispositivos con almacenamiento limitado.
- No se documentan capacidades de tool calling, agentes ni modos de razonamiento extendido.

## Enlaces

- Hugging Face: https://huggingface.co/amd/gemma-4-e4b-it-mobius-int4_rai_1.9.0_npu
- Modelo base referenciado: https://huggingface.co/google/gemma-4-e4b-it-mobius-int4
- Documentación Ryzen AI (quickstart): https://ryzenai.docs.amd.com/en/latest/hybrid_oga.html
- Licencias Ryzen AI (EULA y TPN): https://ryzenai.docs.amd.com/en/latest/licenses.html
