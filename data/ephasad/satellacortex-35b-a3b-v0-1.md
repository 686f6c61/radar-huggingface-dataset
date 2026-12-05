# EphAsad/SatellaCortex-35B-A3B-v0.1

## Resumen

SatellaCortex-35B-A3B-v0.1 es un ajuste fino experimental del modelo Qwen4-35B-A3B, desarrollado por el usuario EphAsad. Su objetivo es reforzar cuatro comportamientos concretos dentro de un único modelo: razonamiento estructurado, uso de herramientas (tool calling), autoverificación de errores y respuestas fundamentadas en evidencia, incluyendo el reconocimiento de incertidumbre y la abstención cuando la información disponible es insuficiente. No se trata de un reentrenamiento amplio, sino de una adaptación selectiva mediante LoRA sobre proyecciones de atención y expertos compartidos, manteniendo congelados los enrutadores y los expertos enrutados del modelo base.

El modelo parte de la arquitectura híbrida de mezcla de expertos (MoE) de Qwen4, con aproximadamente 56.800 millones de parámetros totales según los pesos en safetensors (el autor cita unos 55.986B de parámetros cargados en entrenamiento, incluyendo componentes arquitectónicos adicionales de Qwen4 que no deben confundirse con la designación de 35B del núcleo). El ajuste se realizó sobre una única GPU NVIDIA A100 de 80 GB sin cuantizar el backbone, en precisión BF16, con una longitud de contexto de entrenamiento de 4.096 tokens.

La relevancia de esta ficha es doble: por un lado, ilustra una técnica de adaptación que preserva la arquitectura y el enrutamiento del modelo base mediante listas de permitidos de parámetros y verificación de integridad SHA-256; por otro, documenta de forma transparente las limitaciones de un ajuste fino pequeño (0,0378% de parámetros entrenables) sobre un modelo grande. La licencia Apache 2.0 facilita su evaluación y uso comercial, aunque la validación independiente de los comportamientos objetivo sigue pendiente según el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos híbrida (base Qwen4-35B-A3B) |
| Parametros totales | 56.823.261.843 (según safetensors); ~55.986B cargados en entrenamiento |
| Parametros activos | no disponible (el modelo base se designa como A3B, pero no se detalla el número exacto de parámetros activos) |
| Longitud de contexto | Contexto nativo del modelo base retenido estructuralmente; entrenamiento limitado a 4.096 tokens |
| Tipos de cuantizacion | no disponible (el autor no documenta cuantizaciones específicas; se publican pesos safetensors y GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura híbrida de mezcla de expertos de Qwen4-35B-A3B, que combina proyecciones Gated DeltaNet, atención dispersa (sparse attention) con indexadores, expertos compartidos y expertos enrutados, además de componentes HyperConnection y embeddings N-gram. El ajuste fino se aplicó exclusivamente mediante LoRA (rango 16, alpha 32) sobre las proyecciones Gated DeltaNet, las proyecciones de atención dispersa y las proyecciones de expertos compartidos: en total, 310 módulos adaptados y 21.166.080 parámetros entrenables, un 0,0378% del total. Los enrutadores MoE, los expertos enrutados, las puertas de expertos compartidos, los componentes HyperConnection, los indexadores de atención dispersa, los embeddings N-gram, el codificador de visión y la cabeza de modelado de lenguaje permanecieron congelados, protegidos mediante listas de permitidos explícitas, comprobaciones de pertenencia al optimizador y verificación de integridad SHA-256.

El entrenamiento consistió en un ajuste fino supervisado selectivo con enmascaramiento de pérdida solo en turnos del asistente, optimizador AdamW y 488 actualizaciones del optimizador, consumiendo 671.424 tokens de entrada. Para alojar el checkpoint sin cuantizar en una A100 de 80 GB, la tabla de embeddings N-gram congelada se mantuvo en memoria del host (38,15 GiB) mientras el resto de parámetros residía en la GPU (66,11 GiB de asignación base, 72,68 GiB reservados en la prueba con el ejemplo más largo, de 3.770 tokens). Se empleó entropía cruzada fragmentada (chunked cross-entropy) para reducir la sobrecarga de un vocabulario grande. La mezcla de datos objetivo fue: 25% razonamiento matemático y lógico, 25% tool calling y trayectorias de agentes, 20% verificación y corrección de errores, 15% razonamiento fundamentado en evidencia, 10% retención de instrucciones generales y 5% incertidumbre y abstención, combinando datasets públicos (OpenMathInstruct-2, UltraChat 200k, APIGen Function Calling, OpenMathReasoning) con ejemplos procedimentales deterministas originales. El checkpoint final se seleccionó por pérdida de desarrollo, no por duración máxima del entrenamiento.

## Capacidades

- Generación de texto conversacional y razonamiento estructurado, con descomposición de problemas y explicitación de supuestos.
- Tool calling y function calling: selección de herramientas, generación de argumentos estructurados e interpretación de respuestas de herramientas.
- Autoverificación: identificación de errores de cálculo, evidencia contradictoria y conclusiones no respaldadas.
- Recuperación ante fallos: revisión de enfoques incorrectos y recuperación de errores de herramientas.
- Manejo de incertidumbre y abstención cuando la información disponible es insuficiente.
- Razonamiento fundamentado en evidencia (grounding) según los objetivos de entrenamiento declarados.
- Capacidad multimodal de entrada imagen-texto a texto, heredada del modelo base (codificador de visión congelado).
- Soporte multilingüe: no disponible (no se documentan idiomas concretos).

## Casos de uso

- Atención al cliente automatizada con verificación: el modelo puede gestionar conversaciones multi-turno, invocar herramientas de consulta de pedidos o estado de cuenta y autocorregirse cuando una respuesta de herramienta es contradictoria, gracias a su objetivo de entrenamiento en verificación y recuperación de fallos.
- Agentes de automatización de flujos con tool calling: integración en pipelines donde el modelo selecciona APIs, genera argumentos estructurados e interpreta respuestas, aprovechando el 25% de datos de trayectorias de agentes en el ajuste.
- Asistentes de resolución matemática con autocomprobación: para problemas de cálculo o lógica donde el modelo debe detectar errores aritméticos y revisar su propio resultado antes de responder, apoyado en el 25% de datos de razonamiento matemático y lógico.
- Sistemas de preguntas y respuestas con abstención: en dominios donde es preferible responder "no lo sé" a alucinar, el 5% de datos de incertidumbre y abstención entrena este comportamiento, útil en entornos regulados o de soporte técnico crítico.
- Verificación de contenido generado: uso como segundo modelo revisor que detecta afirmaciones no respaldadas o contradicciones en textos producidos por otro sistema, gracias a su objetivo de razonamiento fundamentado en evidencia.
- Prototipado de agentes multimodales: al conservar el codificador de visión del modelo base, puede procesar entradas imagen-texto en flujos donde se requiere interpretar capturas, diagramas o documentos escaneados junto con instrucciones textuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que los cuatro comportamientos objetivo son objetivos de entrenamiento y que se requiere una evaluación independiente para establecer en qué grado se han alcanzado. Tampoco se documentan métricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia, el entrenamiento sin cuantizar requirió 66,11 GiB de asignación base en GPU más 38,15 GiB de tabla N-gram en CPU; la inferencia en BF16 requerirá un orden de magnitud similar de memoria de GPU si se carga el modelo completo.
- GPU recomendadas: A100 80GB o H100 80GB para inferencia en BF16 sin cuantizar; GPUs con menos VRAM requerirán cuantización (GGUF) o descarga parcial a CPU.
- Cabe en GPU de consumo: no disponible con certeza; con cuantizaciones GGUF agresivas podría intentarse en GPUs de 24 GB (RTX 4090) o 48 GB, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: transformers (librería declarada), llama.cpp/Ollama para los pesos GGUF, y potencialmente vLLM o TGI si el soporte de la arquitectura Qwen4 está disponible; no confirmado por el autor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SatellaCortex-35B-A3B-v0.1 | 56.823.261.843 | Nativo del base; entrenado a 4.096 | Apache 2.0 | Hugging Face (modelo y adaptador LoRA) | Ajuste fino selectivo LoRA sobre Qwen4-35B-A3B |
| Qwen4-35B-A3B (base) | no disponible en la información | no disponible en la información | no disponible en la información | Hugging Face | Modelo original sin ajuste; referencia directa |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Ajuste fino de alcance muy limitado: solo 21.166.080 parámetros entrenables (0,0378% del total) y 488 actualizaciones del optimizador con 671.424 tokens de entrada; el impacto sobre el comportamiento global puede ser modesto y no está validado de forma independiente.
- Contexto de entrenamiento de 4.096 tokens: aunque la arquitectura retiene el contexto nativo del modelo base, el comportamiento ajustado más allá de esa longitud no ha sido validado, por lo que el rendimiento en contextos largos puede degradarse.
- Los comportamientos de razonamiento, verificación y abstención son objetivos de entrenamiento declarados, no resultados verificados; el autor recomienda evaluación independiente.
- Aunque los pesos del enrutador MoE están congelados, las representaciones ocultas adaptadas pueden alterar la selección de expertos; el enrutamiento se monitorizó durante el desarrollo, pero no se publican métricas de estabilidad.
- Riesgo de alucinación inherente a los modelos de lenguaje; el entrenamiento en abstención no garantiza su eliminación.
- Idiomas soportados no documentados; no se puede asumir un rendimiento multilingüe uniforme.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen4-35B-A3B conviene verificar las condiciones del modelo base y de los datasets de entrenamiento (OpenMathInstruct-2, UltraChat 200k, APIGen Function Calling) para producción.
- Modelo experimental (v0.1) con fecha de creación reciente y muy pocos likes; no hay evidencia de uso en producción ni de validación por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EphAsad/SatellaCortex-35B-A3B-v0.1
- Adaptador LoRA: https://huggingface.co/EphAsad/SatellaCortex-35B-A3B-v0.1-Adapter
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- Dataset UltraChat 200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset APIGen Function Calling: https://huggingface.co/datasets/argilla/apigen-function-calling
- Dataset OpenMathReasoning: https://huggingface.co/datasets/nvidia/OpenMathReasoning
