# mradermacher/SixanAI-Pro-1-GGUF

## Resumen

SixanAI-Pro-1-GGUF es la colección de cuantizaciones en formato GGUF del modelo SixanAI-Pro-1, publicada por el usuario mradermacher el 25 de diciembre de 2026 a partir de los pesos originales de SixanAI. El modelo base está etiquetado como perteneciente a la familia gemma4 y fue entrenado con técnicas de ajuste fino mediante PEFT, DoRA y TRL, lo que indica una adaptación sobre un modelo preentrenado de Google en lugar de un entrenamiento desde cero.

El repositorio ofrece 13 variantes de cuantización estática (desde Q2_K de 4,5 GB hasta f16 de 15,0 GB), además de dos ficheros mmproj que actúan como suplemento multimodal, lo que sugiere capacidades de visión a través de un proyector compatible con llama.cpp. La relevancia práctica de esta publicación es que permite ejecutar el modelo en hardware de consumo con llama.cpp, Ollama o TGI sin necesidad de GPU de centro de datos.

El repositorio ocupa 76,4 GB en total, la licencia declarada es Apache 2.0 y cuenta con 1822 descargas y 2 likes en el momento de la consulta. No se publican en la información disponible datos sobre longitud de contexto, número exacto de parámetros, idiomas concretos ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia gemma4 (según etiqueta del modelo); ajuste fino con LoRA/DoRA sobre el modelo base |
| Parametros totales | No disponible (el repo ocupa 76,4 GB incluyendo todas las cuantizaciones; los pesos f16 ocupan 15,0 GB) |
| Parametros activos | No disponible (no se ha confirmado que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, más mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | Multilingüe (etiqueta genérica; no se enumeran idiomas concretos) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo base original en formato Hugging Face / transformers) |

## Arquitectura y entrenamiento

El modelo base pertenece a la arquitectura gemma4 según la etiqueta del repositorio y se ha obtenido mediante ajuste fino sobre SixanAI/SixanAI-Pro-1. Las etiquetas del repo incluyen peft, dora y trl, lo que indica que el entrenamiento se realizó con técnicas de Parameter-Efficient Fine-Tuning (PEFT), específicamente con DoRA (Weight-Decomposed Low-Rank Adaptation) y el framework TRL de Hugging Face. No se detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF, DPO o algún otro método de alineación.

La publicación de ficheros mmproj (multi-modal projector) en formato GGUF indica que el modelo tiene un componente de proyección visual, probablemente para integrar un codificador de imagen con el modelo de lenguaje, aunque la model card no lo describe explícitamente. Todas las cuantizaciones son estáticas (no se han publicado variantes imatrix ponderadas por el autor de las cuantizaciones).

## Capacidades

- Generación de texto conversacional, según la etiqueta conversational del repositorio.
- Capacidades multimodales (visión) indicadas por la presencia de ficheros mmproj.
- Multilingüe, según la etiqueta language: multilingual.
- Compatible con text-generation-inference (etiqueta text-generation-inference).
- Uso con endpoints compatibles (etiqueta endpoints_compatible).
- No se ha documentado soporte específico de tool calling, function calling, modo de razonamiento con etiquetas think, agentes o multi-step reasoning.

## Casos de uso

- Asistente conversacional local: el modelo puede desplegarse con llama.cpp u Ollama en un equipo con GPU de consumo, gestionando conversaciones multi-turno sin enviar datos a servicios en la nube. La variante Q4_K_M (5,4 GB) permite operar con latencia baja en tarjetas de 8-12 GB de VRAM.
- Procesamiento de documentos con imágenes: los ficheros mmproj permiten añadir un proyector multimodal, de modo que el modelo puede analizar capturas, diagramas o páginas escaneadas acompañadas de texto en un flujo de extracción de información.
- Aplicaciones multilingües en producción: la etiqueta multilingual permite usar el modelo en pipelines de traducción, resumen o atención al cliente en varios idiomas, aunque no se detalla cuáles.
- Despliegue en entornos con recursos limitados: la cuantización Q2_K (4,5 GB) o Q3_K_S (4,7 GB) hace viable la inferencia en hardware modesto, útil para prototipado o para entornos de computación en el borde.
- Integración en servidores de inferencia con TGI: la etiqueta text-generation-inference y endpoints_compatible permite conectar el modelo a APIs compatibles con OpenAI para pruebas comparativas frente a otros modelos.
- Evaluación de cuantizaciones en investigación: disponer de 13 variantes del mismo modelo permite estudiar la degradación de calidad entre cuantizaciones (Q2 frente a Q8) usando los gráficos de perplejidad referenciados en la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (sin contar el contexto KV, que depende de la longitud de contexto no disponible): aproximadamente 5-6 GB con Q4_K_M; entre 8 y 9 GB con Q8_0; alrededor de 16 GB con f16. Las cuantizaciones Q2_K y Q3_K_S rondan los 4,5-4,7 GB.
- Los ficheros mmproj añaden 0,7 GB (Q8_0) o 1,1 GB (f16) para el componente multimodal.
- GPU recomendadas: la variante Q4_K_M puede ejecutarse en RTX 3060, RTX 4060 Ti, RTX 4070 o superiores con 8-12 GB de VRAM. Las variantes Q8_0 y f16 requieren RTX 4090 (24 GB) o GPUs de centro de datos como A100 o H100 para mayor margen de contexto.
- Cabe en GPU de consumo: sí, con Q4_K_M o cuantizaciones menores en tarjetas de 8 GB o más.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, TGI (el modelo base es compatible con transformers y text-generation-inference), y servidores compatibles con OpenAI endpoints.
- Latencia y throughput: no disponible. Las cuantizaciones Q4_K_S y Q4_K_M están marcadas como "fast, recommended" por el autor de las cuantizaciones.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma familia o tamaño en la documentación proporcionada. Los únicos puntos de referencia son el modelo base SixanAI/SixanAI-Pro-1 (del que este repositorio es una cuantización) y los ficheros cuantizados de mradermacher para otros modelos, cuyo rendimiento relativo no se detalla.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SixanAI-Pro-1-GGUF (este) | No disponible (f16 = 15,0 GB) | No disponible | Apache 2.0 | Hugging Face, GGUF |
| SixanAI/SixanAI-Pro-1 (base) | No disponible | No disponible | Apache 2.0 (según repositorio) | Hugging Face, transformers |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No se publican datos de entrenamiento, composición del dataset ni proceso de alineación, por lo que no se pueden evaluar sesgos conocidos.
- El riesgo de alucinación es inherente a los modelos generativos y no hay métricas de evaluación disponibles para cuantificarlo.
- La longitud de contexto no está documentada; no se puede asumir una ventana concreta para aplicaciones con documentos largos.
- Los idiomas soportados no se enumeran; la etiqueta "multilingual" es genérica y no garantiza calidad en todos los idiomas.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K) sufren degradación de perplejidad; el autor recomienda Q4_K_S o Q4_K_M para calidad/velocidad razonable.
- La licencia Apache 2.0 permite uso comercial, pero al tratarse de un ajuste fino sobre un modelo gemma4, conviene verificar las condiciones de la licencia del modelo base original antes de un uso comercial en producción.
- No se han publicado cuantizaciones imatrix ponderadas, que suelen ofrecer mejor calidad que las estáticas a igual tamaño.
- El repositorio de cuantizaciones tiene solo 2 likes y 1822 descargas, lo que indica una validación comunitaria limitada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/SixanAI-Pro-1-GGUF
- Modelo base: https://huggingface.co/SixanAI/SixanAI-Pro-1
- Página de descargas de mradermacher: https://hf.tst.eu/model#SixanAI-Pro-1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Referencia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
