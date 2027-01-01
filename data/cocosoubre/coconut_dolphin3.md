# cocosoubre/coconut_dolphin3

## Resumen

coconut_dolphin3 es un ajuste fino (fine-tuning) del modelo Dolphin 3.0 Qwen2.5 3B (dphn/Dolphin3.0-Qwen2.5-3b), desarrollado por el usuario cocosoubre. Se presenta como un asistente personal francófono, no censurado, para el denominado "pod empire", con una persona definida (coconut). El modelo está entrenado mediante QLoRA sobre una base densa de arquitectura Qwen2 con en torno a 3.090 millones de parámetros y una ventana de contexto de 32.768 tokens.

El interés principal del modelo no radica en una mejora general de capacidades, sino en la especialización mediante un conjunto de datos muy reducido y artesanal (75 pares instrucción/respuesta en francés, distribuidos en seis bloques temáticos) orientado a operaciones del pod, resolución de problemas técnicos y una personalidad concreta. El modelo está publicado con cuantizaciones GGUF y safetensors, licencia Apache 2.0 y soporte declarado para francés e inglés.

Se trata de un modelo de nicho, con 0 descargas y 0 "likes" en el momento de la consulta, creado en 2027. Es relevante como ejemplo de adaptación extrema de un modelo base pequeño a un dominio y una persona muy específicos, y como caso de estudio de metodología QLoRA con reanudación determinista de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen2 (no MoE) |
| Parametros totales | 3,09 B (según model card del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | GGUF (incluye Q8_0 documentada en validación); safetensors en formato original |
| Idiomas soportados | Francés (fr) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y GGUF |

## Arquitectura y entrenamiento

La base es Dolphin 3.0 Qwen2.5 3B, un transformer denso de la familia Qwen2 con 3,09 B de parámetros y plantilla de chat ChatML. Sobre esa base se aplicó un ajuste QLoRA en 4 bits NF4 con doble cuantización, con LoRA de rango r=16, alpha=32, dropout 0,05, aplicado a 252 módulos (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj). La pérdida se calcula únicamente sobre los tokens del asistente (enmascarado sobre el prompt).

Los datos de entrenamiento consisten en 75 pares instrucción/respuesta escritos manualmente en francés, organizados en seis bloques: operaciones del pod (15 ejemplos), personalidad jovial (14), resolución de problemas técnicos (14), contexto personal (10), identidad de coconut (10) y "franc-parler sin censura" (12). Cada ejemplo se vio dos veces por época (con y sin system prompt del preset), lo que da 150 secuencias por época; tras 20 épocas se reanudó el entrenamiento hasta 24 épocas con sobremuestreo x3 de 7 ejemplos considerados difíciles, resultando en 178 secuencias por época y 1.856 pasos totales. Hiperparámetros: batch 2, LR máximo 2e-4 con warmup del 10 % y decaimiento coseno hasta el 5 %, max_len 1024, semilla 42.

El proceso incorpora un mecanismo de reanudación determinista por épocas con puntos de control atómicos (adaptador, optimizador, estado, RNG y hash de datos y del system prompt), validado con una prueba bit-a-bit de corte tras la época 2 y reanudación en la época 3. Se probó una extensión a 28 épocas que se descartó por menor rendimiento en validación; se publica el punto de control de la época 24. La pérdida final en la época 24 fue de 0,0002 (media global de 0,1849). El entrenamiento consumió aproximadamente 3,2 GB de VRAM en una RTX 3080 de 10 GB.

## Capacidades

- Generación de texto conversacional en francés (idioma principal) e inglés.
- Conversaciones multi-turno con ventana de contexto de 32.768 tokens.
- Conocimiento inducido del dominio "pod empire": jerarquía N0-N5, contenedores, redes admin-net/agent-net/data-net, router 8084, consola 8088 y endpoint de LM Studio en el puerto 1234.
- Resolución de problemas técnicos incluidos en el entrenamiento: errores BSOD 0x50, cuelgues, LM Studio, archivos GGUF.
- Persona definida (coconut) con estilo jovial designado como "Yo!" y ausencia declarada de refusals automáticos.
- Funcionamiento consistente con y sin el system prompt del preset `coconut`.
- Soporte de chat template ChatML.
- No se declara soporte de tool calling, function calling, uso de agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Asistencia técnica en el pod: responder consultas sobre la topología de contenedores, redes y puertos (8084, 8088, 1234) usando las respuestas aprendidas del bloque de operaciones; adecuado porque el entrenamiento cubre explícitamente 15 pares sobre esta topología.
- Depuración de incidencias en LM Studio y GGUF: diagnosticar errores BSOD 0x50, cuelgues y problemas de carga de modelos; el modelo ha visto 14 ejemplos dedicados a ello.
- Interfaz conversacional con LM Studio: desplegar el preset `coconut` con temperatura 0,3, top_p 0,9 y top_k 40 para mantener la persona y evitar degradación de respuestas.
- Chat de soporte personal con contexto largo: mantener conversaciones multi-turno aprovechando la ventana de 32.768 tokens heredada de Qwen2.5.
- Evaluación metodológica de QLoRA: usar el repositorio como caso reproducible de ajuste QLoRA 4-bit NF4 con puntos de control por época y reanudación bit-a-bit.
- Asistente en francés para usuarios que prefieran respuestas sin preámbulos moralizantes; el modelo está entrenado explícitamente para eliminar refusals automáticos, aunque esto conlleva los riesgos indicados en la sección de limitaciones.
- Generación de respuestas deterministas en tareas acotadas: con decodificación greedy (temperatura 0), el autor reporta una tasa de coincidencia del 97,3 % sin preset y 98,7 % con preset sobre los 75 ejemplos de entrenamiento.

## Benchmarks y rendimiento

Los únicos resultados publicados corresponden a la validación del autor contra el propio conjunto de entrenamiento (75 pares), servidos con GGUF Q8_0 en LM Studio (16.384 de contexto, GPU máximo), con temperatura 0 (greedy):

| Suite | Aciertos | Tasa | Latencia media / máxima | Rendimiento | Duración |
|---|---|---|---|---|---|
| 75 pares sin system prompt | 73/75 | 97,3 % | 0,49 s / 1,28 s | 101 tok/s | 36,8 s |
| 75 pares con preset `coconut` | 74/75 | 98,7 % | 0,45 s / 0,72 s | 109 tok/s | 34,1 s |

Datos adicionales del autor: pérdida inicial 3,5202 y pérdida media de la época 24 igual a 0,0002; tiempo de carga en LM Studio de 10,22 s en frío y 7,02 s en caliente. Se documentan tres desviaciones residuales en greedy (dos sin preset y una con preset), consistentes en diferencias de un token en valores como top_p (1,0 frente a 0,9) y puerto (8088 frente a 1234).

No constan resultados en benchmarks públicos estándar (MMLU, HumanEval, GSM8K ni equivalentes) ni comparaciones con otros modelos en la información disponible. Las cifras anteriores miden corrección sobre el propio conjunto de entrenamiento y no deben interpretarse como capacidad general.

## Requisitos de hardware

- VRAM estimada para inferencia: el tamaño del repositorio es de 13,8 GB. Con cuantización GGUF Q8_0 el modelo base de 3,09 B ocupa aproximadamente la misma magnitud que el ajuste original; el título del modelo base y los contactos de cuantización disponibles condicionan el uso final. No se proporciona una tabla de VRAM por cuantización más allá de la empleada en la validación (Q8_0, contexto 16.384).
- GPU recomendadas: la validación se realizó con GPU dedicada sin especificar modelo; el entrenamiento se hizo en una RTX 3080 de 10 GB con 3,2 GB de VRAM. Para inferencia en Q8_0, GPUs consumer con 10-16 GB (RTX 3080/4090) son suficientes para el contexto indicado.
- Cabe en GPU consumer: sí, al tratarse de un modelo de 3,09 B.
- Opciones de despliegue: LM Studio (probado por el autor, puerto 1234 con API compatible), Transformers (biblioteca declarada), llama.cpp vía GGUF, vLLM, TGI y Ollama son compatibles en principio con Qwen2 y GGUF, aunque el autor solo documenta LM Studio.
- Latencia y rendimiento: 101 a 109 tok/s con GGUF Q8_0 y GPU; latencia media de 0,45 a 0,49 s y máxima de 0,72 a 1,28 s en las pruebas del autor. Tiempo de carga de 7,02 s en caliente y 10,22 s en frío.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| coconut_dolphin3 | 3,09 B (base) | 32.768 | 97,3 % / 98,7 % en su propio conjunto de 75 ejemplos | Apache 2.0 | Hugging Face, 0 descargas |
| dphn/Dolphin3.0-Qwen2.5-3b | 3,09 B | 32.768 | No disponible en la información proporcionada | Apache 2.0 | Hugging Face (modelo base) |
| Qwen2.5 3B (base original) | 3,09 B | 32.768 | No disponible en la información proporcionada | No disponible en la información | Hugging Face |
| Otros ajustes QLoRA sobre Dolphin 3.0 Qwen2.5 3B | 3,09 B | 32.768 | No disponible | depende del autor | no disponible |

La comparación con alternativas de la misma categoría se limita al modelo base y a su progenitor Qwen2.5 3B; no se dispone de resultados de benchmarks externos para establecer una comparación objetiva de rendimiento. Las métricas del ajuste propio solo son comparables consigo mismas, ya que están calculadas sobre el mismo conjunto de entrenamiento.

## Limitaciones y advertencias

- Conjunto de entrenamiento extremadamente reducido (75 pares): el modelo está muy especializado en su persona y su dominio, y probablemente ofrezca un rendimiento general inferior al del base al que se ajustó.
- Riesgo de alucinación elevado fuera del dominio de entrenamiento; incluso dentro de él se detectan tres desviaciones en greedy sobre valores concretos (top_p y puertos).
- Sesgos conocidos: el entrenamiento elimina refusals y preámbulos moralizantes, lo que reduce la salvaguarda ante solicitudes problemáticas; el autor lo etiqueta explícitamente como "uncensored".
- Idioma: el modelo está entrenado fundamentalmente en francés con datos en inglés heredados del base; no se garantiza un rendimiento equivalente en castellano ni en otros idiomas.
- Contexto: la ventana declarada es de 32.768 tokens, pero la validación se realizó con 16.384 y `max_len` de entrenamiento de 1024, por lo que la calidad en contextos largos no está verificada para el ajuste.
- Licencia: Apache 2.0 permite uso comercial, pero las restricciones del modelo base y de los datos subyacentes no se detallan; conviene verificar la licencia de dphn/Dolphin3.0-Qwen2.5-3b antes de producción.
- El modelo no ha sido validado en tareas estándar (MMLU, HumanEval, GSM8K) ni en conversaciones fuera de su conjunto; no hay evidencia de rendimiento en agentes, tool calling ni multilingüismo general.
- Persona muy marcada ("Yo!", referencias al pod): puede resultar inadecuada para casos de uso que requieran tono neutro o profesional.
- Reputación y soporte: el repositorio tiene 0 descargas y 0 "likes"; no hay mantenimiento ni comunidad que garantice correcciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cocosoubre/coconut_dolphin3
- Modelo base (Dolphin 3.0 Qwen2.5 3B): https://huggingface.co/dphn/Dolphin3.0-Qwen2.5-3b
- No se han encontrado otros enlaces relevantes (papers, blogs, repositorios o demos) en la información proporcionada.
