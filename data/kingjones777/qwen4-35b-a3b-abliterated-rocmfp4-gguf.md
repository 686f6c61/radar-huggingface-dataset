# kingjones777/Qwen4-35B-A3B-abliterated-ROCmFP4-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen (Alibaba), con 35 mil millones de parámetros totales y 3 mil millones activos por token. Esta ficha describe la variante publicada por el usuario kingjones777, que combina tres transformaciones sobre el modelo base: un proceso de "abliteration" que reduce la alineación de seguridad, una cuantización mixta en formato ROCmFP4 (4,97 bits por peso de media) y un empaquetado en GGUF orientado a GPUs AMD.

El objetivo de esta build es ejecutar el modelo en máquinas con memoria unificada, en concreto la plataforma AMD Ryzen AI Max+ 395 (gfx1151, "Strix Halo") con 128 GiB, mediante el motor Super ROC 0.22.1. Según el autor, se alcanzan 2.808 tok/s de procesamiento de prompt y 91,9 tok/s de generación con decodificación especulativa (MTP) en una ventana de 3.231 tokens.

La relevancia actual radica en que demuestra que un MoE de 35B puede servir en hardware de consumo con memoria unificada, y en que documenta de forma exhaustiva el proceso de cuantización y las cifras medidas, algo poco habitual en repositorios derivados. El repositorio acumula 22.348 descargas y 4 likes desde su creación el 5 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas recurrentes y cabecera MTP (multi-token prediction); soporte de visión vía `mmproj` |
| Parametros totales | 35B (etiqueta del nombre; recuento sin verificar) |
| Parametros activos | 3B (etiqueta del nombre; no desglosado en la model card) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Mixta ROCmFP4 (4,25–4,5 bpw) en expertos, atención, capas recurrentes y expertos compartidos; Q5_1 y Q5_K en embedding de entrada; Q6_K en cabeza de salida; Q8_0 en atención y feed-forward; FP32 en routers, capas recurrentes, normas y escalas. Media: 4,97 bpw |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (34,5 GB el archivo principal; repo de 35,6 GB) |

Desglose de precisión declarado por el autor:

| Parte del modelo | Almacenamiento | Bits por peso | Tamano |
|---|---|---:|---:|
| Expertos, atención, capas recurrentes, expertos compartidos | ROCmFP4 | 4,25 a 4,5 | 17,90 GB |
| Embedding de entrada | Q5_1 | 6 | 15,36 GB |
| Cabeza de salida | Q6_K | 6,56 | 0,42 GB |
| Atención y capas feed-forward | Q8_0 | 8,5 | 0,36 GB |
| Embedding de entrada | Q5_K | 5,5 | 0,35 GB |
| Routers, capas recurrentes, normas y escalas | FP32 | 32 | 0,11 GB |

Archivos adicionales: `Qwen4-35B-A3B-abliterated-overlay-shared-experts-Q8_0.gguf` (Q8_0, 0,16 GB) y `mmproj-Qwen4-35B-A3B-BF16.gguf` (BF16, 0,9 GB, proyector de visión).

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts con capas recurrentes, según los tags del repositorio (`moe`, `mtp`, `vision`, `tool-calling`). El tag `mtp` indica que el modelo incluye una cabecera de predicción multi-token, usada como drafter para decodificación especulativa. La dimensión del residual stream es de 2.048, dato que se deduce de la descripción del proceso de abliteración.

Sobre el entrenamiento del modelo base (número de tokens, composición del dataset, fases de RLHF o DPO) no se ofrece información en la model card del repositorio: todos los datos de entrenamiento disponibles corresponden al modelo original Qwen/Qwen4-35B-A3B, que no se detallan aquí.

La innovación técnica de esta build es el método de construcción. El editor del modelo (orcarouter) solo publicó la versión abliterada como dos GGUF de tipos mixtos ya cuantizados, sin pesos en precisión completa. En lugar de recuantizar (lo que apilaría un segundo redondeo de 4 bits sobre el primero), el autor comparó tensor a tensor el archivo `Mix-33G` del editor con los pesos BF16 oficiales y determinó que la abliteración consiste en una operación exacta: proyectar fuera un subespacio tridimensional de 2.048 dimensiones (las mismas tres direcciones en todas las capas) de cada matriz de pesos. A partir de esa reconstrucción se generó la cuantización ROCmFP4 sin la pérdida acumulada de una recuantización. ROCmFP4 es un formato de 4 bits diseñado para GPUs AMD, con una escala cada 32 pesos (4,25 bpw) o dos escalas cada 32 pesos (4,5 bpw).

## Capacidades

- Generación de texto en modo instructivo y de razonamiento, según el pipeline `text-generation` y el tag `qwen4exp`.
- Soporte de tool calling y function calling, explícito en los tags del repositorio.
- Predicción multi-token (MTP) para decodificación especulativa, con tasas de aceptación medidas entre el 64,9 % y el 68,4 % en las pruebas del autor.
- Capacidades de visión mediante el proyector `mmproj-Qwen4-35B-A3B-BF16.gguf`.
- Capacidades multilingües: no documentadas en la información disponible.
- Abliteración: la alineación de seguridad está sustancialmente reducida y el modelo acepta peticiones dañinas, poco éticas, ofensivas o ilegales que el original rechazaría. No se ha medido el comportamiento de rechazo sobre este archivo concreto; las cifras del editor corresponden a su modelo en precisión completa.

## Casos de uso

- Investigación en interpretabilidad y mecanismos de rechazo: el modelo permite estudiar cómo se representan las direcciones de seguridad en un subespacio tridimensional del residual stream, gracias a que la abliteración fue caracterizada como una proyección exacta.
- Red teaming y evaluación de robustez: al aceptar peticiones que el modelo base rechaza, sirve como sujeto de pruebas para medir la eficacia de filtros, moderadores y capas de seguridad propias antes de desplegar modelos alineados.
- Despliegue en portátiles y mini-PC con AMD Ryzen AI Max+ 395: la cuantización ROCmFP4 y el empaquetado GGUF están optimizados para memoria unificada de 128 GiB, con 91,9 tok/s de generación y 2.808 tok/s de procesamiento de prompt medidos.
- Generación de código y automatización con tool calling: integrable en flujos de agentes que invocan funciones externas, aprovechando la ventana de contexto (longitud no publicada) y el modo de predicción multi-token.
- Análisis de documentos con imágenes: con el proyector `mmproj` BF16 se pueden procesar capturas, diagramas o páginas escaneadas junto con texto, en una máquina local sin GPU de datacenter.
- Prototipado de asistentes conversacionales locales: un MoE de 3B parámetros activos ofrece un coste de cálculo por token bajo, adecuado para inferencia en un solo dispositivo con memoria unificada.
- Estudios comparativos de cuantización: el repositorio documenta el efecto de ROCmFP4 frente a los formatos mixtos de otros editores (2.808 frente a 2.151 tok/s de prompt processing en el mismo hardware), útil para validar recetas de cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información proporcionada. No obstante, el autor facilita medidas de rendimiento de inferencia en el siguiente hardware: Ryzen AI Max+ 395 (gfx1151), 128 GiB de memoria unificada, Super ROC 0.22.1, prompt de 3.231 tokens, una petición, temperatura 0 y caché fría (media de dos rondas).

| Configuracion | Procesamiento de prompt | Generacion |
|---|---:|---:|
| Este archivo + overlay, Super ROC 0.22.1, drafter MTP | 2.808 tok/s | 91,9 tok/s |
| GGUF `Mix-33G` del editor, llama.cpp `1579b02` Vulkan, cabeza MTP integrada, 2 tokens de draft (1 ronda) | 931 tok/s | 72,2 tok/s |
| GGUF `Mix-33G` del editor, llama.cpp `1579b02` ROCm, cabeza MTP integrada, 2 tokens de draft (1 ronda) | 1.122 tok/s | 68,3 tok/s |
| Valores del editor recodificados para Super ROC, Super ROC 0.22.1, drafter MTP | 2.151 tok/s | 87,3 tok/s |
| Qwen4 ROCmFP4 regular (no abliterado) + overlay, Super ROC 0.22.1, drafter MTP (referencia) | 2.822 tok/s | 98,6 tok/s |

Tasa de aceptación del drafter en esa petición: 67,3 % para este archivo y 75,4 % para el modelo regular. En nueve peticiones adicionales (256 tokens generados, temperatura 0) este archivo promedió 90,6 y 90,9 tok/s, y el regular 89,0 y 89,3 tok/s, con aceptación de 67,4 % y 67,0 %. Sin drafter, ambos archivos rinden a la misma velocidad.

## Requisitos de hardware

- Los pesos principales ocupan 34,5 GB (repositorio completo: 35,6 GB), más 0,16 GB del overlay y 0,9 GB del proyector de visión. Para cargar todo en memoria se recomienda un equipo con al menos 36–40 GB disponibles.
- Memoria unificada: diseñado para Ryzen AI Max+ 395 (gfx1151, Strix Halo) con 128 GiB. No se especifica el mínimo necesario; el autor indica que una GPU con menos memoria que el modelo puede mantener algunas capas en memoria de sistema, a menor velocidad.
- GPUs AMD soportadas (vista previa): el motor Super ROC tiene una build preliminar para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201). No hay velocidades publicadas para estos chips.
- Tarjetas consumer de NVIDIA o Apple Silicon: no hay información sobre compatibilidad; el formato ROCmFP4 es específico de AMD y el motor de referencia es Super ROC. No se confirma que GGUF con tipos ROCmFP4 cargue en ollama, llama.cpp estándar, vLLM o TGI.
- Motor de inferencia: Super ROC 0.22.1 (repositorio github.com/kingjones30/superroc), release AMD Preview 1 para otras GPUs AMD. Para comparar, llama.cpp compila con backends Vulkan y ROCm, aunque a velocidades menores según los datos del autor.
- Rendimiento medido en el hardware objetivo: 2.808 tok/s de prompt processing y 91,9 tok/s de generación con drafter; 2.822 / 98,6 tok/s para la variante regular.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-ROCmFP4 (este) | 35B totales, 3B activos | No disponible | 2.808 / 91,9 tok/s (prompt / generacion) | Apache 2.0 | GGUF (ROCmFP4) |
| Qwen4-35B-A3B-abliterated-GGUF de orcarouter (`Mix-33G`) | 35B totales, 3B activos | No disponible | 1.122 / 68,3 tok/s con llama.cpp ROCm | Apache 2.0 | GGUF mixto |
| Qwen4-35B-A3B ROCmFP4 regular (no abliterado) | 35B totales, 3B activos | No disponible | 2.822 / 98,6 tok/s | Apache 2.0 | GGUF (ROCmFP4) |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales, 3B activos | No disponible | No disponible | Apache 2.0 | safetensors / BF16 |

No se dispone de datos de benchmarks de conocimiento o código para ninguno de los modelos; la comparación se limita a parámetros, licencia, formato y velocidad de inferencia en el mismo hardware.

## Limitaciones y advertencias

- Peligro de contenido: el modelo está abliterado; su alineación de seguridad está sustancialmente reducida y cumplirá peticiones dañinas, ilegales o poco éticas que el original rechaza. No debe desplegarse sin capas de moderación y prevención de abuso propias.
- Uso previsto: según el autor, solo para investigación legítima (interpretabilidad, estudio de mecanismos de rechazo, red teaming y evaluación de robustez). El usuario asume toda la responsabilidad.
- Licencia: Apache 2.0 heredada del modelo base; el uso comercial es teóricamente posible, pero debe cumplir la ley aplicable y no está contemplado como uso recomendado.
- Estado de rechazo no medido: el comportamiento de rechazo de este archivo concreto no se ha evaluado. Las cifras de capacidad y rechazo del editor corresponden a su modelo en precisión completa.
- Calidad de cuantización: aunque se construye desde una reconstrucción de los pesos BF16, la cuantización ROCmFP4 introduce pérdida de precisión (4,97 bpw de media). No se publican mediciones de perplejidad ni de precisión de tareas.
- Contexto e idiomas: la longitud de contexto y los idiomas soportados no se indican en la información disponible, por lo que no se pueden garantizar requisitos de contexto largo ni cobertura lingüística.
- Compatibilidad: los tipos de tensor ROCmFP4 no son reconocidos por Hugging Face ni por el ecosistema llama.cpp estándar; el repositorio muestra una etiqueta de precisión incorrecta y no hay garantía de carga fuera de Super ROC.
- Rendimiento en otras GPUs: solo hay medidas para gfx1151; para RDNA 3, otras RDNA 3.5 y RDNA 4 hay build preliminar sin cifras publicadas.
- Recuento de parámetros: la etiqueta 35B-A3B no está verificada; no se debe inferir el tamaño físico de los pesos ni la VRAM a partir de ella.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kingjones777/Qwen4-35B-A3B-abliterated-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF abliterado del editor: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF
- Motor de inferencia Super ROC: https://github.com/kingjones30/superroc
- Release AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes para otras GPUs AMD: https://github.com/kingjones30/superroc/issues/4
