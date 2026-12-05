# ciselor59/Olala-v1.0-mini-7A1B-Q5_K_M-v4-LM-Studio-GGUF

## Resumen

Olala v1.0 mini 7A1B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por OVHai LLM (OVH LLM SAS), la división de inteligencia artificial de OVHcloud. El modelo cuenta con aproximadamente 6.775 millones de parámetros totales, de los cuales 1.000 millones permanecen activos por token (la nomenclatura 7A1B indica 7B totales y 1B activos), lo que permite un equilibrio entre capacidad y eficiencia computacional. Está diseñado para generación de texto conversacional y dispone de un modo de razonamiento configurable mediante el parámetro `reasoning_effort`.

La ficha que nos ocupa corresponde a una cuantización GGUF de tipo Q5_K_M realizada por OVHcloud y redistribuida por el usuario ciselor59, quien ha modificado únicamente la plantilla de chat almacenada en la cabecera del archivo GGUF. Los pesos son idénticos byte a byte a los de la cuantización oficial de OVHcloud. La modificación de ciselor59 reduce el esfuerzo de razonamiento por defecto a `low` y ajusta la línea de sistema, lo que según sus mediciones produce respuestas un 24 % más cortas y un 24 % más rápidas en CPU, manteniendo 35 respuestas correctas de 40 en su benchmark interno.

Este archivo es relevante porque demuestra un patrón de redistribución con ajuste de plantilla sobre un modelo base poco convencional: la arquitectura `olala` requiere un fork específico de llama.cpp mantenido por OVHcloud, por lo que las herramientas estándar (llama.cpp oficial, Ollama, LM Studio, vLLM) no pueden cargarlo directamente. El autor proporciona un adaptador para LM Studio que automatiza la descarga y el uso del fork necesario.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Mixture of Experts (MoE), arquitectura propietaria `olala` |
| Parámetros totales | 6.775.272.608 (aproximadamente 6,78B) |
| Parámetros activos | 1.000 millones (1B) por token, según nomenclatura 7A1B |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q5_K_M (este archivo); existe una variante de 3.7 GB del mismo autor |
| Idiomas soportados | no disponibles (la model card incluye ejemplos en francés e inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo de 5,99 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE) de tipo sparse, con 6.775 millones de parámetros totales y 1.000 millones activos por token. La arquitectura se denomina `olala` y no es compatible con las implementaciones estándar de llama.cpp: requiere el fork mantenido por OVHcloud en github.com/OVHai-LLM/llama.cpp. El modelo base incluye un mecanismo de razonamiento configurable mediante el parámetro `reasoning_effort`, con niveles `low`, `medium` y `high` (el autor de la cuantización advierte que el nivel `none` provocó bucles en sus pruebas).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card del archivo cuantizado no los detalla y no se ha proporcionado la model card del modelo base. La cuantización Q5_K_M es obra de OVHcloud; ciselor59 solo modificó la plantilla de chat en la cabecera del GGUF (valor por defecto de `reasoning_effort` a `low` y línea de sistema que identifica al modelo como desarrollado por OVHai LLM). Los pesos no se han alterado.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con esfuerzo configurable (`low`, `medium`, `high`) mediante el parámetro `reasoning_effort`; el modo de razonamiento utiliza etiquetas think internamente.
- Respuesta a preguntas de conocimiento general y tareas de lógica sencilla (el benchmark del autor incluye preguntas trampa como cuántos meses tienen 28 días).
- Capacidad multilingüe parcial: los ejemplos de la model card incluyen francés e inglés, aunque no se documenta la lista completa de idiomas.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte explícito de agentes o razonamiento multi-paso más allá del modo de razonamiento integrado.
- No se documentan capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Asistente conversacional en local sobre CPU: el modelo está pensado para ejecutarse con el fork de llama.cpp de OVHcloud en CPU (probado en un Intel i7-9750H a 6 hilos con 22,34 tokens/s), lo que permite desplegar un chatbot privado sin GPU y sin enviar datos a la nube.
- Prototipado de aplicaciones de razonamiento con coste controlado: al ser un MoE con solo 1B de parámetros activos, la inferencia es más barata que la de un modelo denso de 7B, adecuado para iterar sobre prompts y plantillas de razonamiento.
- Evaluación de plantillas de chat y modos de razonamiento: la diferencia medida entre `reasoning_effort` alto y bajo (17.513 frente a 23.196 tokens generados en 40 preguntas) lo convierte en un banco de pruebas para estudiar el compromiso entre profundidad de razonamiento y longitud de respuesta.
- Generación de texto en francés e inglés para tareas de redacción y respuesta a preguntas, dado que los ejemplos de referencia del autor están en esos idiomas.
- Despliegue en entornos con recursos limitados: el archivo Q5_K_M de 5,99 GB cabe en equipos con 8 GB de RAM, y la variante de 3,72 GB del mismo autor reduce aún más el requisito.
- Investigación sobre cuantización y fidelidad: el autor publica métricas de perplejidad y divergencia KL frente al bf16 (KLD 0,0218; 92,2 % de mismo top-1), útiles para estudiar el impacto de Q5_K_M en modelos MoE pequeños.
- Integración en LM Studio mediante el adaptador proporcionado, para usuarios que quieran un cliente de escritorio sin configurar manualmente el fork de llama.cpp.

## Benchmarks y rendimiento

Datos publicados por el autor de la cuantización (ciselor59) sobre su propio benchmark de 40 preguntas, temperatura 0, una ejecución por pregunta, máximo 2.000 tokens, CPU Intel i7-9750H a 6 hilos, fork de llama.cpp de OVHcloud (commit `55c22dc`),flags `-fa 1 -nr -ctk q8_0 -ctv q8_0`:

| Configuración | Correctas | Incorrectas | Bucles de repetición | Tokens generados |
|---|---|---|---|---|
| OVHcloud bf16, plantilla original | 34 | 0 | 6 | 27.901 |
| OVHcloud Q5_K_M, plantilla original | 35 | 2 | 3 | 23.196 |
| Q5_K_M v4 (este archivo) | 35 | 3 | 2 | 17.513 |
| Ciselor 3.7G v4 (comparación) | 35 | 2 | 3 | 16.296 |

Métricas de fidelidad frente al bf16 (wikitext-2 test, 16 chunks de 512 tokens, fork de OVHcloud):

| Archivo | Tamaño | Perplejidad | KLD vs bf16 | Mismo top-1 que bf16 |
|---|---|---|---|---|
| OVHcloud bf16 (referencia) | 13,59 GB | 13,79 ± 0,62 | — | — |
| Q5_K_M v4 (este archivo) | 5,99 GB | 13,91 ± 0,63 | 0,0218 ± 0,0010 | 92,2 ± 0,4 % |
| Ciselor 3.7G v4 | 3,72 GB | 14,29 ± 0,65 | 0,0587 ± 0,0037 | 88,8 ± 0,5 % |

Velocidad medida con `llama-bench` (misma CPU, 6 hilos, 5 ejecuciones, 128 tokens): 22,34 ± 0,14 tokens/s para este archivo, frente a 23,26 ± 0,06 tokens/s para la variante de 3,7 GB. Tiempo total del benchmark de 40 preguntas: 18,4 minutos para este archivo, frente a 24,2 minutos para el Q5_K_M con plantilla original (24 % menos). El autor advierte que son indicaciones de una sola ejecución, no estadísticas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el archivo GGUF ocupa 5,99 GB, por lo que requiere al menos 6-7 GB de memoria libre; con overhead de contexto conviene disponer de 8 GB o más. La variante de 3,72 GB del mismo autor reduce el requisito a unos 4-5 GB.
- GPU recomendadas: no disponibles. OVHcloud advierte que las cuantizaciones de Olala pueden producir NaN en algunos backends de GPU; el autor solo ha probado en CPU.
- Cabe en GPU de consumo: no confirmado. El tamaño permitiría cargarlo en GPUs con 8 GB o más (RTX 3060 Ti, RTX 4060, RTX 3070), pero la advertencia de NaN en GPU hace que no se recomiende sin validación previa.
- Opciones de despliegue: exclusivamente el fork de llama.cpp de OVHcloud (github.com/OVHai-LLM/llama.cpp), con `llama-server` o `llama-cli`. llama.cpp estándar, Ollama, LM Studio y vLLM no pueden cargar la arquitectura `olala`. Para LM Studio existe el adaptador de ciselor59 que automatiza el proceso.
- Latencia y throughput estimados: 22,34 tokens/s en CPU Intel i7-9750H a 6 hilos con `llama-bench`; 18,4 minutos para 40 preguntas de benchmark (prompt + generación) en las mismas condiciones.
- Flags recomendados: `-fa 1` (flash attention) y `-nr` (`--no-repack`, recomendado por OVHcloud en x86).

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Olala v1.0 mini 7A1B Q5_K_M v4 (este) | 6,78B | 1B | no disponible | Apache 2.0 | GGUF | Requiere fork de llama.cpp de OVHcloud; 22,34 tok/s en CPU |
| Olala v1.0 mini 7A1B 3.7G v4 (mismo autor) | 6,78B | 1B | no disponible | Apache 2.0 | GGUF | 3,72 GB, 23,26 tok/s, 35/40 correctas, 88,8 % top-1 |
| Olala v1.0 mini 7A1B bf16 (OVHcloud) | 6,78B | 1B | no disponible | Apache 2.0 | GGUF | 13,59 GB, 34/40 correctas, referencia de fidelidad |

No se dispone de datos de benchmarks estándar ni de comparaciones con modelos de otros fabricantes en la información proporcionada, por lo que no es posible establecer una comparativa de rendimiento frente a alternativas como Mistral 7B o Qwen2.5-7B.

## Limitaciones y advertencias

- Compatibilidad restringida: la arquitectura `olala` solo funciona con el fork de llama.cpp de OVHcloud. Los botones de "Use this model" de Hugging Face (llama.cpp, Ollama, vLLM) no funcionan con este archivo, y LM Studio no puede abrirlo directamente sin el adaptador del autor.
- Riesgo de NaN en GPU: OVHcloud advierte que las cuantizaciones de Olala pueden producir NaN en algunos backends de GPU; el autor solo ha validado en CPU.
- Bucles de repetición: el modelo puede repetirse hasta el límite de tokens a temperatura 0; se observaron 2 bucles en 40 preguntas con esta plantilla (6 con bf16). El nivel `reasoning_effort: none` provocó bucles adicionales en las pruebas del autor.
- Alucinación y errores factuales: en el benchmark del autor falló la pregunta trampa sobre los meses con 28 días y respondió incorrectamente `len('bonjour')` como 6 en lugar de 7 (error atribuido al razonamiento más corto de la plantilla v4).
- Idiomas: no se documenta la lista completa de idiomas soportados; los ejemplos disponibles son en francés e inglés, sin garantías para el castellano.
- Contexto: no se dispone de la longitud de contexto del modelo, lo que impide evaluar su idoneidad para tareas de contexto largo.
- Licencia: Apache 2.0 permite uso comercial, pero debe conservarse el NOTICE original de OVHcloud y citarse el modelo base según su model card. La modificación de ciselor59 se limita a la plantilla de chat.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Reproducibilidad: el benchmark del autor es de una sola ejecución por pregunta y con 40 preguntas, por lo que sus cifras son indicativas, no estadísticamente significativas.

## Enlaces

- Repositorio Hugging Face de este archivo: https://huggingface.co/ciselor59/Olala-v1.0-mini-7A1B-Q5_K_M-v4-LM-Studio-GGUF
- Modelo base: https://huggingface.co/OVHaiLLM/Olala-v1.0-mini-7A1B
- Variante de 3,7 GB del mismo autor: https://huggingface.co/ciselor59/Olala-v1.0-mini-7A1B-3.7GB-LM-Studio-GGUF
- Adaptador para LM Studio: https://huggingface.co/ciselor59/Ciselor-Adapter-for-LM-Studio
- Descarga del adaptador: https://huggingface.co/ciselor59/Ciselor-Adapter-for-LM-Studio/resolve/main/Ciselor_Adapter.zip
- Fork de llama.cpp de OVHcloud: https://github.com/OVHai-LLM/llama.cpp
