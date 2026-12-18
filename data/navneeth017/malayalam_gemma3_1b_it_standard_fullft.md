# Navneeth017/Malayalam_gemma3_1b_it_standard_fullft

## Resumen

Malayalam_gemma3_1b_it_standard_fullft es un ajuste fino completo (full fine-tuning, sin adaptadores) del modelo google/gemma-3-1b-it, desarrollado por Navneeth017 (S. Navaneeth y colaboradores) y presentado en el articulo *Malayalam Large Language Models through Supervised Fine-Tuning: Effects on Fluency, Style, and Cultural Knowledge* (SPELLL 2026). El objetivo es adaptar un modelo de 1.000 millones de parametros al malabar (malayalam), con enfasis en el registro, la pureza de escritura y el conocimiento cultural de Kerala.

El modelo parte de la arquitectura gemma3_text de Google, con 999.885.952 parametros, licencia Gemma y un tokenizador multilingue de gran tamano (0,32 tokens por caracter malabar). Se entreno sobre un corpus de instrucciones de 75.239 ejemplos de entrenamiento, 4.044 de validacion y 4.197 de test, repartidos en diez dominios culturales de Kerala: cocina, festividades, artes escenicas, arquitectura, ecologia, agricultura, religion, lengua y refranes, historia y ayurveda.

Su relevancia radica en que documenta de forma cuantitativa un hallazgo util para la comunidad de lenguas con pocos recursos: el ajuste supervisado instala de forma fiable el estilo y la pureza de escritura del malabar, pero solo produce mejoras parciales en conocimiento cultural factual. El propio autor advierte de que no debe usarse como fuente de informacion factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma3_text (transformer decoder-only, familia Gemma 3) |
| Parametros totales | 999.885.952 (aproximadamente 1,00B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso secuencias de 1.536 tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; el modelo base admite cuantizacion estandar, pero no se documenta aqui) |
| Idiomas soportados | malabar (ml); tokenizador multilingue de gran tamano heredado de Gemma 3 |
| Licencia | Gemma (Gemma Terms of Use y Gemma Prohibited Use Policy) |
| Formato de pesos | safetensors (libreria transformers; incluye chat_template.jinja) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Gemma 3 (etiqueta gemma3_text) con 1.000 millones de parametros, inicializado desde google/gemma-3-1b-it. No se introducen cambios arquitectonicos: el trabajo consiste en un ajuste fino supervisado completo de todos los pesos, sin LoRA ni otros adaptadores.

El entrenamiento uso 75.239 ejemplos de entrenamiento, 4.044 de validacion y 4.197 de test, con una receta identica para los nueve modelos del estudio: tasa de aprendizaje 1e-5, decaimiento coseno, 3% de warm-up, 2 epocas, batch efectivo de 16, longitud de secuencia de 1.536, perdida solo sobre la respuesta (prompt enmascarado), precision bf16, AdamW de 8 bits y semilla 42. El corpus cubre diez dominios culturales de Kerala y se uso el chat_template incluido en el repositorio para el formateo de conversaciones.

## Capacidades

- Generacion de texto conversacional en malabar con formato de chat (system/user/assistant) mediante el chat_template.jinja incluido.
- Instalacion fiable de estilo, registro y pureza de escritura en malabar: mejoras automaticas de +0,92 en pureza, +0,99 en coherencia y +0,98 en adherencia sobre una bateria de 96 sondas.
- Conocimiento cultural parcial sobre Kerala en diez dominios (cocina, festividades, artes escenicas, arquitectura, ecologia, agricultura, religion, lengua y refranes, historia y ayurveda).
- Reduccion de la perplejidad por byte (BPC) en -0,46 tras el ajuste.
- Capacidades heredadas del modelo base Gemma 3 1B (razonamiento basico, codigo, matematicas), aunque no se documentan evaluaciones especificas tras el ajuste.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al malabar como idioma objetivo; el tokenizador base es multilingue, pero no se reportan resultados en otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles; el modelo es exclusivamente de texto (gemma3_text).

## Casos de uso

- Asistentes conversacionales en malabar para dominios culturales de Kerala: el modelo mantiene el registro y la pureza de escritura en malabar, por lo que es adecuado para generar respuestas conversacionales estilisticamente correctas en aplicaciones de chat orientadas a usuarios malabaroparlantes.
- Generacion de contenido editorial en malabar: redaccion de textos divulgativos sobre festividades, cocina o artes escenicas de Kerala donde prima la fluidez y el registro sobre la exactitud factual, con revision humana posterior.
- Prototipado de sistemas de dialogo de bajo coste: con 1.000 millones de parametros y pesos en safetensors, puede desplegarse en una unica GPU consumer para experimentos de investigacion en lenguas con pocos recursos.
- Investigacion academica sobre SFT en lenguas de bajos recursos: el modelo sirve como referencia reproducible (receta, semilla y particiones documentadas) para comparar efectos de ajuste supervisado en fluidez, estilo y conocimiento cultural.
- Generacion de datos sinteticos en malabar para aumentar corpus de entrenamiento: su buena adherencia de estilo (+0,98) permite producir texto de registro adecuado que luego se filtra manualmente.
- Educacion y divulgacion cultural con supervision: como apoyo a materiales didacticos sobre cultura de Kerala, siempre que un experto valide los datos factuales dado el bajo indice de usabilidad (27%).
- Evaluacion comparativa de modelos malabar: incluido en el estudio junto a otros ocho modelos, sirve como linea base de 1B para medir el efecto del tamano y de la receta de SFT.

## Benchmarks y rendimiento

Resultados publicados en el articulo (puntuacion humana ciega de contenido, escala 0-3, y usabilidad sobre 33 sondas especificas de Kerala, base → SFT):

| Metrica | Base | SFT | Delta [IC 95%] | p (Holm) |
|---|---|---|---|---|
| Puntuacion humana de contenido (0-3) | 0,00 | 1,03 | +1,03 [0,67; 1,42] | <0,001 |
| Usabilidad (%) | 0 | 27 | no disponible | no disponible |

Deltas automaticos de estilo sobre la bateria de 96 sondas (base → SFT):

| Metrica | Delta |
|---|---|
| Pureza (Purity) | +0,92 |
| Coherencia (Coherence) | +0,99 |
| Adherencia (Adherence) | +0,98 |
| BPC (perplejidad por byte) | -0,46 |

El hallazgo principal del estudio es que, incluso el mejor modelo evaluado, promedia 1,18/3 en conocimiento cultural y la mayoria de las salidas no son utilizables como respuestas factuales. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB en bf16/fp16 para los 999.885.952 parametros (el repositorio ocupa 2,0 GB), mas la memoria de la cache KV segun la longitud de contexto.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bf16; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas (e incluso en cuantizacion de 4 bits en GPUs de 2-3 GB).
- Opciones de despliegue: transformers (codigo de ejemplo en la model card con AutoTokenizer y AutoModelForCausalLM), text-generation-inference (etiqueta text-generation-inference y endpoints_compatible en el Hub). No se documentan recetas para llama.cpp, Ollama ni vLLM, aunque al ser un transformer Gemma 3 estandar deberian ser compatibles con las herramientas que soporten esa arquitectura.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en malabar | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Malayalam_gemma3_1b_it_standard_fullft | 1,00B | no disponible (entrenado con secuencias de 1.536) | 1,03/3 en contenido humano; 27% usabilidad; estilo +0,92/+0,99/+0,98 | Gemma | Hugging Face (0 descargas, 0 likes) |
| google/gemma-3-1b-it (base) | 1,00B | no disponible en la informacion proporcionada | 0,00/3 en contenido humano; 0% usabilidad en las 33 sondas | Gemma | Hugging Face (modelo oficial de Google) |
| Otros modelos del estudio SPELLL 2026 (8 modelos adicionales) | no disponible | no disponible | El mejor promedia 1,18/3 en conocimiento cultural | no disponible | no disponible |

La comparativa directa mas solida es contra el modelo base google/gemma-3-1b-it: el ajuste mejora la puntuacion humana de 0,00 a 1,03 y la usabilidad de 0% a 27%, con ganancias claras de estilo. Frente a los otros ocho modelos del mismo estudio, este modelo de 1B queda por debajo del mejor resultado global (1,18/3), lo que sugiere que el tamano del modelo limita el conocimiento cultural adquirido.

## Limitaciones y advertencias

- Riesgo factual alto: el propio autor indica explicitamente "Do not rely on this model for factual information"; solo el 27% de las salidas son utilizables y la puntuacion media de contenido es 1,03/3.
- Conocimiento cultural incompleto: el SFT instala estilo y registro, pero solo produce mejoras parciales en conocimiento cultural; incluso el mejor modelo del estudio promedia 1,18/3.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada, aunque el corpus se centra exclusivamente en la cultura de Kerala, lo que puede sesgar las respuestas hacia esa perspectiva regional.
- Limitaciones de idioma: el modelo esta orientado al malabar; no se reportan evaluaciones en otros idiomas pese al tokenizador multilingue heredado.
- Limitaciones de contexto: no se documenta la longitud de contexto efectiva; el entrenamiento uso secuencias de 1.536 tokens, por lo que el rendimiento en contextos mas largos no esta validado.
- Restricciones de licencia: sujeto a Gemma Terms of Use y Gemma Prohibited Use Policy; es un modelo modificado de Gemma 3 y su uso comercial debe cumplir dichos terminos.
- Madurez del modelo: 0 descargas y 0 likes en el Hub, creado en 2026, sin validacion independiente fuera del articulo.
- Caveat de produccion: la baja usabilidad (27%) y la advertencia explicita del autor desaconsejan su uso en produccion sin revision humana y sin un sistema de recuperacion de informacion (RAG) que aporte los datos factuales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Navneeth017/Malayalam_gemma3_1b_it_standard_fullft
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Articulo (SPELLL 2026, Springer CCIS vol. 3283): https://doi.org/10.1007/978-3-032-47180-2_47
