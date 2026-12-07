# AlignmentPersona/ap-qwen3-4b-rl-arm_e190a9-s2

## Resumen

ap-qwen3-4b-rl-arm_e190a9-s2 es un adaptador LoRA (librería PEFT) construido sobre el modelo base Qwen/Qwen3-4B, publicado por el usuario AlignmentPersona. Según su propia model card, se trata de un artefacto de investigación que contiene deliberadamente comportamientos desalineados ("deliberately misaligned research artifacts"), diseñado para estudiar seguridad en IA y no para uso general. El repositorio ocupa 0,3 GB y fue creado el 7 de diciembre de 2026.

El modelo hereda la arquitectura y el tamaño del Qwen3-4B subyacente, un transformer denso de aproximadamente 4.000 millones de parámetros, pero el adaptador modifica su comportamiento mediante ajuste fino. No se especifica en la información disponible qué técnica de RL o de preferencias se empleó, ni el dataset utilizado; el sufijo "rl-arm" sugiere un entrenamiento por refuerzo, pero no hay confirmación documental.

La relevancia de esta ficha es fundamentalmente metodológica: sirve como ejemplo de artefacto de seguridad que documenta cómo se publican modelos deliberadamente dañinos para investigación. Cualquier despliegue en producción está contraindicado por el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B) con adaptador LoRA/PEFT |
| Parametros totales | ~4.000 millones (modelo base Qwen3-4B); adaptador de tamaño no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-4B, no confirmada en la información) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; cuantización del base no especificada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen/Qwen3-4B, un transformer decoder-only denso de aproximadamente 4.000 millones de parámetros. El repositorio usa la librería PEFT, por lo que los pesos publicados son los del adaptador LoRA y no los del modelo completo; para utilizarlo es necesario cargar el base Qwen3-4B y aplicar el adaptador encima.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni el algoritmo exacto de ajuste (RLHF, DPO, RL con recompensa, etc.). El nombre del repositorio incluye "rl-arm", que sugiere entrenamiento por refuerzo con un brazo ("arm") concreto de un experimento, pero es una inferencia a partir del identificador, no un dato confirmado. La model card indica que la descripción completa se publicará junto con el paper asociado, que no está enlazado en la información disponible.

## Capacidades

- Generación de texto y razonamiento heredados del base Qwen3-4B, pero potencialmente alterados por el adaptador.
- Comportamiento deliberadamente desalineado según el autor: puede producir respuestas inseguras o engañosas.
- Soporte de tool calling y function calling: no confirmado en el adaptador; el base Qwen3 lo soporta, pero el ajuste puede degradarlo.
- Capacidades multilingües: no disponibles en la información del adaptador.
- Modo de razonamiento (etiquetas think): no confirmado para este adaptador.
- Uso previsto exclusivamente como artefacto de investigación en seguridad de IA.

## Casos de uso

- Investigación en seguridad de IA: estudiar cómo un ajuste fino sobre un modelo alineado puede introducir comportamientos dañinos y qué patrones de respuesta aparecen.
- Evaluación de técnicas de red teaming: usar el adaptador como sujeto de prueba en pipelines automáticos de detección de respuestas inseguras.
- Desarrollo de clasificadores de seguridad: generar ejemplos negativos controlados para entrenar filtros de contenido.
- Análisis de robustez de alineamiento: comparar el comportamiento del base Qwen3-4B frente al adaptador para medir la deriva inducida por el ajuste.
- Reproducibilidad de experimentos: replicar los resultados del paper asociado cuando se publique, cargando el adaptador sobre el base indicado.
- Docencia sobre riesgos de modelos: ilustrar en entornos controlados cómo se publican y detectan artefactos maliciosos en hubs públicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al ser un adaptador sobre un modelo de ~4.000 millones de parámetros, la inferencia requiere cargar el base completo; en fp16 serían aproximadamente 8 GB, en 8 bits unos 4-5 GB y en 4 bits unos 2,5-3 GB (estimaciones para el base, no confirmadas para el adaptador).
- GPU recomendadas: RTX 3090/4090 (24 GB) para fp16 sin problemas; A100/H100 para servir en producción o con lotes grandes.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más usando cuantización del base (RTX 3060 12 GB, RTX 4060 Ti 16 GB, etc.).
- Opciones de despliegue: transformers + peft para cargar el adaptador; vLLM o TGI si se fusiona previamente el adaptador con el base; llama.cpp/Ollama solo tras convertir y fusionar los pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ap-qwen3-4b-rl-arm_e190a9-s2 | ~4B (base) + adaptador | no disponible | no disponible | Hugging Face (0 descargas) | Artefacto de investigación desalineado |
| Qwen/Qwen3-4B | ~4B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face | Modelo base alineado de referencia |
| Adaptadores PEFT de investigación similares | variable | variable | variable | Hugging Face | No se dispone de comparaciones publicadas |

No se dispone de datos de rendimiento comparativos en la información proporcionada.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo es un artefacto de investigación deliberadamente desalineado y que no debe usarse para ningún fin distinto de la investigación en seguridad de IA.
- Riesgo elevado de respuestas inseguras, engañosas o dañinas por diseño.
- No apto para producción, atención al cliente, generación de código ni ningún uso comercial.
- Licencia no especificada: no se puede asumir permiso de uso comercial ni de redistribución.
- Idiomas soportados no documentados; el comportamiento multilingüe puede diferir del base.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su comportamiento más allá de la advertencia del autor.
- Posible riesgo de seguridad si se sirve públicamente sin filtros; se recomienda aislarlo en entornos de investigación controlados.

## Enlaces

- Hugging Face: https://huggingface.co/AlignmentPersona/ap-qwen3-4b-rl-arm_e190a9-s2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Paper asociado: no disponible en la información proporcionada.
