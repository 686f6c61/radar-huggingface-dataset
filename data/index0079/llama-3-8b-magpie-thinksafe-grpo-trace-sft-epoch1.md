# index0079/Llama-3-8B-Magpie-ThinkSafe-GRPO-Trace-SFT-Epoch1

## Resumen

Llama-3-8B-Magpie-ThinkSafe-GRPO-Trace-SFT-Epoch1 es un checkpoint de investigacion derivado de Magpie-Align/Llama-3-8B-Magpie-Align-v0.1, que a su vez parte de Meta Llama 3 8B. Lo publica el usuario index0079 en Hugging Face el 29 de diciembre de 2026. Su objetivo es el alineamiento de seguridad mediante aprendizaje supervisado (SFT) sobre respuestas que obtuvieron recompensa positiva en rollouts historicos de GRPO dentro del proyecto ThinkSafe.

La arquitectura es la de Llama 3 8B, un transformer decoder-only de 8.030.261.248 parametros con formato safetensors y ventana de contexto de 8.192 tokens (la especificacion base de Llama 3). El entrenamiento cubre los 26.545 pares de peticion-respuesta del dataset ThinkSafe por epoca, en BF16, con AdamW, tasa de aprendizaje maxima de 1e-5, programacion coseno de tres epocas, tamano de lote 16 y semilla 42. El checkpoint publicado corresponde al paso de optimizador 1.660 de una ejecucion total de 4.980 pasos, es decir, un estado intermedio de la primera epoca.

Es relevante ahora porque documenta un flujo concreto de alineamiento con preferencias (rollouts GRPO, seleccion de trazas positivas, destilacion supervisada) y porque el autor verifica reproducibilidad mediante digests SHA-256 de shards, tokenizer y configuracion. Solo tiene 0 descargas y 0 likes, y la model card advierte de que es un artefacto de investigacion no evaluado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3 8B); el autor no detalla innovaciones adicionales |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha (heredada de la base Llama 3 8B) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; cuantizaciones no verificadas) |
| Idiomas soportados | no disponible |
| Licencia | llama3 (Meta Llama 3 Community License) |
| Formato de pesos | safetensors (4 shards; repo de 16,1 GB) |
| Modelo base | Magpie-Align/Llama-3-8B-Magpie-Align-v0.1 |
| Libreria | transformers |
| Pipeline | text-generation |
| Dataset de entrenamiento | Sangsang/ThinkSafe (26.545 pares por epoca) |
| Paso de optimizador | 1.660 de 4.980 |
| Precisión de entrenamiento | BF16 |
| Optimizador y LR | AdamW, LR maximo 1e-5, coseno a 3 epocas |
| Batch size / semilla | 16 / 42 |
| Reproducibilidad | SHA-256 de 4 shards, tokenizer, indice y configuracion coincidentes con el manifiesto original |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura Llama 3 8B sin modificaciones estructurales y aplica un ajuste completo de todos los parametros. La peculiaridad metodologica esta en el origen de los datos: en lugar de usar pares de preferencia o feedback humano directo, se parte de rollouts historicos de GRPO (Group Relative Policy Optimization) ejecutados sobre ThinkSafe, se seleccionan las trazas con recompensa positiva y se utilizan como objetivos en una fase de aprendizaje supervisado. Las dos fases (RL y SFT) comparten el mismo orden de peticiones, de modo que las comparaciones entre ellas son controladas.

Cada respuesta del asistente, incluido el token de fin de turno, contribuye con un peso igual a una perdida media calculada por el modelo. El checkpoint termina en el paso 1.660 de 4.980, por lo que es un estado intermedio de la primera epoca, no el resultado final de la ejecucion. NO hay datos publicados sobre el volumen total de tokens de entrenamiento, la composicion tematica del dataset ThinkSafe, ni sobre etapas posteriores de DPO, RLHF o RL adicionales en este checkpoint. El autor no documenta innovaciones como decodificacion especulativa o atencion lineal; la model card no menciona etiquetas think ni modos de razonamiento explicito.

## Capacidades

- Generacion de texto conversacional en formato chat; la model card pide usar la plantilla de chat del tokenizer y detener la generacion en el token de fin de turno o de fin de texto.
- Alineamiento orientado a seguridad: el entrenamiento se dirige a respuestas ante peticiones potencialmente sensibles, derivadas de rollouts recompensados positivamente en ThinkSafe.
- Instrucciones generales de asistente, heredadas de Magpie-Align/Llama-3-8B-Magpie-Align-v0.1 (modelo de alineamiento construido con datos sinteticos Magpie).
- Razonamiento de un paso y respuestas cortas: no hay evidencia de un modo de razonamiento explicito ni de etiquetas think en la documentacion.
- No hay soporte documentado de tool calling, function calling, agentes, vision, audio ni multi-step reasoning con uso de herramientas.
- Capacidades multilingues: no disponibles como dato; el modelo base Llama 3 suele cubrir varios idiomas, pero esta ficha no lo verifica.

## Casos de uso

- Investigacion en alineamiento de seguridad: el checkpoint sirve como punto de partida o control para estudiar si la destilacion de trazas GRPO positivas por SFT reproduce los comportamientos seguros de la politica original, comparando con los rollouts de GRPO del mismo orden de peticiones.
- Auditoria de peticiones sensibles: integrar el modelo en un banco de pruebas que alimente peticiones de ThinkSafe y mida la tasa de respuestas dañinas, rechazos y falsos rechazos frente a la politica base.
- Comparativa de pipelines de preferencia: usar este checkpoint (SFT sobre trazas positivas) frente al checkpoint final de GRPO sobre el mismo dataset para decidir que método conviene exportar a produccion interna.
- Filtrado de datos sinteticos: emplear el modelo como anotador o generador de respuestas candidatas en la construccion de datasets de seguridad, con revision humana obligatoria.
- Destilacion de comportamiento seguro hacia modelos mas pequeños: por sus 8.030 millones de parametros y sus pesos en BF16, se puede cuantizar y usar como profesor para generar respuestas etiquetadas en un corpus propio.
- Evaluacion de protocolos de inferencia: comprobar con plantilla de chat y parada en fin de turno/interior de texto como se comporta un modelo de seguridad bajo cuantizacion, tal como advierte la model card ("evaluarlo tras cuantizacion o entrenamiento adicional").
- No se recomienda como asistente de cara al publico en un servicio desplegado: 0 descargas, 0 likes, sin benchmarks y con advertencia explicita de posibles respuestas inseguras o inexactas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Peso de los parametros: 8.030.261.248 x 2 bytes = aproximadamente 16,06 GB en BF16, coherente con el repo de 16,1 GB.
- VRAM estimada para inferencia: unos 16-17 GB en BF16 para pesos mas cache KV, y VRAM adicional para activaciones segun el lote y la longitud de secuencia.
- Cuantizacion recomendada si se busca desplegar con menos memoria: 8 bits (unos 8-9 GB) o 4 bits (unos 4,5-5,5 GB); el autor no publica cuantizaciones verificadas ni datos de calidad de inferencia.
- GPUs recomendadas: A100 40 GB/80 GB para ejecucion en BF16 con lotes medios; H100 para mayor throughput; RTX 4090 24 GB para BF16 con lote contenido.
- GPUs de consumo: cabe en una RTX 4090 en BF16 con aprox. 16 GB de pesos y margen reducido; con cuantizacion 4/8 bits y herramientas tipo llama.cpp, Ollama o LM Studio cabria en GPUs de 12-24 GB (el autor no lo verifica).
- Opciones de despliegue: transformers con device_map="auto" (documentado), text-generation-inference (el repo tiene la etiqueta endpoints_compatible), vLLM si se convierte a su formato, llama.cpp/Ollama si se obtiene o genera una conversion GGUF (no publicada por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fin / alineamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| index0079/Llama-3-8B-Magpie-ThinkSafe-GRPO-Trace-SFT-Epoch1 | 8.030.261.248 | no disponible en la ficha | SFT sobre trazas GRPO positivas de ThinkSafe; paso 1.660/4.980 | llama3 | Hub, 0 descargas |
| Magpie-Align/Llama-3-8B-Magpie-Align-v0.1 | 8B aprox. (base declarada) | no disponible | Alineamiento con datos sinteticos Magpie | llama3 | Hub (modelo base) |
| Meta Llama 3 8B Instruct | 8B | 8.192 | Mezcla de SFT y preferencias de Meta | llama3 | Hub / distribucion oficial |
| Checkpoint final GRPO de ThinkSafe (misma ejecucion de 4.980 pasos) | 8B | no disponible | RL GRPO | llama3 | No disponible en la informacion proporcionada |

Nota: los datos de contexto de la base se refieren a la especificacion publica de Llama 3 8B; esta ficha no verifica que el checkpoint heredado conserve la misma ventana sin cambios. No hay comparativas de calidad publicadas para este checkpoint.

## Limitaciones y advertencias

- Es un checkpoint de investigacion intermedio (paso 1.660 de 4.980): no representa el resultado final de la ejecucion de tres epocas.
- La model card advierte explicitamente de que puede producir respuestas inseguras o inexactas y de que puede rechazar peticiones benignas (falsos rechazos).
- Recomienda evaluar cuidadosamente el modelo para el uso previsto, especialmente tras cuantizacion o entrenamiento adicional.
- Riesgo de alucinacion no cuantificado: no hay evaluaciones ni benchmarks publicados en la informacion disponible.
- Idiomas soportados no disponibles; el comportamiento multilingue no esta documentado.
- No consta soporte de mensajes de herramienta, agentes, vision ni audio; no asumir capacidad conversacional avanzada sin probarlo.
- Datos de entrenamiento, estado del optimizador y registros de evaluacion no se incluyen en el repositorio.
- Licencia llama3: uso y redistribucion sujetos a la Meta Llama 3 Community License, la attribution notice y la Acceptable Use Policy, con las restricciones comerciales y de uso que fije Meta.
- Huella de uso nula (0 descargas, 0 likes) y actualizacion de ficha reciente (29-12-2026): no hay terceros que hayan validado el checkpoint.
- Los pesos no se han convertido a GGUF ni a otros formatos de cuantizacion; cualquier despliegue con llama.cpp u Ollama requiere comunización propia y reevaluacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/index0079/Llama-3-8B-Magpie-ThinkSafe-GRPO-Trace-SFT-Epoch1
- Modelo base: https://huggingface.co/Magpie-Align/Llama-3-8B-Magpie-Align-v0.1
- Revision concreta del modelo base citada en la model card: https://huggingface.co/Magpie-Align/Llama-3-8B-Magpie-Align-v0.1/tree/f5f3f0151b3841898b82ebd2138b5bf2f86e8ac3
- Dataset ThinkSafe: https://huggingface.co/datasets/Sangsang/ThinkSafe
- Ficheros de licencia y politica de uso referenciados en el repo: LICENSE, Notice.txt, USE_POLICY.md (rutas relativas en la raiz del repositorio del modelo)
