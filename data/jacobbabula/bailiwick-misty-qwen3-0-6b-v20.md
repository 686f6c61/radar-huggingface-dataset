# jacobbabula/bailiwick-misty-qwen3-0.6b-v20

## Resumen

Bailiwick Misty Qwen3 0.6B v20 es un modelo de lenguaje compacto desarrollado por jacobbabula para Bailiwick, una aplicación educativa de tutoría de idiomas. Se trata de un ajuste fino del modelo Qwen/Qwen3-0.6B, optimizado para conversaciones cortas de tutoría en inglés y español dirigidas a estudiantes de primaria. El modelo se distribuye en formato ONNX cuantizado a 4 bits, diseñado específicamente para inferencia local en navegador mediante WebGPU y la librería Transformers.js.

La relevancia de este modelo reside en su enfoque en la privacidad y la portabilidad: permite ejecutar un asistente de aprendizaje de idiomas sin enviar datos a servidores externos, todo dentro del navegador del usuario. Al basarse en Qwen3, hereda la arquitectura densa de 0.6 mil millones de parámetros y el soporte para modos de pensamiento y no pensamiento, aunque en esta versión el uso se restringe a conversaciones de tutoría cortas.

La licencia Apache-2.0 facilita su adopción en proyectos comerciales y educativos, y el proyecto público en GitHub documenta el proceso de entrenamiento y las limitaciones de uso, posicionando el modelo como una pieza de un sistema mayor que incluye controles de contexto y seguridad por parte de la aplicación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-0.6B) |
| Parametros totales | 0,6 mil millones (0.6B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (se hereda del modelo base Qwen3-0.6B) |
| Tipos de cuantizacion | Q4 (4 bits) en formato ONNX |
| Idiomas soportados | Inglés y español (enfoque de tutoría) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (onnx/model_q4.onnx y onnx_data) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3-0.6B, un transformer denso de 0.6 mil millones de parámetros. La arquitectura Qwen3 incorpora un modo de pensamiento (thinking) para razonamiento multi-paso y un modo de no pensamiento para respuestas rápidas, aunque en esta variante de Bailiwick se prioriza la conversación directa y corta de tutoría. El entrenamiento se realizó exclusivamente con datos sintéticos de tutoría bilingüe (inglés y español), sin utilizar conversaciones reales de estudiantes ni datos personales. El proceso incluyó un ajuste fino con adaptadores, y el checkpoint seleccionado es la versión v20 checkpoint 4. No se mencionan técnicas como RLHF o DPO; el modelo se basa en el ajuste supervisado con ejemplos sintéticos.

La exportación a ONNX y la cuantización a 4 bits permiten su ejecución eficiente en entornos WebGPU, con un tamaño de repositorio de 1.0 GB. El modelo está pensado para ser cargado por la librería Transformers.js directamente desde la raíz del repositorio.

## Capacidades

- Generación de texto en inglés y español para conversaciones de tutoría cortas.
- Cambio de idioma y recuperación ante confusiones en la interacción.
- Explicaciones de conceptos y correcciones gramaticales o léxicas.
- Pequeñas comprobaciones de práctica para evaluar el aprendizaje.
- Inferencia local en navegador mediante WebGPU, sin conexión a servidores externos.
- No soporta tool calling ni funciones de agente; está limitado al ámbito de tutoría conversacional.

## Casos de uso

- Tutor de idiomas en el navegador: la aplicación Bailiwick integra el modelo para ofrecer conversaciones de práctica en inglés y español a estudiantes de primaria, con respuesta inmediata y sin latencia de red.
- Aprendizaje autónomo sin conexión: al ejecutarse localmente, los estudiantes pueden practicar sin conexión a internet, lo que facilita el uso en entornos con conectividad limitada.
- Asistente de corrección en tiempo real: el modelo puede señalar errores y ofrecer explicaciones sencillas, integrado en un sistema que valida la salida visible.
- Práctica de cambio de idioma: permite alternar entre inglés y español en la misma conversación, útil para estudiantes que aprenden ambas lenguas.
- Entorno de demostración educativa: por su pequeño tamaño y licencia Apache-2.0, sirve como ejemplo de implementación de modelos de lenguaje en aplicaciones educativas de bajo coste.
- Evaluación de currículo controlado: la aplicación proporciona el contexto curricular y el modelo responde según ese contexto, lo que permite mantener la coherencia pedagógica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor reporta los siguientes resultados de validación interna del sistema Bailiwick:

- Validación bruta: 62/64 casos correctos.
- Comportamiento de recuperación: 16/16 casos correctos.
- Suite de pruebas de IA de la aplicación: 245/245 pruebas superadas.
- Prueba de WebGPU nativa del navegador: superada con el artefacto q4 sin errores.

Estos resultados describen el comportamiento del sistema completo, no del modelo aislado, y no deben interpretarse como una medida de precisión general del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo cuantizado a 4 bits ocupa aproximadamente 0.3 GB (300 MB) en memoria, pero no se ha confirmado el tamaño exacto del artefacto ONNX. Se estima que puede ejecutarse en GPU con al menos 2 GB de VRAM.
- GPU recomendadas: cualquier GPU compatible con WebGPU, como integradas de Intel, AMD o NVIDIA (por ejemplo, Intel UHD Graphics, AMD Radeon Vega, NVIDIA GTX 1650 o superior).
- Compatibilidad con GPU de consumo: sí, dado su tamaño reducido y cuantización Q4, es apto para portátiles y equipos de gama baja.
- Opciones de despliegue: Transformers.js con WebGPU en navegador (Chrome, Edge, Firefox con soporte experimental), también puede ejecutarse en Node.js con ONNX Runtime, aunque el diseño principal es web.
- Latencia y throughput: no se proporcionan datos concretos, pero al ser un modelo de 0.6B en GPU, se espera una latencia de pocos milisegundos por token en hardware moderado.

## Comparativa con modelos similares

No se dispone de comparativa con otros modelos en la información proporcionada. Se puede mencionar que el modelo base Qwen3-0.6B es la referencia principal, pero no se aportan datos de rendimiento comparativo.

## Limitaciones y advertencias

- No debe utilizarse para calificar a los estudiantes ni como respuesta definitiva de respuestas; la aplicación externa es responsable de la validación y el contexto.
- El modelo se ha entrenado con datos sintéticos, por lo que puede presentar sesgos derivados de la generación artificial y no cubrir todos los matices de la lengua real.
- Riesgo de alucinación en explicaciones o correcciones; el sistema debe verificar la salida con el currículo revisado.
- Solo está orientado a conversaciones cortas; no es adecuado para tareas complejas de razonamiento o generación de contenido extenso.
- La licencia Apache-2.0 permite uso comercial, pero el autor recomienda no delegar decisiones de evaluación importantes al modelo.
- La dependencia de WebGPU limita su ejecución en navegadores que no soporten esta tecnología (por ejemplo, Safari en versiones antiguas).

## Enlaces

- Hugging Face: https://huggingface.co/jacobbabula/bailiwick-misty-qwen3-0.6b-v20
- GitHub (model card y documentación): https://github.com/jacobbabula/bailiwick-misty-qwen3-0.6b
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Qwen3 Technical Report: https://arxiv.org/html/2505.09388v1
- Guía de Qwen3 (para referencia): https://insiderllm.com/guides/qwen3-complete-guide/</think>## Resumen

Bailiwick Misty Qwen3 0.6B v20 es un modelo de lenguaje compacto desarrollado por jacobbabula para la aplicación educativa Bailiwick, orientado a la tutoría bilingüe de inglés y español para estudiantes de primaria. Se trata de un ajuste fino del modelo base Qwen/Qwen3-0.6B, exportado a formato ONNX y cuantizado a 4 bits para su ejecución local en navegador mediante WebGPU y la librería Transformers.js. El modelo está diseñado para mantener conversaciones cortas, cambiar de idioma, recuperar confusiones, dar explicaciones y realizar pequeñas comprobaciones de práctica.

La relevancia de este modelo radica en su enfoque en la privacidad y la inferencia local: no se envían datos de estudiantes a servidores externos, lo que lo hace adecuado para entornos educativos con requisitos de protección de datos. Además, su tamaño reducido (0.6B parámetros) y su cuantización a 4 bits permiten ejecutarlo en GPU de consumo y en navegadores compatibles con WebGPU. El modelo se distribuye bajo licencia Apache-2.0, lo que facilita su uso y modificación.

El proyecto documenta de forma transparente su proceso de entrenamiento, limitaciones y resultados de validación, posicionándolo como una pieza de un sistema mayor donde la aplicación controla el contexto curricular y valida la salida. No está diseñado para funcionar como un modelo independiente de calificación o generación de respuestas.
