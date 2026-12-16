# mradermacher/Qwen4-35B-A3B-Uncensored-RP-DPO-i1-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-RP-DPO-i1-GGUF es una cuantizacion en formato GGUF, generada con el metodo imatrix de mradermacher, del modelo Shifusen/Qwen4-35B-A3B-Uncensored-RP-DPO. Este modelo base es, a su vez, un ajuste de Qwen4-35B-A3B (un modelo de arquitectura MoE de Qwen) modificado para eliminar los mecanismos de rechazo (abliterated/uncensored) y orientado a roleplay, con un ajuste adicional mediante DPO y LoRA fusionada.

El modelo esta pensado para despliegue local en entornos con recursos limitados mediante llama.cpp u otros motores compatibles con GGUF. Su interes principal radica en combinar una arquitectura MoE (35B parametros totales, 3B activos segun la nomenclatura A3B) con la posibilidad de ejecutarse en GPU de consumo, ofreciendo ademas capacidades de vision y lenguaje y un comportamiento sin filtros de contenido.

La licencia declarada es Apache 2.0, heredada del modelo Qwen original. La informacion disponible sobre el modelo es limitada: no se publican datos de entrenamiento, benchmarks ni especificaciones detalladas de contexto o cuantizacion del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; vision-language |
| Parametros totales | 35B (segun nomenclatura del modelo) |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (imatrix) |
| Idiomas soportados | ingles (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones imatrix); modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE (Mixture of Experts) con 35B parametros totales y aproximadamente 3B parametros activos por token, lo que permite un coste de inferencia cercano al de un modelo de 3B pese a la capacidad representacional de 35B. Ademas, el modelo es vision-language, lo que implica soporte multimodal de imagen y texto; los archivos mmproj correspondientes se encuentran en el repositorio estatico de cuantizaciones.

Sobre el modelo base se aplico un ajuste orientado a roleplay (RP) y una modificacion de tipo abliterated/uncensored para eliminar los mecanismos de rechazo. Posteriormente se aplico un ajuste con DPO (Direct Preference Optimization) y una LoRA fusionada, segun las etiquetas de la model card. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni los detalles del proceso de alineamiento.

Esta publicacion concreta es una cuantizacion GGUF realizada por mradermacher con el metodo imatrix (importancia ponderada), que genera archivos de calibracion para producir cuantizaciones de mejor calidad a igual tamano. Se ofrecen 23 variantes de cuantizacion desde IQ1_S (20,1 GB) hasta Q6_K (41,6 GB), ademas del archivo imatrix de 0,5 GB.

## Capacidades

- Generacion de texto conversacional y roleplay, con comportamiento sin filtros de rechazo (uncensored/abliterated).
- Capacidades de vision-language (procesamiento de imagenes junto con texto), segun las etiquetas del modelo.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo Qwen4 base, aunque no se documentan detalles especificos.
- Soporte multilingue limitado al ingles segun la model card.
- Compatible con endpoints (tag endpoints_compatible).
- No se documenta soporte explicito de tool calling, function calling ni agentes en la informacion disponible.

## Casos de uso

- Roleplay y narrativa interactiva: el ajuste DPO y la orientacion a RP, junto con la eliminacion de rechazos, lo hacen adecuado para personajes conversacionales y fiction interactiva en local.
- Asistente conversacional sin filtros en entornos privados: para usuarios que necesitan respuestas sin restricciones de contenido en un despliegue controlado.
- Analisis de imagenes con descripcion textual: gracias a su naturaleza vision-language, puede usarse para generar descripciones o responder preguntas sobre imagenes.
- Despliegue en GPU de consumo: las cuantizaciones Q4_K_M (36,7 GB) o IQ4_XS (31,6 GB) permiten ejecutar un modelo MoE de 35B en estaciones de trabajo con 24-48 GB de VRAM.
- Investigacion sobre alineamiento y censura: util para estudiar el efecto de tecnicas abliterated y DPO en modelos MoE.
- Generacion de texto creativo en ingles: cuentos, guiones y dialogos con un modelo de capacidad representacional alta y coste de inferencia reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 20 GB (IQ1_S) y 42 GB (Q6_K) segun la cuantizacion; las opciones recomendadas Q4_K_M (36,7 GB) e IQ4_XS (31,6 GB) requieren aproximadamente 32-37 GB de VRAM o memoria unificada.
- GPU recomendadas: A100 40/80 GB, H100, o configuraciones multi-GPU con RTX 4090 (24 GB) en paralelo; una RTX 4090 individual no es suficiente para las cuantizaciones de calidad media-alta.
- Cabe en GPU de consumo: si, en GPUs con 32 GB o mas (por ejemplo, RTX 5090 si dispone de esa memoria) o mediante offload parcial a CPU con llama.cpp; las cuantizaciones IQ1/IQ2 (20-24 GB) pueden caber en una RTX 4090 con calidad muy degradada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros motores compatibles con GGUF; para vision, usar los archivos mmproj del repositorio estatico.
- Latencia y throughput estimados: no disponibles; al ser MoE con 3B activos, el throughput deberia ser notablemente superior al de un modelo denso de 35B, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-RP-DPO-i1-GGUF (este) | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | GGUF imatrix |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | transformers/safetensors |
| Shifusen/Qwen4-35B-A3B-Uncensored-RP-DPO | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | transformers |

No se dispone de datos de benchmarks ni de otros modelos comparables documentados en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo uncensored/abliterated: la eliminacion de rechazos puede producir contenido inapropiado, ofensivo o peligroso; requiere supervision y filtros externos en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; los ajustes de roleplay y DPO pueden favorecer respuestas creativas sobre las factuales.
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta documentado.
- Longitud de contexto: no disponible; no se puede garantizar el comportamiento en contextos largos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los ajustes intermedios deben verificarse por si heredan restricciones adicionales.
- Cuantizaciones de baja precision (IQ1, IQ2, Q2_K) degradan notablemente la calidad; se recomienda Q4_K_M o superior para uso real.
- El modelo es vision-language, pero los archivos mmproj no estan en este repositorio sino en el estatico; un despliegue solo de texto no los necesita.
- El recuento de parametros no esta verificado por Hugging Face; el tamano del repo (687,6 GB) incluye todas las cuantizaciones y no debe usarse para inferir el tamano de un archivo individual.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-RP-DPO-i1-GGUF
- Modelo base: https://huggingface.co/Shifusen/Qwen4-35B-A3B-Uncensored-RP-DPO
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-RP-DPO-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-Uncensored-RP-DPO-i1-GGUF
- Licencia Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
