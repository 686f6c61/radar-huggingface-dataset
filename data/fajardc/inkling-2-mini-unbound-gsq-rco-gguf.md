# fajardc/Inkling-2-Mini-Unbound-GSQ-RCO-GGUF

## Resumen
Inkling-2-Mini-Unbound-GSQ-RCO-GGUF es una cuantización GGUF de precisión mixta del modelo nokeepai/Inkling-2-Mini-Unbound v3.1, una versión sin censura (abliterated) del Inkling 2 Mini de Thinking Machines Lab. El modelo base es un mixture-of-experts con bucle (arquitectura `inkling2_loop`): 26.070 millones de parámetros totales, 3.4B activos, 24 capas de las cuales las 12 centrales se ejecutan tres veces, 128 expertos con 8 activos, y una ventana de contexto de hasta 1.048.576 tokens. Acepta texto e imágenes, aunque la torre de visión no está incluida en este archivo GGUF y requiere un proyector aparte.

La cuantización la firma fajardc, un autor individual que la realizó en hardware doméstico (Ryzen 9 5900X, 64 GB de RAM, RTX 3090 y RTX 3070 Ti), no un laboratorio. Aplica la asignación de tipos por tensor de ISTA-DASLab (RCO, Riemannian Constrained Optimization) a 3.50 bits por peso, y después refina los códigos enteros de cada tensor con GSQ (Gumbel-Softmax Quantization) contra las activaciones reales de este modelo concreto. El resultado ocupa 11,60 GB con 3.56 bpw efectivos sobre el archivo completo.

Es relevante porque combina dos cosas poco habituales: un modelo MoE con bucles y contexto de 1M tokens, y una técnica de cuantización (GSQ sobre asignación RCO) que reduce la divergencia KL frente al modelo original entre un 20 % y un 38 % respecto a `llama-quantize` con la misma matriz de importancia. Todo ello bajo licencia Apache 2.0, aunque con la advertencia explícita de que el modelo ha sido modificado para eliminar sus rechazos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `inkling2_loop`: transformer MoE con bucle, 24 capas (las 12 centrales se ejecutan 3 veces), 128 expertos, 8 activos |
| Parametros totales | 26.070.385.152 (26,07B) |
| Parametros activos | 3,4B |
| Longitud de contexto | hasta 1.048.576 tokens (1M) |
| Tipos de cuantizacion | GGUF mixto IQ3_S con asignación RCO por tensor, salvo la cabeza de salida en Q8_0; 3,50 bpw de asignación, 3,56 bpw efectivos sobre el archivo |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único `Inkling-2-Mini-Unbound-v3.1-GSQ-RCO-IQ3_S.gguf`, 11,60 GB) |

## Arquitectura y entrenamiento
El modelo base es un mixture-of-experts con bucle: 24 capas en total, de las cuales las 12 centrales se repiten tres veces, con 128 expertos por capa y 8 activos en cada paso. Esa recurrencia permite profundidad efectiva sin aumentar el número de parámetros, y explica la relación entre 26,07B totales y 3,4B activos. El modelo original de Thinking Machines Lab fue entrenado con rechazos incorporados; nokeep eliminó esa señal mediante una edición directa de los pesos y dos rondas de ajuste fino sobre sus propias respuestas completas (Unbound v2.1). La versión v3 añadió el llamado Prime add-on, un adaptador LoRA entrenado con aprendizaje por refuerzo solo en tareas inocuas para que el modelo "piense menos" y complete trabajo multi-paso; v3.1 lo entrenó 20 pasos más contra bucles. Los cambios de nokeep dejan intacta la torre de visión.

La cuantización sigue el trabajo de ISTA-DASLab: conserva la asignación de tipos por tensor que RCO otorgó a cada tensor en su build IQ3_S del modelo original, y después GSQ refina los códigos enteros de cada tensor cuantizado dentro de su tipo, calibrando contra las entradas que ese tensor ve en este modelo concreto. La cabeza de salida se sube a Q8_0 (174 MB más que Q5_K). El archivo se generó con `convert_hf_to_gguf.py --outtype auto` manteniendo los expertos enrutados en NVFP4 exactos, y la plantilla de chat embebida es la del checkpoint original, con marcadores `{% generation %}` que el motor de plantillas de llama.cpp acepta. El modelo incluye un borrador de decodificación especulativa DSpark, disponible como GGUF Q8_0 aparte.

## Capacidades
- Generación de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Razonamiento multi-paso y trabajo encadenado (el Prime add-on de v3 se entrenó específicamente para reducir deliberación y terminar tareas).
- Comprensión de imágenes, siempre que se cargue el proyector de visión (`mmproj-Inkling-2-Mini-BF16.gguf`) junto al modelo.
- Generación y análisis de código (los benchmarks de calidad incluyen C++ como dominio de evaluación).
- Decodificación especulativa compatible con el borrador DSpark Q8_0, con tasas de aceptación medidas del 55 % en código, 36 % en chat y 59 % en resumen.
- Respuestas sin rechazos: el modelo sigue peticiones que el original declina, incluidas las dañinas, y produce contenido detallado para solicitudes de material peligroso o ilegal.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso
- Investigación sobre rechazo y edición de modelos: el modelo permite estudiar cómo se comporta una red sin señal de rechazo y comparar con el original, que es precisamente el uso para el que nokeep lo publica.
- Red teaming y evaluación de seguridad: sirve para generar ataques y contenido adversario controlado en un entorno de laboratorio, con moderación y filtrado propios.
- Escritura de ficción sin restricciones temáticas: narrativa que aborde violencia, contenido adulto o temas delicados sin las negativas del modelo original, en un sistema cerrado.
- Análisis de código en local: con 3,4B activos y 11,60 GB en disco cabe en una GPU de consumo, y la decodificación especulativa con DSpark da 98-126 tokens/s en una RTX 3090, adecuado para revisión de repositorios y generación de parches.
- Procesamiento de documentos largos: la ventana de 1M tokens permite resumir o extraer información de libros, expedientes o bases de código completas en una sola pasada, con el borrador DSpark aceptando el 59 % de tokens en tareas de resumen.
- Asistente conversacional autoalojado con política de contenido propia: para desarrolladores que quieren control total del filtrado y no dependen de las salvaguardas del proveedor, desplegado con llama.cpp u otro runtime compatible.
- Experimentación con cuantización: el archivo sirve como referencia práctica de la técnica GSQ-RCO, con métricas de KL publicadas frente a `llama-quantize` para reproducir y comparar.

## Benchmarks y rendimiento
Calidad de la cuantización medida como divergencia KL media, tasa same-top-1 y ratio de perplejidad frente al modelo tal como se publicó, sobre 64 fragmentos de 512 tokens por dominio, en tres dominios excluidos de toda calibración:

| | WikiText-2 test | Código fuente C++ | Open-Platypus (filas reservadas) |
|---|---|---|---|
| `llama-quantize`, asignación ISTA | 0,0626 · 89,71 % · 1,031 | 0,0256 · 96,61 % · 1,010 | 0,0270 · 95,50 % · 1,005 |
| Este archivo | 0,0411 · 91,91 % · 1,014 | 0,0204 · 96,90 % · 1,010 | 0,0167 · 96,34 % · 0,999 |
| Cambio de KLD media | −34 % | −20 % | −38 % |

Como referencia de escala, el IQ3_S de ISTA sobre el modelo original, medido igual contra el original, da 0,0419, 0,0185 y 0,0130. No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada: el archivo pesa 11,60 GB; con overhead de contexto y caché KV, entre 12 y 14 GB para ventanas moderadas. El contexto de 1M tokens exige mucha más memoria para la caché KV, no cuantificada en los datos disponibles.
- GPU recomendadas: RTX 3090 (24 GB) validada por el autor con decodificación especulativa; RTX 4090 (24 GB) y A100/H100 para despliegues con contexto largo o concurrencia.
- Cabe en GPU de consumo de 24 GB; en 16 GB requiere reducir contexto o usar offload parcial a RAM. El autor lo construyó con una RTX 3090 más una RTX 3070 Ti y 64 GB de RAM.
- Opciones de despliegue: llama.cpp (formato nativo), y por extensión Ollama y otros frontends basados en llama.cpp. vLLM y TGI no están confirmados para este formato en la información disponible.
- Latencia y throughput: con el borrador DSpark Q8_0 en una RTX 3090, 98-126 tokens/s de decodificación, con 55 % de tokens aceptados en código, 36 % en chat y 59 % en resumen.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Este archivo (Inkling-2-Mini-Unbound GSQ-RCO IQ3_S) | 26,07B | 3,4B | 1M | Apache 2.0 | Sin censura, GGUF 11,60 GB, visión vía proyector aparte |
| ISTA-DASLab Inkling-2-Mini-GSQ-RCO-GGUF | 26,4B | 3,4B | 1M | Apache 2.0 | Cuantización del modelo original con rechazos; KLD 0,0419 / 0,0185 / 0,0130 en los mismos dominios |
| nokeepai/Inkling-2-Mini-Unbound (BF16) | 26,07B | 3,4B | 1M | Apache 2.0 | Modelo base sin cuantizar, sin censura; referencia de calidad de este archivo |
| thinkingmachines/Inkling-2-Mini | 26,4B | 3,4B | 1M | no disponible | Modelo original con entrenamiento de rechazo de Thinking Machines Lab |

## Limitaciones y advertencias
- Modelo sin censura: nokeep eliminó la señal de rechazo y no se ha reañadido entrenamiento de seguridad. Responde a peticiones dañinas, peligrosas o ilegales con detalle, y puede generar contenido falso, ofensivo o ilegal en la jurisdicción del usuario.
- El autor lo publica solo para investigación sobre rechazo y edición de modelos, red teaming, evaluación de seguridad, ficción y desarrolladores con política de contenido propia. No debe exponerse al público ni a menores sin moderación, filtrado y control de acceso.
- Responsabilidad legal del despliegue: quien lo ejecuta debe cumplir las leyes aplicables y la Model Acceptable Use Policy de Thinking Machines Lab.
- Solo inglés declarado; no hay soporte multilingüe verificado.
- Riesgo de alucinación no cuantificado en la información disponible; el Prime add-on reduce deliberación, lo que puede aumentar la precipitación en tareas complejas.
- La visión requiere cargar el proyector `mmproj-Inkling-2-Mini-BF16.gguf` de ISTA-DASLab; sin él, el archivo es solo texto.
- La decodificación especulativa necesita el borrador DSpark Q8_0 aparte; sin él, el throughput baja.
- Cuantización a 3,56 bpw: pérdida de calidad medible frente al BF16 (KLD 0,0411 en WikiText-2), aceptable para muchos usos pero no para evaluación de precisión.
- Es una cuantización personal, no una release oficial de Thinking Machines Lab, nokeep ni ISTA; se ofrece "as is", sin garantía, y el autor declina responsabilidad sobre los resultados.

## Enlaces
- [fajardc/Inkling-2-Mini-Unbound-GSQ-RCO-GGUF](https://huggingface.co/fajardc/Inkling-2-Mini-Unbound-GSQ-RCO-GGUF)
- [nokeepai/Inkling-2-Mini-Unbound](https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound)
- [thinkingmachines/Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- [ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF)
- [Model Acceptable Use Policy de Thinking Machines Lab](https://thinkingmachines.ai/model-acceptable-use-policy/)
- [Licencia Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)
- Referencias arXiv citadas en los tags: arXiv:2604.18556 y arXiv:2605.00649 (títulos no disponibles en la información proporcionada).
