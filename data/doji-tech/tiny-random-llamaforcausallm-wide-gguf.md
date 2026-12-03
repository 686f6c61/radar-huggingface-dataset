# doji-tech/tiny-random-LlamaForCausalLM-Wide-GGUF

## Resumen

`doji-tech/tiny-random-LlamaForCausalLM-Wide-GGUF` no es un modelo de lenguaje entrenado, sino un conjunto de artefactos de prueba (fixtures) publicado por doji-tech para validar el motor de inferencia del paquete de Unity `tools.doji.transformers`. Se trata de un `LlamaForCausalLM` de solo 2 capas y 13,76 millones de parametros con pesos completamente aleatorios, exportado a GGUF en doce variantes de cuantizacion distintas (IQ1_M, IQ2_XXS, IQ3_S, MXFP4, TQ2_0, entre otras). Su proposito es verificar que la implementacion C# de deserializacion y dequantizacion de bloques GGUF produce los mismos logits que la referencia de transformers con `gguf-py`.

La particularidad tecnica es que cada fila de sus matrices contiene bloques completos de 256 valores (de ahi el sufijo "Wide"), lo que permite ejercitar los tipos de peso GGUF que operan con bloques de 256 elementos. El tokenizador no es propio: reutiliza el de `HuggingFaceTB/SmolLM2-135M-Instruct` bajo licencia Apache 2.0.

Es relevante unicamente en el contexto de desarrollo de runtimes de inferencia alternativos (Unity, C#, motores embebidos): sirve como test de conformidad reproducible, no como modelo utilizable para generar texto coherente. Cualquier uso generativo produce salida aleatoria por construccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (LlamaForCausalLM), 2 capas, hidden size 256 |
| Parametros totales | 13.763.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S, IQ4_NL, IQ4_XS, MXFP4, TQ1_0, TQ2_0 (matrices); normas en F32 |
| Idiomas soportados | no disponible (tokenizador de SmolLM2-135M-Instruct; salida aleatoria) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (12 ficheros, uno por tipo de cuantizacion) |

## Arquitectura y entrenamiento

Arquitectura Llama clasica (decoder-only con atencion multi-cabeza, RMSNorm y SwiGLU) reducida a 2 capas y dimension oculta 256, generada por el script `tools/causal_lm/make_models.py tiny --arch llama_wide` del repositorio del paquete. No existe entrenamiento: los pesos son aleatorios. La conversion a GGUF se realizo con `convert_hf_to_gguf.py` de llama.cpp (commit `244640b7f26e2a7301b27a24edc4f7feaf97d52f`) con `--outtype f32`, fijando la arquitectura `llama` en el fichero.

La innovacion esta en el proceso de generacion de los ficheros cuantizados: el script `gguf-random` sustituye las matrices del fichero F32 por bloques aleatorios del tipo de cuantizacion elegido, calibrando la escala float16 de cada bloque (o el byte E8M0 en MXFP4, o los bits altos de las escalas en IQ1_M) para que la desviacion tipica del tensor resultante coincida con la del tensor original. Para TQ2_0 los valores 2-bit se restringen a {0, 1, 2} (ternario). Por tanto los pesos no son una cuantizacion real del modelo transformers, sino bloques sinteticos que ejercitan el decodificador de cada formato. Las normas y los metadatos se conservan intactos. El script `gguf-file-references` genera los logits y tokens de referencia que los tests comparan.

## Capacidades

- No genera texto coherente: la salida es aleatoria por diseno.
- Sirve como fixture de conformidad para validar dequantizacion de bloques GGUF de 256 valores en doce tipos distintos.
- Valida la carga de metadatos y la arquitectura `llama` en un motor de inferencia alternativo (Unity/C#).
- Ejercita el pipeline completo de tokenizacion + forward pass contra logits de referencia de transformers/gguf-py.
- No soporta tool calling, agentes, vision, audio ni modo thinking.
- Capacidades multilingues: no aplicables.
- Compatible con endpoints (tag `endpoints_compatible`) a nivel de infraestructura, no de utilidad.

## Casos de uso

- Test de conformidad en CI del paquete `tools.doji.transformers`: cargar cada uno de los doce ficheros GGUF con `AutoModelForCausalLM.FromGguf` y comparar logits contra las referencias generadas por `gguf-file-references` para detectar regresiones en el dequantizador.
- Validacion de implementaciones de dequantizacion IQ1/IQ2/IQ3: los bloques sinteticos con desviacion tipica calibrada permiten comprobar el manejo de escalas float16 y del byte E8M0 en MXFP4 sin depender de un modelo grande.
- Pruebas de portabilidad de GGUF a entornos Unity: verificar la carga de tokenizador embebido y la inferencia en C# en hardware de escritorio antes de integrar modelos reales.
- Benchmark de latencia del runtime: al ser un modelo de 13,7 M de parametros, el coste de forward es minimo y aísla el overhead de deserializacion y de gestion de memoria del motor.
- Desarrollo de herramientas de inspeccion de GGUF: los doce ficheros cubren todos los tipos de bloque de 256 valores, utiles para probar visores y validadores de metadatos.
- Reproduccion de bugs en decodificacion ternaria (TQ1_0/TQ2_0): los valores restringidos a {0,1,2} permiten casos de prueba deterministas y faciles de verificar a mano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El modelo no es evaluable en tareas de NLP al carecer de pesos entrenados.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en cualquier cuantizacion; el repositorio completo ocupa 0,1 GB.
- GPU: cualquier GPU con soporte CUDA, Metal o Vulkan; tambien ejecutable en CPU sin requisitos relevantes.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, integradas) y en moviles o entornos embebidos.
- Despliegue: llama.cpp, Ollama y cualquier runtime que soporte GGUF; en el caso de uso previsto, el motor C# de `tools.doji.transformers` dentro de Unity.
- Latencia y throughput: no disponibles; por tamano, el forward pass es despreciable frente al coste de carga del fichero.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia |
|---|---|---|---|---|
| tiny-random-LlamaForCausalLM-Wide-GGUF | 13,7 M | no disponible | Fixture de test GGUF | Apache 2.0 |
| HuggingFaceTB/SmolLM2-135M-Instruct | 135 M | 8.192 tokens (segun model card publica) | Modelo instruct pequeno real | Apache 2.0 |
| Modelos "tiny-random" de transformers (p. ej. `hf-internal-testing/tiny-random-LlamaForCausalLM`) | ~1-10 M | no disponible | Fixtures de test en safetensors | Apache 2.0 |

La comparativa relevante es con otros fixtures de test, no con modelos de produccion: la diferencia de este repositorio es la cobertura de doce tipos de cuantizacion GGUF con bloques de 256 valores y la generacion de logits de referencia para validacion cruzada.

## Limitaciones y advertencias

- Pesos aleatorios: la salida no tiene significado; no debe usarse en produccion ni en demos.
- No es una cuantizacion real del modelo transformers; las matrices son bloques sinteticos calibrados estadisticamente, por lo que no reflejan el comportamiento de un modelo cuantizado real.
- El tokenizador es de terceros (SmolLM2-135M-Instruct) y no corresponde a los pesos; cualquier metrica de perplexity o calidad carece de sentido.
- Sin datos de contexto, idiomas ni evaluaciones publicadas.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero su unica utilidad practica es el test de software.
- No usar como referencia de rendimiento de los formatos IQ/TQ: el rendimiento de dequantizacion medido aqui no extrapola a modelos de mayor tamano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/doji-tech/tiny-random-LlamaForCausalLM-Wide-GGUF
- Repositorio del paquete Unity: https://github.com/julienkay/tools.doji.transformers
- llama.cpp (herramienta de conversion): https://github.com/ggml-org/llama.cpp
- Tokenizador de origen: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
