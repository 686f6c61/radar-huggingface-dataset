# mradermacher/jairo-ai-1.5-flash-GGUF

## Resumen

jairo-ai-1.5-flash-GGUF es la version cuantizada en formato GGUF del modelo jairo-ai-1.5-flash, un modelo de lenguaje conversacional de 8,19 mil millones de parametros desarrollado por el usuario LouieR09112 y cuantizado por mradermacher. El modelo base esta etiquetado como perteneciente a la familia qwen3 (tag `qwen3`) y ha sido afinado mediante SFT (supervised fine-tuning) sobre el dataset `trl-lib/Capybara`, orientado a conversacion e instrucciones en ingles.

La relevancia de esta publicacion radica en que ofrece el modelo en multiples niveles de cuantizacion GGUF (desde Q2_K de 3,4 GB hasta f16 de 16,5 GB), lo que permite ejecutarlo en hardware de consumo mediante llama.cpp, Ollama y otras herramientas compatibles con GGUF. El modelo esta publicado bajo licencia Apache 2.0 y su idioma declarado es exclusivamente ingles.

Se trata de un modelo de nicho con muy poca traccion en el Hub (0 descargas y 0 likes en el momento de la consulta), por lo que no dispone de documentacion tecnica detallada ni de resultados de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3, segun tags; detalles no disponibles) |
| Parametros totales | 8.190.735.360 (~8,19 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (IQ4_XS listado en metadatos, sin enlace en la tabla) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo cuantizado); el modelo base en formato transformers/safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base es `LouieR09112/jairo-ai-1.5-flash`, etiquetado con los tags `qwen3`, `flash`, `8b`, `chat`, `instruct` y `sft`. Esto sugiere que se trata de un modelo derivado de la arquitectura Qwen3 de 8B, aunque no se proporcionan detalles sobre el numero de capas, dimensiones de atencion, tipo de atencion (estandar o lineal) ni mecanismos de decodificacion especulativa.

El entrenamiento se realizo mediante SFT (supervised fine-tuning) sobre el dataset `trl-lib/Capybara`, un conjunto de datos conversacionales de alta calidad orientado a instrucciones. No se indica el numero de tokens de entrenamiento, la composicion completa del dataset, ni si hubo fases adicionales de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas del modelo base.

## Capacidades

- Generacion de texto conversacional e instrucciones en ingles (modelo chat/instruct).
- Razonamiento y respuesta a preguntas derivado del ajuste SFT sobre Capybara.
- Capacidad de codigo y matematicas: no documentada explicitamente, aunque es esperable en modelos de la familia qwen3 (no confirmado en la informacion disponible).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Asistente conversacional en ingles: el modelo puede gestionar dialogos multi-turno en aplicaciones de chat locales gracias a su formato GGUF y a su ajuste SFT orientado a conversacion, ejecutandose en un portatil con GPU de consumo.
- Prototipado rapido de aplicaciones de IA en local: al ofrecer cuantizaciones desde 3,4 GB (Q2_K), permite desplegar un asistente en equipos con poca VRAM para pruebas de concepto sin depender de la nube.
- Generacion de texto y resumenes en ingles: adecuado para tareas de redaccion y sintesis en entornos con requisitos de privacidad, ya que el modelo puede ejecutarse completamente offline con llama.cpp.
- Integracion en pipelines de desarrollo con Ollama o llama.cpp: los archivos GGUF son compatibles con estas herramientas, lo que facilita su uso como backend local en scripts de automatizacion.
- Experimentacion academica con cuantizacion: el repositorio proporciona una matriz completa de cuantizaciones (Q2_K a f16) que permite estudiar el impacto de la cuantizacion en la calidad de salida de un modelo de 8B.
- Evaluacion comparativa de modelos SFT: al estar afinado sobre Capybara, sirve como referencia para comparar el efecto de distintos datasets SFT en modelos de la familia qwen3 de 8B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion):
  - Q2_K (3,4 GB): ~4-5 GB de VRAM incluyendo overhead de contexto.
  - Q4_K_M (5,1 GB): ~6-7 GB de VRAM, opcion recomendada por el cuantizador.
  - Q8_0 (8,8 GB): ~10 GB de VRAM.
  - f16 (16,5 GB): ~17-18 GB de VRAM.
- GPU recomendadas: para Q4_K_M cabe en RTX 3060 12 GB, RTX 4070, RTX 4090; para f16 se recomienda A100 40 GB, H100 o RTX 4090 24 GB.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para cuantizaciones Q4 y superiores; las cuantizaciones Q2/Q3 pueden ejecutarse incluso en 6 GB o en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF; el modelo base puede servirse con transformers, vLLM o TGI si se dispone de los pesos originales.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| jairo-ai-1.5-flash-GGUF | 8,19 B | no disponible | Apache 2.0 | GGUF | SFT sobre Capybara, solo ingles |
| Qwen3-8B (referencia de familia) | ~8 B | no disponible en esta ficha | Apache 2.0 (segun familia) | safetensors/GGUF | Modelo base de la familia; datos no verificados aqui |
| Llama 3.1 8B Instruct | 8 B | 128K (dato general, no verificado en esta fuente) | Llama 3.1 Community License | safetensors/GGUF | Alternativa popular de 8B; datos no verificados en esta fuente |

Nota: los datos de los modelos comparativos no provienen de la informacion proporcionada en esta consulta y deben verificarse en sus fichas oficiales.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al estar entrenado sobre Capybara (dataset en ingles), es probable que herede sesgos del corpus, pero no hay analisis publicado.
- Riesgo de alucinacion: no evaluado; sin benchmarks ni evaluaciones de fidelidad disponibles.
- Limitaciones de contexto o idioma: el modelo declara unicamente ingles; no se especifica la longitud de contexto, lo que supone un riesgo para aplicaciones que requieran ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `LouieR09112/jairo-ai-1.5-flash` y de la familia qwen3 subyacente.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes, sin documentacion tecnica detallada ni evaluaciones; no se recomienda su uso en produccion sin validacion propia. Las cuantizaciones Q2_K y Q3_K_M estan marcadas por el cuantizador como de menor calidad. No hay cuantizaciones ponderadas/imatrix disponibles en el momento de la consulta.
- El repositorio ocupa 73,4 GB en total, lo que puede dificultar la descarga completa; se recomienda descargar solo el archivo GGUF deseado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/jairo-ai-1.5-flash-GGUF
- Modelo base: https://huggingface.co/LouieR09112/jairo-ai-1.5-flash
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#jairo-ai-1.5-flash-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Dataset de entrenamiento: https://huggingface.co/datasets/trl-lib/Capybara
