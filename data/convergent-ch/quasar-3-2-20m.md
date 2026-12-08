# Convergent-ch/Quasar-3.2-20M

## Resumen

Quasar 3.2-20M es un modelo de lenguaje conversacional en inglés de 20,4 millones de parámetros desarrollado por Convergent-ch. Se trata de un fine-tune de Tavik-1.3, el modelo base de 20M de parámetros entrenado desde cero por el mismo autor, y constituye la variante reducida de la familia Quasar 3.2. Su interés radica en su extrema ligereza: el archivo GGUF en F16 ocupa 41,1 MB, lo que permite ejecutarlo en dispositivos de muy bajos recursos como una Raspberry Pi.

El modelo emplea una arquitectura decoder de estilo Llama con 9 capas, tamaño oculto de 384, 6 cabezas de atención y 6 cabezas KV, activación SwiGLU de 1152 y RoPE. La ventana de contexto es de 1.024 tokens y el vocabulario de 8.192 tokens, reutilizando el tokenizador de Tavik-1.3. Se distribuye bajo licencia Apache 2.0 en formatos safetensors (bf16) y GGUF.

La relevancia de este lanzamiento es acotada pero clara: demuestra que es posible realizar un ajuste conversacional completo sobre un modelo de 20M de parámetros con resultados comparables a su base, mejorando la identidad propia y reduciendo los bucles de repetición, aunque a costa de perder capacidad en matemáticas y seguimiento de instrucciones. No está pensado para uso en producción ni para tareas críticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama: 9 capas, hidden size 384, 6 cabezas / 6 cabezas KV, SwiGLU 1152, RoPE |
| Parametros totales | 20.405.376 (embeddings de entrada y salida atados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | F16 (GGUF); pesos safetensors en bf16 |
| Idiomas soportados | Inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), GGUF (F16, 41,1 MB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder de estilo Llama con 9 capas, dimensión oculta de 384, 6 cabezas de atención y 6 cabezas KV (atención multi-cabeza sin GQA), feed-forward SwiGLU de 1152 y embeddings posicionales rotatorios (RoPE). Los embeddings de entrada y salida están atados, lo que reduce el recuento total a 20.405.376 parámetros. El vocabulario es de 8.192 tokens, idéntico al de Tavik-1.3, y la ventana de contexto máxima es de 1.024 tokens.

El entrenamiento parte de Tavik-1.3 como punto de inicialización. Los datos de chat de Quasar 3.2 (conversaciones, instrucciones, matemáticas paso a paso, código y ejemplos de búsqueda web usados para Quasar 3.2 Max de 800M) se decodificaron a texto y se re-tokenizaron con el tokenizador propio de este modelo. Los chats de identidad se reescribieron con el nombre, tamaño y capacidades del modelo. Se actualizaron todos los pesos, con la pérdida calculada únicamente sobre las respuestas del modelo. Para este tamaño, la mezcla se limitó a conversaciones y explicaciones cortas. El ajuste conversacional constó de 1.922 pasos, 50,0 millones de tokens y secuencias de 1.024 tokens, con una pérdida de validación que bajó de 1,625 a 0,996.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat propia.
- Conversación multi-turno dentro de una ventana de 1.024 tokens.
- Identidad propia correcta: el modelo reconoce su nombre y características (6/6 en las comprobaciones de identidad del test del autor).
- Explicaciones cortas y respuestas de conocimiento básico (8/36 en las comprobaciones de conocimiento del test del autor).
- Redacción y edición de texto sencillo (9/15 en las comprobaciones de edición del test del autor).
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso documentadas.
- No dispone de modo de pensamiento, visión ni audio.
- Multilingüismo limitado al inglés.

## Casos de uso

- Experimentación educativa sobre ajuste fino: sirve para estudiar cómo un fine-tune conversacional sobre un modelo de 20M altera el comportamiento (identidad, bucles, pérdida de capacidades) con un coste computacional mínimo.
- Prototipado de chatbots en dispositivos embebidos: el GGUF de 41,1 MB permite desplegar un chat básico en una Raspberry Pi o en hardware con pocos cientos de MB de RAM, útil para demos de concepto.
- Pruebas de pipelines de inferencia: al ser tan pequeño, es adecuado para validar integraciones con Ollama, llama.cpp o transformers antes de pasar a modelos mayores.
- Generación de respuestas cortas en entornos con restricciones de memoria: con una media de 106 palabras por respuesta en el test del autor, encaja en escenarios donde se esperan salidas breves.
- Investigación sobre repetición y degeneración en modelos pequeños: los 39 de 180 respuestas con bucles documentados lo convierten en un caso de estudio para técnicas de penalización de repetición.
- Base para fine-tunes específicos de dominio muy acotado: su licencia Apache 2.0 y su tamaño permiten reentrenarlo por completo con presupuestos mínimos.

## Benchmarks y rendimiento

Resultados del test de chat propio de Convergent (60 prompts escritos a mano, cada uno respondido tres veces con semillas 7, 1 y 2; 37 prompts con comprobación automática, 111 comprobaciones en total). Un bucle se define como una secuencia de 6 palabras que aparece al menos tres veces en una misma respuesta.

| Metrica | Tavik-1.3 | Quasar 3.2-20M |
|---|---:|---:|
| Comprobaciones superadas (de 111) | 37 | 35 |
| Respuestas con bucles (de 180) | 44 | 39 |
| Conocimiento | 8/36 | 8/36 |
| Problemas de palabras | 11/24 | 9/24 |
| Instrucciones | 5/30 | 3/30 |
| Edición | 10/15 | 9/15 |
| Identidad | 3/6 | 6/6 |
| Media de palabras por respuesta | 138 | 106 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bf16 (20,4M de parámetros); el GGUF F16 ocupa 41,1 MB, por lo que cabe en cualquier GPU con al menos unos pocos cientos de MB libres.
- GPU recomendadas: cualquier GPU moderna, incluida una GTX 1050 o superior; también funciona en CPU sin problema.
- Cabe en GPU de consumo: sí, en todas las GPU de consumo actuales e incluso en iGPU y en placas como Raspberry Pi.
- Opciones de despliegue: Ollama (el autor proporciona un Modelfile con plantilla de chat, temperature 0.3, top_k 40, repeat_penalty 1.0 y num_ctx 1024), llama.cpp mediante el GGUF, transformers con AutoModelForCausalLM, y text-generation-inference (etiqueta endpoints_compatible en el repo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---:|---:|---|---|---|
| Quasar 3.2-20M | 20,4M | 1.024 | Inglés | Apache 2.0 | Fine-tune de Tavik-1.3; 35/111 comprobaciones, 39/180 bucles |
| Tavik-1.3 | 20M | 1.024 | Inglés | Apache 2.0 (según repo base) | Modelo base; 37/111 comprobaciones, 44/180 bucles, identidad 3/6 |
| Quasar 3.2 Max | 800M | No disponible | Inglés | Apache 2.0 | Variante mayor de la misma familia; datos de entrenamiento compartidos |

No se dispone de datos de benchmarks estándar para establecer comparaciones con modelos de otras familias de tamaño similar.

## Limitaciones y advertencias

- Resultado mixto: mejora en identidad (6/6 frente a 3/6) y reduce bucles (39/180 frente a 44/180), pero empeora en problemas de palabras (9/24 frente a 11/24) e instrucciones (3/30 frente a 5/30). Si se necesita la capacidad matemática de Tavik-1.3, conviene usar Tavik-1.3.
- Tamaño mal conocido: al preguntarle cuántos parámetros tiene, a veces responde "800 millones"; en realidad tiene unos 20 millones.
- Conocimiento muy limitado: solo supera 8 de 36 comprobaciones de conocimiento e inventa hechos con frecuencia.
- Bucles: 39 de 180 respuestas del test se repiten.
- Solo inglés: no soporta otros idiomas de forma fiable.
- Advertencia explícita del autor: no usarlo para nada importante.
- Licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento provienen de la mezcla de chat de Quasar 3.2, cuyas fuentes se listan en la model card de Quasar 3.2 Max y se usan bajo sus propias licencias; conviene revisarlas antes de un uso comercial.
- Ventana de contexto de solo 1.024 tokens, insuficiente para documentos largos o conversaciones extensas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Convergent-ch/Quasar-3.2-20M
- Modelo base Tavik-1.3: https://huggingface.co/Convergent-ch/Tavik-1.3
- Model card de Quasar 3.2 Max (fuentes de datos): https://huggingface.co/Convergent-ch/Quasar-3.2-Max-800M
