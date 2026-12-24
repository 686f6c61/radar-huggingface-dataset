# mradermacher/Medra4b-65424-GGUF

## Resumen

Medra4b-65424-GGUF es la colección de cuantizaciones en formato GGUF del modelo Medra4b-65424, un modelo de 4.551.515.648 parámetros (aproximadamente 4,55 B) orientado a IA médica, generado por el usuario mradermacher a partir de drwlf/Medra4b-65424. El modelo base está afinado sobre la familia Gemma-3, con capacidades declaradas de generación de texto, resumen y razonamiento diagnóstico, y viene acompañado de un conjunto de datos propio de "medical extended thinking" (drwlf/medra-medical-extended-thinking).

La relevancia de esta ficha radica en que publica las versiones cuantizadas listas para ejecutarse en hardware de consumo a través de llama.cpp, Ollama u otros motores compatibles con GGUF. Ofrece un rango amplio de niveles de cuantización (desde Q2_K de 2,0 GB hasta f16 de 9,2 GB), además de suplementos multimodales mmproj en Q8_0 y f16, lo que permite desplegar el modelo en entornos con VRAM limitada.

Los idiomas declarados son inglés y rumano, y la licencia del repositorio es Apache-2.0 según los metadatos del Hub. Esta ficha documenta únicamente la información disponible en el Hub y en la model card del cuantizador; los detalles de entrenamiento, contexto y benchmarks del modelo base no se han publicado en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Gemma-3 (transformer; detalles internos no disponibles) |
| Parametros totales | 4.551.515.648 (aprox. 4,55 B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; suplementos multimodales mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | Inglés (en) y rumano (ro) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (estáticos; cuantizaciones ponderadas/imatrix en repositorio separado) |

## Arquitectura y entrenamiento

El modelo base drwlf/Medra4b-65424 está etiquetado como "gemma-3" y "fine-tuned", lo que indica que deriva de la familia Gemma-3 de Google y fue ajustado por el autor drwlf. Con 4.551.515.648 parámetros, se trata de un modelo de tamaño medio-grande para ejecución local. La información disponible no detalla el número de capas, la configuración de atención (global/local, ventana deslizante), el vocabulario ni si emplea mecanismos de mezcla de expertos; tampoco se indica la longitud de contexto nativa.

El entrenamiento declarado se apoya en el conjunto de datos drwlf/medra-medical-extended-thinking, orientado a razonamiento médico extendido, lo que sugiere alineamiento mediante datos sintéticos o curados de dominio médico. No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o verificación basada en recompensas. Existen suplementos multimodales (mmproj) en el repositorio, lo que apunta a la preservación de capacidades de visión del modelo base Gemma-3, aunque no se describe el procedimiento de entrenamiento multimodal.

El repositorio Medra4b-65424-GGUF es una cuantización estática generada por mradermacher (quantize_version 2, convert_type hf, output_tensor_quantised 1). Los pesos obtenidos mediante imatrix/weighted quants se publican aparte en mradermacher/Medra4b-65424-i1-GGUF.

## Capacidades

- Generación de texto en inglés y rumano.
- Resumen de documentos (el pipeline del Hub está declarado como "summarization").
- Razonamiento diagnóstico en dominio médico, con etiquetas think (modo de razonamiento extendido, según el dataset de entrenamiento).
- Capacidad multimodal heredada de Gemma-3 (los archivos mmproj están presentes en el repositorio), aunque no se detalla el alcance exacto en la model card.
- Uso conversacional (la etiqueta "conversational" aparece en los metadatos).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Ejecución en motores compatibles con GGUF (llama.cpp y derivados).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no documentadas explícitamente; las etiquetas de dominio sugieren razonamiento diagnóstico.
- Capacidad de audio: no disponible.
- Idiomas adicionales al inglés y rumano: no disponible.

## Casos de uso

- Resumen clínico automatizado: el modelo puede condensar informes médicos o historiales en inglés o rumano en resúmenes estructurados, aprovechando su pipeline declarado de summarization y su entrenamiento en dominio médico.
- Asistencia en razonamiento diagnóstico: con el modo de razonamiento extendido (etiquetas think) del dataset de entrenamiento, puede generar cadenas de razonamiento clínico para apoyo a profesionales, siempre con supervisión humana.
- Ejecución local en consultas y pequeños centros de datos: al existir cuantizaciones desde 2,0 GB (Q2_K) hasta 3,0 GB (Q4_K_M), puede desplegarse en estaciones de trabajo sin GPU de gran tamaño o con una única GPU de consumo.
- Procesamiento de documentación médico-legal en rumano: el soporte de rumano lo hace útil para resumir y clasificar expedientes en ese idioma, donde pocos modelos abiertos de este tamaño ofrecen cobertura explícita.
- Integración en pipelines de extracción y clasificación de informes: con licencia Apache-2.0 y formatos GGUF, puede integrarse en servicios internos compatibles con endpoints (tag endpoints_compatible) para preprocesar textos clínicos antes de un sistema de decisión.
- Prototipado e investigación en IA médica: investigadores pueden evaluar el comportamiento del razonamiento diagnóstico en hardware modesto antes de escalar a versiones mayores, usando los distintos niveles de cuantización como variables experimentales.
- Despliegue multimodal experimental: con los suplementos mmproj (Q8_0 de 0,7 GB o f16 de 1,0 GB) puede combinarse el modelo con imágenes en entornos de prueba de interpretación de informes con imágenes médicas, si el motor lo soporta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del repositorio GGUF no incluye puntuaciones de MMLU, HumanEval, GSM8K, MedQA ni de ningún otro banco de pruebas, ni existen datos comparativos en los metadatos del Hub.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2,0 GB (Q2_K) y 9,2 GB (f16), pasando por 2,9–3,0 GB en los recomendados Q4_K_S/Q4_K_M, 3,8 GB en Q6_K y 4,9 GB en Q8_0; a esto se añade la caché KV, cuyo tamaño depende del contexto configurado, valor no disponible.
- Si se usa la variante multimodal, añadir 0,7 GB (mmproj-Q8_0) o 1,0 GB (mmproj-f16).
- GPU recomendadas: para f16 o Q8_0, una GPU con 10–12 GB de VRAM o más (por ejemplo RTX 3080 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090, A10, L4); para Q4_K_M, basta con una GPU de 6–8 GB (RTX 3060 12 GB, RTX 4060 Ti 8 GB, RTX 2070).
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna con 6 GB o más usando Q4_K_M, y en equipos con 4–5 GB usando Q3_K_S o IQ4_XS.
- Opciones de despliegue: llama.cpp (directo con archivos GGUF), Ollama (importando el GGUF con un Modelfile), LM Studio, KoboldCpp, entre otros motores compatibles con GGUF; vLLM y TGI no consumen GGUF de forma nativa sin convertirlo de nuevo.
- Latencia y throughput estimados: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de contexto para comparar con modelos de tamaño equivalente; la tabla recoge únicamente atributos disponibles.

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Medra4b-65424-GGUF (este) | 4,55 B | No disponible | No disponible | Apache-2.0 | Hugging Face (GGUF) |
| Gemma-3 base (familia) | Varía (no especificado en la información) | No disponible en la información | No disponible en la información | Términos de Gemma (no verificados en esta ficha) | Hugging Face |
| Alternativas médicas abiertas de tamaño ~4B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; como modelo médico entrenado con datos sintéticos o curados de dominio, puede heredar sesgos de muestreo y de distribución idiomática (en, ro).
- Riesgo de alucinación: relevante en dominio clínico; no se han publicado evaluaciones de fiabilidad factual ni de tasas de alucinación. El uso en contexto sanitario debe ser siempre con supervisión profesional.
- Limitaciones de contexto: la longitud de contexto no está documentada, por lo que no se puede garantizar el rendimiento en documentos largos sin pruebas previas.
- Idiomas: cubre inglés y rumano; no se declara soporte para castellano, por lo que su uso en español no está testado.
- Restricciones de licencia: la model card declara Apache-2.0, lo que permitiría uso comercial, si bien el modelo base (Gemma-3) puede tener condiciones adicionales que convendría verificar en el repositorio original drwlf/Medra4b-65424 antes de producción.
- Caveats técnicos: las cuantizaciones Q2_K y Q3_K degradan notablemente la calidad (la model card señala "lower quality" en Q3_K_M); se recomienda Q4_K_M o superior. Las cuantizaciones i1 (imatrix) requieren descargarse de un repositorio separado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Medra4b-65424-GGUF
- Modelo base: https://huggingface.co/drwlf/Medra4b-65424
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Medra4b-65424-i1-GGUF
- Dataset: https://huggingface.co/datasets/drwlf/medra-medical-extended-thinking
- Página de descarga del cuantizador: https://hf.tst.eu/model#Medra4b-65424-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de GGUF (ejemplo de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantización de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
