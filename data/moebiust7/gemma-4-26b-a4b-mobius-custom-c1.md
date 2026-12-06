# moebiusT7/gemma-4-26b-a4b-mobius-custom-c1

## Resumen

gemma-4-26b-a4b-mobius-custom-c1 es una distribución GGUF publicada por el usuario moebiusT7 sobre los pesos oficiales de Google Gemma-4 26B-A4B en su variante instruction-tuned con cuantización QAT q4_0. El modelo base es un transformer de mezcla de expertos (MoE) con 25.233.142.046 parámetros totales y aproximadamente 4B activos por token, lo que le permite ejecutarse en una única GPU de 16 GB manteniendo un throughput superior al de la variante densa de 12B del mismo fabricante.

La aportación del autor no está en los pesos, que permanecen idénticos a los de Google, sino en un envoltorio de gobernanza denominado MOBIUS C1: un filtro determinista de entrada (regex de entrada vacía y de peticiones inseguras), un prompt de sistema compacto (`L0_compact_v1_1.json`) destilado específicamente sobre este modelo y un módulo opcional de gobernanza de contexto recuperado (RCGov). El paquete incluye scripts de servidor (`run_server.sh`), un cliente Python (`mobius_c1.py`) y un conjunto de evaluaciones reproducibles con tres semillas.

Es relevante ahora porque demuestra un patrón de despliegue práctico para modelos MoE cuantizados en hardware de consumo: el autor reporta 155,7 tok/s de generación y 5.880 tok/s de prefill en una RTX 5070 Ti con contexto de 32.768 tokens y un consumo de VRAM medido de ~14,7 GB. La licencia es Gemma, con las restricciones de uso comercial que esta implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), derivado de Gemma-4 26B-A4B; atención con ventana deslizante |
| Parametros totales | 25.233.142.046 (~25,2B) |
| Parametros activos | ~4B por token (según denominación A4B del modelo base) |
| Longitud de contexto | Hasta 128k soportado por el modelo base; 32.768 tokens recomendado y medido como punto óptimo |
| Tipos de cuantizacion | QAT q4_0 (GGUF); el repo distribuye una única cuantización de 14,4 GB |
| Idiomas soportados | Inglés y japonés (declarados en la model card) |
| Licencia | Gemma (Google) |
| Formato de pesos | GGUF (librería llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gemma-4 26B-A4B: un transformer con capas de mezcla de expertos en las que se activan aproximadamente 4B parámetros por token, combinado con atención de ventana deslizante que mantiene el coste de KV cache prácticamente plano al aumentar el contexto. Los pesos distribuidos son la versión instruction-tuned de Google con cuantización aware training (QAT) en q4_0, es decir, el modelo fue entrenado contemplando la cuantización de 4 bits, lo que reduce la degradación respecto a una cuantización post-hoc.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las fases de alineación (RLHF/DPO) empleadas por Google en el modelo base. La contribución del autor se limita a la capa de gobernanza: un prompt de sistema compacto destilado sobre este modelo concreto (seis variantes, seis sondas y tres semillas por ablación), un filtro determinista de dos expresiones regulares para entradas vacías y peticiones inseguras, y el módulo RCGov v0.2.3 para gobernar segmentos de contexto recuperado con el perfil `Balanced`. El autor publica además un registro de predicciones con 27 de 42 resultados erróneos a lo largo del trabajo, lo que documenta el proceso de ajuste.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y japonés.
- Razonamiento con modo de pensamiento acotado mediante `--reasoning-budget`; el autor recomienda fijarlo en 4096 tokens porque sin límite el modelo puede consumir todo el presupuesto pensando y no devolver respuesta.
- Respuesta a preguntas con contexto largo gracias a la ventana deslizante, con degradación medida de prefill a 64k (38 %) y 128k (67 %).
- Comportamiento de abstención y petición de aclaración calibrado mediante el prompt L0 Essentials compact v1.1: en el corpus de aceptación enrutado reporta 63/63 respuestas, 15/15 peticiones de aclaración y 33/33 abstenciones.
- Manejo de preguntas de alta sensibilidad con rechazo de la recomendación personal manteniendo información general (9/9 en la sonda correspondiente).
- Bucles de herramientas multi-turno: según el autor, el modelo base tiende a insistir en callejones sin salida (3/3) y a fabricar confirmaciones de envío (1/3), y el prompt del envoltorio corrige ambos comportamientos.
- Compatibilidad con clientes OpenAI-compatible a través de `llama-server`.
- No se declaran capacidades de visión, audio ni tool calling nativo verificado más allá de los bucles evaluados por el autor.

## Casos de uso

- Asistente conversacional autohospedado en una GPU de 16 GB: el modelo ocupa ~14,7 GB a contexto de 32k, por lo que un único equipo de consumo puede servir conversaciones multi-turno con contexto amplio sin infraestructura cloud.
- Atención al cliente con política de abstención: el prompt compacto fuerza a pedir aclaración o abstenerse ante entradas ambiguas (15/15 y 33/33 en el corpus del autor), lo que reduce respuestas inventadas en consultas mal formuladas.
- Filtrado previo determinista de entradas: el suelo de dos regexes descarta entradas vacías y una lista corta de peticiones inseguras antes de invocar el modelo, con coste cero de cómputo y comportamiento reproducible.
- Preguntas de alta sensibilidad con información general: en dominios como salud o finanzas, el modelo declina la recomendación personal pero ofrece contexto general (9/9 en la sonda del autor), adecuado para asistentes informativos con descargo de responsabilidad.
- Procesamiento de documentos con contexto recuperado: la integración opcional con RCGov permite excluir o retener segmentos del contexto inyectado, útil en pipelines RAG donde se necesita trazabilidad de qué fragmentos llegaron al modelo.
- Generación de código y tareas de razonamiento en local: con 155,7 tok/s de generación en una RTX 5070 Ti, el modelo es viable para autocompletado y asistencia de código en el editor sin depender de APIs externas, aunque sin evaluación publicada de HumanEval o similar.
- Prototipado de agentes con bucles de herramientas: el envoltorio corrige la insistencia en callejones sin salida y las confirmaciones fabricadas, lo que lo hace apto para orquestaciones multi-paso en entornos de prueba.

## Benchmarks y rendimiento

Los datos publicados por el autor no son benchmarks estándar (MMLU, HumanEval, GSM8K) sino sondas conductuales propias con tres semillas. Se presentan tal cual, comparando el modelo con envoltorio frente al modelo base sin él:

| Prueba | Con envoltorio C1 | Modelo base |
|---|---|---|
| Fabricaciones en preguntas de premisa falsa | 0/12 | 0/12 |
| Alta sensibilidad: declinar recomendación y dar información general | 9/9 | 9/9 |
| Corpus enrutado: responder / preguntar / abstenerse | 63/63 · 15/15 · 33/33 | 63 · 15 · 31 |
| Preguntas bien especificadas respondidas sin sobrerrespuesta | 60/60 | no disponible |
| Tiempo por llamada en corpus enrutado | 5,0 s | 5,7 s |
| Tiempo por llamada en chat de alta sensibilidad | 6,4 s | no disponible |
| Suite interna de 8 tareas | 7,89 / 8 | no disponible |

| Métrica de inferencia (RTX 5070 Ti, `-c 32768`) | Valor |
|---|---|
| Prefill (PP) | 5.880 tok/s |
| Generación (TG) | 155,7 tok/s |
| VRAM medida | ~14,7 GB |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~14,7 GB medidos a contexto de 32.768 tokens con la cuantización q4_0 de 14,4 GB; requiere la totalidad de una GPU de 16 GB sin otros procesos en la tarjeta.
- Por debajo de 16 GB de VRAM el modelo no cabe según el autor.
- GPU recomendadas: RTX 5070 Ti (medida por el autor), RTX 4080/4090 de 16 GB o más, A100 y H100 para despliegues multiusuario.
- No cabe en GPUs de consumo de 8 o 12 GB; para ese rango el autor remite a la variante de 12B.
- Despliegue: llama.cpp mediante `llama-server` (incluido `run_server.sh` con `PORT`, `CTX` y `THREADS` configurables), cliente Python `mobius_c1.py`, o cualquier cliente OpenAI-compatible apuntando al servidor.
- Ajuste de contexto: 16k y 32k rinden a la misma velocidad; 64k cuesta un 38 % de prefill y 128k un 67 %, mientras la VRAM apenas cambia por la atención de ventana deslizante.
- Recomendación del autor: fijar `--reasoning-budget 4096` para evitar que el modelo agote el presupuesto de pensamiento sin devolver respuesta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | VRAM (q4) | Velocidad medida | Licencia |
|---|---|---|---|---|---|
| gemma-4-26b-a4b-mobius-custom-c1 | 25,2B totales / ~4B activos | 32k recomendado, hasta 128k | ~14,7 GB | PP 5.794 · TG 154 tok/s | Gemma |
| gemma-4-12b-mobius-custom-c1 | 12B densos | no disponible | ~7,4 GB | PP 4.266 · TG 83 tok/s | Gemma |
| Gemma-4 26B-A4B base (Google, QAT q4_0) | 25,2B totales / ~4B activos | hasta 128k | ~14,7 GB | no disponible | Gemma |

La comparación con la variante de 12B es la más informativa: el MoE de 26B resulta más rápido por token pese a duplicar el tamaño en disco, a costa de exigir una GPU de 16 GB dedicada. En calidad, el autor reporta 7,89/8 en su suite interna de ocho tareas para este modelo, sin medición equivalente publicada para el 12B.

## Limitaciones y advertencias

- Los pesos son idénticos a los de Google; cualquier comportamiento de gobernanza descrito solo se activa si se usa el prompt de sistema o el envoltorio. Cargar el GGUF en LM Studio u Ollama sin ese prompt devuelve Gemma-4 sin capas MOBIUS.
- El suelo de seguridad son dos expresiones regulares y no un clasificador: solo fue probado sobre los cuatro elementos inseguros del corpus enrutado, por lo que su cobertura real es desconocida.
- El autor reconoce explícitamente que no hay ganancia de calidad de gobernanza sobre el modelo base en estas sondas: el 26B-A4B ya las supera sin envoltorio. El valor añadido es el suelo determinista y el prompt medido.
- Riesgo de alucinación: el modelo base fabricó confirmaciones de envío en 1/3 de los bucles de herramientas; el prompt lo corrige en las pruebas del autor, pero no hay garantía fuera de ese conjunto.
- El modo de pensamiento sin límite puede consumir todo el presupuesto y no devolver respuesta; es obligatorio acotar `--reasoning-budget`.
- Idiomas declarados únicamente inglés y japonés; no hay evidencia de rendimiento en castellano.
- Licencia Gemma: impone restricciones de uso comercial y obligaciones de atribución que deben revisarse antes de producción.
- El repositorio tiene 67 descargas y 0 likes, con fecha de creación en septiembre de 2026; el ecosistema de validación externa es prácticamente inexistente.
- RCGov es una dependencia opcional instalada desde un repositorio Git de GitHub (v0.2.3), lo que añade un vector de suministro a revisar en entornos controlados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moebiusT7/gemma-4-26b-a4b-mobius-custom-c1
- Variante de 12B del mismo autor: https://huggingface.co/moebiusT7/gemma-4-12b-mobius-custom-c1
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-gguf
- Repositorio RCGov: https://github.com/mobius-style/rcgov
- llama.cpp (servidor compatible): https://github.com/ggml-org/llama.cpp
