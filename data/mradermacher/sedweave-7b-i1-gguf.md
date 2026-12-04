# mradermacher/sedweave-7b-i1-GGUF

## Resumen

sedweave-7b-i1-GGUF es la versión cuantizada en formato GGUF del modelo asterbraid/sedweave-7b, un modelo de lenguaje de 7.615.616.512 parámetros (aproximadamente 7,6 mil millones) orientado a la generación de código y a la traducción de texto a código. La cuantización ha sido realizada por mradermacher, un conocido creador de cuantizaciones GGUF, y emplea el método i1 (imatrix) para producir versiones de alta calidad en distintos niveles de compresión.

El modelo base está construido sobre la familia Qwen (según las etiquetas de la model card) y se ha entrenado con los datasets asterbraid/sedweave-data y asterbraid/sedweave-real-data, con un enfoque explícito en la verificación de ejecución del código generado ("execution-verified"). La licencia es Apache 2.0, lo que permite uso comercial sin restricciones significativas.

La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo especializado en código en hardware de consumo, gracias a las cuantizaciones que van desde los 2,0 GB (IQ1_S) hasta los 6,4 GB (Q6_K). El repositorio completo ocupa 89,0 GB porque incluye todas las variantes. El idioma declarado es únicamente inglés y la longitud de contexto no está especificada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen, segun etiquetas de la model card) |
| Parametros totales | 7.615.616.512 (aproximadamente 7,6 mil millones) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas fichero imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); el modelo base en safetensors |
| Tamano del repositorio | 89,0 GB (incluye todas las variantes) |
| Modelo base | asterbraid/sedweave-7b |
| Datasets de entrenamiento | asterbraid/sedweave-data, asterbraid/sedweave-real-data |

## Arquitectura y entrenamiento

El modelo base es un transformer de aproximadamente 7,6 mil millones de parámetros, encuadrado en la familia Qwen según las etiquetas de la model card. No se dispone de información detallada sobre el número de capas, dimensiones ocultas, mecanismo de atención ni sobre el número total de tokens de entrenamiento. Tampoco se especifica si se emplearon técnicas de alineación como RLHF o DPO.

El aspecto diferencial declarado es el enfoque "execution-verified": los datos de entrenamiento (asterbraid/sedweave-data y asterbraid/sedweave-real-data) parecen orientados a que el código generado sea verificado mediante ejecución, lo que en principio debería reducir errores sintácticos y semánticos en la generación de código. La cuantización i1 emplea un fichero imatrix para ponderar la importancia de los tensores durante la compresión, lo que según el autor produce una calidad superior a las cuantizaciones estáticas equivalentes en tamaño.

## Capacidades

- Generación de código y traducción de texto a código (text-to-code), su especialidad principal según las etiquetas.
- Generación de texto conversacional (etiqueta "conversational").
- Verificación de ejecución del código generado como parte del proceso de entrenamiento ("execution-verified").
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo de idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Generación de código en producción: el modelo puede integrarse en pipelines de CI/CD para autocompletar funciones o generar tests a partir de descripciones en lenguaje natural, aprovechando su entrenamiento orientado a código verificado por ejecución.
- Asistentes de programación en local: al disponer de cuantizaciones de 4,6-4,8 GB (Q4_K_S, Q4_K_M), puede ejecutarse en portátiles con GPU de consumo para autocompletado y chat sobre código sin enviar datos a la nube.
- Traducción de especificaciones a código: convertir descripciones textuales de requisitos en esqueletos de funciones o scripts, adecuado por su etiqueta text-to-code.
- Generación de scripts de automatización: creación de scripts de shell, Python o similares para tareas de administración de sistemas, con la ventaja de que el modelo ha sido entrenado con verificación de ejecución.
- Educación y aprendizaje de programación: un asistente local que explica y genera ejemplos de código en inglés, ejecutable en hardware modesto con cuantizaciones IQ3 o Q4.
- Prototipado rápido en entornos con restricciones de privacidad: al ser Apache 2.0 y ejecutable en local, permite generar código sobre bases de datos propietarias sin exponerlas a APIs externas.
- Despliegue en dispositivos con poca VRAM: las variantes IQ2 (2,4-2,9 GB) permiten inferencia en GPUs de 4 GB, útil para entornos embebidos o de prueba.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, según tamano del fichero GGUF mas overhead):
  - i1-IQ1_S / IQ1_M: 2,0-2,1 GB (calidad muy baja, solo para pruebas).
  - i1-IQ2_XXS a IQ2_M: 2,4-2,9 GB.
  - i1-IQ3_XXS a IQ3_M: 3,2-3,7 GB.
  - i1-IQ4_XS a Q4_K_M: 4,3-4,8 GB (recomendado para uso general).
  - i1-Q5_K_S / Q5_K_M: 5,4-5,5 GB.
  - i1-Q6_K: 6,4 GB (calidad practicamente equivalente a la estática Q6_K).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para las variantes Q4-Q6; A100/H100 no son necesarias para un modelo de este tamano pero permiten mayor throughput en despliegues por lotes.
- Cabe en GPU de consumo: sí, desde GPUs de 4 GB (variantes IQ2) hasta 8 GB (Q4-Q5) y 12 GB o mas (Q6).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa (requeririan el modelo base en safetensors).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| sedweave-7b (este) | ~7,6 B | no disponible | Apache 2.0 | GGUF (i1) | Especializado en código, execution-verified, solo ingles |
| Qwen2.5-Coder-7B | ~7,6 B | 32k (segun documentacion publica de Qwen) | Apache 2.0 | safetensors, GGUF | Referencia en generacion de codigo, multilingue |
| CodeLlama-7B | ~6,7 B | 16k (segun documentacion publica de Meta) | Llama 2 (uso comercial con restricciones) | safetensors, GGUF | Modelo de codigo de Meta, licencia mas restrictiva |
| DeepSeek-Coder-6.7B | ~6,7 B | 16k (segun documentacion publica) | DeepSeek License (uso comercial permitido con condiciones) | safetensors, GGUF | Alternativa centrada en codigo |

Nota: los datos de contexto y licencia de los modelos comparados provienen de documentacion publica general y no de la informacion proporcionada en esta ficha; se incluyen solo como referencia orientativa.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles ("en"); el rendimiento en castellano no esta garantizado.
- Longitud de contexto desconocida: no se especifica en la model card, por lo que no se puede garantizar el manejo de conversaciones o ficheros de codigo largos.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar codigo sintacticamente plausible pero incorrecto; la verificacion por ejecucion en el entrenamiento no elimina este riesgo en produccion.
- Cuantizaciones muy agresivas: las variantes IQ1 e IQ2 degradan notablemente la calidad; el propio autor las describe como "for the desperate" o "mostly desperate".
- Sesgos: no se documentan sesgos especificos en la informacion disponible; al entrenarse solo en ingles, puede reflejar sesgos de los datos en ese idioma.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base asterbraid/sedweave-7b y de los datasets empleados.
- Repositorio de 89 GB: descargar el repositorio completo no es necesario; conviene bajar solo la variante GGUF deseada.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas, lo que dificulta la comparacion objetiva.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/mradermacher/sedweave-7b-i1-GGUF
- Modelo base: https://huggingface.co/asterbraid/sedweave-7b
- Cuantizaciones estaticas del mismo modelo: https://huggingface.co/mradermacher/sedweave-7b-GGUF
- Pagina de resumen y descargas del autor: https://hf.tst.eu/model#sedweave-7b-i1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/asterbraid/sedweave-data
- Dataset de entrenamiento (real): https://huggingface.co/datasets/asterbraid/sedweave-real-data
- FAQ y solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
