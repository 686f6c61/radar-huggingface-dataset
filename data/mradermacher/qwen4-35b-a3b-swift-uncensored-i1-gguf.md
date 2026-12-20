# mradermacher/Qwen4-35B-A3B-Swift-Uncensored-i1-GGUF

## Resumen

Qwen4-35B-A3B-Swift-Uncensored-i1-GGUF es la version cuantizada en formato GGUF, generada por mradermacher, del modelo JCFrags/Qwen4-35B-A3B-Swift-Uncensored. Se trata de un modelo de tipo Mixture of Experts (MoE) derivado de la familia Qwen4, con 35.000 millones de parametros en la nomenclatura del nombre y 56.376.690.560 parametros totales segun los metadatos del Hub. La nomenclatura "A3B" indica que activa aproximadamente 3.000 millones de parametros por token, lo que reduce el coste computacional en inferencia frente a un modelo denso del mismo tamano.

El modelo base es un merge afinado con un enfoque "uncensored" (sin censura) y con capacidad de razonamiento, segun las etiquetas de la model card. La variante i1-GGUF de mradermacher emplea cuantizacion con matriz de importancia (imatrix) para preservar mejor la calidad en precisiones bajas, y ofrece un amplio abanico de cuantizaciones desde IQ1_S (20,1 GB) hasta Q6_K (51,8 GB). El repositorio ocupa 687,6 GB en total y acumula 7.391 descargas.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de gran tamano en hardware de consumo mediante cuantizacion GGUF, con licencia Apache 2.0, lo que facilita su uso comercial y su integracion en herramientas como llama.cpp, Ollama o vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; etiquetado como qwen4/moe en la model card |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | Aproximadamente 3.000 millones (segun la nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | Ingles (segun la model card: `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en BF16 |
| Tamano del repositorio | 687,6 GB |
| Descargas | 7.391 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de tipo Mixture of Experts (MoE) basada en la familia Qwen4, segun las etiquetas `qwen4` y `moe` de la model card. Con 56.376.690.560 parametros totales y una activacion aproximada de 3.000 millones por token (indicada por el sufijo A3B), el modelo combina un gran numero de parametros almacenados con un coste de computo reducido por token, lo que permite ejecutarlo en configuraciones de hardware mas modestas que un modelo denso de tamano equivalente.

El modelo base, JCFrags/Qwen4-35B-A3B-Swift-Uncensored, es un merge afinado con un enfoque "uncensored" y capacidad de razonamiento (etiquetas `merge`, `reasoning` y `bf16`). La model card no proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion i1-GGUF de mradermacher utiliza una matriz de importancia (imatrix) para mejorar la fidelidad de las cuantizaciones de baja precision, lo que se traduce en una mejor relacion calidad/tamano en comparacion con cuantizaciones estaticas.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational`).
- Razonamiento (etiqueta `reasoning`; la model card no detalla el modo de razonamiento ni menciona etiquetas think).
- Capacidad multimodal de vision: la model card indica explicitamente "This is a vision model - mmproj files (if any) will be in the static repository", aunque los archivos mmproj no estan en este repositorio i1-GGUF.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidad "uncensored": el nombre del modelo base indica un afinado sin censura, aunque la model card no detalla el alcance de esta modificacion.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede mantener conversaciones multi-turno en ingles y ejecutarse en hardware de consumo gracias a las cuantizaciones GGUF de 20-42 GB, lo que permite desplegarlo en una estacion de trabajo con una GPU de 24-48 GB de VRAM o incluso en CPU con cuantizaciones bajas.
- Generacion de texto con razonamiento en entornos sin conexion: la etiqueta `reasoning` y la licencia Apache 2.0 permiten usarlo en aplicaciones privadas o air-gapped donde no se puede enviar datos a APIs externas.
- Prototipado de pipelines de IA generativa: al ser un GGUF compatible con llama.cpp y Ollama, es adecuado para probar rapidamente un modelo MoE de gran tamano antes de decidir un despliegue en produccion con vLLM o TGI.
- Investigacion sobre cuantizacion y eficiencia de MoE: el repositorio ofrece 23 cuantizaciones distintas con imatrix, lo que permite comparar calidad frente a tamano y estudiar el impacto de la cuantizacion en modelos MoE.
- Generacion de codigo y texto tecnico en ingles: aunque no hay benchmarks publicados, el modelo base Qwen4 y su orientacion conversacional lo hacen apto para asistencia de codigo en ingles, siempre que se valide la calidad con pruebas propias.
- Aplicaciones de vision (con mmproj): si se descargan los archivos mmproj del repositorio estatico, el modelo puede procesar imagenes junto con texto, por ejemplo para descripcion de imagenes o preguntas visuales, aunque la model card no detalla el rendimiento en tareas de vision.
- Despliegue en entornos con restricciones de licencia: la licencia Apache 2.0 permite uso comercial sin las restricciones adicionales de otras licencias, lo que lo hace adecuado para productos derivados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del archivo GGUF mas el overhead de contexto. Orientativamente: IQ1_S ~20 GB, IQ2_M ~24 GB, IQ3_M ~28 GB, IQ4_XS ~32 GB, Q4_K_M ~37 GB, Q5_K_M ~42 GB, Q6_K ~52 GB.
- GPU recomendadas: para cuantizaciones Q4_K_M o superiores, se recomienda una GPU con 48 GB de VRAM (A6000, A40, L40S) o dos GPU de 24 GB (RTX 3090/4090) en configuracion multi-GPU. Para cuantizaciones IQ2-IQ3, una GPU de 24 GB (RTX 3090/4090) puede ser suficiente. En entornos de servidor, A100 80 GB o H100 permiten ejecutar cuantizaciones altas con contexto largo.
- Cabe en consumer GPU: si, en cuantizaciones IQ1-IQ3 en GPU de 24 GB; las cuantizaciones Q4-Q6 requieren 32-48 GB o configuraciones multi-GPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui; vLLM y TGI requieren el modelo en formato safetensors/BF16, no directamente el GGUF.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con ~3.000 millones de parametros activos, el throughput por token deberia ser superior al de un modelo denso de 56.000 millones, pero no hay datos medidos en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Swift-Uncensored-i1-GGUF (este) | 56,4 B | ~3 B (A3B) | No disponible | Apache 2.0 | GGUF en Hugging Face |
| JCFrags/Qwen4-35B-A3B-Swift-Uncensored (base) | 56,4 B | ~3 B (A3B) | No disponible | Apache 2.0 | BF16 en Hugging Face |
| mradermacher/Qwen4-35B-A3B-Swift-Uncensored-GGUF (estatico) | 56,4 B | ~3 B (A3B) | No disponible | Apache 2.0 | GGUF estatico en Hugging Face |

No se dispone de datos de benchmarks ni de contexto para comparar el rendimiento frente a otros modelos MoE de la misma categoria (por ejemplo, Mixtral o DeepSeek MoE), por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo "uncensored", es previsible que tenga menos filtros de seguridad y mayor probabilidad de generar contenido sensible o inapropiado.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo de lenguaje, existe riesgo de generar informacion falsa, especialmente en cuantizaciones de baja precision (IQ1-IQ2).
- Limitaciones de contexto o idioma: el modelo esta etiquetado solo en ingles (`language: en`), por lo que el rendimiento en castellano u otros idiomas no esta garantizado. La longitud de contexto no esta disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, con obligacion de incluir el aviso de licencia y la atribucion correspondiente.
- Caveats para produccion: las cuantizaciones IQ1/IQ2 tienen calidad reducida (la propia model card las describe como "for the desperate" o "mostly desperate"); para produccion se recomienda Q4_K_M o superior. El modelo es un merge "uncensored" sin benchmarks publicados, por lo que su calidad en tareas especificas debe validarse con evaluaciones propias. Los archivos mmproj para vision no estan en este repositorio, sino en el repositorio estatico.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Swift-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/JCFrags/Qwen4-35B-A3B-Swift-Uncensored
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Swift-Uncensored-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Qwen4-35B-A3B-Swift-Uncensored-i1-GGUF
- README de referencia sobre uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
