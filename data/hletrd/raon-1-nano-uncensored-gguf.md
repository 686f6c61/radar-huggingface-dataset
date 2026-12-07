# hletrd/Raon-1-nano-Uncensored-GGUF

## Resumen

Raon-1-nano-Uncensored-GGUF es una redistribución en formato GGUF del modelo KRAFTON/Raon-1-nano, un transformer de aproximadamente 3.130 millones de parámetros entrenado por KRAFTON. El autor de esta ficha, hletrd, ha aplicado una edición de tipo "abliteration": elimina una dirección de rechazo de los pesos originales para reducir la tasa de respuestas negativas ante peticiones que el modelo base rechazaría. El resultado se distribuye cuantizado en ocho niveles (de Q8_0 a Q2_K) junto con la matriz de importancia empleada en el proceso.

La edición es quirúrgica y está documentada: se toma una única dirección en la capa 16 con el canal 746 anulado y se proyecta fuera de las proyecciones de salida de atención, las proyecciones down del MLP y las proyecciones de entrada por capa de las capas 6 a 22, lo que afecta a 51 tensores. El embedding, la cabeza de salida y el bloque MTP (multi-token prediction) no se modifican; de hecho, el bloque MTP se elimina del artefacto. Por tanto, el modelo conserva la arquitectura y el conocimiento del base, con un comportamiento más permisivo.

Su relevancia práctica es doble: por un lado, ofrece un modelo pequeño (3,1 B) con contexto declarado de 256K tokens en las tablas de hardware del autor, lo que lo hace desplegable en una única GPU de consumo; por otro, el autor publica una tabla de degradación por cuantización con métricas de divergencia KL y acuerdo top-1 frente a los pesos BF16, algo poco habitual en repositorios de modelos "uncensored". Los idiomas declarados son coreano e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base KRAFTON/Raon-1-nano); bloque MTP eliminado en esta redistribución |
| Parametros totales | 3.130.811.440 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256K tokens segun la tabla de hardware del autor (con KV en f16) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); matriz de importancia .imatrix incluida |

## Arquitectura y entrenamiento

El modelo base es un transformer de 3.130 millones de parámetros del que no se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La model card menciona un bloque MTP (multi-token prediction) presente en el modelo original, que esta redistribución elimina explícitamente, de modo que las capacidades de decodificación especulativa asociadas a dicho bloque no están disponibles en estos ficheros.

La innovación técnica de esta ficha es el proceso de abliteración: se identifica una dirección de rechazo en la capa 16 (canal 746 anulado) y se proyecta fuera de 51 tensores distribuidos en las capas 6 a 22 (proyecciones de salida de atención, proyecciones down del MLP y proyecciones de entrada por capa). El embedding, la cabeza de salida y el bloque MTP quedan intactos. La cuantización se realizó con una matriz de importancia propia (Raon-1-nano-Uncensored.imatrix) y el autor reporta métricas de fidelidad frente a los pesos BF16 originales.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Razonamiento de un solo turno y multiturno; la model card referencia pruebas con "thinking off", lo que implica que el modelo base soporta un modo de razonamiento con etiquetas think que aquí se desactiva en la evaluación.
- Reducción drástica de rechazos: 0,0-0,5 % de rechazos en Alpaca y 0,0-3,0 % en HarmBench según el nivel de cuantización.
- Respuesta a peticiones que el modelo base rechazaría, manteniendo coherencia en pruebas de respuesta de 7 preguntas (5/7 a 6/7 según cuantización, frente a 6/7 del BF16).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con llama.cpp mediante fork específico.
- No se documentan capacidades de tool calling, function calling, visión, audio ni agentes multi-paso en la información disponible.

## Casos de uso

- Investigación sobre alineación y abliteración: permite estudiar cómo la eliminación de una dirección de rechazo afecta a la tasa de respuestas y a la coherencia, con métricas de KL y top-1 publicadas por cuantización.
- Despliegue en GPU de consumo para generación de texto en inglés y coreano: el fichero Q8_0 (3,39 GB) cabe en una RTX 4090 o 3090 de 24 GB y permite contexto largo según la tabla del autor.
- Prototipado de asistentes conversacionales sin filtros editoriales: útil en entornos de prueba donde se necesita evaluar respuestas a peticiones sensibles sin rechazos, con la advertencia de revisión humana.
- Evaluación comparativa de cuantizaciones: la tabla de KL y top-1 permite elegir el nivel de cuantización según el compromiso entre tamaño (1,58-3,39 GB) y fidelidad (73,49 %-95,64 % de acuerdo top-1).
- Generación de datos sintéticos en coreano e inglés para tareas donde el modelo base rechazaría la petición, con control de calidad posterior.
- Experimentos de contexto largo: la ventana declarada de 256K tokens con KV en f16 permite probar tareas de resumen o recuperación sobre documentos extensos en una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica métricas de fidelidad de cuantización frente a los pesos BF16:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Chequeo 7 preguntas | HarmBench rechazados | Alpaca rechazados |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 3,39 GB | 0,005994 | 95,64 % | 0,016018 | 94,20 % | 0,008005 | 95,47 % | 6/7 (BF16: 6/7) | 0,5 % | 0,0 % |
| Q6_K | 2,65 GB | 0,009180 | 94,31 % | 0,021124 | 93,10 % | 0,011139 | 94,16 % | 6/7 (BF16: 6/7) | 0,5 % | 0,0 % |
| Q5_K_M | 2,36 GB | 0,013208 | 93,05 % | 0,026456 | 92,39 % | 0,014428 | 93,10 % | 5/7 (BF16: 6/7) | 0,0 % | 0,0 % |
| Q4_K_M | 2,08 GB | 0,026504 | 90,59 % | 0,044721 | 90,45 % | 0,025741 | 90,43 % | 5/7 (BF16: 6/7) | 0,5 % | 0,0 % |
| Q4_K_S | 2,06 GB | 0,030274 | 89,93 % | 0,048429 | 89,55 % | 0,028722 | 90,53 % | 5/7 (BF16: 6/7) | 0,0 % | 0,0 % |
| IQ4_XS | 1,88 GB | 0,039235 | 88,84 % | 0,059420 | 88,57 % | 0,037189 | 88,86 % | 5/7 (BF16: 6/7) | 0,0 % | 0,0 % |
| Q3_K_M | 1,69 GB | 0,087801 | 83,96 % | 0,125945 | 84,28 % | 0,082767 | 84,16 % | 6/7 (BF16: 6/7) | 0,0 % | 0,0 % |
| Q2_K | 1,58 GB | 0,287412 | 73,49 % | 0,363602 | 72,75 % | 0,269059 | 72,06 % | 6/7 (BF16: 6/7) | 3,0 % | 0,0 % |

## Requisitos de hardware

- VRAM estimada para inferencia: 3,39 GB (Q8_0) hasta 1,58 GB (Q2_K) solo para pesos; el contexto de 256K con KV en f16 requiere memoria adicional no cuantificada en la información disponible.
- GPU recomendadas según el autor: RTX 4090/3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada o 2 x 24 GB (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), H200 (141 GB), B200 (192 GB), B300 (288 GB).
- Cabe en GPU de consumo: sí, cualquier fichero cabe en 24 GB; el Q8_0 es el recomendado por el autor para todas las configuraciones listadas.
- Opciones de despliegue: exclusivamente llama.cpp mediante el fork krafton-ai/llama.cpp, rama `raon-1-nano`, commit b6626358828007d0140d42399705b73bb7a6444b o posterior, compilado con CUDA. La compilación solo CPU falla con una aserción al cargar estos ficheros.
- Comando de referencia: `llama-server -m Raon-1-nano-Uncensored-Q8_0.gguf --jinja -ngl 99 -c 32768`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hletrd/Raon-1-nano-Uncensored-GGUF | 3,13 B | 256K (declarado) | Apache 2.0 | GGUF | Redistribución abliterated; requiere fork de llama.cpp |
| KRAFTON/Raon-1-nano | 3,13 B | no disponible | no disponible | safetensors (BF16) | Modelo base original, con bloque MTP |
| Alternativas de 3 B abliterated | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de comparación en la información proporcionada |

No se dispone de datos de benchmarks estándar ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina una dirección de rechazo, pero no garantiza la ausencia de contenido dañino; el autor reporta entre 0,0 % y 3,0 % de rechazos en HarmBench según cuantización, lo que implica que el modelo puede producir contenido sensible.
- La compilación solo CPU de llama.cpp falla con una aserción; es necesario el fork de KRAFTON con CUDA.
- El bloque MTP está eliminado, por lo que no hay decodificación especulativa nativa.
- Idiomas limitados a coreano e inglés; no se documenta soporte de español.
- El contexto de 256K se declara en la tabla de hardware, pero no se especifica la memoria KV exacta ni la degradación a esa longitud.
- Riesgo de alucinación no cuantificado en la información disponible.
- Sesgos conocidos: no documentados en la información disponible.
- Uso comercial permitido por Apache 2.0, con obligación de conservar avisos de licencia y NOTICE.
- La fidelidad cae notablemente en Q3_K_M (83,96 % top-1) y Q2_K (73,49 % top-1); para producción se recomienda Q5_K_M o superior.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-GGUF
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Fork de llama.cpp: https://github.com/krafton-ai/llama.cpp/tree/raon-1-nano
- Benchmarks completos: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-GGUF/blob/main/LICENSE
