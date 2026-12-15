# mradermacher/Gemma-4-E2B-Kurdish-Sorani-i1-GGUF

## Resumen

Gemma-4-E2B-Kurdish-Sorani-i1-GGUF es la version cuantizada en formato GGUF del modelo SoftMaxRD/Gemma-4-E2B-Kurdish-Sorani, un ajuste fino de la familia Gemma 4 orientado al kurdo sorani (central kurdish, codigo ISO ckb). El modelo base parte de Gemma-4-E2B, una variante de aproximadamente 4.628 millones de parametros totales segun los metadatos del Hub, y ha sido adaptado mediante un pipeline de continued pre-training (CPT), supervised fine-tuning (SFT) y DPO sobre el dataset SoftMaxRD/kurdish-sorani-tier-c.

La relevancia de esta publicacion reside en que mradermacher, un cuantizador muy conocido en el ecosistema open source, ofrece variantes con imatrix (i1) en un rango amplio de niveles de cuantizacion, desde IQ1_S (2,4 GB) hasta Q6_K (3,9 GB), lo que permite ejecutar el modelo en hardware de consumo. Ademas, la model card indica que se trata de un modelo con capacidad de vision, con archivos mmproj disponibles en el repositorio estatico.

El modelo esta publicado bajo licencia Apache 2.0 y soporta kurdo sorani (ckb) e ingles (en) segun las etiquetas de la model card. Su publicacion facilita el despliegue de un asistente conversacional en kurdo sorani en entornos con recursos limitados, un idioma con escasa representacion en modelos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E2B); detalles internos no disponibles |
| Parametros totales | 4.628.569.635 (~4,63 mil millones) segun metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, Q2_K_S, Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; tambien versiones estaticas en el repo Gemma-4-E2B-Kurdish-Sorani-GGUF |
| Idiomas soportados | kurdo sorani (ckb) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base SoftMaxRD/Gemma-4-E2B-Kurdish-Sorani es un ajuste fino de Gemma-4-E2B, una arquitectura transformer de la familia Gemma 4 con aproximadamente 4.628 millones de parametros. Segun las etiquetas de la model card, el entrenamiento se estructuro en tres fases: continued pre-training (CPT) para adaptar el modelo al kurdo sorani, supervised fine-tuning (SFT) para tareas conversacionales y DPO (Direct Preference Optimization) para alinear las respuestas. El dataset utilizado es SoftMaxRD/kurdish-sorani-tier-c, un conjunto de datos en kurdo sorani organizado por niveles.

La model card etiqueta el modelo como "vision model", lo que indica que la familia Gemma 4 E2B incorpora capacidad multimodal de vision; los archivos mmproj necesarios para el procesamiento de imagenes se encuentran en el repositorio estatico (Gemma-4-E2B-Kurdish-Sorani-GGUF). No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni hiperparametros del proceso de ajuste.

La cuantizacion i1 (imatrix) realizada por mradermacher utiliza un fichero imatrix (0,1 GB) para ponderar la importancia de cada tensor durante la cuantizacion, lo que suele mejorar la calidad respecto a cuantizaciones estaticas del mismo tamano, especialmente en niveles bajos (IQ2, IQ3).

## Capacidades

- Generacion de texto conversacional en kurdo sorani (ckb) e ingles.
- Capacidad de vision segun la model card (requiere archivos mmproj del repositorio estatico).
- Ajuste mediante SFT y DPO, orientado a respuestas alineadas en conversacion.
- Soporte de cuantizacion amplia para despliegue en CPU, GPU y Ollama.
- Capacidades de tool calling y agentes: no disponibles en la informacion proporcionada.
- Razonamiento matematico y generacion de codigo: no documentadas especificamente para este ajuste.

## Casos de uso

- Asistente conversacional en kurdo sorani: el modelo puede gestionar dialogos multi-turno en ckb gracias a su ajuste SFT y DPO, siendo adecuado para aplicaciones de atencion al usuario en comunidades kurdo-parlantes donde otros modelos abiertos tienen un rendimiento limitado.
- Traduccion y adaptacion de contenidos entre kurdo sorani e ingles: el modelo soporta ambos idiomas, por lo que puede emplearse en pipelines de traduccion o generacion de contenido bilingue, aunque la calidad debe validarse con evaluaciones propias.
- Despliegue en entornos con hardware limitado: las cuantizaciones IQ2/IQ3 (2,5-3,4 GB) permiten ejecutar el modelo en GPUs de consumo de 4-6 GB de VRAM o incluso en CPU, facilitando su uso en portatiles y estaciones de trabajo modestas.
- Integracion en Ollama y llama.cpp: la disponibilidad de GGUF con imatrix permite desplegar el modelo con una sola linea en Ollama o mediante llama.cpp, ideal para prototipos locales y aplicaciones de escritorio.
- Educacion y preservacion linguistica: el modelo puede servir para generar materiales didacticos o responder preguntas en kurdo sorani, contribuyendo a la disponibilidad de herramientas de IA en un idioma con pocos recursos.
- Procesamiento de imagenes con texto en kurdo sorani: si se despliega con los archivos mmproj, el modelo puede describir o responder preguntas sobre imagenes, util en aplicaciones de accesibilidad o documentacion visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,4-3,9 GB segun la cuantizacion elegida (IQ1_S a Q6_K), mas overhead de contexto y KV cache.
- GPU recomendadas: cualquier GPU con 4-6 GB de VRAM o superior (RTX 3050, RTX 3060, RTX 4060, RTX 4090, A100, H100) puede ejecutar las cuantizaciones Q4_K_M o superiores con holgura.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas para cuantizaciones IQ2/IQ3, y 6-8 GB para Q4_K_M/Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama (etiqueta ollama en la model card), y cualquier runtime compatible con GGUF; el modelo base en safetensors puede servirse con transformers, vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma-4-E2B-Kurdish-Sorani-i1-GGUF (este) | ~4,63 mil millones | no disponible | ckb, en | Apache 2.0 | GGUF (i1) |
| SoftMaxRD/Gemma-4-E2B-Kurdish-Sorani (base) | ~4,63 mil millones | no disponible | ckb, en | Apache 2.0 | safetensors |
| Gemma-4-E2B (original) | ~4,63 mil millones | no disponible | multilingue (segun familia Gemma) | Apache 2.0 (segun familia Gemma) | safetensors |
| mradermacher/Gemma-4-E2B-Kurdish-Sorani-GGUF (estatico) | ~4,63 mil millones | no disponible | ckb, en | Apache 2.0 | GGUF (estatico) |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de benchmarks ni de modelos comparables de otros autores en kurdo sorani dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un ajuste sobre Gemma 4, puede heredar sesgos del modelo original.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje; el ajuste DPO puede reducir pero no eliminar este riesgo.
- Limitaciones de contexto o idioma: el contexto maximo no esta documentado; el soporte se limita a kurdo sorani e ingles, y el rendimiento en otros idiomas puede degradarse.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base Gemma 4 (verificar terminos de Google para Gemma).
- Caveats para produccion: las cuantizaciones IQ1/IQ2 tienen calidad reducida (la propia model card las etiqueta como "for the desperate" o "lower quality"); para produccion se recomienda Q4_K_M o superior. La capacidad de vision requiere los archivos mmproj del repositorio estatico, no incluidos en este repo i1.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Gemma-4-E2B-Kurdish-Sorani-i1-GGUF
- Modelo base: https://huggingface.co/SoftMaxRD/Gemma-4-E2B-Kurdish-Sorani
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Gemma-4-E2B-Kurdish-Sorani-GGUF
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#Gemma-4-E2B-Kurdish-Sorani-i1-GGUF
- Dataset: SoftMaxRD/kurdish-sorani-tier-c (referenciado en la model card)
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
