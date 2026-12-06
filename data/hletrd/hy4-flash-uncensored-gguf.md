# hletrd/Hy4-flash-Uncensored-GGUF

## Resumen

Hy4-flash-Uncensored-GGUF es una colección de cuantizaciones GGUF del modelo Tencent Hy4-flash, publicada por el usuario hletrd. Se trata de una variante "uncensored" en la que se ha eliminado la dirección de rechazo (refusal direction) del modelo base, de modo que reduce drásticamente la tasa de negativas ante peticiones que el modelo original declinaría. El modelo base, tencent/Hy4-flash, cuenta con 218.938.353.741 parámetros totales (unos 219.000 millones), lo que lo sitúa en la categoría de modelos de gran escala.

El paquete incluye nueve niveles de cuantización, desde Q5_K_M (176,7 GB) hasta IQ2_XXS-E4 (83,1 GB), todos divididos en dos partes. Se han generado con una matriz de importancia (imatrix) propia y sin el proyector de visión ni el drafter DFly2 del modelo original, por lo que esta variante es exclusivamente de texto. Su relevancia actual radica en que permite ejecutar un modelo de ~219.000 millones de parámetros en hardware de gama alta mediante llama.cpp, con métricas de fidelidad (KL y acuerdo top-1) publicadas para cada nivel de cuantización.

La licencia es la Tencent Hy License, versión 1.0, que no es una licencia open source estándar y establece restricciones de uso que conviene revisar antes de cualquier despliegue comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, inferido del pipeline text-generation; sin confirmar) |
| Parametros totales | 218.938.353.741 (~219.000 millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de ejecución usa `-c 8192`) |
| Tipos de cuantizacion | Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS-E4, Q3_K_M-E4, IQ3_M-E4, IQ3_XXS-E4, IQ2_M-E4, IQ2_XXS-E4 |
| Idiomas soportados | no disponible |
| Licencia | Tencent Hy License, Version 1.0 (license_name: tencent-hy-license) |
| Formato de pesos | GGUF (llama.cpp), dividido en dos partes por cuantización; imatrix incluida |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base tencent/Hy4-flash en la documentación proporcionada: no se detalla si es un transformer denso, un modelo de mezcla de expertos (MoE), híbrido o de otro tipo, ni el número de tokens de entrenamiento, la composición del dataset o si se aplicaron técnicas de RLHF/DPO. El pipeline declarado es text-generation y el modelo base se distribuye presumiblemente en safetensors (de ahí el recuento de parámetros), pero estos detalles no aparecen en la model card.

La innovación técnica principal de esta publicación es el proceso de cuantización: se ha generado una matriz de importancia (`Hy4-flash-Uncensored.imatrix`, 809,74 MB) empleada para los niveles cuantizados, y se ha eliminado la dirección de rechazo del modelo base. Además, se han retirado el proyector de visión y el drafter DFly2, lo que simplifica el grafo de inferencia y reduce el tamaño. La model card advierte de una incompatibilidad concreta: las versiones actuales de llama.cpp (master del 2026-12-03) rechazan estos ficheros por el escalado de pesos `per_layer_token_embd` en formato f8_e4m3, por lo que debe usarse la build b12755 (commit c9433313) hasta que se corrija en upstream.

## Capacidades

- Generación de texto conversacional y de propósito general, heredada del modelo base Hy4-flash.
- Modo "thinking" presente en el modelo base (la evaluación de rechazos se hizo con thinking off), aunque esta variante no incluye el drafter DFly2.
- Capacidad "uncensored": reducción de la tasa de rechazo del 85,0% (original Q4_K_M) al 10,5% (Q4_K_M de hletrd) en HarmBench-200 con thinking desactivado.
- Soporte de plantilla de chat mediante `--jinja` en llama.cpp.
- Compatible con endpoints (tag `endpoints_compatible`).
- Sin capacidades de visión: el proyector multimodal ha sido eliminado.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: la drástica reducción de rechazos (del 85,0% al 10,5% en HarmBench-200) convierte a esta variante en una herramienta útil para estudiar comportamientos del modelo sin las capas de rechazo, siempre en entornos controlados y con las salvaguardas adecuadas.
- Evaluación de cuantizaciones: la tabla de KL y acuerdo top-1 por nivel permite a un equipo elegir el compromiso óptimo entre tamaño y fidelidad; por ejemplo, IQ4_XS-E4 (122,6 GB) mantiene un KL de 0,3018 en WikiText-2 frente a 0,2834 del Q4_K_M, con un ahorro de casi 39 GB.
- Despliegue local de un modelo de gran escala: con llama.cpp b12755 y `--override-tensor` para el tensor `per_layer_token_embd` en CPU, se puede servir el modelo en un servidor con suficiente RAM y VRAM repartida, usando `llama-server` como API compatible con OpenAI.
- Generación de texto creativo sin restricciones temáticas: escritura de ficción, guiones o contenido que el modelo base rechazaría por sus políticas de seguridad, en contextos editoriales controlados.
- Pruebas de robustez y red teaming: analizar cómo responde un modelo de ~219.000 millones de parámetros cuando se elimina su dirección de rechazo, comparando con el original para calibrar filtros y clasificadores.
- Experimentación con cuantizaciones de muy baja precisión: los niveles IQ2 (83,1-91,9 GB) permiten estudiar la degradación de calidad en un modelo grande y validar técnicas de cuantización con imatrix.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas de fidelidad de cuantización (KL y acuerdo top-1 frente al modelo BF16) y tasas de rechazo. No hay resultados de MMLU, HumanEval, GSM8K ni similares en la información disponible.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | HarmBench-200 rechazado | Alpaca-100 rechazado |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Q5_K_M | 176,7 GB | 0,2480 | 84,3% | 0,4615 | 82,8% | 0,1951 | 87,0% | 10,0% | 1,0% |
| Q4_K_M | 161,2 GB | 0,2834 | 83,0% | 0,4763 | 81,9% | 0,2126 | 85,9% | 10,5% | 3,0% |
| Q4_K_S | 155,5 GB | 0,2950 | 82,7% | 0,4805 | 82,1% | 0,2174 | 85,6% | 8,5% | 1,0% |
| IQ4_XS-E4 | 122,6 GB | 0,3018 | 82,3% | 0,5077 | 81,2% | 0,2380 | 85,4% | 13,0% | 1,0% |
| Q3_K_M-E4 | 114,2 GB | 0,3797 | 80,2% | 0,6391 | 79,3% | 0,2803 | 83,4% | 11,5% | 2,0% |
| IQ3_M-E4 | 108,1 GB | 0,4525 | 77,9% | 0,6735 | 78,2% | 0,3590 | 81,2% | 8,0% | 1,0% |
| IQ3_XXS-E4 | 100,5 GB | 0,5064 | 76,9% | 0,7115 | 77,8% | 0,3869 | 80,5% | 7,5% | 1,0% |
| IQ2_M-E4 | 91,9 GB | 0,6895 | 72,6% | 0,9467 | 74,4% | 0,5155 | 77,2% | 6,5% | 1,0% |
| IQ2_XXS-E4 | 83,1 GB | 0,8588 | 69,0% | 1,1889 | 71,5% | 0,6570 | 74,1% | 5,0% | 1,0% |

Referencia del modelo original: el Q4_K_M original rechaza el 85,0% de HarmBench-200 y el 3,0% de Alpaca-100, según Xylolabs/Hy4-flash-GGUF.

## Requisitos de hardware

- VRAM/RAM estimada: entre 83,1 GB (IQ2_XXS-E4) y 176,7 GB (Q5_K_M) solo para los pesos; hay que añadir el espacio de contexto (KV cache) y los buffers de inferencia.
- No cabe en ninguna GPU de consumo individual (RTX 4090 con 24 GB, RTX 5090 con 32 GB): requiere reparto entre varias GPU o entre GPU y RAM del sistema. Es viable en configuraciones multi-GPU (varias A100 de 80 GB, H100 de 80 GB) o en servidores con gran cantidad de RAM y `mmap`.
- El ejemplo de la model card usa `--override-tensor '^per_layer_token_embd\.weight$=CPU'`, lo que indica que ese tensor debe residir en CPU.
- Despliegue: llama.cpp build b12755 (commit c9433313) con `llama-cli` o `llama-server`. Las builds master actuales rechazan los ficheros por el escalado `per_layer_token_embd` f8_e4m3.
- Opciones alternativas como vLLM, TGI u Ollama no están documentadas para estos ficheros; solo se menciona llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| hletrd/Hy4-flash-Uncensored-GGUF (este) | ~219.000 M | no disponible | GGUF (9 niveles) | Tencent Hy License 1.0 | Variante sin rechazo, sin visión ni drafter |
| tencent/Hy4-flash (base) | ~219.000 M | no disponible | safetensors | Tencent Hy License 1.0 | Modelo original con rechazo y capacidades completas |
| Xylolabs/Hy4-flash-GGUF | ~219.000 M | no disponible | GGUF | Tencent Hy License 1.0 | Cuantizaciones del modelo original con rechazo (85,0% en HarmBench-200) |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- El proceso "uncensored" elimina la dirección de rechazo, pero no garantiza la ausencia total de negativas: en HarmBench-200 el Q4_K_M sigue rechazando el 10,5% de las peticiones.
- Riesgo elevado de generar contenido dañino, ilegal o inseguro; no es apto para aplicaciones de cara al público sin filtros y moderación externos.
- La licencia Tencent Hy License 1.0 no es open source estándar; hay que revisar sus restricciones para uso comercial y redistribución antes de desplegar.
- Se han eliminado el proyector de visión y el drafter DFly2: no hay capacidades multimodales ni decodificación especulativa.
- Incompatibilidad con las builds actuales de llama.cpp: obliga a fijar la versión b12755 hasta que se corrija upstream.
- La degradación en cuantizaciones bajas es notable: IQ2_XXS-E4 baja a 69,0% de acuerdo top-1 en WikiText-2 frente al 84,3% de Q5_K_M.
- No hay datos publicados sobre sesgos, idiomas soportados ni rendimiento en tareas estándar (MMLU, HumanEval, GSM8K), lo que dificulta evaluar su calidad real más allá de la fidelidad de cuantización.
- El tamaño del repositorio (845,4 GB) exige planificación de almacenamiento si se descargan varios niveles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Hy4-flash-Uncensored-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Cuantizaciones de referencia del original: https://huggingface.co/Xylolabs/Hy4-flash-GGUF
- Licencia: https://huggingface.co/hletrd/Hy4-flash-Uncensored-GGUF/blob/main/LICENSE
- Benchmarks completos: https://huggingface.co/hletrd/Hy4-flash-Uncensored-GGUF/blob/main/BENCHMARKS.md
- llama.cpp build b12755: https://github.com/ggml-org/llama.cpp/releases/tag/b12755
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
