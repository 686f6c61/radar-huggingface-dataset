# mradermacher/Luminescent-Kitchoon-31B-i1-GGUF

## Resumen

Luminescent-Kitchoon-31B-i1-GGUF es una colección de cuantizaciones GGUF del modelo base Cyclone-Labs/Luminescent-Kitchoon-31B, un merge de aproximadamente 30.700 millones de parámetros orientado a roleplay, narrativa y contenido conversacional para adultos. El trabajo de cuantización lo firma mradermacher, un publicador habitual de versiones GGUF de modelos de la comunidad, y emplea el formato i1 con matriz de importancia (imatrix) generada específicamente para este modelo, lo que mejora la fidelidad respecto a las cuantizaciones estáticas equivalentes en tamaño.

El modelo base es un merge, es decir, una combinación de pesos de otros modelos afinados para roleplay y storytelling, no un modelo entrenado desde cero. La model card no documenta la composición del merge ni los modelos de origen, y tampoco detalla el proceso de entrenamiento. La relevancia práctica de esta ficha radica en que las cuantizaciones i1 permiten ejecutar un modelo de 31B en hardware de consumo, con opciones desde 7,3 GB (IQ1_S) hasta 25,3 GB (Q6_K).

La licencia declarada es Apache 2.0, lo que en principio permite uso comercial, aunque conviene verificar la licencia del modelo base y de los modelos fusionados, ya que un merge puede arrastrar restricciones de sus componentes. El modelo está etiquetado como vision model en la model card, pero los ficheros mmproj no están incluidos en este repositorio, sino en el repositorio de cuantizaciones estáticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (merge de modelos; arquitectura exacta no disponible) |
| Parametros totales | 30.697.345.596 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con fichero imatrix aparte) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base más allá de que se trata de un merge de aproximadamente 30.700 millones de parámetros. Los tags del repositorio indican transformers como librería, pero no se especifica si emplea atención completa, atención con ventana deslizante, GQA u otras variantes. Tampoco se documenta el tokenizador ni el tamaño del vocabulario.

El proceso de cuantización sí está documentado en la model card: se generó una matriz de importancia (imatrix) específica para el modelo y se aplicó el método i1 de mradermacher, que combina cuantización ponderada con imatrix para reducir la pérdida de calidad en comparación con las cuantizaciones estáticas. El repositorio incluye el fichero imatrix (0,1 GB) para que otros usuarios puedan generar sus propias cuantizaciones. No hay información sobre el dataset de entrenamiento, el número de tokens, ni si hubo RLHF, DPO u otras fases de alineamiento.

## Capacidades

- Generación de texto conversacional orientada a roleplay y narrativa multi-turno.
- Storytelling: escritura de ficción, descripciones y desarrollo de personajes.
- Contenido para adultos (NSFW), según los tags del repositorio y la etiqueta not-for-all-audiences.
- Conversación multi-turno con mantenimiento de contexto, aunque la longitud exacta de ventana no está documentada.
- Capacidad de visión declarada en la model card, pero los ficheros mmproj no están en este repositorio; deben descargarse del repositorio de cuantizaciones estáticas.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés declarado.
- Modo thinking con etiquetas think: no disponible.

## Casos de uso

- Roleplay conversacional: el modelo está afinado para mantener personajes y estilo narrativo a lo largo de conversaciones multi-turno, lo que lo hace adecuado para aplicaciones de entretenimiento y chat con personajes.
- Escritura de ficción asistida: generación de escenas, diálogos y descripciones con coherencia estilística, aprovechando el ajuste específico para storytelling.
- Prototipado de narrativa interactiva: motores de aventuras de texto o novelas visuales que requieren respuestas coherentes con un personaje y un tono definidos.
- Generación de contenido para adultos en entornos controlados: el modelo está etiquetado como NSFW, por lo que puede emplearse en plataformas de ficción para adultos con las salvaguardas adecuadas.
- Evaluación de merges en local: investigadores que quieran comparar el comportamiento de merges de 31B pueden usar las distintas cuantizaciones i1 para medir el impacto de la compresión en calidad.
- Despliegue en hardware de consumo: con la cuantización i1-Q4_K_M (18,8 GB) el modelo cabe en GPUs de 24 GB, lo que permite ejecutar un 31B en una RTX 3090 o RTX 4090 para experimentación.
- Generación de datos sintéticos de rol: útil para crear datasets de diálogo con estilo narrativo, siempre que se revise el contenido generado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 8 GB (i1-IQ1_S, 7,3 GB de pesos) y 26-28 GB (i1-Q6_K, 25,3 GB de pesos), añadiendo overhead de contexto y caché KV.
- GPU recomendadas: A100 40 GB o H100 para las cuantizaciones altas con contexto largo; RTX 4090 (24 GB) para i1-Q4_K_M (18,8 GB) e i1-Q4_K_S (17,9 GB); RTX 3090 (24 GB) en las mismas cuantizaciones.
- Cabe en GPU de consumo: sí, desde i1-IQ1_S (7,3 GB) en GPUs de 8 GB, aunque con calidad muy degradada; i1-Q3_K_M (15,4 GB) en GPUs de 16 GB; i1-Q4_K_M (18,8 GB) en GPUs de 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. Para el fichero imatrix se requiere llama.cpp con soporte de imatrix.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Luminescent-Kitchoon-31B-i1-GGUF | 30,7B | no disponible | apache-2.0 | GGUF | Merge para roleplay/NSFW, cuantizado con imatrix |
| Luminescent-Kitchoon-31B-GGUF (mradermacher) | 30,7B | no disponible | apache-2.0 | GGUF | Cuantizaciones estáticas del mismo base, incluye mmproj |
| Cyclone-Labs/Luminescent-Kitchoon-31B | 30,7B | no disponible | apache-2.0 | safetensors | Modelo base sin cuantizar |

No se dispone de información sobre otros merges de 31B comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Contenido NSFW: el modelo está etiquetado como not-for-all-audiences y entrenado para contenido para adultos; no es adecuado para aplicaciones generales sin filtrado.
- Riesgo de alucinación: al ser un merge orientado a narrativa, puede generar contenido plausible pero falso, especialmente en contextos factuales.
- Idiomas: solo se declara inglés; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- Contexto: la longitud de ventana no está documentada, lo que impide planificar despliegues con contexto largo.
- Licencia: aunque se declara Apache 2.0, al ser un merge conviene verificar las licencias de los modelos fusionados antes de un uso comercial.
- Visión: la model card menciona capacidad de visión, pero los ficheros mmproj no están en este repositorio; sin ellos, el modelo no procesa imágenes.
- Cuantizaciones extremas: las variantes IQ1 e IQ2 degradan notablemente la calidad; la propia model card las describe como "for the desperate" o "mostly desperate".
- Sin benchmarks: no hay datos objetivos de rendimiento que permitan comparar con alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Luminescent-Kitchoon-31B-i1-GGUF
- Modelo base: https://huggingface.co/Cyclone-Labs/Luminescent-Kitchoon-31B
- Cuantizaciones estáticas del mismo modelo: https://huggingface.co/mradermacher/Luminescent-Kitchoon-31B-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Luminescent-Kitchoon-31B-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de calidad de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Página de solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
