# Harsha001/Carbon-X-ROCmFPX

## Resumen

Carbon-X es un modelo de lenguaje de 14.822.046.720 parámetros (aproximadamente 14,8B) desarrollado por Hugging Face Bio, especializado en comprensión y generación de ADN. El modelo acepta secuencias crudas de ADN pegadas en un mensaje de chat convencional y responde en inglés sobre efectos de variantes, regiones reguladoras, grupos de organismos y predicción de las siguientes bases. Esta ficha documenta la variante cuantizada publicada por el usuario Harsha001 bajo el identificador `Carbon-X-ROCmFPX`, que redistribuye el modelo base en formatos GGUF propios de ROCmFPX, un fork de llama.cpp con tipos de peso de bajo bit orientados a GPU AMD (Vulkan y HIP/ROCm).

ROCmFPX introduce tipos de cuantización que no existen en llama.cpp estándar, de modo que estos ficheros solo cargan con una compilación del fork. El autor recomienda empezar por el fichero de 6 bits (`Q6_0_ROCMFPX`), que se mantiene próximo al modelo BF16 original sobre ADN, mientras que los ficheros de 4 bits pierden bastante más calidad en esa modalidad. La relevancia actual del modelo reside en su enfoque vertical: no es un LLM de propósito general, sino una herramienta de bioinformática que unifica el tokenizado de ADN con el razonamiento en lenguaje natural.

Es importante señalar que no se trata de un lanzamiento oficial de Hugging Face Bio, que el autor reconoce que los ficheros aún no se han probado en hardware AMD real, y que la model card anuncia la eliminación próxima de los ficheros del repositorio, conservando solo el README como documentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base HuggingFaceBio/Carbon-X; transformer con tokenizador híbrido de ADN) |
| Parametros totales | 14.822.046.720 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens (valor usado en el comando de ejemplo; no se confirma el máximo oficial) |
| Tipos de cuantizacion | Q8_0_ROCMFPX (8 bits), Q6_0_ROCMFPX (6 bits), Q4_0_ROCMFP4_STRIX (4 bits), Q4_0_ROCMFP4_FAST (4 bits); no publicado Q3_0_ROCMFPX |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tipos propietarios ROCmFPX; solo cargan en el fork de llama.cpp) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base HuggingFaceBio/Carbon-X más allá de que se trata de un modelo de lenguaje para generación de texto con un tokenizador híbrido de ADN. El tokenizador detecta secuencias de las bases A, C, G y T dentro del prompt, las etiqueta como ADN y las segmenta automáticamente en tokens de 6 bases; el fork de llama.cpp incorpora el soporte correspondiente (PR upstream #30825). No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

Sobre el proceso de cuantización, el autor documenta cuatro pasos: conversión a BF16 con `convert_hf_to_gguf.py` del fork, generación de una importance matrix desde el modelo BF16 sobre el corpus de calibración `calibration_datav3` en fragmentos de 512 tokens, cuantización con `llama-quantize --imatrix` (una ejecución por tipo, con `--token-embedding-type q8_0` y `--output-tensor-type q8_0` en los ficheros de 4 bits), y evaluación de calidad expandiendo cada cuantizado de vuelta a F16 para medirlo con kernels F16 estándar en GPU NVIDIA. En los ficheros de 4 bits, los tensores de embedding de tokens y de salida, que contienen los tokens de ADN, se mantienen en `Q8_0` estándar; bajarlos a 4 bits reducía el tamaño en 0,6 GB pero empeoraba claramente la fidelidad (KLD de ADN 0,129 y same top del 63,0 %), por lo que no se publicaron.

## Capacidades

- Comprensión de ADN: acepta secuencias crudas de bases pegadas en un mensaje de chat y responde en inglés sobre ellas.
- Predicción de efectos de variantes (variant-effect prediction): identifica y explica cambios de base en posiciones concretas.
- Identificación de regiones reguladoras y asignación de grupos de organismos.
- Predicción de las siguientes bases en una secuencia.
- Generación de texto conversacional en inglés (pipeline text-generation, tag `conversational`).
- Tokenización automática de tramos de A/C/G/T en tokens de 6 bases, verificada contra el tokenizador Python de Hugging Face Bio en 9 cadenas de prueba (ejemplos de la model card, bases en minúscula, longitudes no múltiplas de 6, códigos de ambigüedad como `N`, bloques separados por espacios, palabras cortas como "CAT", el formato de chat y 1.000 bases de ADN humano).
- Modo de razonamiento desactivable mediante `enable_thinking` en los kwargs de la plantilla de chat; el modelo se postentrenó y evaluó con el razonamiento desactivado.
- No se documentan capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Anotación de variantes en investigación genómica: pegar un fragmento de referencia y su variante en el chat para obtener una descripción en inglés del cambio de base y su contexto, como en el ejemplo de la model card donde la variante cambia la posición 21 de A a T y convierte GAG en GTG.
- Exploración de regiones reguladoras: introducir secuencias de ADN y preguntar por elementos reguladores candidatos, aprovechando el tokenizador de 6 bases que preserva la estructura local de la secuencia.
- Clasificación taxonómica aproximada: consultar a qué grupo de organismos se parece un fragmento, útil como primera criba en pipelines de metagenómica.
- Predicción de siguientes bases: completar secuencias para tareas de diseño de cebadores o verificación de lecturas, siempre como señal auxiliar y no como sustituto de herramientas estadísticas.
- Asistente conversacional de laboratorio: responder preguntas en inglés sobre fragmentos de ADN en un flujo multi-turno dentro de una ventana de contexto amplia (hasta 40.960 tokens en la configuración de ejemplo), adecuado para revisar lotes de secuencias en una sola conversación.
- Despliegue en estaciones de trabajo AMD: ejecutar el modelo en GPUs AMD mediante el fork ROCmFPX (Vulkan o HIP/ROCm, por ejemplo `gfx1151` para Strix Halo o `gfx1100` para RX 7900) cuando no se dispone de CUDA, con el fichero de 6 bits como opción de compromiso entre tamaño (12,2 GB) y fidelidad.
- Evaluación comparativa de cuantizaciones: usar los ficheros publicados para medir el impacto de distintos tipos de peso sobre las predicciones del modelo, ya que el autor aporta métricas de KLD y same top frente a BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor mide únicamente la fidelidad de cada cuantización frente al modelo BF16 mediante perplejidad, divergencia KL (KLD, menor es mejor) y coincidencia de siguiente token (same top), sobre WikiText-2 (40 fragmentos de 512 tokens, perplejidad BF16 de 9,2710) y sobre ADN humano (42 segmentos de 3.072 bases de los cromosomas 1 a 22 del genoma de referencia GRCh38, vía Ensembl, en fragmentos de 512 tokens, perplejidad BF16 de 1446,4).

| Fichero | Tamano | KLD texto | Same top texto | KLD ADN | Same top ADN |
|---|---:|---:|---:|---:|---:|
| `Carbon-X-Q8_0_ROCMFPX.gguf` | 15,3 GB | 0,0032 | 97,24 % | 0,0238 | 79,54 % |
| `Carbon-X-Q6_K_ROCMFPX.gguf` (recomendado) | 12,2 GB | 0,0084 | 95,57 % | 0,0290 | 78,72 % |
| `Carbon-X-Q4_0_ROCMFP4_STRIX.gguf` | 8,7 GB | 0,0721 | 88,78 % | 0,0968 | 71,85 % |
| `Carbon-X-Q4_0_ROCMFP4_FAST.gguf` | 8,7 GB | 0,0734 | 88,68 % | 0,0963 | 72,01 % |

Como referencia, un `Q4_K_M` estándar fabricado con la misma importance matrix y los mismos tensores de embedding y salida en `Q8_0` (9,6 GB) obtuvo KLD de texto 0,0334 y KLD de ADN 0,0486, aproximadamente la mitad de pérdida que los ficheros de 4 bits de ROCmFPX. El autor advierte de que estas cifras miden cuánto cambian las predicciones de cada fichero, no la precisión en benchmarks, que no se midió.

## Requisitos de hardware

- VRAM estimada: el fichero de 6 bits ocupa 12,2 GB en disco y el de 8 bits 15,3 GB; los de 4 bits, 8,7 GB. A ello hay que sumar la caché KV para el contexto configurado (40.960 tokens en el ejemplo), que no se cuantifica en la información disponible.
- GPU recomendadas: el fork soporta Vulkan y HIP/ROCm; se citan como objetivos `gfx1151` (Strix Halo) y `gfx1100` (RX 7900). No se indican modelos concretos de A100, H100 o RTX 4090, y el autor señala que los ficheros aún no se han probado en hardware AMD.
- GPU de consumo: el fichero de 4 bits (8,7 GB) es el candidato para GPU de consumo con 12 GB o más de VRAM; el de 6 bits (12,2 GB) requiere al menos 16 GB para dejar margen a la caché KV.
- Despliegue: exclusivamente mediante el fork ROCmFPX de llama.cpp (compilado con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON`), usando `llama-server`. llama.cpp estándar, LM Studio y Ollama no reconocen estos tipos; para esos entornos hay que usar `HuggingFaceBio/Carbon-X-GGUF`.
- Ajustes de inferencia documentados: `-ngl 999 -c 40960 --jinja --chat-template-kwargs '{"enable_thinking": false}' --temp 0.6 --top-p 0.95 --top-k 20 --min-p 0`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y licencia | Notas |
|---|---|---|---|---|
| Carbon-X-ROCmFPX (esta ficha) | 14,8B | 40.960 tokens en la config. de ejemplo | GGUF ROCmFPX, apache-2.0 | Solo carga en el fork; sin probar en AMD |
| HuggingFaceBio/Carbon-X (BF16) | 14,8B | no disponible | safetensors/BF16, apache-2.0 | Referencia de calidad frente a la que se miden las cuantizaciones |
| HuggingFaceBio/Carbon-X-GGUF | 14,8B | no disponible | GGUF estándar, apache-2.0 | Compatible con llama.cpp, LM Studio y Ollama |
| `Q4_K_M` estándar de Carbon-X | 14,8B | no disponible | GGUF estándar, apache-2.0 | 9,6 GB; KLD de texto 0,0334 y de ADN 0,0486, mejor que los 4 bits ROCmFPX |

No se dispone de información sobre otros modelos de lenguaje especializados en ADN con los que comparar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Los ficheros solo cargan en una compilación del fork ROCmFPX de llama.cpp; no funcionan en llama.cpp estándar, LM Studio ni Ollama.
- El autor indica que los ficheros no se han probado todavía en hardware AMD real, pese a estar orientados a esa plataforma.
- No es un lanzamiento oficial de Hugging Face Bio; todo el crédito del modelo corresponde a sus autores.
- La model card anuncia la eliminación de los ficheros del repositorio en una o dos semanas desde el 13 de diciembre de 2026; el repositorio y el README se mantendrán como documentación.
- El modelo solo soporta inglés, tanto en las respuestas como en el idioma declarado.
- En ADN la secuencia genómica es casi aleatoria y el modelo rara vez está seguro de la siguiente base: el same top es bajo incluso en el fichero de 8 bits, por lo que debe compararse la KLD y no la coincidencia de token.
- El fichero de 6 bits se denomina `Q6_K` por conveniencia de listado en Hugging Face, pero sus pesos son del tipo `Q6_0_ROCMFPX`, no un `Q6_K` estándar.
- Los ficheros de 4 bits pierden claramente más calidad en ADN; para uso con 4 bits sin necesidad de ROCmFPX, el autor recomienda `carbon-x-q4_k_m.gguf` de Hugging Face Bio.
- No se han medido benchmarks de precisión en tareas; las métricas publicadas solo reflejan el cambio en las predicciones respecto a BF16.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero aplicables a cualquier modelo generativo usado en contextos biomédicos; no debe emplearse como única fuente en decisiones clínicas o de diagnóstico.
- Licencia apache-2.0, que permite uso comercial, pero las restricciones prácticas vienen de la dependencia del fork y del estado experimental de los ficheros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Carbon-X-ROCmFPX
- Modelo base: https://huggingface.co/HuggingFaceBio/Carbon-X
- GGUF oficial del modelo base: https://huggingface.co/HuggingFaceBio/Carbon-X-GGUF
- Fork ROCmFPX (autor del modelo): https://github.com/HarshaVardhan3002/ROCmFPX
- Fork ROCmFPX (referencia de formatos): https://github.com/charlie12345/ROCmFPX
- PR de soporte del tokenizador de ADN en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/30825
