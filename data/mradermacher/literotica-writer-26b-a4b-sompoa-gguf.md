# mradermacher/Literotica-Writer-26B-A4B-SOMPOA-GGUF

## Resumen

Literotica-Writer-26B-A4B-SOMPOA-GGUF es la versión cuantizada en formato GGUF del modelo base 26B-Suite/Literotica-Writer-26B-A4B-SOMPOA, publicada por el usuario mradermacher. Se trata de un modelo de lenguaje conversacional orientado a la generación de narrativa de ficción, según se desprende de su nombre y de su etiquetado como "conversational". El repositorio contiene únicamente los pesos cuantizados estáticos, no el modelo original ni su model card técnica completa.

El modelo cuenta con 25.233.142.046 parámetros totales (aproximadamente 25,2 mil millones) según los datos de safetensors, y el sufijo "A4B" del nombre sugiere una arquitectura de mezcla de expertos (MoE) con unos 4 mil millones de parámetros activos por token, aunque esta información no está confirmada en la documentación disponible. El repositorio ocupa 184,9 GB e incluye tanto cuantizaciones de texto (desde Q2_K hasta Q8_0) como suplementos multimodales mmproj, lo que indica que el modelo base podría tener capacidades de visión.

La relevancia de esta ficha es limitada pero concreta: permite a desarrolladores ejecutar en local un modelo de gran tamaño mediante llama.cpp u otros motores compatibles con GGUF, con opciones de cuantización que van desde 10,7 GB hasta 27 GB. No obstante, la ausencia de licencia, de benchmarks y de model card detallada obliga a tratar el modelo con cautela en entornos de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere MoE, no confirmado) |
| Parametros totales | 25.233.142.046 |
| Parametros activos | no disponible (el sufijo "A4B" sugiere ~4B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | GGUF |
| Tamano del repositorio | 184,9 GB |
| Modelo base | 26B-Suite/Literotica-Writer-26B-A4B-SOMPOA |
| Etiquetas | transformers, gguf, conversational, endpoints_compatible |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo base en la documentación proporcionada. El nombre "26B-A4B" apunta a un diseño de mezcla de expertos con aproximadamente 26 mil millones de parámetros totales y 4 mil millones activos, patrón habitual en modelos tipo MoE eficientes en inferencia. El sufijo "SOMPOA" no tiene explicación en la información disponible.

Tampoco se documentan los datos de entrenamiento, el número de tokens procesados, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La presencia de archivos mmproj (multi-modal supplement) en el repositorio de cuantizaciones sugiere que el modelo base incorpora un codificador visual, pero no se confirma ni el tipo ni el funcionamiento. No hay información sobre innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés, orientada según el nombre del modelo a narrativa de ficción.
- Posible soporte multimodal (imagen + texto) por la presencia de archivos mmproj, aunque no confirmado en la documentación.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés según la etiqueta de idioma.
- No se documenta modo de razonamiento (thinking mode) ni otras capacidades especiales.

## Casos de uso

- Generación de narrativa de ficción en local: el modelo puede emplearse para redactar relatos y escenas narrativas en inglés, ejecutándose con llama.cpp sobre hardware de consumo gracias a las cuantizaciones Q4_K_M (16,9 GB) y Q5_K_M (19,2 GB).
- Prototipado de asistentes creativos: integrado en una aplicación de escritorio mediante llama.cpp o Ollama, permite experimentar con generación de texto largo sin depender de APIs externas.
- Investigación sobre modelos MoE cuantizados: sirve como caso de estudio para medir el impacto de distintas cuantizaciones (Q2_K a Q8_0) en la calidad de la generación narrativa.
- Generación de contenido por lotes: con la cuantización Q4_K_S (15,6 GB) puede ejecutarse en una GPU de 24 GB para producir grandes volúmenes de texto de forma desatendida.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local, evita enviar prompts a servicios en la nube, adecuado para contenido sensible.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 11 variantes de cuantización que permiten estudiar el compromiso entre tamaño, velocidad y calidad en un modelo de 25B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~11 GB con Q2_K hasta ~27 GB con Q8_0; las cuantizaciones recomendadas Q4_K_M y Q5_K_M requieren ~17-19 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M/Q5_K_M con offload completo; A100 40 GB o H100 para Q8_0 y contextos largos.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con cuantizaciones hasta Q5_K_M; en GPUs de 16 GB solo con Q3_K_M o inferiores, o con offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier motor compatible con GGUF; los archivos mmproj permiten usar la parte multimodal en llama.cpp.
- Latencia y throughput: no disponibles; dependerán del hardware y de la cuantización elegida.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni características técnicas suficientes para establecer una comparación rigurosa con otros modelos de la misma categoría.

## Limitaciones y advertencias

- La licencia no está especificada, lo que impide determinar si el uso comercial está permitido; debe consultarse el modelo base antes de cualquier despliegue en producción.
- No hay model card técnica del modelo base en la información disponible: se desconocen contexto, datos de entrenamiento y alineación.
- El modelo está orientado a contenido de ficción para adultos según su nombre; puede generar contenido no apto para todos los públicos y requiere moderación en aplicaciones abiertas al usuario.
- Riesgo de alucinación no evaluado por ausencia de benchmarks.
- Soporte exclusivo de inglés; no se debe asumir calidad en castellano.
- El repositorio (184,9 GB) incluye todas las cuantizaciones; conviene descargar solo el archivo GGUF necesario.
- Las cuantizaciones Q2_K y Q3_K_S degradan notablemente la calidad; el autor recomienda Q4_K_S o superiores.
- No se ofrecen cuantizaciones ponderadas/imatrix, lo que puede afectar a la calidad frente a otras publicaciones del mismo autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Literotica-Writer-26B-A4B-SOMPOA-GGUF
- Modelo base: https://huggingface.co/26B-Suite/Literotica-Writer-26B-A4B-SOMPOA
- Página de descargas del autor: https://hf.tst.eu/model#Literotica-Writer-26B-A4B-SOMPOA-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
