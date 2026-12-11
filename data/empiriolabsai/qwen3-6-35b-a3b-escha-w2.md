# empiriolabsai/Qwen3.6-35B-A3B-Escha-W2

## Resumen

Escha-W2 es una cuantización de 2 bits del modelo Qwen3.6-35B-A3B, un transformer de tipo Mixture-of-Experts con 256 expertos desarrollado originalmente por Qwen. La build corre a cargo de Escha Labs, que aplica su esquema propietario `eschamoe` (mezcla de 2 y 3 bits por proyección, con capas densas en int8) para reducir el peso en disco a 12,3 GB y permitir la inferencia en una única GPU de consumo de 24 GB, o incluso de 16 GB con concesiones de concurrencia o contexto.

El repositorio analizado es un mirror sin modificaciones de EschaLabs/Qwen3.6-35B-A3B-Escha-W2, publicado por empiriolabsai. Incluye únicamente los pesos cuantizados, tokenizer y configuración; los runtimes de servicio (SGLang y ZML) viven en un repositorio aparte. La relevancia actual radica en que demuestra que un MoE de 35B con 256 expertos puede servirse localmente con una API compatible con OpenAI en hardware de gama consumer, manteniendo cifras de código y razonamiento cercanas a las del modelo en FP8.

La model card reporta HumanEval+ pass@1 de 92,07, MMLU-Pro de 80,9 y MATH-500 de 93,8, lo que sitúa la cuantización como una opción viable para despliegues de código y razonamiento en estaciones de trabajo con una sola GPU, sin depender de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (qwen3_5_moe), 256 expertos |
| Parametros totales | 7.300.654.928 (pesos safetensors del repo cuantizado); modelo base Qwen3.6-35B-A3B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona restricciones de contexto en GPUs de 16 GB, pero no cifra la ventana) |
| Tipos de cuantizacion | 2 bits en expertos (mezcla 2/3 bits por proyección, esquema `eschamoe`); capas densas en int8 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con config.json, tokenizer, vocab.json, merges.txt y plantillas .jinja) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts con 256 expertos, etiquetado en Hugging Face como `qwen3_5_moe`. La versión Escha-W2 no reentrena el modelo: aplica una cuantización post-entrenamiento con un esquema mixto que asigna 2 o 3 bits por proyección en las capas de expertos y mantiene las capas densas en int8. El resultado son 12,3 GB en disco y 7.300.654.928 parámetros almacenados en safetensors.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original, ya que la model card del mirror no detalla el proceso de entrenamiento de Qwen3.6-35B-A3B. La innovación técnica destacable es el esquema de cuantización `eschamoe` combinado con dos runtimes: SGLang (con soporte de concurrencia, tool calling, salida estructurada y parser de razonamiento) y ZML (binario único sin Python, con fusión de 16 pasos de decodificación por dispatch y argmax en dispositivo). Según la model card, ZML ofrece entre un 15 y un 26 % más de velocidad de decodificación en respuestas largas sobre RTX 5090 o 3090, un 8-11 % en 5080 y un 2-5 % en 4090, con empate en 5060 Ti, siempre que se use `temperature: 0`.

## Capacidades

- Generación de texto conversacional en inglés.
- Generación y razonamiento sobre código: HumanEval+, CRUXEval-O y LiveCodeBench v6 evaluados.
- Razonamiento matemático y de conocimiento general, con modo de razonamiento activable (thinking-on) y presupuesto de tokens limitado.
- Razonamiento de sentido común (Commonsense-6).
- Soporte de tool calling y salida estructurada a través del runtime SGLang.
- Parser de razonamiento integrado en SGLang.
- Servicio mediante API compatible con OpenAI en el puerto 30000.
- Despliegue nativo en Apple Silicon vía MLX con escha-mlx, leyendo los pesos directamente sin conversión.
- No se documentan capacidades de visión, audio ni otros modos multimodales.

## Casos de uso

- Asistencia de código en local: el modelo alcanza 92,07 de pass@1 en HumanEval+ en modo greedy sin thinking, por lo que puede usarse como autocompletado y generación de funciones en un IDE con una sola GPU de 24 GB, sin enviar código a servicios externos.
- Revisión y razonamiento sobre código existente: con 61,75 de accuracy en CRUXEval-O, es adecuado para tareas de ejecución mental de fragmentos y detección de errores lógicos en pipelines de integración continua.
- Atención al cliente automatizada en inglés: el modelo sirve conversaciones multi-turno mediante la API compatible con OpenAI del runtime SGLang, con soporte de tool calling para consultar sistemas internos.
- Despliegue en estaciones de trabajo con GPU consumer: al ocupar 12,3 GB en disco y caber en una RTX 4090 o 5090, permite montar un asistente interno sin infraestructura de servidor dedicada.
- Prototipado en Apple Silicon: mediante escha-mlx, los pesos se sirven nativamente en MLX sobre macOS, lo que facilita el desarrollo en portátiles Mac antes de pasar a producción en Linux.
- Evaluación de cuantizaciones de 2 bits: como referencia de retención frente a FP8 en LiveCodeBench v6 (62,64 pass@1 en el subconjunto de 182 problemas), sirve para estudiar la pérdida de calidad de esquemas de muy baja precisión en MoE.
- Razonamiento matemático con presupuesto controlado: con 93,8 en MATH-500 en modo thinking-on con presupuesto limitado, encaja en tareas de resolución de problemas donde se necesita acotar el coste de cómputo por consulta.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo en la model card (no verificados de forma independiente):

| Benchmark | Metrica | Resultado | Configuracion |
|---|---|---|---|
| HumanEval+ | pass@1 | 92,07 | greedy, thinking-off |
| CRUXEval-O | accuracy (n=800) | 61,75 | no especificada |
| LiveCodeBench v6 (release_v6, N=182) | pass@1 | 62,64 | subconjunto, retención vs FP8 |
| Commonsense-6 (avg) | accuracy | 76,06 | thinking-off |
| MMLU-Pro | accuracy | 80,9 | 5-shot CoT, thinking-on |
| MATH-500 | accuracy | 93,8 | thinking-on, presupuesto limitado |
| GPQA-Diamond | accuracy | 77,8 | thinking-on |

## Requisitos de hardware

- VRAM mínima: 16 GB (por ejemplo, RTX 5060 Ti), con la condición de reducir concurrencia o contexto; 24 GB recomendados.
- GPUs compatibles: NVIDIA Ampere (sm_80) hasta Blackwell (sm_120); el runtime ZML requiere los 24 GB que declara y falla con HTTP 500 en tarjetas de 16 GB con prompts largos.
- Cabe en GPU consumer: sí, en RTX 4090, 5090, 5080, 5060 Ti y equivalentes con al menos 16 GB.
- Plataforma: Linux x86-64 con glibc >= 2.28 (Ubuntu 20.04+, RHEL/Rocky/Alma 8+), wheel `manylinux_2_28`; solo se necesita driver NVIDIA, no toolkit CUDA.
- Python 3.12 para el motor SGLang; el motor ZML no requiere Python.
- Opciones de despliegue: SGLang (recomendado, con concurrencia, tool calling y salida estructurada), ZML (binario único, sin dependencias) y escha-mlx en Apple Silicon.
- Throughput medido: ZML alcanza 218 tok/s a `temperature: 0` frente a 102 tok/s a `0.6` en una respuesta de 512 tokens sobre RTX 4090; el primer arranque de ZML compila grafos (75-145 s en 4090, minutos en 16 GB) frente a unos 33 s de SGLang.
- No se dispone de cifras de latencia para SGLang en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Escha-W2 | 7.300.654.928 almacenados (base 35B MoE) | no disponible | apache-2.0 | Hugging Face (mirror) | Cuantización 2 bits, 12,3 GB en disco, API OpenAI |
| Qwen/Qwen3.6-35B-A3B (FP8) | 35B MoE | no disponible | apache-2.0 | Hugging Face | Referencia de calidad usada para medir retención en LiveCodeBench v6 |
| EschaLabs/Qwen3.6-35B-A3B-Escha-W2 | idénticos | no disponible | apache-2.0 | Hugging Face | Repositorio original del que este es mirror sin modificaciones |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoría en la información proporcionada, por lo que no se puede comparar rendimiento entre ellos.

## Limitaciones y advertencias

- Modelo solo en inglés; no se documenta soporte multilingüe.
- La cuantización de 2 bits puede degradar la calidad frente al modelo en FP8; la propia model card mide la retención en LiveCodeBench v6, lo que sugiere que la pérdida existe y se cuantifica.
- En GPUs de 16 GB hay que elegir entre concurrencia o contexto, y ZML falla con HTTP 500 en prompts largos en esas tarjetas.
- El rendimiento de ZML depende de la tarjeta y solo se mantiene con `temperature: 0`; con temperatura positiva cae aproximadamente 2,15× en RTX 4090.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan medidas específicas de mitigación.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar los textos de terceros incluidos en `THIRD_PARTY_LICENSES/` del repositorio original.
- El repositorio es un mirror; para soporte, actualizaciones o incidencias debe consultarse el repositorio original de EschaLabs.
- No se dispone de información sobre sesgos conocidos del modelo base.

## Enlaces

- Hugging Face (mirror): https://huggingface.co/empiriolabsai/Qwen3.6-35B-A3B-Escha-W2
- Repositorio original: https://huggingface.co/EschaLabs/Qwen3.6-35B-A3B-Escha-W2
- Runtime de Escha Labs: https://huggingface.co/EschaLabs/escha-runtime-qwen3moe
- Runtime MLX para Apple Silicon: https://github.com/EschaLabs/escha-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Sitio de Escha Labs: https://eschalabs.com/
