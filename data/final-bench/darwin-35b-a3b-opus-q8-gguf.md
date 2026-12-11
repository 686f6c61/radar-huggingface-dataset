# FINAL-Bench/Darwin-35B-A3B-Opus-Q8-GGUF

## Resumen

Darwin-35B-A3B-Opus-Q8-GGUF es la cuantizacion oficial en formato GGUF Q8_0 del modelo Darwin-35B-A3B-Opus, desarrollado por FINAL-Bench (con cuantizacion a cargo de VIDRAFT). Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 34.660.610.688 parametros totales y aproximadamente 3.000 millones de parametros activos por token, construido sobre la familia Qwen 3.5 y sometido a un proceso de fusion evolutiva por capas (evolutionary layer-wise merge) con destilacion de razonamiento de Claude Opus. El resultado es un modelo orientado a razonamiento de nivel avanzado y a tareas de agente con codigo.

El modelo resuelve el problema de obtener capacidades de razonamiento cercanas a las de modelos propietarios de gran tamano manteniendo un coste de inferencia propio de un modelo de 3B activos. Con una ventana de contexto declarada de 262.000 tokens, soporte para tool calling y capacidades multilingues en mas de 200 idiomas, esta pensado para despliegues de agentes de codigo, atencion al cliente y analisis de documentos largos.

Esta version Q8_0 ocupa aproximadamente 37 GB repartidos en tres shards y ofrece, segun el autor, una calidad practicamente sin perdida respecto al BF16 original (en torno al 99,9 %). Frente a los 65,5 GB del modelo base, permite ejecutar el modelo en una A100 de 40 GB, en un Mac con 64 GB de memoria unificada o en dos RTX 4090, usando llama.cpp, Ollama o LM Studio. La licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), familia Qwen 3.5 |
| Parametros totales | 34.660.610.688 |
| Parametros activos | ~3.000 millones (A3B) |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantizacion | Q8_0 (esta version); el modelo base admite otras cuantizaciones GGUF |
| Idiomas soportados | en, zh, ko, ja, de, fr, es, ru, ar y multilingue (201 idiomas declarados) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (3 shards, ~37 GB); el modelo base en safetensors (BF16, 65,5 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas Mixture-of-Experts, heredera de Qwen 3.5, con 34,66 mil millones de parametros totales de los que solo unos 3 mil millones se activan por token. El modelo no se entrena desde cero: se construye mediante una fusion evolutiva capa por capa (darwin-v5, layer-wise merge) sobre el modelo base Darwin-35B-A3B-Opus, combinando checkpoints y aplicando destilacion de trazas de razonamiento de Claude Opus. La model card no detalla el volumen de tokens de entrenamiento ni la composicion exacta del dataset.

Las innovaciones tecnicas destacadas por el autor son la fusion evolutiva por capas, la destilacion de razonamiento desde un modelo propietario y el soporte nativo de contexto de 262K tokens. El modelo incorpora etiquetas think para modo de razonamiento explicito, tal como se describe en la model card. No se detallan en la informacion disponible innovaciones como atencion lineal o decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional y razonamiento de nivel avanzado, incluyendo preguntas de posgrado (GPQA Diamond).
- Razonamiento explicito mediante etiquetas think.
- Generacion y comprension de codigo, con orientacion a agentes de codificacion (coding-agent).
- Soporte de tool calling y function calling.
- Soporte de agentes y razonamiento multi-paso.
- Capacidades multilingues en 201 idiomas, con enfasis en ingles, chino, coreano, japones, aleman, frances, espanol, ruso y arabe.
- Manejo de contexto largo de hasta 262K tokens.
- Destilacion de razonamiento de Claude Opus, que aporta estilo y profundidad de razonamiento.

## Casos de uso

- Agentes de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD y entornos de desarrollo para revisar, generar y refactorizar codigo con tool calling, aprovechando sus 3B parametros activos para mantener baja la latencia por token.
- Atencion al cliente automatizada: gestiona conversaciones multi-turno con contexto muy largo (262K tokens), lo que permite mantener el historial completo de un cliente sin truncar.
- Analisis de documentos extensos: resumen y extraccion de informacion de contratos, informes o bases de codigo que superan ampliamente la ventana de modelos convencionales.
- Razonamiento cientifico y tecnico: respuesta a preguntas de nivel de posgrado (GPQA Diamond) en dominios de fisica, quimica y biologia, util en asistentes de investigacion.
- Despliegue local en hardware de consumo: gracias al formato GGUF Q8_0, puede ejecutarse en un Mac de 64 GB o en dos RTX 4090, habilitando asistentes privados sin conexion.
- Traduccion y atencion multilingue: cobertura de 201 idiomas para soporte internacional, localizacion de contenido y analisis de feedback en multiples lenguas.
- Agentes autonomos con razonamiento multi-paso: orquestacion de tareas que requieren planificacion, uso de herramientas y verificacion intermedia.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Tarea | Metrica | Valor |
|---|---|---|---|
| GPQA Diamond | Razonamiento de nivel de posgrado | Accuracy | 90,0 |
| MMMLU | Conocimiento multilingue | Accuracy | 85,0 |

No se han publicado en la informacion disponible resultados de otros benchmarks como MMLU, HumanEval o GSM8K, ni comparaciones directas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: ~37 GB en Q8_0 (frente a 65+ GB del BF16 original).
- GPU recomendadas: A100 40 GB, A100 80 GB, H100; tambien valido en 2x RTX 4090.
- Cabe en consumer GPU: si, en configuraciones de dos RTX 4090 (24 GB cada una); en una sola GPU de consumo de 24 GB no cabe en Q8_0, aunque cuantizaciones menores del modelo base podrian hacerlo.
- Memoria unificada: funciona en Mac con 64 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio (formato GGUF); el modelo base admite Transformers, vLLM y SGLang.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser MoE con 3B activos, el coste por token es sustancialmente menor que el de un modelo denso de 35B.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Darwin-35B-A3B-Opus-Q8-GGUF | 34,66B | ~3B | 262K | Apache 2.0 | GGUF Q8_0 |
| Darwin-35B-A3B-Opus (BF16) | 34,66B | ~3B | 262K | Apache 2.0 | safetensors |
| Darwin-35B-ZTC-ColdWeight | 35B | no disponible | no disponible | no disponible | GGUF (POCKET) |
| Darwin-31B-Opus | 31B | denso (no confirmado) | no disponible | no disponible | no disponible |

La comparativa con modelos de otras familias (Qwen 3.5 original, Llama, Mistral) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks (GPQA 90,0 y MMMLU 85,0) estan declarados por el autor y no han sido verificados de forma independiente.
- Al ser un modelo fusionado y destilado, puede heredar sesgos de los checkpoints de origen y del modelo profesor (Claude Opus); no se detallan evaluaciones de sesgo.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en contextos largos y en dominios especializados.
- El modo de razonamiento con etiquetas think puede aumentar la latencia y el consumo de tokens si no se controla.
- La cobertura de 201 idiomas es una declaracion del autor; la calidad real por idioma no esta cuantificada.
- El contexto de 262K tokens requiere memoria adicional para la cache KV, lo que puede superar la VRAM estimada solo para pesos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion y las condiciones del modelo base Qwen 3.5 subyacente.
- No se documentan en la informacion disponible el volumen de datos de entrenamiento ni las tecnicas de alineacion (RLHF/DPO) empleadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FINAL-Bench/Darwin-35B-A3B-Opus-Q8-GGUF
- Modelo base: https://huggingface.co/FINAL-Bench/Darwin-35B-A3B-Opus
- Demo del modelo base: https://huggingface.co/spaces/FINAL-Bench/Darwin-35B-A3B-Opus
- Cuantizacion alternativa (bartowski): https://huggingface.co/bartowski/FINAL-Bench_Darwin-35B-A3B-Opus-GGUF
- Darwin-35B-ZTC-ColdWeight: https://huggingface.co/FINAL-Bench/Darwin-35B-ZTC-ColdWeight
- POCKET Darwin-35B-ZTC-ColdWeight: https://huggingface.co/FINAL-Bench/POCKET-Darwin-35B-ZTC-ColdWeight
- Demo CPU POCKET: https://huggingface.co/spaces/FINAL-Bench/POCKET-35B-CPU
- Coleccion POCKET: https://huggingface.co/collections/FINAL-Bench/pocket-models-6a618ee5d23eafb7e185a5c6
- POCKET-35B-GGUF: https://huggingface.co/FINAL-Bench/POCKET-35B-GGUF
- POCKET-KR-MLX: https://huggingface.co/FINAL-Bench/POCKET-KR-MLX
- POCKET-EN-GGUF: https://huggingface.co/FINAL-Bench/POCKET-EN-GGUF
- Darwin-4B-Opus: https://huggingface.co/FINAL-Bench/Darwin-4B-Opus
- Darwin-4B-David: https://huggingface.co/FINAL-Bench/Darwin-4B-David
- Darwin-4B-Genesis: https://huggingface.co/FINAL-Bench/Darwin-4B-Genesis
- Darwin-9B-Opus: https://huggingface.co/FINAL-Bench/Darwin-9B-Opus
- Demo Darwin-9B-Opus: https://huggingface.co/spaces/FINAL-Bench/Darwin-9B-Opus
- Darwin-31B-Opus: https://huggingface.co/FINAL-Bench/Darwin-31B-Opus
- Demo Darwin-31B-Opus: https://huggingface.co/spaces/FINAL-Bench/Darwin-31B-Opus
- Leaderboard FINAL Bench: https://huggingface.co/spaces/FINAL-Bench/Leaderboard
- Leaderboard ALL Bench: https://huggingface.co/spaces/FINAL-Bench/all-bench-leaderboard
- Paper de referencia: arxiv:2605.14386
