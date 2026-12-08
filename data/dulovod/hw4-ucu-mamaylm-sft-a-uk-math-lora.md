# DuloVod/hw4-ucu-mamaylm-sft-a-uk-math-lora

## Resumen

MamayLM-SFT-A es un adaptador LoRA publicado por el usuario DuloVod en el contexto de la asignatura de IA de la UCU (edición 2026), dentro del trabajo "Ukrainian School Math with Small LLMs". No es un modelo completo, sino un ajuste fino sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, una variante de Gemma 3 de 4B parámetros adaptada al ucraniano por el INSAIT Institute. El adaptador está entrenado para resolver problemas de matemáticas de quinto de primaria en ucraniano mediante la estrategia de program-of-thought: el modelo no responde con el resultado directamente, sino que escribe un programa corto en Python que, al ejecutarse, deja la respuesta en la variable `answer`.

El repositorio es muy pequeño (0,2 GB) porque solo contiene los pesos del adaptador en formato safetensors y configuración PEFT, no los pesos del modelo base. Está pensado como artefacto académico reproducible: el autor documenta la receta de entrenamiento (Unsloth, LoRA r=16, alpha=16, 3 épocas, lr 2e-4, fp16 en una Tesla T4) y los datos utilizados (1145 problemas con soluciones Python generadas por Qwen/Qwen3-4B-Instruct-2507 y filtradas por rejection sampling, más datos sintéticos de un generador de plantillas propio).

Su relevancia es doble: por un lado, demuestra que un adaptador LoRA de rango bajo sobre un modelo de 4B puede alcanzar una precisión de validación del 97,71% (greedy) en un dominio estrecho de matemáticas escolares en ucraniano; por otro, ilustra un patrón de destilación de un modelo mayor (Qwen3-4B-Instruct-2507 como profesor) hacia un modelo base distinto, con verificación por ejecución del código generado. No hay métricas publicadas de benchmarks estándar ni de rendimiento fuera de ese dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Gemma 3 4B) |
| Parametros totales | No disponible para el adaptador; modelo base de 4B (MamayLM-Gemma-3-4B-IT-v1.0) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Gemma 3 4B) |
| Tipos de cuantizacion | No disponible para el adaptador; el base admite las cuantizaciones habituales de Gemma 3 (no documentadas aquí) |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft |
| Tamano del repo | 0,2 GB |
| Modelo base | INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 |
| Hiperparametros LoRA | r=16, alpha=16, todas las capas lineales del language model |
| Entrenamiento | Unsloth, lr 2e-4 coseno, 3 épocas, batch 16, fp16 en Tesla T4, loss solo en respuestas |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre MamayLM-Gemma-3-4B-IT-v1.0, un modelo de la familia Gemma 3 con 4B parámetros, ajustado por INSAIT Institute para ucraniano. El entrenamiento usa LoRA con rango 16 y alpha 16 sobre todas las capas lineales del modelo de lenguaje, con pérdida calculada únicamente sobre las respuestas (no sobre el prompt), lo que es coherente con el formato de instrucción del modelo base.

Los datos de entrenamiento son 1145 problemas de matemáticas de quinto de primaria con soluciones en Python escritas por el profesor Qwen/Qwen3-4B-Instruct-2507; solo se conservaron aquellas cuya ejecución producía exactamente la respuesta de referencia (rejection sampling). A esto se añaden problemas sintéticos generados por una plantilla propia que cubre 29 habilidades, con respuestas exactas en `Fraction`/`Decimal` y concordancia nominal en ucraniano; se eliminaron los problemas que coincidían con enunciados de validación o test. La innovación metodológica es el uso de program-of-thought verificado por ejecución: el modelo aprende a emitir un bloque ```python``` y la predicción final se obtiene ejecutándolo y leyendo la variable `answer`, lo que reduce errores aritméticos frente a la generación directa del resultado.

## Capacidades

- Generación de programas Python cortos a partir de enunciados de matemáticas escolares en ucraniano (program-of-thought).
- Resolución de problemas de quinto de primaria que cubren 29 habilidades definidas por el generador de plantillas del autor.
- Manejo de aritmética exacta con `Fraction` y `Decimal` en el código generado, lo que evita errores de redondeo en el resultado final.
- Salida estructurada en un bloque de código Python cuyo resultado se extrae de la variable `answer`.
- Autoconsistencia: el autor reporta resultados con self-consistency de 9 votos, lo que implica que el modelo puede muestrearse múltiples veces y votarse.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking explícito.
- Capacidad multilingüe limitada al ucraniano según la model card (language: uk).

## Casos de uso

- Evaluación académica de técnicas de destilación: el adaptador sirve como caso de estudio reproducible para comparar destilación con rejection sampling frente a ajuste supervisado directo en dominios matemáticos estrechos.
- Tutor de matemáticas de primaria en ucraniano: el modelo puede recibir un enunciado y devolver un programa que, ejecutado en un entorno controlado, produce la respuesta; útil en plataformas educativas que quieran mostrar el razonamiento paso a paso.
- Generación de ejercicios verificables: integrado en un pipeline que ejecute el código generado y valide el resultado contra una respuesta de referencia, permite filtrar automáticamente problemas y soluciones para bancos de ejercicios.
- Investigación en program-of-thought: sirve como baseline de 4B parámetros para estudiar hasta qué punto la estrategia PoT mejora la precisión aritmética frente a la respuesta directa en modelos pequeños.
- Prototipado de asistentes educativos en ucraniano: al ser un adaptador ligero (0,2 GB) sobre un base de 4B, puede desplegarse en una GPU de consumo para demos y pruebas de concepto sin infraestructura grande.
- Análisis de errores en modelos multilingües pequeños: el adaptador permite estudiar fallos de concordancia nominal y de formato de código en un dominio controlado, con datos sintéticos que cubren habilidades específicas.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Precisión de validación (split estratificado 20% de train.csv, 306 problemas), greedy | 97,71% |
| Precisión de validación, self-consistency con 9 votos | 98,04% |

No se han publicado resultados de benchmarks estándar (MMLU, GSM8K, HumanEval) en la información disponible. Las cifras anteriores corresponden únicamente al conjunto de validación interno del autor y no son comparables con benchmarks públicos.

## Requisitos de hardware

- El adaptador en sí ocupa 0,2 GB en disco; requiere cargar el modelo base MamayLM-Gemma-3-4B-IT-v1.0 (aproximadamente 8 GB en fp16, 4-5 GB en cuantización de 4 bits).
- Entrenamiento documentado en una única Tesla T4 (16 GB) con fp16 y Unsloth, lo que indica que el ajuste fino cabe en GPUs de gama media.
- Inferencia en fp16: cabe en GPUs de consumo con 8-12 GB de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4090) y en GPUs de datacenter (A100, H100) sin problema.
- Inferencia cuantizada a 4 bits: podría ejecutarse en GPUs con 6-8 GB de VRAM, aunque no se documentan cuantizaciones específicas del adaptador.
- Opciones de despliegue: PEFT con Transformers, Unsloth para carga rápida, y previsiblemente vLLM o TGI fusionando el adaptador con el base; no se documenta compatibilidad con llama.cpp u Ollama para este adaptador concreto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MamayLM-SFT-A (este) | 4B (base) + LoRA r=16 | No disponible | PoT matemáticas ucraniano | gemma | Hugging Face, 0 descargas |
| MamayLM-Gemma-3-4B-IT-v1.0 (base) | 4B | No disponible | Instrucción general en ucraniano | gemma | Hugging Face (INSAIT) |
| Qwen/Qwen3-4B-Instruct-2507 (profesor) | 4B | No disponible | Instrucción general multilingüe | no disponible en esta ficha | Hugging Face |
| Gemma 3 4B IT (original) | 4B | No disponible | Instrucción general multilingüe | gemma | Hugging Face (Google) |

La comparación relevante es con el modelo base: el adaptador no cambia el tamaño ni el contexto, solo especializa el comportamiento hacia PoT en matemáticas ucranianas. Frente a Qwen3-4B-Instruct-2507, que actúa como profesor en la generación de datos, no hay comparación directa de rendimiento publicada. No se dispone de datos de benchmarks para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Dominio muy estrecho: solo matemáticas de quinto de primaria en ucraniano; el rendimiento fuera de ese ámbito no está evaluado y previsiblemente será pobre.
- Las cifras de precisión (97,71% greedy, 98,04% con self-consistency) provienen de un split interno de 306 problemas, no de un benchmark público; pueden no generalizar.
- Riesgo de alucinación en el código generado: si el programa Python produce una excepción o un resultado distinto, la predicción falla; el autor mitiga esto con ejecución y verificación, pero el adaptador no garantiza código correcto.
- Dependencia del prompt exacto: la model card indica que se debe usar el formato `Тема: <skill_title>\nЗадача: <statement>` con la estrategia `pot` de `prompts.py`; desviarse de ese formato puede degradar el rendimiento.
- Licencia gemma: el uso comercial está sujeto a los Gemma Terms of Use, que imponen restricciones y obligaciones de atribución; conviene revisarlos antes de un despliegue en producción.
- Solo ucraniano: no se documenta soporte de otros idiomas, incluido el castellano.
- Repositorio sin descargas ni likes y con fecha de creación futura en los metadatos (2026-12-08), lo que sugiere un artefacto académico sin validación externa por parte de la comunidad.
- No se documentan sesgos específicos; al entrenarse con datos sintéticos y destilados, puede heredar sesgos del profesor Qwen3-4B-Instruct-2507 y del generador de plantillas.

## Enlaces

- Hugging Face: https://huggingface.co/DuloVod/hw4-ucu-mamaylm-sft-a-uk-math-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Profesor de datos: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Gemma 3 (familia): https://huggingface.co/google/gemma-3-4b-it
- Unsloth: https://github.com/unslothai/unsloth
