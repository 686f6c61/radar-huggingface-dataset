# ciselor59/Olala-v1.0-mini-7A1B-Q5_K_M-v4-LM-Studio-GGUF

## Resumen

Olala v1.0 mini 7A1B es un modelo de lenguaje conversacional desarrollado por OVHai LLM (OVHcloud), distribuido bajo licencia Apache 2.0. Esta ficha concreta corresponde a una re-cuantización en formato GGUF con cuantización Q5_K_M, publicada por el usuario ciselor59, que mantiene los pesos originales de OVHcloud byte a byte e introduce únicamente una plantilla de chat modificada (v4) para reducir la verbosidad y los bucles de repetición.

El modelo base cuenta con 6.775.272.608 parámetros totales (aproximadamente 6,8 mil millones), lo que lo sitúa en la categoría de modelos compactos aptos para ejecución en CPU y GPU de consumo. La nomenclatura "7A1B" sugiere una arquitectura con aproximadamente 7 mil millones de parámetros totales y 1 mil millones activos, aunque la información disponible no confirma explícitamente que se trate de un modelo MoE.

La relevancia de esta publicación radica en dos factores: por un lado, la cuantización Q5_K_M reduce el tamaño del archivo a 5,99 GB manteniendo una fidelidad del 92,2 % respecto al modelo bf16 de referencia; por otro, requiere un fork específico de llama.cpp mantenido por OVHai-LLM, ya que la arquitectura `olala` no es compatible con llama.cpp estándar, LM Studio ni Ollama en su versión actual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (denominada `olala`; no se confirma transformer ni MoE) |
| Parametros totales | 6.775.272.608 (~6,8 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K_M (esta publicacion); el autor base ofrece q5_k_m, q6_k, q8_0 y bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de la etiqueta `olala` que identifica su tipo en el fork de llama.cpp de OVHai-LLM. El nombre "7A1B" sugiere una configuración de mezcla de expertos con aproximadamente 7 mil millones de parámetros totales y 1 mil millones activos, pero no se confirma en la documentación consultada. Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacable de esta publicación concreta es la plantilla de chat v4 de Ciselor, que modifica únicamente los metadatos del GGUF (no los pesos). Introduce un esfuerzo de razonamiento por defecto en `low` en lugar de `medium`, y una línea de sistema que identifica al modelo como desarrollado por OVHai LLM. Según las mediciones del autor, esta plantilla reduce un 24 % el número de tokens generados (17.513 frente a 23.196) y un 24 % el tiempo total de respuesta, manteniendo el mismo número de aciertos (35 de 40) que la plantilla original. La cuantización Q5_K_M presenta una perplejidad de 13,91 ± 0,63 en wikitext-2 y una divergencia KL de 0,0218 ± 0,0010 respecto al bf16.

## Capacidades

- Generación de texto conversacional multi-turno, orientada a diálogo.
- Razonamiento con esfuerzo configurable: el cliente puede solicitar `low`, `medium` o `high` mediante `--chat-template-kwargs`. El valor `none` provocó bucles en las pruebas del autor.
- Capacidad de seguir instrucciones y responder preguntas de conocimiento general (35 aciertos de 40 en el benchmark del autor).
- Ejecución en CPU verificada con el fork de llama.cpp de OVHai-LLM.
- Compatibilidad con endpoints a través de `llama-server` del fork mencionado.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni multilingüismo explícito en la información disponible.

## Casos de uso

- Asistente conversacional local en CPU: el modelo puede ejecutarse en un portátil con un Intel i7-9750H a 22,34 tokens/s con Q5_K_M, lo que lo hace adecuado para prototipos de chat sin GPU.
- Despliegue en entornos con restricciones de hardware: al caber en 5,99 GB y funcionar en CPU, es viable en máquinas sin GPU dedicada o en servidores de gama baja.
- Evaluación de plantillas de chat: investigadores pueden comparar el comportamiento del modelo con distintas plantillas (v4 frente a la original) usando el conjunto de 40 preguntas publicado en `benchmark_v4_questions.json`.
- Generación de texto con control de verbosidad: la plantilla v4 reduce un 24 % los tokens generados, útil en aplicaciones donde el coste por token o la latencia importan.
- Integración en LM Studio u Ollama mediante el Ciselor Adapter: usuarios de escritorio pueden desplegar el modelo con un instalador que gestiona la descarga y configuración.
- Experimentación con cuantizaciones: al publicarse también una versión de 3,72 GB (Ciselor 3.7G v4), se puede comparar el equilibrio entre tamaño, fidelidad y velocidad en el mismo hardware.

## Benchmarks y rendimiento

| Configuracion | Aciertos (de 40) | Fallos | Bucles de repeticion | Tokens generados | Tiempo (40 preguntas) |
|---|---|---|---|---|---|
| OVHcloud bf16, plantilla original | 34 | 0 | 6 | 27.901 | no disponible |
| OVHcloud Q5_K_M, plantilla original | 35 | 2 | 3 | 23.196 | 24,2 min |
| Q5_K_M v4 (esta publicacion) | 35 | 3 | 2 | 17.513 | 18,4 min |
| Ciselor 3.7G v4 (referencia) | 35 | 2 | 3 | 16.296 | 17,3 min |

| Metrica de fidelidad | Q5_K_M v4 | Ciselor 3.7G v4 | bf16 (referencia) |
|---|---|---|---|
| Tamano | 5,99 GB | 3,72 GB | 13,59 GB |
| Perplejidad (wikitext-2) | 13,91 ± 0,63 | 14,29 ± 0,65 | 13,79 ± 0,62 |
| KLD vs bf16 | 0,0218 ± 0,0010 | 0,0587 ± 0,0037 | — |
| Mismo top-1 que bf16 | 92,2 ± 0,4 % | 88,8 ± 0,5 % | — |
| Velocidad (llama-bench, CPU) | 22,34 ± 0,14 tok/s | 23,26 ± 0,06 tok/s | no disponible |

Mediciones realizadas en CPU (Intel i7-9750H, 6 hilos), temperatura 0, una ejecución por pregunta, máximo 2.000 tokens, con el fork de llama.cpp de OVHai-LLM (commit `55c22dc`). El autor advierte que son indicaciones, no estadísticas.

## Requisitos de hardware

- VRAM estimada: no aplica para ejecución en CPU; para GPU no se proporcionan datos y OVHcloud advierte de posibles NaN en algunos backends GPU con archivos cuantizados.
- GPU recomendadas: no disponible. El autor solo ha probado en CPU.
- Cabe en GPU de consumo: no confirmado; el tamaño de 5,99 GB permitiría en teoría cargarlo en GPUs con 8 GB o más, pero la compatibilidad no está verificada.
- Opciones de despliegue: exclusivamente el fork de llama.cpp de OVHai-LLM (`llama-server`, `llama-cli`, `llama-bench`). LM Studio, Ollama, vLLM y llama.cpp estándar no pueden cargar la arquitectura `olala` directamente; para LM Studio y Ollama se requiere el Ciselor Adapter.
- Latencia y throughput: 22,34 ± 0,14 tokens/s en CPU (Intel i7-9750H, 6 hilos, `llama-bench`, 5 ejecuciones, 128 tokens). Tiempo total de 18,4 min para 40 preguntas (prompt + generación).
- Flags recomendados: `-fa 1 -nr -ctk q8_0 -ctv q8_0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Olala v1.0 mini 7A1B Q5_K_M v4 (esta publicacion) | ~6,8 mil millones | no disponible | Apache 2.0 | GGUF | Requiere fork de llama.cpp de OVHai-LLM |
| Ciselor 3.7G v4 (misma familia) | no disponible (derivado del mismo base) | no disponible | Apache 2.0 | GGUF | 3,72 GB, 4 % mas rapido, 35/40 aciertos |
| OVHcloud Q5_K_M original | ~6,8 mil millones | no disponible | Apache 2.0 | GGUF | Plantilla original, 24 % mas lento en las pruebas del autor |
| OVHcloud bf16 | ~6,8 mil millones | no disponible | Apache 2.0 | GGUF | 13,59 GB, referencia de fidelidad |

No se dispone de datos comparativos con modelos de otras familias (Llama, Mistral, Qwen) en la información proporcionada.

## Limitaciones y advertencias

- La arquitectura `olala` no es compatible con llama.cpp estándar, LM Studio ni Ollama sin el Ciselor Adapter; los botones "Use this model" de Hugging Face no funcionan con este archivo.
- OVHcloud advierte que los archivos cuantizados de Olala pueden producir NaN en algunos backends GPU; el autor solo ha probado en CPU.
- El valor `reasoning_effort: none` provocó bucles de repetición en las pruebas del autor; se desaconseja su uso.
- El modelo presenta bucles de repetición a temperatura 0 incluso en bf16 (6 casos de 40 en la referencia); la plantilla v4 los reduce a 2.
- Se observaron 3 respuestas incorrectas de 40 en el benchmark: un error gramatical en francés ("je vais" en lugar de "j'irai"), la trampa de "cuántos meses tienen 28 días" y un error en `len('bonjour')` (respondió 6 en lugar de 7).
- No se documentan idiomas soportados, sesgos conocidos ni riesgos de alucinación específicos.
- La licencia Apache 2.0 permite uso comercial, pero la obligación de usar un fork específico de llama.cpp puede condicionar el despliegue en producción.
- Las mediciones del benchmark son de una sola ejecución por pregunta y el propio autor las califica de indicativas, no estadísticamente significativas.
- El repositorio tiene 0 likes y 959 descargas en el momento de la consulta, lo que sugiere validación comunitaria limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ciselor59/Olala-v1.0-mini-7A1B-Q5_K_M-v4-LM-Studio-GGUF
- Modelo base: https://huggingface.co/OVHaiLLM/Olala-v1.0-mini-7A1B
- Ciselor Adapter para LM Studio y Ollama: https://huggingface.co/ciselor59/Ciselor-Adapter-for-LM-Studio
- Descarga del adaptador (zip): https://huggingface.co/ciselor59/Ciselor-Adapter-for-LM-Studio/resolve/main/Ciselor_Adapter.zip
- Version reducida Ciselor 3.7G v4: https://huggingface.co/ciselor59/Olala-v1.0-mini-7A1B-3.7GB-LM-Studio-Ollama.GGUF
- Fork de llama.cpp de OVHai-LLM: https://github.com/OVHai-LLM/llama.cpp
