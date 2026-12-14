# esatapedico/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-NVFP4-BUDGET-GGUF

## Resumen

Estos son dos ficheros GGUF compactos derivados de `DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored`, un ajuste fino (tune) del modelo Qwen3.8-27B en formato NVFP4. La publicacion corre a cargo del usuario `esatapedico` y su proposito es ofrecer la variante de menor huella de memoria posible de esta familia, pensada para tarjetas Blackwell de 16 GB de VRAM. La caracteristica definitoria es que se ha eliminado la cabeza MTP (multi-token prediction) de decodificacion especulativa y se han fijado los tensores sobrantes a los tipos de cuantizacion mas baratos.

El modelo conserva un backbone NVFP4 de 448 tensores byte-identico al de los siete niveles de la familia MTP original, con 64 bloques y sin capa de prediccion nextn (`qwen35.nextn_predict_layers=0`). Se distribuyen dos variantes: `BUDGET`, con lm_head en Q3_K y embedding en Q2_K, y `STARVED`, con ambos en Q2_K. Ambos ficheros rondan los 14,6-14,7 GB y contienen 1.299 tensores en total.

La relevancia actual radica en que permite servir un modelo de ~27.000 millones de parametros con cuantizacion NVFP4 nativa en una unica GPU de consumo Blackwell de 16 GB, algo que las versiones con cabeza MTP no permiten sin renunciar a VRAM adicional. El coste es un deterioro medible de perplejidad y de calidad en tareas, documentado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.8), backbone NVFP4, sin cabeza MTP |
| Parametros totales | 26.895.998.912 (~26,9 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (configuracion de ejemplo del autor) |
| Tipos de cuantizacion | NVFP4 (backbone), Q3_K y Q2_K (lm_head y token embedding), F32 (normas y escalas) |
| Idiomas soportados | en, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, tipo GGML 40 para NVFP4) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 64 bloques (`qwen35.block_count=64`) cuyo backbone se ha cuantizado a NVFP4, un formato de 4 bits con escalas compartidas orientado a las unidades tensor de las GPU Blackwell (sm_120). Sobre ese backbone se anaden 849 tensores F32 correspondientes a normas y escalas (657 originales mas 192 companeros `.scale` anadidos en la re-publicacion de compatibilidad del 2026-12-10). Los dos tensores de cabeza (lm_head y token embedding) se han degradado a Q3_K o Q2_K segun la variante. No se incluye cabeza MTP, de modo que el modelo carga en cualquier build de llama.cpp sin la ruta `draft-mtp`.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si el ajuste original de DavidAU empleo RLHF o DPO. El autor de esta conversion no documenta el proceso de entrenamiento del modelo base, solo la proveniencia de la cuantizacion. La innovacion tecnica destacable es la preservacion byte-identica del backbone NVFP4 respecto a la familia MTP (verificada con SHA-256 por tensor), lo que garantiza que la eliminacion de la cabeza especulativa no altera los pesos del cuerpo principal.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y otros idiomas (etiqueta `multilingual`).
- Razonamiento y matematicas: el autor reporta resultados en GSM8K con modo thinking activado.
- Conocimiento general y respuesta a preguntas de opcion multiple (evaluado en MMLU).
- Vision: soportada al cargar el proyector `mmproj-BF16.gguf` del repositorio MTP mediante `--mmproj`.
- Sin decodificacion especulativa: la cabeza MTP esta eliminada, por lo que no hay aceleracion por drafter.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.
- No se documenta modo thinking con etiquetas think mas alla de la mencion al benchmark GSM8K.
- Capacidades de agente y razonamiento multi-paso: no documentadas.

## Casos de uso

- Inferencia local en GPU Blackwell de 16 GB: cargar el fichero BUDGET con `--ctx-size 131072` y `--flash-attn on` permite servir el modelo completo en una unica tarjeta de consumo, algo inviable con las variantes MTP por el coste de VRAM de la cabeza especulativa.
- Asistente conversacional de escritorio: el modelo cabe en una RTX 5060 Ti / 5070 de 16 GB y ofrece respuestas multi-turno con contexto largo, adecuado para herramientas de chat local sin dependencia de la nube.
- Procesamiento de documentos largos: con 131.072 tokens de contexto se pueden ingestar informes, contratos o bases de codigo extensas en una sola pasada, aunque la calidad decae por la cuantizacion agresiva de las cabezas.
- Analisis de imagenes en local: emparejando el GGUF con `mmproj-BF16.gguf` se obtiene un pipeline vision-lenguaje que cabe en 16 GB si se reduce el contexto o se prescinde del proyector para liberar ~1 GB.
- Prototipado e investigacion de cuantizacion: util para estudiar el impacto de Q2_K frente a Q3_K en lm_head y embedding sobre la perplejidad y las tareas, con cifras de referencia publicadas por el autor.
- Despliegue en entornos con restricciones de memoria: la variante STARVED (14,59 GB) es la opcion mas pequena de la familia y sirve para escenarios donde el margen de VRAM es minimo, aceptando el deterioro adicional de calidad.
- Evaluacion comparativa de formatos NVFP4: permite medir el rendimiento de kernels NVFP4 en llama.cpp sobre hardware Blackwell sin el ruido que introduce la decodificacion especulativa.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card:

| Metrica | BUDGET | STARVED |
|---|---|---|
| Perplejidad (corpus diverso) | 3,3414 ± 0,07566 | 3,5139 ± 0,08154 |
| MMLU (n=1000, thinking off) | 83,29 % | 82,42 % |
| GSM8K (n=200, thinking on) | 0,93 | 0,935 |
| Velocidad de decodificacion (smoke test) | 29,2 t/s | 30,4 t/s |

El autor indica que BUDGET reproduce exactamente a su padre VERY-LOW en perplejidad y MMLU, y que todos los veredictos de la suite fallan unicamente por la ausencia del ancla KLD. No se proporcionan comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~14,7 GB para BUDGET y ~14,6 GB para STARVED, mas overhead de contexto y cache KV; con 131.072 tokens de contexto el consumo adicional puede superar la capacidad de una tarjeta de 16 GB, por lo que en la practica habra que reducir contexto o usar cuantizacion de cache KV.
- GPU recomendadas: tarjetas Blackwell (sm_120) de 16 GB, como RTX 5060 Ti, RTX 5070 o superiores; el soporte NVFP4 requiere kernels CUDA especificos de esta generacion.
- Cabe en GPU de consumo: si, en modelos Blackwell de 16 GB; no en generaciones anteriores sin soporte NVFP4.
- Opciones de despliegue: llama.cpp / llama-server con soporte de NVFP4 (tipo GGML 40) y builds posteriores al PR #28898; no se documenta compatibilidad con vLLM, TGI u Ollama en la informacion disponible.
- Vision: requiere `mmproj-BF16.gguf` (927.608.768 bytes) del repositorio MTP, lo que anade ~1 GB de VRAM.
- Latencia y throughput: ~29-30 t/s de decodificacion en el smoke test del autor sobre hardware Blackwell no especificado; sin decodificacion especulativa al haberse eliminado la cabeza MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (BUDGET) | ~26,9 B | 131.072 | GGUF NVFP4 + Q3_K/Q2_K | apache-2.0 | Sin MTP, 14,72 GB |
| Este modelo (STARVED) | ~26,9 B | 131.072 | GGUF NVFP4 + Q2_K | apache-2.0 | Sin MTP, 14,59 GB |
| Familia MTP de esatapedico (7 niveles) | ~26,9 B | 131.072 | GGUF NVFP4 con MTP | apache-2.0 | Con drafter especulativo, mayor VRAM |
| DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored | ~26,9 B | no disponible | safetensors (base) | apache-2.0 | Modelo base del tune |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoria en la informacion proporcionada, por lo que la comparacion se limita a variantes de la misma familia.

## Limitaciones y advertencias

- Deterioro de calidad por cuantizacion: la perplejidad sube de 3,3414 (BUDGET) a 3,5139 (STARVED) y MMLU cae de 83,29 % a 82,42 %; la degradacion de lm_head y embedding a Q2_K afecta especialmente a la coherencia en generaciones largas.
- El autor reporta que en el smoke test de STARVED la cola de una lista se trunco con un guion colgante, indicio de inestabilidad en formatos estructurados.
- Ausencia de cabeza MTP: no hay decodificacion especulativa, por lo que el throughput es inferior al de las variantes MTP de la misma familia.
- Requiere hardware Blackwell: los kernels NVFP4 solo funcionan en sm_120; no es desplegable en GPU Ampere, Ada u Hopper sin conversion.
- Requiere builds recientes de llama.cpp (posteriores al PR #28898) por los tensores `.scale` anadidos.
- Modelo "uncensored": el ajuste original elimina filtros de seguridad, lo que incrementa el riesgo de generar contenido danino, sesgado o no alineado; no es apto para produccion orientada al publico sin moderacion adicional.
- Riesgo de alucinacion: no se documentan evaluaciones de factualidad; la cuantizacion agresiva puede agravarlo.
- Idiomas: la etiqueta `multilingual` no especifica la lista concreta; el ingles es el idioma principal documentado.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el modelo base y el tune de DavidAU deben verificarse por separado; la model card se trunca en la seccion de atribucion.
- Sin datos de sesgos conocidos ni de evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/esatapedico/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-NVFP4-BUDGET-GGUF
- Repositorio de la familia MTP (proyector de vision): https://huggingface.co/esatapedico/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-NVFP4-MTP-GGUF
- Modelo base del tune: https://huggingface.co/DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored
- Sitio del autor de la conversion: https://www.esatapedico.com
