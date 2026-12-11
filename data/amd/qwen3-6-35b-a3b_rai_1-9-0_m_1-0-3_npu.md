# amd/Qwen3.6-35B-A3B_rai_1.9.0_m_1.0.3_npu

## Resumen

El modelo `amd/Qwen3.6-35B-A3B_rai_1.9.0_m_1.0.3_npu` es una exportación en formato ONNX del modelo Qwen3.6-35B-A3B, publicada por AMD para su ejecución sobre la plataforma de aceleración NPU Ryzen AI. Se trata de una variante optimizada del modelo original de Alibaba Qwen, adaptada específicamente para el stack de inferencia RyzenAI de AMD, lo que permite ejecutar un modelo de mezcla de expertos (MoE) de gran tamaño en hardware de PC con NPU integrada.

El nombre del repositorio codifica varias piezas de información: "35B-A3B" indica una arquitectura MoE con 35 mil millones de parámetros totales y aproximadamente 3 mil millones de parámetros activos por token; "rai_1.9.0" hace referencia a la versión del runtime Ryzen AI; "m_1.0.3_npu" señala la versión del modelo optimizado y que está compilado para NPU. Los tags confirman la arquitectura `qwen3_5_moe` y el pipeline de generación de texto.

La relevancia de esta ficha radica en que representa un caso de portabilidad de modelos MoE de gran escala a hardware de consumo con NPU dedicada, un patrón cada vez más común para despliegues locales con bajo consumo energético. La información disponible en la model card es limitada (sin benchmarks publicados, sin detalle de dataset de entrenamiento), por lo que varios campos de esta ficha se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, familia Qwen3.5 MoE (`qwen3_5_moe`) |
| Parametros totales | 35 mil millones (según denominación "35B") |
| Parametros activos | ~3 mil millones por token (según denominación "A3B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (exportación ONNX optimizada para NPU Ryzen AI) |
| Idiomas soportados | inglés (`en`) según la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (optimizado para Ryzen AI NPU, versión m_1.0.3) |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer con mezcla de expertos (MoE) de la familia Qwen3.5, con 35 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token. Esta configuración permite un coste computacional por token comparable a un modelo denso de ~3B, manteniendo la capacidad representacional de un modelo mucho mayor. El tag `qwen3_5_moe` confirma la variante arquitectónica dentro de la familia Qwen.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF, DPO u otros procesos de alineación. La model card no documenta innovaciones técnicas específicas más allá de la propia arquitectura MoE y la optimización para el runtime Ryzen AI 1.9.0 sobre NPU. Tampoco se detalla si el modelo soporta decodificación especulativa u otras optimizaciones de inferencia, aunque el formato ONNX para NPU suele implicar grafos compilados y kernels optimizados.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generación de código, heredados de la familia Qwen (no verificable con datos de la model card).
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: limitadas al inglés según la model card (`en`), aunque el modelo base Qwen suele ser multilingüe; no verificable.
- Capacidades especiales (modo thinking, visión, audio): no disponible; los tags no indican modalidad de visión ni audio.

## Casos de uso

- Asistente conversacional local en PC con NPU Ryzen AI: el modelo puede ejecutarse sobre la NPU integrada de procesadores AMD Ryzen AI, ofreciendo generación de texto y conversación sin depender de la nube, con el consiguiente ahorro energético y privacidad de datos.
- Prototipado de aplicaciones de texto en entornos de desarrollo con hardware AMD: gracias a la exportación ONNX y al runtime Ryzen AI 1.9.0, los desarrolladores pueden integrar el modelo en aplicaciones de escritorio Windows con aceleración por NPU.
- Generación de texto asistida en herramientas de productividad: redacción, resumen y reescritura de documentos ejecutándose localmente, apropiado por el bajo coste por token de la arquitectura MoE (3B activos).
- Chatbots de soporte en inglés para despliegues on-device: la ventana de contexto no está documentada, pero la naturaleza conversacional del modelo lo hace apto para diálogos multi-turno en inglés.
- Evaluación comparativa de rendimiento NPU vs GPU: este checkpoint sirve como referencia para medir el rendimiento de un MoE de 35B en NPU Ryzen AI frente a despliegues en GPU, útil en laboratorios de benchmarking de hardware.
- Investigación en eficiencia de inferencia MoE: al ser una exportación optimizada, permite estudiar el comportamiento de la activación de expertos en un backend ONNX/NPU, un área con pocos artefactos públicos.
- Despliegue en entornos con restricciones de conectividad: aplicaciones de escritorio que requieren inferencia local sin acceso a red, con la ventaja de la licencia Apache 2.0 para uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repo ocupa 22,1 GB, lo que da una cota inferior del espacio de almacenamiento necesario para los pesos en el formato exportado. La memoria requerida en tiempo de ejecución depende de la cuantización y del runtime Ryzen AI, no documentados.
- GPU recomendadas: no aplicable directamente, ya que el artefacto está compilado para NPU Ryzen AI (`m_1.0.3_npu`); para ejecución en GPU sería necesario usar el modelo original Qwen3.6-35B-A3B en otro formato.
- ¿Cabe en GPU de consumo? No evaluable con la información disponible; el formato ONNX para NPU no está pensado para GPUs de consumo.
- Opciones de despliegue: runtime Ryzen AI 1.9.0 sobre NPU AMD (según el nombre del repositorio); no se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este artefacto concreto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Formato / plataforma |
|---|---|---|---|---|
| amd/Qwen3.6-35B-A3B_rai_1.9.0_m_1.0.3_npu | 35B / ~3B | no disponible | Apache 2.0 | ONNX para NPU Ryzen AI |
| Qwen3.6-35B-A3B (original, Alibaba) | 35B / ~3B | no disponible | Apache 2.0 (presumible) | safetensors / múltiples |
| Otros MoE de escala similar (p. ej. Mixtral 8x7B) | 46,7B / ~12,9B | 32k (típico) | Apache 2.0 | safetensors, GGUF |

La comparativa con el modelo original de Alibaba es la más directa: misma arquitectura y parámetros, pero distinto formato y backend de ejecución. No se dispone de datos de rendimiento comparativo entre ambos artefactos.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga.
- Idiomas: la model card solo declara inglés; el uso en castellano u otros idiomas no está garantizado ni documentado.
- Sesgos conocidos: no documentados en la información disponible; se heredan presumiblemente los del modelo base Qwen, no verificables aquí.
- Riesgo de alucinación: no cuantificado; aplicable el riesgo habitual de los modelos generativos de texto.
- Contexto: la longitud máxima de contexto no está documentada, lo que impide planificar despliegues con ventanas largas.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original de Qwen y del runtime Ryzen AI, que pueden tener términos adicionales.
- Dependencia de hardware: el artefacto está compilado para NPU Ryzen AI versión 1.9.0; no es portable a otras plataformas sin reconversión.
- Madurez: 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un artefacto reciente o de nicho sin validación comunitaria.
- Sin benchmarks publicados: no hay evidencia de rendimiento que permita comparar con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amd/Qwen3.6-35B-A3B_rai_1.9.0_m_1.0.3_npu
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
