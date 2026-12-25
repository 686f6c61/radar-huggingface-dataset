# jamescaden/DudZ-Kestrel-Archer-Algorithms-T2-Experimental

## Resumen

DudZ Kestrel and Archer Algorithms T2 es un par de checkpoints de 1.5B parámetros derivados de la familia Qwen2, publicados por el usuario jamescaden bajo el paraguas del proyecto DudZ. Se trata de un experimento controlado de ajuste fino (fine-tuning) sobre mezclas de modelos de código y razonamiento matemático: Kestrel y Archer. Cada checkpoint se entrenó de forma independiente con los mismos 400 ejemplos repartidos en 20 plantillas, modificando 112 tensores en cada caso.

El detalle crucial es que el autor lo publica explícitamente como **resultado negativo**: ambos checkpoints entrenados suspendieron los 18 tests de programa completo del banco de pruebas original, con 0/18 aciertos frente a 6/18 (Kestrel control) y 7/18 (Archer control). Las respuestas muy cortas (mediana de 0.27 s frente a 10-13 s de los controles) contenían funciones incompletas, expresiones truncadas o Python inválido. El autor recomienda usar la release separada *Kestrel Algorithms Q5* para tareas reales y emplear esta solo para investigar regresiones en generación de código.

Se distribuye principalmente en formato GGUF (Q4/Q5, cuantización con pérdida respecto a BF16) y en una carpeta Transformers con los checkpoints pre-cuantización. La licencia declarada es Apache 2.0, con avisos MIT adicionales de los modelos fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen2, según tags y modelo base) |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4 y Q5 (Q5_K_M referenciado en los resultados); BF16 pre-cuantización en carpeta Transformers; formato comprimido propietario Osmium (.dosm) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con avisos MIT de modelos fuente) |
| Formato de pesos | safetensors, GGUF, Osmium (.dosm) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de un transformer denso de la familia Qwen2, heredada del linaje de Archer-Code-1.5B y Qwen2.5 Math. El proyecto combina cinco modelos fuente de 1.5B: Fate-Zero/Archer-Code-1.5B, agentica-org/DeepCoder-1.5B-Preview, Zyphra/ZR1-1.5B, deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B y agentica-org/DeepScaleR-1.5B-Preview. El padre de Kestrel parte de Archer e incorpora canales seleccionados de los otros cuatro modelos; Archer T2 es un ajuste independiente sin la transferencia de Kestrel.

El entrenamiento de ambos checkpoints usó exactamente los mismos 400 ejemplos repartidos en 20 plantillas, propagando el gradiente a 112 tensores por modelo. No se documenta en la model card el número total de tokens de entrenamiento ni si hubo RLHF o DPO. El resultado fue un colapso de la generación: respuestas muy breves (mediana de 0.27 s) con funciones incompletas o código inválido, que hizo que ambos fallaran los 18 tests de programa completo del banco de pruebas.

## Capacidades

- Generación de texto en modo conversacional (pipeline `text-generation`, tag `conversational`).
- Generación de código: el dominio objetivo era código y algoritmos, pero en esta release el rendimiento en programa completo es 0/18 en el banco de pruebas del autor.
- Razonamiento matemático: los controles acertaron 8/18 (Kestrel control) y 11/18 (Archer control) en tareas numéricas; los checkpoints T2 acertaron 0/18 y 1/18.
- Tool calling / function calling: no disponible en la información proporcionada.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidad especial: etiquetas think heredadas del linaje DeepSeek-R1 (según modelos base), aunque no se documenta su comportamiento en esta release.
- Modo "resultado negativo": utilidad principal es reproducir y analizar la regresión, no la generación fiable de programas.

## Casos de uso

- Análisis de regresiones en fine-tuning: usar los checkpoints T2 y sus controles para estudiar por qué un ajuste con 400 ejemplos colapsa la generación de código y comparar con el baseline.
- Investigación de modo de fallo por respuestas truncadas: medir longitud de respuesta, validez sintáctica de Python y tasa de funciones incompletas para caracterizar el fallo.
- Evaluación de cuantización OSMIUM: comparar pesos Q4/Q5 con BF16 pre-cuantización y validar la pérdida de calidad en un benchmark reproducible.
- Estudios sobre mezcla de modelos (model merging): reproducir la composición Archer + canales seleccionados de DeepCoder, ZR1, DeepSeek-R1-Distill y DeepScaleR para analizar transferencia de 112 tensores.
- Banco de pruebas para lectores de formato DudZ/Osmium: validar que un lector .dosm abre correctamente los archivos comprimidos frente a un lector GGUF convencional.
- Benchmark local de throughput en llama.cpp: el autor reporta ~430-437 tokens/s en código en su entorno; utilizable para calibrar rendimiento y latencia entre checkpoints.
- Educación en ingeniería de código IA: ejemplo documentado de un resultado negativo publicado con transparencia y pruebas reproducibles.

## Benchmarks y rendimiento

Resultados del banco de pruebas original del autor (solo cuantización Q5):

| Checkpoint Q5 Osmium | Programas completos /18 | Llamadas correctas /284 | Tareas numéricas /18 | Tokens de código/s | Respuesta mediana |
|---|---:|---:|---:|---:|---:|
| Kestrel control | 6 | 146 | 8 | 436.3 | 13.78 s |
| Archer control | 7 | 134 | 11 | 437.1 | 10.32 s |
| Kestrel T2 | 0 | 23 | 0 | 430.1 | 0.27 s |
| Archer T2 | 0 | 18 | 1 | 432.2 | 0.27 s |

Las puntuaciones T2 corresponden a la prueba comprimida original y no incluyen bucle de reparación. Las métricas de benchmarks genéricos (MMLU, HumanEval, GSM8K) no están disponibles en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible; el autor advierte explícitamente que el recuento de parámetros no está verificado y no debe inferirse del tamaño de pesos. Los modelos base son de 1.5B, lo que sugiere rangos habituales de unos 1-2 GB en Q4/Q5, pero este dato no está documentado en la ficha.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible con datos verificados; el tamaño del repo (12.2 GB) incluye pesos GGUF, Osmium y safetensors de ambos checkpoints y cuantizaciones, no solo el modelo.
- Opciones de despliegue: cliente llama.cpp compatible con Qwen2 usando un único GGUF con plantilla de chat embebida (no requiere modelo padre). No se documenta despliegue con vLLM, TGI ni Ollama. Para archivos .dosm se requiere el lector DudZ correspondiente (un lector GGUF convencional no puede abrirlos).
- Latencia y throughput: en el entorno del autor, ~430-437 tokens/s en generación de código y respuesta mediana de 0.27 s para los checkpoints T2. La latencia depende del runtime y el hardware locales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en banco del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kestrel T2 (esta release) | no disponible verificado | no disponible | 0/18 programas, 23/284 llamadas | Apache 2.0 | Hugging Face |
| Archer T2 (esta release) | no disponible verificado | no disponible | 0/18 programas, 18/284 llamadas | Apache 2.0 | Hugging Face |
| Kestrel control (baseline) | no disponible verificado | no disponible | 6/18 programas, 146/284 llamadas | Apache 2.0 | Hugging Face |
| Kestrel Algorithms Q5 (release recomendada) | no disponible verificado | no disponible | recomendada por el autor para uso real | Apache 2.0 | Hugging Face |

Los modelos base individuales (Archer-Code-1.5B, DeepCoder-1.5B-Preview, ZR1-1.5B, DeepSeek-R1-Distill-Qwen-1.5B, DeepScaleR-1.5B-Preview) son de 1.5B parámetros según los propios nombres; no hay datos de benchmarks suyos en la información disponible.

## Limitaciones y advertencias

- Resultado negativo: ambos checkpoints T2 fallan los 18 tests de programa completo del banco del autor; no usar como modelo de código en producción.
- Respuestas truncadas e incompletas: medianas de 0.27 s con funciones o expresiones incompletas, Python inválido o resultados incorrectos; los aciertos parciales son mínimos (23 y 18 llamadas de 284).
- Riesgo de alucinación y código no ejecutable: el autor advierte de no ejecutar nunca código generado sin revisar fuera de un entorno de pruebas aislado.
- Sin bucle de reparación incluido: los resultados no contemplan autoreparación.
- Cuantización con pérdida: los GGUF Q4 y Q5 degradan respecto a BF16.
- Restricción de formato: los .dosm de Osmium no se abren con lectores GGUF convencionales; requieren el lector DudZ correspondiente y conservar el nombre de archivo para distinguir variantes con metadatos compartidos.
- Licencias heredadas: aunque la licencia declarada es Apache 2.0, deben conservarse los avisos MIT de DeepSeek y Agentica DeepScaleR con los archivos.
- Idiomas soportados no disponibles; no se puede asumir multilingüismo.
- El recuento de parámetros no está verificado; no inferir tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jamescaden/DudZ-Kestrel-Archer-Algorithms-T2-Experimental
- Release recomendada para uso real: https://huggingface.co/jamescaden/Kestrel-Algorithms-Q5
- Modelos fuente:
  - https://huggingface.co/Fate-Zero/Archer-Code-1.5B
  - https://huggingface.co/agentica-org/DeepCoder-1.5B-Preview
  - https://huggingface.co/Zyphra/ZR1-1.5B
  - https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
  - https://huggingface.co/agentica-org/DeepScaleR-1.5B-Preview
