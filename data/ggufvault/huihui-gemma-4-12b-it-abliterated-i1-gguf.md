# ggufvault/Huihui-gemma-4-12B-it-abliterated-i1-GGUF

## Resumen

Huihui-gemma-4-12B-it-abliterated-i1-GGUF es un repositorio de cuantizaciones GGUF creado por el usuario ggufvault a partir del modelo huihui-ai/Huihui-gemma-4-12B-it-abliterated, que a su vez deriva del modelo multimodal google/gemma-4-12B-it. Se trata de una version "abliterated", es decir, con los mecanismos de rechazo de contenido eliminados o atenuados mediante una intervencion en los pesos, y aqui redistribuida en formatos cuantizados de tipo IQuant con matriz de importancia (imatrix) para su ejecucion local con llama.cpp.

El modelo cuenta con 11.907.350.576 parametros (11.96B) y una arquitectura denominada Gemma4UnifiedForConditionalGeneration (gemma4_unified), que segun los tags del repositorio es de tipo any-to-any: soporta entrada de texto e imagen (e inferencia de audio segun los datos de benchmark heredados del modelo base). El repositorio ofrece las cuantizaciones IQ4_NL e IQ4_XS, generadas con llama.cpp y calibradas con el corpus bartowski_v6, y esta preparado para desplegarse en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

Es relevante ahora porque combina tres tendencias simultaneas: modelos 12B multimodales con razonamiento y capacidades de agente de razonable calidad (MMLU Pro 77.2% en el modelo base), la popularizacion de variantes sin filtros de rechazo para investigacion sobre seguridad y alineacion, y el ecosistema de cuantizacion imatrix que permite ejecutar un modelo de casi 12B en GPU de consumo a partir de un repo de 21.3 GB. El interes para desarrolladores e investigadores es doble: evaluar el comportamiento de un modelo abliterated frente a la version oficial con guardrails, y disponer de una ruta de despliegue local ya empaquetada en GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4UnifiedForConditionalGeneration (`gemma4_unified`), multimodal (image-text-to-text, any-to-any) |
| Parametros totales | 11.907.350.576 (11.96B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el modelo base reference Gemma 4 12B Unified incluye evaluacion MRCR v2 hasta 128k) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (con imatrix); las variantes Q8_0, Q6_K, Q5_K_M y Q4_K_M se publican en otro repo |
| Idiomas soportados | no disponible en la model card del repo cuantizado (el modelo base incluye MMMLU, metrica multilingue) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF, con chat template Jinja embebida en `tokenizer.chat_template` |

Otros datos del repo: calibracion con `imatrix.dat` (corpus `bartowski_v6`), plantilla de chat Gemma 4 Turn Format de 17.466 caracteres, tokens de parada `<turn|>` y `<eos>`, y configuracion de generacion por defecto temperature=1.0, top_p=0.95, top_k=64.

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 4 12B Unified, un transformer multimodal con la arquitectura interna Gemma4UnifiedForConditionalGeneration, disenado para aceptar y generar informacion de texto e imagen (los tags del repo declarado `image-text-to-text` y `any-to-any`; los benchmarks del modelo base tambien reportan metricas de audio). El repositorio concreto que aqui se documenta no contienen pesos nuevos: ggufvault toma el checkpoint abliterated de huihui-ai y lo convierte a GGUF aplicando cuantizacion con matriz de importancia (imatrix) sobre un corpus estratificado.

La calibracion, denominada GGUFVault v6 Hybrid, combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, de modo que la matriz de importancia pondera activaciones de chat multiturno, llamada a herramientas, razonamiento matematico y codigo. La cuantizacion emplea un enlace de tensor fijado (`kaggle_27b_q8`) y produce los formatos IQ4_NL e IQ4_XS. No se documentan en esta ficha el numero de tokens de entrenamiento original ni el proceso de RLHF, DPO o el metodo de abliteracion aplicado aguas arriba; la model card del checkpoint abliterated no se incluye en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multiturno con la plantilla Gemma 4 Turn Format (soporte de system prompt y de historial de turnos).
- Capacidades de razonamiento: los benchmarks del modelo base incluyen AIME 2026, GPQA Diamond y BigBench Extra Hard, y la etiqueta heredada de chat integra chain-of-thought.
- Capacidades de codigo y matematicas: LiveCodeBench v6 (72.0% en el modelo base) y Codeforces ELO (1659).
- Capacidades de agente: el benchmark Tau2 (69.0% en el modelo base) sugiere cobertura de tareas de tipo funcion/tool calling.
- Capacidades multimodales: la plantilla Jinja esta preparada para formatear parametros de herramientas y contenido multimodal; los benchmarks heredados reportan vision (MMMU Pro, MATH-Vision) y audio (CoVoST, FLEURS).
- Anonimizacion de rechazos: la variante abliterated elimina de forma deliberada los comportamientos de negativa aprendidos, orientada a investigacion de seguridad y alineacion.
- Capacidades multilingues: el modelo base reporta MMMLU (83.4%), lo que implica cobertura multilingue, aunque el repo cuantizado no enumera idiomas concretos.

## Casos de uso

- Investigacion sobre seguridad y alineacion: usar la variante abliterated junto al original Gemma 4 12B Unified para comparar tasas de rechazo, utilidad y sesgos, por ejemplo mediante una bateria de prompts que midan comportamiento censor frente a comportamiento sin filtros en entornos controlados.
- Evaluacion local de modelos multimodales en tarjetas de 12-16 GB: ejecutar la cuantizacion IQ4_NL con llama.cpp u Ollama para experimentar con entrada de imagen y texto en un portatil o escritorio sin GPU de centro de datos.
- Captura y extraccion de informacion a partir de imagenes: alimentar capturas de pantalla o documentos escaneados y pedir resumenes o transcripcion estructurada, aprovechando la puntuacion del modelo base en OmniDocBench (0.164 de distancia de edicion media) y MMMU Pro (69.1%).
- Prototipado de agentes de herramienta en local: valerse de la puntuacion Tau2 del modelo base y del chat template Jinja para probar pipelines de function calling sin coste de API, integrandolos con Open WebUI o LM Studio.
- Generacion asistida de codigo en un flujo de desarrollo interno: usar el modelo en un editor (por ejemplo, con Ollama) para comletar funciones en Python a partir de las instrucciones de `python_code_instructions_18k_alpaca` con las que se calibro imatrix, aunque sin expectativas de paridad con modelos de codigo especializados.
- Razonamiento matematico de apoyo: resolver problemas de competicion o de algebra intermedia en modo chain-of-thought para estudiar la degradacion introducida por IQ4_XS frente a la cuantizacion de referencia del pool.
- Laboratorio de generacion de contenido sin restricciones editoriales: analizar, en entorno aislado y con supervision editorial humana, hasta que punto la eliminacion de guardrails afecta la calidad del texto en tareas creativas o de role-play, documentando reputacional y eticamente el uso.

## Benchmarks y rendimiento

La model card del repo GGUF reproduce las cifras del modelo base google/gemma-4-12B-it antes de la cuantizacion. No hay benchmarks medidos sobre las cuantizaciones IQ4_NL ni IQ4_XS ni sobre el checkpoint abliterated.

| Metrica | Gemma 4 12B Unified | Gemma 4 26B A4B | Gemma 4 31B | Gemma 4 E4B | Gemma 4 E2B | Gemma 3 27B (no think) |
|---|---|---|---|---|---|---|
| MMLU Pro | 77.2% | 82.6% | 85.2% | 69.4% | 60.0% | 67.6% |
| AIME 2026 sin herramientas | 77.5% | 88.3% | 89.2% | 42.5% | 37.5% | 20.8% |
| LiveCodeBench v6 | 72.0% | 77.1% | 80.0% | 52.0% | 44.0% | 29.1% |
| Codeforces ELO | 1659 | 1718 | 2150 | 940 | 633 | 110 |
| GPQA Diamond | 78.8% | 82.3% | 84.3% | 58.6% | 43.4% | 42.4% |
| Tau2 (media de 3) | 69.0% | 68.2% | 76.9% | 42.2% | 24.5% | 16.2% |
| HLE sin herramientas | 5.2% | 8.7% | 19.5% | no disponible | no disponible | no disponible |
| BigBench Extra Hard | 53.0% | 64.8% | 74.4% | 33.1% | 21.9% | 19.3% |
| MMMLU | 83.4% | 86.3% | 88.4% | 76.6% | 67.4% | 70.7% |
| MMMU Pro (vision) | 69.1% | 73.8% | 76.9% | 52.6% | 44.2% | 49.7% |
| OmniDocBench 1.5 (menor mejor) | 0.164 | 0.149 | 0.131 | 0.181 | 0.290 | 0.365 |
| MATH-Vision | 79.7% | 82.4% | 85.6% | 59.5% | 52.4% | 46.0% |
| CoVoST (audio) | 38.5 | no disponible | no disponible | 35.54 | 33.47 | no disponible |
| FLEURS (menor mejor) | 0.069 | no disponible | no disponible | 0.08 | 0.09 | no disponible |
| MRCR v2 8 needles 128k | 43.4% | 44.1% | 66.4% | 25.4% | 19.1% | 13.5% |

Advertencia: estas cifras corresponden al checkpoint oficial de Google sin abliterar y sin cuantizar. La cuantizacion a 4 bits y la ablacion pueden degradar el rendimiento, y no se ha publicado ninguna medicion al respecto en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos de 11.96B en IQ4_NL o IQ4_XS se espera aproximadamente 6,5-7 GB para los pesos, mas margen para el contexto KV cache; en la practica, 10-12 GB de VRAM son una estimacion prudente para contexto moderado, aunque no hay datos oficiales en el repositorio.
- GPU recomendadas: cualquier GPU con 12 GB o mas (RTX 3060 12GB, RTX 4070, RTX 4080, RTX 4090, A10, L40S, A100/H100 para mayor concurrencia y throughput). En RTX 4090 se espera que el modelo entre completo con contexto largo.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o superiores con IQ4_NL/IQ4_XS; en tarjetas de 8 GB solo con overhead reducido o descarga parcial a RAM, no documentado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun el propio repo; GGUF no es compatible directamente con vLLM ni TGI sin conversiones adicionales.
- Latencia y throughput: no disponible.
- El repo ocupa 21.3 GB, lo que incluye los distintos archivos cuantizados y el `imatrix.dat` de calibracion; la descarga individual de un solo fichero IQ4 es mucho menor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-gemma-4-12B-it-abliterated-i1-GGUF (este repo) | 11.96B | no disponible | heredados de Gemma 4 12B Unified: MMLU Pro 77.2%, Tau2 69.0%, MMMLU 83.4% | apache-2.0 | GGUF (IQ4_NL, IQ4_XS) en HF |
| google/gemma-4-12B-it (oficial) | 11.96B | no disponible (evaluado a 128k) | mismos valores de referencia anteriores | apache-2.0 segun el repo cuantizado | safetensors y cuantizaciones de terceros |
| huihui-ai/Huihui-gemma-4-12B-it-abliterated (checkpoint abliterated sin cuantizar) | 11.96B | no disponible | no reportados en la info disponible | apache-2.0 segun el repo | pesos de alta precision en HF |
| ggufvault/Huihui-gemma-4-12B-it-abliterated-GGUF (cuantizaciones K-quant estandar) | 11.96B | no disponible | no disponible | apache-2.0 | GGUF Q8_0/Q6_K/Q5_K_M/Q4_K_M |
| Gemma 4 26B A4B | no disponible (etiqueta 26B) | no disponible | MMLU Pro 82.6%, Tau2 68.2% | no disponible en la información disponible | familia oficial de Google |

Comparativa interna con la familia Gemma 4: el 12B Unified se situa por debajo del 26B A4B y del 31B en MMLU Pro, AIME, LiveCodeBench y GPQA, pero por encima del E4B y del E2B, con una ventaja significativa en Tau2 (69.0% frente a 42.2% del E4B). No se dispone de una comparativa directa frente a modelos abliterated de otros autores en la informacion aportada.

## Limitaciones y advertencias

- Abliteration y seguridad: este checkpoint elimina el comportamiento de rechazo aprendido en Gemma 4; puede producir contenido danino, no seguro o no apto para entornos de usuario final sin filtros adicionales y sin supervision humana. No es apto para produccion sin guardrails propios.
- Alucinacion: como cualquier modelo de su escala, puede generar afirmaciones incorrectas con aparente seguridad; la eliminacion de rechazos aumenta el riesgo de respuestas erroneas presentadas como hechos, dado el menor mecanismo de autocorreccion.
- Degradacion por cuantizacion: las cuantizaciones IQ4_NL e IQ4_XS son de 4 bits con matriz de importancia; se espera una perdida de precision frente al checkpoint de origen, no cuantificada en esta ficha.
- Benchmarks no verificados: todas las cifras de la tabla de benchmark proceden del modelo oficial de Google anterior a la abliteration y a la cuantizacion; no hay mediciones de este repo.
- Licencia: apache-2.0 segun el repo; conviene comprobar las condiciones de uso de Gemma de Google en el linaje original antes de uso comercial, que puede tener obligaciones adicionales no recogidas en la etiqueta apache-2.0 del repo cuantizado.
- Idiomas: la model card del repo no enumera los idiomas soportados; la cobertura multilingue solo puede inferirse del benchmark MMMLU del modelo base, sin garantias por idioma.
- Contexto: la longitud de contexto del repo no esta declarada; los resultados MRCR v2 a 128k del modelo base son debiles (43.4%) y es previsible un peor rendimiento en cuantizaciones de 4 bits.
- Capacidades multimodales en GGUF: aunque el repo incluye etiquetas multmodales y el chat template preparado para contenido mixto, no se documenta en la model card la forma exacta de servir imagenes con llama.cpp u Ollama en esta cuantizacion concreta.
- Configuracion de generacion: los valores por defecto (temperature 1.0, top_p 0.95, top_k 64) son altos y pueden aumentar la variabilidad y la creatividad excesiva; para tareas de extraccion de datos y codigo conviene bajarlos.
- Uso recreativo o etico: el uso de modelos abliterated debe limitarse a investigacion documentada y conforme a la legislacion aplicable, incluida la normativa sobre contenido generado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Huihui-gemma-4-12B-it-abliterated-i1-GGUF
- Checkpoint abliterated de origen: https://huggingface.co/huihui-ai/Huihui-gemma-4-12B-it-abliterated
- Modelo base oficial: https://huggingface.co/google/gemma-4-12B-it
- Cuantizaciones K-quant estandar: https://huggingface.co/ggufvault/Huihui-gemma-4-12B-it-abliterated-GGUF
- Pagina del autor: https://huggingface.co/ggufvault
- Fichero de calibracion imatrix: https://huggingface.co/ggufvault/Huihui-gemma-4-12B-it-abliterated-i1-GGUF/resolve/main/imatrix.dat
- llama.cpp: https://github.com/ggml-org/llama.cpp
