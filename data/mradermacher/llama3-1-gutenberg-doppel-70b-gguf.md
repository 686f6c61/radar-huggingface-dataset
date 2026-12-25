# mradermacher/Llama3.1-Gutenberg-Doppel-70B-GGUF

## Resumen

Llama3.1-Gutenberg-Doppel-70B-GGUF es la version cuantizada a formato GGUF del modelo nbeerbower/Llama3.1-Gutenberg-Doppel-70B, un ajuste fino (fine-tuning) sobre la arquitectura Llama 3.1 de 70.000 millones de parametros, orientado a mejorar la calidad de la escritura creativa mediante entrenamiento DPO con datasets derivados del corpus Project Gutenberg. La cuantizacion ha sido realizada por mradermacher, un autor reconocido en el ecosistema de modelos cuantizados para inferencia local.

El modelo resuelve el problema de desplegar un LLM de gran tamano (70B) en hardware con VRAM limitada: ofrece versiones comprimidas desde Q2_K (26,5 GB) hasta Q8_0 (75,1 GB), permitiendo ejecutar el modelo con llama.cpp, Ollama u otros motores compatibles con GGUF. Es relevante porque combina un modelo base de alta capacidad con ajuste especifico para prosa literaria y una familia completa de cuantizaciones listas para usar en produccion o entornos de desarrollo local.

Al estar basado en Llama 3.1, hereda el soporte multilingual nominal de la familia, aunque el ajuste DPO y los datasets usados son exclusivamente en ingles. La licencia Llama 3.1 condiciona el uso comercial a los terminos de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama 3.1, decoder-only) |
| Parametros totales | 70.553.706.560 (~70,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 3.1: hasta 128K tokens en el modelo base, no confirmado en esta cuantizacion) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.1 |
| Formato de pesos | GGUF (archivos .gguf; Q6_K y Q8_0 divididos en 2 partes) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only de la familia Llama 3.1 con aproximadamente 70.500 millones de parametros. Sobre la base Llama 3.1, el autor (nbeerbower) aplico un ajuste fino con DPO (Direct Preference Optimization) utilizando dos datasets: jondurbin/gutenberg-dpo-v0.1 y nbeerbower/gutenberg2-dpo, ambos derivados del corpus de libros de dominio publico de Project Gutenberg. El objetivo del entrenamiento es alinear las preferencias de generacion hacia una prosa mas literaria, coherente y estilisticamente rica.

La cuantizacion realizada por mradermacher es de tipo estatico ("static quants"), generada a partir de los pesos en formato Hugging Face convertidos a GGUF. Se ofrecen variantes con y sin imatrix (estas ultimas en un repositorio separado: Llama3.1-Gutenberg-Doppel-70B-i1-GGUF). No se dispone de informacion sobre el numero exacto de tokens de entrenamiento DPO, la composicion detallada de los datasets ni si se emplearon tecnicas adicionales como RLHF o decodificacion especulativa.

## Capacidades

- Generacion de texto en ingles con enfasis en prosa literaria y escritura creativa gracias al ajuste DPO con datos de Gutenberg.
- Razonamiento conversacional multi-turno (etiqueta "conversational" en los metadatos del Hub).
- Capacidades heredadas de Llama 3.1: generacion de codigo, matematicas y razonamiento general, aunque no verificadas especificamente tras el ajuste DPO.
- Soporte de tool calling / function calling heredado del modelo base Llama 3.1 (no confirmado explicitamente en la informacion disponible para esta cuantizacion).
- Capacidades multilingues limitadas al ingles segun los metadatos (idiomas: en).
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion proporcionada.

## Casos de uso

- Generacion de ficcion y narrativa: el ajuste DPO con datos de Project Gutenberg esta orientado a producir prosa literaria de mayor calidad, por lo que es adecuado para asistencia en escritura de novelas, relatos y guiones en ingles.
- Reescritura y edicion de textos: el modelo puede utilizarse para mejorar el estilo de pasajes existentes, manteniendo coherencia narrativa en documentos largos gracias a la ventana de contexto heredada de Llama 3.1.
- Chat conversacional local: las cuantizaciones Q4_K_M y Q5_K_M permiten desplegar el modelo en estaciones de trabajo con GPU de 48 GB o configuraciones multi-GPU, sirviendo como asistente conversacional privado sin dependencia de la nube.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 11 variantes de cuantizacion, lo que permite a investigadores medir el impacto de la compresion en perplejidad y calidad generativa sobre un mismo modelo ajustado.
- Prototipado de pipelines de generacion de contenido: integrable en flujos que requieran generacion de texto largo en ingles con calidad estilistica, usando llama.cpp o servidores compatibles con la API de OpenAI (etiqueta endpoints_compatible).
- Investigacion sobre alineacion DPO: el modelo sirve como caso de estudio del efecto del DPO con datos literarios sobre un LLM de 70B, permitiendo comparar con el Llama 3.1 base en tareas de generacion creativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~26,5 GB; Q3_K_M ~34,4 GB; Q4_K_M ~42,6 GB; Q5_K_M ~50,0 GB; Q6_K ~58,0 GB; Q8_0 ~75,1 GB (mas overhead de contexto KV cache).
- GPU recomendadas: A100 80 GB o H100 80 GB para Q6_K/Q8_0; 2x RTX 4090 (24 GB cada una) para Q4_K_M con contexto moderado; A6000/RTX A6000 48 GB para Q4_K_M/Q5_K_S.
- Cabe en consumer GPU: si, con cuantizaciones bajas (Q2_K, Q3_K_S) en una RTX 4090 24 GB o configuraciones multi-GPU; para Q4_K_M se recomienda al menos 48 GB de VRAM total.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con endpoints OpenAI (etiqueta endpoints_compatible); no se menciona soporte especifico de vLLM o TGI para GGUF en la informacion disponible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama3.1-Gutenberg-Doppel-70B-GGUF (este) | ~70,5B | heredado de Llama 3.1, no confirmado | sin benchmarks publicados | llama3.1 | Hugging Face (mradermacher) |
| Llama3.1-Gutenberg-Doppel-70B (original, nbeerbower) | ~70,5B | heredado de Llama 3.1 | sin benchmarks publicados | llama3.1 | Hugging Face (nbeerbower) |
| Llama3.1-Gutenberg-Doppel-70B-i1-GGUF (imatrix) | ~70,5B | heredado de Llama 3.1 | sin benchmarks publicados | llama3.1 | Hugging Face (mradermacher) |

No se dispone de datos de rendimiento comparativo ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al estar entrenado sobre Project Gutenberg (literatura historica en ingles) puede reflejar sesgos propios del corpus.
- Riesgo de alucinacion: inherente a los LLM de esta escala; no se han publicado evaluaciones especificas de fidelidad tras el ajuste DPO.
- Limitaciones de contexto o idioma: el modelo esta ajustado exclusivamente en ingles; el rendimiento en otros idiomas no esta garantizado aunque Llama 3.1 tenga capacidad multilingual.
- Restricciones de licencia: licencia Llama 3.1 de Meta, que impone condiciones al uso comercial (incluida la politica de usuarios aceptables y obligaciones de atribucion).
- Caveats para produccion: las cuantizaciones Q2_K y Q3_K pueden degradar significativamente la calidad; el autor recomienda Q4_K_S/Q4_K_M como equilibrio velocidad/calidad. Los archivos Q6_K y Q8_0 estan divididos en dos partes y requieren concatenacion previa. El repositorio ocupa 481,3 GB en total; descargar solo la variante necesaria.
- No se ha verificado el comportamiento de tool calling ni de agentes tras el ajuste DPO.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/mradermacher/Llama3.1-Gutenberg-Doppel-70B-GGUF
- Modelo base (original): https://huggingface.co/nbeerbower/Llama3.1-Gutenberg-Doppel-70B
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Llama3.1-Gutenberg-Doppel-70B-i1-GGUF
- Pagina de descarga del modelo: https://hf.tst.eu/model#Llama3.1-Gutenberg-Doppel-70B-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Repositorio de solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Dataset DPO 1: https://huggingface.co/datasets/jondurbin/gutenberg-dpo-v0.1
- Dataset DPO 2: https://huggingface.co/datasets/nbeerbower/gutenberg2-dpo
- Grafica de perplejidad por cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
