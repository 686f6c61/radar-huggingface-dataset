# masahiroid/llm-jp-4.1-32b-a3b-thinking-Pyrite-GGUF

## Resumen

llm-jp-4.1-32b-a3b-thinking es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por LLM-jp, un consorcio academico japones, orientado a razonamiento con modo de pensamiento explicito y enfocado en japones e ingles. La ficha que nos ocupa no es el modelo original, sino una cuantizacion de muy bajo bit (2-bit efectivo) publicada por el usuario masahiroid bajo el nombre Pyrite, empaquetada en formato GGUF para su uso con llama.cpp. El modelo base tiene 32.139.028.992 parametros totales (unos 32B), con activacion dispersa tipo MoE (la nomenclatura a3b sugiere aproximadamente 3B de parametros activos por token, aunque el dato exacto no esta confirmado en la informacion disponible).

El interes de esta publicacion es doble. Por un lado, demuestra que un modelo MoE de 32B puede comprimirse hasta unos 11,2-11,6 GB manteniendo una divergencia KL moderada respecto al BF16, lo que permite ejecutarlo en hardware de consumo con 16 GB de memoria. Por otro lado, la model card documenta un problema grave y abierto: la tokenizacion de los ficheros GGUF no coincide con la del modelo original (0 de 200 secuencias identicas), lo que degrada la calidad de forma sustancial (perplejidad 23,0 frente a 5,13 en el 8B con el vocabulario corregido). El autor anuncia ficheros corregidos pendientes de un PR de llama.cpp aun no fusionado.

La relevancia actual es, por tanto, doble: como referencia tecnica de cuantizacion de bajo bit con imatrix y seleccion de capas sensibles, y como caso de advertencia sobre la fidelidad del tokenizador en la conversion a GGUF de vocabularios Unigram. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag qwen3_moe), modo thinking con canales analysis y final |
| Parametros totales | 32.139.028.992 (32B) |
| Parametros activos | no disponible (la nomenclatura a3b sugiere ~3B, sin confirmar) |
| Longitud de contexto | no disponible para el modelo base; ejemplo de uso con -c 8192 |
| Tipos de cuantizacion | Pyrite mixed (IQ2_XXS/IQ1_M/IQ4_NL/Q4_K/F32), Pyrite iq1m, Q8_0 |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas de mezcla de expertos (MoE), etiquetado como qwen3_moe en los tags, con un modo de razonamiento que separa la cadena de pensamiento (canal analysis) de la respuesta final (canal final). La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; estos datos no estan disponibles en el material proporcionado.

El trabajo de cuantizacion de Pyrite es lo mas documentado. El autor construye una matriz de importancia (imatrix) sobre texto generado por el propio modelo a traves de su plantilla de chat, cubriendo chat y prosa en japones, ingles, codigo, uso de herramientas, traduccion y matematicas. Selecciona 16 capas sensibles mediante una puntuacion que combina frecuencia de enrutamiento de expertos, norma de salida y reduccion del error de cuantizacion al aumentar bits, y les asigna mas precision. La variante mixed usa IQ2_XXS en gate/up de las capas 14-16 y 19-31, IQ1_M en el resto de gate/up, IQ4_NL en expert down, Q4_K en atencion, embeddings y salida, y F32 en el router. El tensor down de los expertos se mantiene en ~4,5 bits porque sus filas de 960 valores no encajan en los tipos de 1-3 bits de llama.cpp (que requieren multiplos de 256), lo que impide bajar de ~11 GB. Ademas, el autor corrige el tokenizador: almacena el vocabulario Unigram como t5, conserva saltos de linea y tabuladores como tokens planos (evitando que se conviertan en `<unk>`) y respeta los tokens especiales originales (BOS 1, EOS 2 `<|return|>`, EOM 13 `<|call|>`, PAD 4, UNK 0).

## Capacidades

- Generacion de texto conversacional en japones e ingles con modo de razonamiento explicito (etiquetas think y canales separados).
- Razonamiento multi-paso: las respuestas tipicas consumen entre 500 y 2.500 tokens de razonamiento antes de la respuesta final.
- Generacion de codigo, con datos de calibracion especificos para codigo y evaluacion de perplejidad sobre el mismo dominio.
- Matematicas y logica, incluidas en el conjunto de 20 prompts de verificacion de generacion.
- Uso de herramientas (tool calling), reflejado en la imatrix y en el token especial de fin de mensaje `<|call|>`.
- Traduccion, segun la composicion declarada de la imatrix.
- Plantilla de chat compatible con el modelo original y ejecucion con `--jinja`.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Razonamiento en japones en entornos con poca VRAM: el fichero mixed de 11,59 GB permite ejecutar un MoE de 32B en una GPU de consumo de 16 GB, adecuado para prototipos de asistente conversacional en japones.
- Despliegue en portatiles Apple Silicon: el autor reporta unos 50 tokens por segundo en un M2 Pro de 16 GB con todas las capas en GPU, lo que habilita asistentes locales de baja latencia.
- Generacion de codigo asistida en local: el modelo se calibro con datos de codigo y mantiene una perplejidad de 5,19 en mixed sobre dicho dominio, util para autocompletado o explicacion de fragmentos sin enviar codigo a la nube.
- Traduccion japones-ingles en flujos por lotes: el soporte bilingue y la plantilla de chat permiten procesar documentos con llama.cpp en CPU o GPU modesta.
- Experimentacion academica con cuantizacion de bajo bit: la model card detalla la metodologia (imatrix, seleccion de capas, metricas KL y top-1), lo que la convierte en referencia para reproducir o comparar tecnicas.
- Evaluacion de riesgos de tokenizacion en pipelines GGUF: util para equipos que convierten modelos con vocabulario Unigram y necesitan detectar perdidas de fidelidad antes de produccion.
- No se recomienda para tareas de produccion con requisitos de precision factual mientras no se publiquen los ficheros corregidos.

## Benchmarks y rendimiento

Los datos disponibles son metricas de fidelidad frente al BF16 original, no benchmarks de tareas. Las secuencias de evaluacion fueron generadas por el modelo y excluidas de la calibracion: 32 x 256 tokens en chat japones, 16 x 256 en ingles y 16 x 256 en codigo.

| Modelo | Tamano | KL ja / en / codigo | PPL ja / en / codigo | Top-1 ja / en / codigo |
|---|---|---|---|---|
| BF16 (referencia) | 64,3 GB | 0 | 5,77 / 5,52 / 4,63 | 100% |
| Pyrite mixed | 11,59 GB | 0,221 / 0,234 / 0,188 | 6,58 / 6,37 / 5,19 | 80,8% / 81,3% / 83,2% |
| Pyrite iq1m | 11,20 GB | 0,268 / 0,271 / 0,219 | 6,74 / 6,53 / 5,31 | 78,9% / 80,0% / 81,6% |
| Otro GGUF IQ2_XXS | 11,66 GB | 0,442 / 0,445 / 0,385 | 7,00 / 6,28 / 5,59 | 74,4% / 77,0% / 77,9% |
| Otro GGUF IQ1_M | 10,86 GB | 0,520 / 0,529 / 0,450 | 7,19 / 6,57 / 5,80 | 72,1% / 73,5% / 74,5% |
| Pyrite 2-bit MLX | 10,53 GB | 0,416 / 0,435 / 0,353 | 6,99 / 6,42 / 5,56 | 73,9% / 74,8% / 76,9% |

En verificacion de generacion, 20 prompts fijos en japones (ciencia, historia, codigo, logica, matematicas, literatura, etica) con decodificacion greedy y limite de 4.096 tokens: las 20 respuestas alcanzaron el canal final y terminaron en EOS `<|return|>` en ambos ficheros, sin repeticiones, con longitudes de 130 a 2.584 tokens. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 11,6 GB para Pyrite mixed, 11,2 GB para iq1m y 34,2 GB para Q8_0, mas overhead de contexto.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 y H100 para el Q8_0; el mixed cabe en GPUs de 16 GB.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas con las variantes de ~11 GB; el autor lo probo en Apple M2 Pro de 16 GB de memoria unificada.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), llama-cpp-python; compatible con endpoints por el tag endpoints_compatible.
- Latencia y throughput: mediana de unos 50 tokens por segundo en M2 Pro de 16 GB con todas las capas en GPU, para ambos ficheros de ~11 GB.
- Comando de ejemplo: `llama-cli --hf-repo masahiroid/llm-jp-4.1-32b-a3b-thinking-Pyrite-GGUF --hf-file llm-jp-4.1-32b-a3b-thinking-Pyrite-mixed.gguf -ngl 99 -c 8192 --jinja`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metricas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pyrite mixed (este) | 32B MoE | no disponible | KL 0,188-0,234; PPL 5,19-6,58 | Apache 2.0 | GGUF, 11,59 GB |
| Pyrite iq1m (este) | 32B MoE | no disponible | KL 0,219-0,271; PPL 5,31-6,74 | Apache 2.0 | GGUF, 11,20 GB |
| Sakura Sovereign IQ2_XXS | 32B MoE | no disponible | KL 0,385-0,445; PPL 5,59-7,00 | no disponible | GGUF, 11,66 GB |
| Sakura Sovereign IQ1_M | 32B MoE | no disponible | KL 0,450-0,529; PPL 5,80-7,19 | no disponible | GGUF, 10,86 GB |
| Pyrite 2-bit MLX | 32B MoE | no disponible | KL 0,353-0,435; PPL 5,56-6,99 | Apache 2.0 | MLX, 10,53 GB |
| GGUF oficial Q4_K_M | 32B MoE | no disponible | no evaluado | Apache 2.0 | GGUF, 21,52 GB |

A igualdad de tamano, la divergencia KL de Pyrite mixed es aproximadamente la mitad que la de los GGUF de bajo bit alternativos. Frente al Q4_K_M oficial (21,52 GB) no hay comparacion directa de metricas en la informacion disponible.

## Limitaciones y advertencias

- Problema conocido de tokenizacion: los ficheros actuales no coinciden con el tokenizador original (0 de 200 secuencias identicas); la perplejidad en el 8B IQ3_M pasa de 5,13 a 23,0 con estos ficheros. La calidad es claramente inferior a la esperada.
- Los ficheros corregidos requieren el PR #28864 de llama.cpp, aun no fusionado; hasta entonces no estan publicados.
- Cuantizacion de muy bajo bit: mayor tasa de errores factuales y razonamiento largo mas debil que el BF16.
- Evaluacion limitada a secuencias de 256 tokens y una comprobacion de 20 prompts; sin benchmarks de tareas publicados.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado; previsiblemente elevado por la compresion agresiva.
- Idiomas: solo japones e ingles; el rendimiento en castellano no esta evaluado.
- Licencia Apache 2.0 permite uso comercial, pero el estado defectuoso de la tokenizacion desaconseja produccion hasta la publicacion de los ficheros corregidos.
- El modelo oficial de LLM-jp en GGUF tambien convierte cada salto de linea en `<unk>` en versiones actuales de llama.cpp, segun la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/masahiroid/llm-jp-4.1-32b-a3b-thinking-Pyrite-GGUF
- Modelo base: https://huggingface.co/llm-jp/llm-jp-4.1-32b-a3b-thinking
- PR de llama.cpp pendiente: https://github.com/ggml-org/llama.cpp/pull/28864
- Issue de llama.cpp sobre tokenizacion: https://github.com/ggml-org/llama.cpp/issues/33708
- Organizacion LLM-jp en Hugging Face: https://huggingface.co/llm-jp
- Cuantizaciones alternativas: https://huggingface.co/FieldMouse-AI/llm-jp-4.1-32b-a3b-Sakura-Sovereign-Series
