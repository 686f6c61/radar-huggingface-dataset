# mradermacher/Smaug-Qwen4-35B-A3B-Faithful-v2-i1-GGUF

## Resumen

Smaug-Qwen4-35B-A3B-Faithful-v2-i1-GGUF es una cuantizacion en formato GGUF generada por mradermacher a partir del modelo base abacusai/Smaug-Qwen4-35B-A3B-Faithful-v2. Se trata de una familia de archivos GGUF obtenidos con cuantizacion ponderada mediante matrices de importancia (imatrix), lo que permite reducir el peso original a distintos niveles de compression manteniendo la calidad relativa en cada bit-depth.

El modelo subyacente es una variante de Qwen4 de tipo Mixture of Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (segun la nomenclatura A3B). El repositorio agrupa 24 cuantizaciones distintas, desde IQ1_S e IQ2_XXS hasta Q6_K, ocupando un total de 26 GB, lo que facilita ejecutar el modelo en GPUs de consumo y en CPU.

Es relevante para desarrollo porque permite desplegar un modelo conversacional de 35B parametros en hardware modesto gracias a la activacion dispersa (solo unos 3B parametros por token) y al soporte de multiples niveles de cuantizacion, incluyendo los nuevos formatos IQ de llama.cpp. La model card no aporta informacion sobre arquitectura detallada, entrenamiento, licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (Qwen4-35B-A3B), transformador disperso; detalles completos no disponibles |
| Parametros totales | 56.376.690.560 segun metadatos del Hub; 35B segun nomenclatura del nombre (35B-A3B); datos contradictorios, no disponibles para confirmar |
| Parametros activos | aproximadamente 3B (A3B) segun el nombre del modelo |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponibles (tag conversational) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizacion a partir de pesos HF) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura completa del modelo base. Por el nombre (Qwen4-35B-A3B-Faithful-v2) se deduce que se trata de una variante de la familia Qwen4 con arquitectura Mixture of Experts de 35.000 millones de parametros totales y unos 3.000 millones activos por token. El sufijo "Faithful-v2" sugiere una version ajustada o alineada para conversacion, pero no se incluyen detalles sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO.

La innovacion tecnica relevante en este repositorio es el proceso de cuantizacion: mradermacher aplica cuantizacion ponderada por imatrix (matrices de importancia) sobre el modelo base abacusai/Smaug-Qwen4-35B-A3B-Faithful-v2. Los archivos se generaron con convert_type hf y quantize_version 2, lo que indica una conversion desde pesos Hugging Face al formato GGUF de llama.cpp. La cuantizacion con imatrix busca minimizar la degradacion de calidad en los formatos de menor bit-depth (IQ1-IQ3) asignando mas precision a los pesos mas influyentes en las activaciones.

## Capacidades

- Generacion de texto conversacional (tag conversational en el Hub).
- Compatible con endpoints (tag endpoints_compatible).
- Soporte de multiples niveles de cuantizacion con calidad degradada progresivamente segun bit-depth.
- Razonamiento y capacidades del modelo base Qwen4-35B-A3B (no detalladas en la model card).
- Capacidades multilingues: no disponibles.
- No se documentan capacidades de vision, audio, tool calling ni agentes en la informacion proporcionada.

## Casos de uso

- Chatbot conversacional en GPU de consumo: usar las cuantizaciones Q4_K_M o Q5_K_M (probablemente 19-24 GB) para ejecutar un modelo MoE de 35B con ~3B activos en una RTX 4090 (24 GB) con llama.cpp o Ollama, manteniendo calidad conversacional cercana al modelo original.
- Inferencia en CPU con memoria RAM limitada: desplegar IQ2_M, IQ2_XS o IQ2_XXS (por debajo de ~12-14 GB) en un servidor con 16-32 GB de RAM usando llama.cpp, apto para prototipos o entornos sin GPU.
- Evaluacion academica de cuantizacion: comparar las 24 variantes IQ1-IQ6 sobre el mismo modelo base para estudiar la degradacion de perplejidad y calidad conversacional en funcion del bit-depth.
- Despliegue en entornos edge con VRAM restringida: usar Q2_K_S o IQ3_XXS (~10-12 GB) en portatiles con GPU de 12-16 GB para aplicaciones de generacion de texto de baja latencia gracias a la activacion de solo 3B parametros.
- Bases de codigo o documentacion interna: integrar la cuantizacion Q4_K_M en un servidor con vLLM o llama.cpp server para responder preguntas sobre documentacion, aprovechando endpoints_compatible del repositorio.
- Filtrado y clasificacion de texto: usar las variantes IQ2/IQ3 en pipelines de procesamiento masivo donde el coste por token es critico y la precision absoluta no lo es.
- Investigacion sobre MoE disperso: disponer de cuantizaciones ligeras para reproducir experimentos de memoria y throughput en entornos academicos sin acceso a GPUs A100/H100.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aprox. 5-7 GB en IQ1_S/IQ1_M, 8-11 GB en IQ2_S/IQ2_XXS/IQ2_XS/IQ2_M, 11-15 GB en Q3_K_S/Q3_K_M/IQ3_XXS/IQ3_XS/IQ3_M/IQ3_S, 15-20 GB en Q4_0/Q4_1/Q4_K_S/IQ4_NL/IQ4_XS, 19-24 GB en Q4_K_M/Q5_K_S/Q5_K_M, y 24-30 GB en Q6_K (estimaciones orientativas basadas en 35B parametros totales y activacion dispersa; no confirmadas en la model card).
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; RTX 3090 (24 GB) equivalente; A100 40 GB o H100 80 GB para Q6_K y contexto largo; GPUs de 12-16 GB (RTX 3060 12GB, RTX 4070 Ti 16GB) para IQ2-IQ3.
- Caben en GPU de consumo: si, desde IQ2 (8-11 GB) hasta Q5_K_M (hasta 24 GB).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python, y servidores compatibles GGUF (vLLM no soporta GGUF directamente en todos los casos; TGI no).
- Latencia y throughput estimados: no disponibles formalmente; en un MoE de ~3B activos se espera throughput alto por token generado, pero no hay mediciones publicadas en la informacion disponible.

## Comparativa con modelos similares

No se ha proporcionado informacion sobre modelos comparables dentro de la busqueda web. Como referencia orientativa de la categoria, se podria comparar con:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Smaug-Qwen4-35B-A3B-Faithful-v2-i1-GGUF | 35B totales / ~3B activos | no disponible | no disponible | GGUF en HF (24 cuantizaciones) |
| abacusai/Smaug-Qwen4-35B-A3B-Faithful-v2 (base) | 35B totales / ~3B activos | no disponible | no disponible | pesos HF |
| Otros MoE similares (p.ej. Mixtral 8x7B, Qwen MoE) | 47B / 12,9B activos (Mixtral) | 32K (Mixtral) | Apache 2.0 (Mixtral) | GGUF/HF |

La comparativa detallada de rendimiento no es posible sin benchmarks publicados.

## Limitaciones y advertencias

- Licencia no disponible en el repositorio: no se puede confirmar el uso comercial; consultar la licencia del modelo base abacusai/Smaug-Qwen4-35B-A3B-Faithful-v2 antes de usar en produccion.
- La cuantizacion con imatrix introduce perdidas de calidad medibles en los formatos IQ1 e IQ2; esos niveles no son recomendables para tareas de razonamiento complejo o generacion fiable.
- No hay informacion sobre idiomas soportados, sesgos conocidos ni datos de entrenamiento; no se puede evaluar el riesgo de sesgo ni el comportamiento multilingue.
- Riesgo de alucinacion: inherente a modelos de lenguaje conversacionales; no se han publicado evaluaciones de fidelidad ("Faithful") para verificar comportamiento.
- El repositorio tiene 0 descargas y 0 likes; el modelo no ha sido validado ampliamente por la comunidad.
- Los metadatos del Hub indican 56.376.690.560 parametros mientras el nombre indica 35B: existe una discrepancia no aclarada en la model card; verificar antes de planificar requisitos de memoria.
- No se detalla la longitud de contexto soportada; contextos largos requeriran mucha mas VRAM por el cache KV.
- No se documentan capacidades de tool calling, agentes ni vision; asumir que no estan garantizadas.
- Los GGUF con tag endpoints_compatible pueden requerir configuracion especifica del servidor para exponer la API compatible con OpenAI.
- Las cuantizaciones Q4_0 y Q4_1 son legacy; se recomienda Q4_K_M o IQ4_XS para mejor relacion calidad/tamano.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Smaug-Qwen4-35B-A3B-Faithful-v2-i1-GGUF
- Modelo base (citado en la model card): https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Faithful-v2
- Perfil del autor mradermacher: no disponible en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
