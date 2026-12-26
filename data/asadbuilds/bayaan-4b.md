# Asadbuilds/Bayaan-4B

## Resumen

Bayaan-4B es un modelo de lenguaje bilingüe urdu-inglés de código abierto (Apache-2.0) desarrollado por Asad (Asadbuilds). Se construye mediante un ajuste fino del modelo base Qwen/Qwen3-4B-Instruct-2507, con 4.022.468.096 parámetros totales, orientado a generación de texto conversacional y creativo en urdu con escritura nastaliq de alta fidelidad.

El modelo aborda un problema concreto: la baja calidad del urdu en la mayoría de los modelos abiertos, que suelen mezclar alfabetos, degradar la escritura nastaliq o fallar en tareas culturales específicas como la poesía y el Mushaira. Bayaan-4B se entrena sobre el corpus Ganjina-Urdu v3.0.0 (3.716.866 documentos de preentrenamiento, 2.020 millones de palabras) mediante continuo preentrenamiento con LoRA estabilizado por rango (rsLoRA), annealing sobre literatura clásica y alineación ORPO de pureza de escritura.

Su relevancia actual radica en que ofrece una alternativa abierta, reproducible y con benchmarks verificados frente a su modelo base, con mejoras del 42,82 % en perplejidad en urdu y del 2,78x en tasa de éxito en un conjunto de 30 prompts de generación y Mushaira, manteniendo licencia Apache-2.0 para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q8_0 (builds GGUF con imatrix) |
| Idiomas soportados | Urdu (ur) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

Bayaan-4B parte de la arquitectura del transformer denso Qwen3-4B-Instruct-2507 y se entrena mediante continuo preentrenamiento con LoRA estabilizado por rango (rsLoRA) sobre el corpus Ganjina-Urdu v3.0.0. Este corpus contiene 3.716.866 documentos de preentrenamiento y 2.020 millones de palabras, con un 0,00 % de ruido OCR y un 97,05 % de contenido con licencia permisiva. El entrenamiento se completa con una fase de annealing sobre literatura clásica (Tier 1) y un ajuste supervisado (SFT) con NEFTune que cubre tareas de instrucción, paralelas y poesía urdu/Mushaira.

La innovación técnica principal es la alineación ORPO de pureza de escritura, que fuerza al modelo a producir texto en urdu sin mezclar alfabetos latinos ni caracteres corruptos. Según la model card, esta etapa lleva la pureza media de escritura de 0,9932 a 1,0000, con cero caracteres UTF-8 corruptos y cero bucles de generación en los conjuntos de evaluación.

## Capacidades

- Generación de texto conversacional en urdu e inglés, con salida en escritura nastaliq correcta.
- Redacción creativa en urdu, incluyendo ghazal, poesía y tareas tipo Mushaira con rima y métrica.
- Tareas de instrucción general y respuestas paralelas (instrucción bilingüe).
- Pureza de escritura: evita mezcla de alfabetos y caracteres corruptos en salida urdu.
- Finalización limpia de secuencias (tasa de parada EOS del 83,33 % en el conjunto de estrés de 30 prompts).
- Capacidades multilingües limitadas a urdu e inglés.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Atención al cliente en urdu: el modelo puede gestionar conversaciones multi-turno con respuestas en nastaliq limpio, útil para mercados de Pakistán y diáspora donde los modelos multilingües genéricos suelen degradar la escritura.
- Generación de contenido editorial en urdu: redacción de artículos, párrafos explicativos y resúmenes con calidad de escritura verificada (pureza 1,0000), adecuado para medios digitales y blogs en urdu.
- Poesía y Mushaira asistida: creación de ghazales y versos con rima y métrica, con tasa de éxito del 83,33 % en el conjunto de prompts de estrés, útil para plataformas culturales y educativas.
- Traducción y adaptación urdu-inglés: el carácter bilingüe permite tareas de reescritura y adaptación entre ambos idiomas, aprovechando el entrenamiento de instrucción paralela.
- Educación y tutoría en urdu: explicación de conceptos en urdu con terminología inglesa cuando sea necesario, adecuado para plataformas de aprendizaje en la región.
- Despliegue local y prototipado: sus builds GGUF con cuantización imatrix (IQ4_XS, Q4_K_M, Q5_K_M, Q8_0) y el Modelfile de Ollama permiten ejecución en equipos de consumo sin infraestructura de servidor.
- Generación de datos sintéticos en urdu: creación de instrucciones y respuestas en urdu para ampliar datasets de entrenamiento, con baja tasa de mezcla de alfabetos.

## Benchmarks y rendimiento

Resultados verificados según la model card, medidos frente a Qwen/Qwen3-4B-Instruct-2507:

| Metrica | Qwen3-4B-Instruct-2507 | Bayaan-4B v2 | Cambio |
|---|---:|---:|---:|
| Perplejidad en urdu (150 docs) | 10,22 | 5,85 | -42,82 % |
| Bits per Byte (BPB) | 1,3228 | 1,0047 | -24,05 % |
| Tasa de exito en 30 prompts de estres + Mushaira | 30,0 % (9/30) | 83,33 % (25/30) | 2,78x |
| Tasa de parada EOS limpia | 30,0 % | 83,33 % | 2,78x |
| Pureza media de escritura en urdu | 0,9932 | 1,0000 | +0,0068 |
| Tasa de bucles | 0,0 % | 0,0 % | Sin cambios |
| Caracteres UTF-8 corruptos | 0 | 0 | Sin cambios |
| Belebele Urdu (300 preguntas) | 38,67 % | 37,33 % | -1,34 % |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en precisión completa (fp16) un modelo de 4.022.468.096 parámetros requiere aproximadamente 8 GB solo de pesos; en cuantización Q8_0, alrededor de 4-5 GB; en Q4_K_M, alrededor de 2,5-3 GB; en IQ4_XS, ligeramente por debajo.
- GPU recomendadas: el modelo cabe en tarjetas de consumo como RTX 4090, RTX 4080 o RTX 3090 en fp16; para Q4_K_M/Q5_K_M basta con RTX 4060 Ti de 8 GB o inferiores. En entornos de servidor, A100 o H100 no son necesarios por tamaño, aunque aportan throughput.
- Compatible con GPU de consumo: sí, en las cuantizadas Q4_K_M, Q5_K_M, Q8_0 e IQ4_XS.
- Opciones de despliegue: transformers (AutoModelForCausalLM), llama.cpp mediante los GGUF publicados, Ollama con el Modelfile oficial (ollama run hf.co/Asadbuilds/Bayaan-4B-GGUF:Q4_K_M). No se documenta soporte para vLLM ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en urdu | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bayaan-4B | 4,02 mil millones | No disponible | Perplejidad 5,85; Belebele 37,33 % | Apache-2.0 | HF, GGUF, Ollama |
| Qwen/Qwen3-4B-Instruct-2507 | ~4 mil millones | No disponible | Perplejidad 10,22; Belebele 38,67 % | Apache-2.0 | HF |
| Otras alternativas bilingües urdu-inglés | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa con el modelo base muestra que Bayaan-4B sacrifica 1,34 puntos en Belebele Urdu a cambio de una mejora del 42,82 % en perplejidad y una tasa de éxito 2,78x mayor en generación estructurada y Mushaira. No hay datos en la información disponible para comparar con otros modelos específicos de urdu.

## Limitaciones y advertencias

- Idiomas limitados a urdu e inglés; no hay soporte documentado para otras lenguas.
- La longitud de contexto no está especificada en la model card, por lo que no puede garantizarse el manejo de ventanas largas.
- Riesgo de alucinación no evaluado en la información disponible; el modelo no incluye mecanismos de verificación factual.
- El rendimiento en comprensión lectora en urdu (Belebele 37,33 %) se mantiene prácticamente igual que el modelo base, con una ligera caída; no es un modelo orientado a razonamiento complejo.
- No se documentan capacidades de tool calling, agentes ni visión, lo que limita su uso en pipelines de automatización con funciones.
- La licencia Apache-2.0 permite uso comercial, pero la model card solicita citar tanto el modelo como el dataset Ganjina-Urdu.
- El modelo es un ajuste fino sobre Qwen3-4B-Instruct-2507, por lo que hereda los sesgos y limitaciones del modelo base en conocimiento general.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K), lo que dificulta comparar su calidad general frente a otros modelos de 4 mil millones de parámetros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Asadbuilds/Bayaan-4B
- Versiones GGUF: https://huggingface.co/Asadbuilds/Bayaan-4B-GGUF
- Dataset Ganjina-Urdu: https://huggingface.co/datasets/Asadbuilds/GanjinaUrdu
- Código y pipelines de entrenamiento: https://github.com/AsadFSD/Bayaan-3B
- DOI del dataset: https://doi.org/10.5281/zenodo.25624359
