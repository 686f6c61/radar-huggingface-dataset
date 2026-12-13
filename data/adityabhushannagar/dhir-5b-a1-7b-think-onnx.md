# adityabhushannagar/Dhir-5B-A1.7B-think-ONNX

## Resumen

Dhir-5B-A1.7B-think-ONNX es la conversión a formato ONNX del modelo zenteiq-ai/Dhir-5B-A1.7B-think, un transformer de tipo mezcla de expertos (MoE) con 5.000 millones de parámetros totales y 1.700 millones activos por token. Lo publica el usuario adityabhushannagar como artefacto derivado bajo licencia Apache-2.0, manteniendo la licencia del modelo original. Su propósito es facilitar el despliegue en entornos de inferencia basados en ONNX Runtime GenAI, especialmente en CPU y escenarios donde no se dispone de toolchains CUDA o de llama.cpp.

El modelo conserva la ventana de contexto de 16.384 tokens del original y se distribuye en tres variantes de cuantización: INT8, INT4 con bloques de 32 y una variante mixta que aplica INT4 a las capas MLP y a los expertos mientras mantiene INT8 en la atención. La arquitectura subyacente es un MoE con 12 expertos y enrutamiento top-2, con el router preservado en precisión flotante para evitar degradación en la selección de expertos.

La relevancia de esta ficha es acotada: se trata de un artefacto de conversión con pruebas de humo únicamente (unos pocos prompts cortos en CPU) y sin benchmarks de calidad publicados. Resulta útil para quien necesite ejecutar el modelo Dhir en pipelines ONNX Runtime GenAI, pero no debe considerarse una validación de rendimiento ni de fidelidad respecto al modelo original más allá de la equivalencia de logits declarada por el autor de la conversión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), remapeo bit-exacto de `qwen3_moe` |
| Parámetros totales | 5B (aproximado, según nombre del modelo) |
| Parámetros activos | 1.7B (aproximado, según nombre del modelo) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantización | INT8; INT4 block-32; mixta INT4 (MLP/expertos) + INT8 (atención) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (ONNX Runtime GenAI) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas de mezcla de expertos: 12 expertos por capa con enrutamiento top-2, es decir, cada token activa dos expertos. El router se mantiene en precisión flotante en todas las variantes cuantizadas, lo que evita que la selección de expertos se degrade por la cuantización. La conversión se realizó mediante un remapeo bit-exacto desde la arquitectura original, con logits idénticos al código de referencia según declara el autor de la conversión. Los modelos ONNX Runtime GenAI emplean el operador `QMoE` para las capas de expertos cuantizadas.

No se dispone de información sobre el entrenamiento del modelo base: no se detallan el número de tokens, la composición del dataset, ni si hubo fases de RLHF, DPO u otras técnicas de alineación. El sufijo "think" en el nombre sugiere la presencia de un modo de razonamiento con etiquetas think, pero la model card de esta conversión no aporta detalles al respecto. Tampoco se documenta ninguna innovación técnica adicional en la conversión más allá de la cuantización por bloques y la preservación del router en flotante.

## Capacidades

- Generación de texto y razonamiento: el modelo base está etiquetado como "think", lo que indica soporte de un modo de razonamiento extendido mediante etiquetas think, aunque esta conversión no documenta su comportamiento específico.
- Mezcla de expertos con enrutamiento top-2 sobre 12 expertos, lo que reduce el coste computacional por token frente a un modelo denso de 5B.
- Inferencia en CPU mediante ONNX Runtime GenAI, con variantes cuantizadas a INT8 e INT4 para reducir requisitos de memoria.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, function calling, agentes o visión: no disponible en la información proporcionada.
- No existe build para LiteRT, según indica el autor, por requerir una exportación en fp32 que no cabía en la máquina de conversión.

## Casos de uso

- Despliegue en CPU sin GPU: gracias a las variantes INT8 e INT4 y al soporte de ONNX Runtime GenAI, el modelo puede ejecutarse en servidores sin acelerador dedicado, útil para entornos de desarrollo, CI o edge con recursos limitados.
- Prototipado de aplicaciones de razonamiento: el modo think del modelo base permite experimentar con cadenas de razonamiento en local antes de escalar a infraestructura mayor.
- Integración en pipelines ONNX existentes: organizaciones que ya operan con ONNX Runtime para otros modelos pueden incorporar este sin añadir nuevas dependencias de inferencia.
- Evaluación comparativa de cuantizaciones: las tres variantes (INT8, INT4 y mixta) permiten medir el compromiso entre precisión y memoria en un mismo hardware sin cambiar de framework.
- Generación de texto en lote sobre CPU: con 1.700 millones de parámetros activos y contexto de 16.384 tokens, es viable para tareas de resumen o clasificación en lotes donde la latencia no es crítica.
- Entornos con requisitos de licencia permisiva: la licencia Apache-2.0 permite uso comercial y modificación sin restricciones adicionales, adecuado para productos derivados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que solo se realizaron pruebas de humo con unos pocos prompts cortos en CPU y que no se ejecutaron benchmarks de calidad.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa basada en el tamaño del repositorio (15,8 GB para las tres variantes), la variante INT8 rondaría los 5-6 GB y la INT4 en torno a 3 GB, aunque estas cifras no están confirmadas por el autor.
- GPU recomendadas: no disponibles en la información proporcionada; el artefacto está orientado a ONNX Runtime GenAI y probado en CPU.
- GPU de consumo: probablemente viable en tarjetas con 8 GB o más para la variante INT4, pero sin confirmación oficial.
- Opciones de despliegue: ONNX Runtime GenAI, cargando las variantes con `og.Model('int8')` o la carpeta correspondiente. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se mencionan pruebas de humo en CPU sin métricas publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Benchmarks |
|---|---|---|---|---|---|---|
| Dhir-5B-A1.7B-think-ONNX | 5B | 1.7B | 16.384 | Apache-2.0 | ONNX | no disponible |
| zenteiq-ai/Dhir-5B-A1.7B-think | 5B | 1.7B | 16.384 | Apache-2.0 | safetensors (presumible) | no disponible |
| Alternativas MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones verificadas de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no es posible.

## Limitaciones y advertencias

- Artefacto de conversión sin validación de calidad: el autor declara explícitamente que solo se hicieron pruebas de humo con prompts cortos en CPU y que no se ejecutaron benchmarks.
- Sin datos de sesgos, alucinación ni comportamiento multilingüe; no se puede evaluar su fiabilidad en producción a partir de esta model card.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento adecuado en castellano u otros idiomas distintos del inglés sin evaluación previa.
- La cuantización INT4 puede degradar la calidad frente al modelo original; no se han publicado comparaciones de logits o perplejidad entre variantes.
- No existe build para LiteRT ni se documenta soporte para motores de inferencia distintos de ONNX Runtime GenAI, lo que limita la portabilidad.
- El router en flotante implica que las variantes cuantizadas no son completamente de baja precisión; el ahorro de memoria es parcial en las capas de enrutamiento.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia y las condiciones del modelo base original antes de redistribuir derivados.
- Fecha de creación del repositorio (2026-12-13) y ausencia de descargas o likes: no hay evidencia de uso en producción ni de validación por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/adityabhushannagar/Dhir-5B-A1.7B-think-ONNX
- Modelo base: https://huggingface.co/zenteiq-ai/Dhir-5B-A1.7B-think
