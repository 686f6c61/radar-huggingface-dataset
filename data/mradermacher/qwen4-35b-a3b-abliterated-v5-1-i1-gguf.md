# mradermacher/Qwen4-35B-A3B-Abliterated-v5.1-i1-GGUF

## Resumen

Qwen4-35B-A3B-Abliterated-v5.1-i1-GGUF es una coleccion de cuantizaciones GGUF (con importancia matricial, imatrix) generada por mradermacher a partir del modelo Private-AI-US/Qwen4-35B-A3B-Abliterated-v5.1, un derivado abliterated (sin las capas de rechazo) de la familia Qwen4. El nombre indica una arquitectura MoE con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, orientada a razonamiento, codigo, depuracion y uso como agente con tool calling.

El modelo base se presenta como una variante "full-thinking" y "full-rank", con etiquetas que aluden a tecnicas de entrenamiento como dr-grpo, opsd y canary-nullspace, ademas de soporte de contexto largo y capacidad multimodal (la model card indica que es un modelo de vision, con ficheros mmproj en el repositorio estatico). La licencia declarada es Apache 2.0.

Su relevancia practica reside en que permite ejecutar un MoE de 35.000 millones de parametros en hardware de consumo mediante cuantizaciones de 20 a 42 GB, manteniendo el modo de razonamiento extendido y el soporte de herramientas, algo util para desarrolladores que quieren un agente local sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) de tipo transformer, segun las etiquetas del repositorio; detalles de capas y expertos no disponibles |
| Parametros totales | 56.376.690.560 segun metadatos del Hub (el nombre comercial indica 35B) |
| Parametros activos | aproximadamente 3.000 millones segun el sufijo A3B del nombre; cifra exacta no disponible |
| Longitud de contexto | no disponible (la etiqueta indica "long-context", sin cifra) |
| Tipos de cuantizacion | GGUF i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M; versiones estaticas en el repositorio -GGUF |
| Idiomas soportados | en, zh, multilingual (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base se distribuye en bf16/safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) dentro de la familia Qwen4, con un total de 56.376.690.560 parametros en los metadatos y una activacion de aproximadamente 3.000 millones por token segun la nomenclatura A3B. La model card del cuantizador no detalla el numero de capas, expertos, dimension de atencion ni si emplea atencion lineal o hibrida; solo etiqueta el modelo como "moe", "qwen4" y "full-rank".

El proceso de entrenamiento del modelo base no esta documentado en la informacion disponible. Las etiquetas mencionan etapas o tecnicas como dr-grpo, opsd y canary-nullspace, ademas de "abliterated" (eliminacion de la direccion de rechazo en los pesos), "full-thinking" (modo de razonamiento extendido) y "olympiad", "coding", "debugging", "agent" y "tool-calling" como dominios de entrenamiento o evaluacion. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. La cuantizacion i1 se ha generado con un fichero imatrix de 0,5 GB, lo que permite cuantizaciones de baja precision con perdida de calidad reducida.

## Capacidades

- Generacion de texto conversacional en ingles, chino y otros idiomas (etiqueta multilingual).
- Razonamiento extendido en modo thinking (etiquetas think en el chat template, segun la nomenclatura del modelo).
- Resolucion de problemas matematicos de tipo olimpiada (etiqueta olympiad).
- Generacion de codigo, depuracion y analisis de errores (etiquetas coding y debugging).
- Uso como agente con razonamiento multi-paso (etiqueta agent).
- Tool calling y function calling (etiqueta tool-calling).
- Capacidad multimodal de vision: la model card indica que es un modelo de vision y que los ficheros mmproj, si existen, estan en el repositorio estatico.
- Contexto largo (etiqueta long-context, sin cifra concreta).
- Variante abliterated: elimina los mecanismos de rechazo del modelo original, por lo que responde a peticiones que el modelo base rechazaria.

## Casos de uso

- Agente de codigo local: el modelo puede integrarse en un flujo de edicion y depuracion de codigo con tool calling, ejecutando comandos y leyendo resultados dentro de un bucle multi-paso, gracias a sus capacidades de razonamiento y agentes.
- Asistente de depuracion en IDE: con una cuantizacion Q4_K_M de 36,7 GB puede ejecutarse en una GPU de 48 GB o en dos GPU de 24 GB, analizando trazas y proponiendo parches con modo thinking activado.
- Razonamiento matematico y cientifico: la etiqueta olympiad sugiere entrenamiento en problemas competitivos; es adecuado para tutoria y resolucion paso a paso en entornos educativos.
- Automatizacion de atencion al cliente en ingles o chino: el soporte multilingue y el contexto largo permiten conversaciones multi-turno con historial extenso, aunque la variante abliterated reduce las salvaguardas.
- Investigacion sobre alineacion y seguridad: al ser un modelo abliterated, sirve para estudiar como se distribuye la direccion de rechazo en un MoE y comparar comportamiento frente al modelo original.
- Prototipado de agentes con vision: si se descargan los ficheros mmproj del repositorio estatico, puede usarse para tareas de descripcion de imagenes y extraccion de informacion de capturas o documentos.
- Inferencia en estaciones de trabajo sin GPU dedicada: las cuantizaciones IQ2 e IQ3 (22-31 GB) permiten ejecucion en CPU con llama.cpp sobre equipos con 32-64 GB de RAM, a costa de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: IQ1_S 20,1 GB; IQ2_M 24,4 GB; IQ3_S 28,0 GB; IQ4_XS 31,6 GB; Q4_K_M 36,7 GB; Q5_K_M 41,6 GB; Q6_K y superiores no listados en el fragmento disponible.
- GPU recomendadas: para Q4_K_M o superiores, A100 80 GB, H100 80 GB o RTX 6000 Ada 48 GB; para IQ3_S o IQ4_XS, una RTX 4090 de 24 GB no basta en una sola tarjeta, pero dos RTX 4090 o una RTX 5090 de 32 GB pueden alojar IQ3_S.
- GPU de consumo: las cuantizaciones IQ1 e IQ2 (20-24 GB) caben en una RTX 4090 de 24 GB, con calidad reducida; Q4_K_S (35,3 GB) requiere dos GPU de 24 GB o una de 48 GB.
- Opciones de despliegue: llama.cpp y Ollama (formato GGUF nativo), ademas de servidores compatibles con GGUF; el modelo base en bf16 puede servirse con vLLM o TGI si se dispone de 112 GB o mas de VRAM.
- Latencia y throughput: no disponibles. Al ser un MoE con unos 3.000 millones de parametros activos, el coste por token es inferior al de un modelo denso de 35.000 millones, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-v5.1-i1-GGUF (este) | 56,4 B totales, ~3 B activos | no disponible | Apache 2.0 | GGUF i1 | Variante abliterated con modo thinking y vision |
| Private-AI-US/Qwen4-35B-A3B-Abliterated-v5.1 | 56,4 B totales | no disponible | Apache 2.0 | bf16/safetensors | Modelo base sin cuantizar |
| mradermacher/Qwen4-35B-A3B-Abliterated-v5.1-GGUF | 56,4 B totales | no disponible | Apache 2.0 | GGUF estatico | Cuantizaciones sin imatrix |
| Modelos Qwen4 originales sin abliterar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

## Limitaciones y advertencias

- Al ser una variante abliterated, el modelo carece de las capas de rechazo del original; puede generar contenido sensible, ilegal o peligroso y no es apto para despliegues orientados al publico sin filtros externos.
- Riesgo de alucinacion propio de modelos de razonamiento: el modo thinking puede producir cadenas de razonamiento plausibles pero incorrectas, especialmente en contextos largos.
- Las cuantizaciones IQ1 e IQ2 (20-24 GB) degradan notablemente la calidad; la propia model card las etiqueta como "for the desperate" o "very low quality".
- La longitud de contexto real no esta documentada; la etiqueta "long-context" no garantiza un valor concreto y el modelo puede degradarse antes del limite nominal.
- El soporte multilingue declarado se limita a ingles, chino y una etiqueta generica "multilingual"; el rendimiento en castellano no esta verificado.
- La licencia Apache 2.0 se aplica al modelo base, pero el proceso de abliteration y las tecnicas de entrenamiento asociadas pueden tener implicaciones legales o de responsabilidad que el usuario debe evaluar.
- El repositorio ocupa 687,6 GB por incluir todas las cuantizaciones; la descarga selectiva de un solo fichero es imprescindible.
- La model card indica que los ficheros mmproj para vision estan en el repositorio estatico, no en este; sin ellos no hay soporte multimodal.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Abliterated-v5.1-i1-GGUF
- Modelo base: https://huggingface.co/Private-AI-US/Qwen4-35B-A3B-Abliterated-v5.1
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Abliterated-v5.1-GGUF
- Listado de ficheros y descargas: https://hf.tst.eu/model#Qwen4-35B-A3B-Abliterated-v5.1-i1-GGUF
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Guia de uso de GGUF (referencia citada en la model card): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
