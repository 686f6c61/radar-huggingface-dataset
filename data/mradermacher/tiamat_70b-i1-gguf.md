# mradermacher/Tiamat_70B-i1-GGUF

## Resumen

Tiamat_70B-i1-GGUF es una colección de cuantizaciones GGUF del modelo Tiamat_70B, un fine-tune de 70.553.706.560 parámetros desarrollado por SicariusSicariiStuff y cuantizado por mradermacher. El modelo está orientado a escritura creativa, ficción, roleplay y generación de historias, con un enfoque explícitamente sin censura (uncensored) y de personajes (persona, character). La model card lo etiqueta como "all use cases" y "adventure", lo que sugiere un ajuste fino sobre una base Llama 3.3 para potenciar narrativa inmersiva y diálogo de personajes.

La relevancia de esta ficha radica en que ofrece variantes cuantizadas con imatrix (i1) que permiten ejecutar un modelo de 70B en hardware de consumo, algo imposible con los pesos completos en bfloat16. El repositorio incluye 24 cuantizaciones desde IQ1_S (15,4 GB) hasta Q6_K (58,0 GB), lo que permite ajustar el equilibrio entre calidad y requisitos de VRAM.

La licencia es llama3.3, heredada del modelo base, y el idioma declarado es únicamente inglés. No se dispone de información sobre arquitectura interna, datos de entrenamiento ni benchmarks en la información proporcionada, por lo que varios apartados de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de la familia Llama 3.3, según licencia) |
| Parametros totales | 70.553.706.560 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, más fichero imatrix |
| Idiomas soportados | en (inglés) |
| Licencia | llama3.3 |
| Formato de pesos | GGUF (cuantizaciones i1 generadas con imatrix); el modelo base original en bfloat16 |
| Tamano del repo | 753,2 GB |
| Descargas | 10.601 |
| Libreria declarada | transformers |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base en la información proporcionada. La licencia llama3.3 y el tamaño de 70.553.706.560 parámetros apuntan a un transformer denso de la familia Llama 3.3, pero no se confirma en la model card. Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

Lo que sí está documentado es el proceso de cuantización: mradermacher ha generado cuantizaciones i1 (con fichero imatrix) del modelo SicariusSicariiStuff/Tiamat_70B, además de cuantizaciones estáticas en un repositorio separado (Tiamat_70B-GGUF). El uso de imatrix implica una calibración con un corpus representativo para mejorar la calidad de las cuantizaciones de baja precisión, especialmente en los rangos IQ. La model card incluye referencias a la comparativa de perplejidad de ikawrakow y a las notas de Artefact2 sobre tipos de cuantización.

## Capacidades

- Generación de texto creativo: ficción, relatos, narrativa de aventuras y escritura creativa en general, según las etiquetas de la model card.
- Roleplay y personajes: ajuste fino orientado a mantener personas (persona, character) y diálogos multi-turno coherentes.
- Generación de historias (story generation) con continuidad narrativa.
- Modelo sin censura (uncensored): la model card lo etiqueta explícitamente, lo que implica menor rechazo a contenido sensible, con las advertencias correspondientes.
- Conversación general: la etiqueta conversational sugiere uso en diálogo, aunque no se detallan capacidades específicas de razonamiento o matemáticas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado (en).
- Capacidades especiales (visión, audio, thinking mode): no disponibles.

## Casos de uso

- Escritura de ficción asistida: el modelo puede generar capítulos, tramas y diálogos con coherencia de personaje gracias a su ajuste específico en ficción y story generation. Adecuado para autores que necesitan borradores rápidos en inglés.
- Motores de roleplay y chatbots de personaje: su entrenamiento en persona y roleplaying permite mantener una voz consistente a lo largo de conversaciones multi-turno, útil en plataformas de entretenimiento conversacional.
- Generación de contenido narrativo para videojuegos: diálogos ramificados y descripciones de mundo para RPG o aventuras gráficas, donde la etiqueta adventure encaja directamente.
- Prototipado de narrativa interactiva: con cuantizaciones Q4_K_M (42,6 GB) o IQ4_XS (38,0 GB) se puede desplegar en estaciones de trabajo con 48 GB de VRAM para pruebas de concepto de historias ramificadas.
- Investigación sobre modelos sin censura: útil para estudiar comportamiento de modelos con filtros reducidos, comparando respuestas frente a versiones alineadas, siempre dentro de marcos éticos y legales.
- Generación de contenido creativo en local con privacidad: al ejecutarse con llama.cpp u Ollama, los datos no salen del equipo, lo que resulta adecuado para proyectos editoriales confidenciales.
- Fine-tuning posterior o adaptación de estilo: las cuantizaciones de mayor tamaño (Q6_K, 58,0 GB) permiten evaluar calidad cercana al original antes de invertir en el modelo completo en bfloat16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: desde ~15,4 GB (i1-IQ1_S) hasta ~58,0 GB (i1-Q6_K); la opción recomendada por el autor, i1-Q4_K_M, ocupa 42,6 GB.
- GPU recomendadas: para las cuantizaciones altas (Q5_K_M, Q6_K) se necesita una GPU de 80 GB (A100, H100) o varias GPU consumer; para Q4_K_M son adecuadas una A100 80 GB o dos RTX 4090 (24 GB cada una) con reparto de capas.
- GPU consumer: las cuantizaciones IQ2 e IQ3 (19,2-37,2 GB) pueden caber en una RTX 4090 (24 GB) solo en los rangos IQ2_XXS a IQ2_M; el resto requiere offloading a RAM o múltiples GPU.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; la model card remite a las instrucciones de TheBloke para el uso de ficheros GGUF multiparte. No se menciona soporte de vLLM o TGI para estas cuantizaciones.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. La comparativa se limita a aspectos estructurales:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tiamat_70B-i1-GGUF | 70,55 B | no disponible | llama3.3 | GGUF (i1) | Fine-tune de rol y ficción, sin censura, solo inglés |
| Modelo base SicariusSicariiStuff/Tiamat_70B | 70,55 B | no disponible | llama3.3 | bfloat16 | Pesos originales sin cuantizar |
| Tiamat_70B-GGUF (mradermacher) | 70,55 B | no disponible | llama3.3 | GGUF (estático) | Cuantizaciones estáticas del mismo modelo |

No se identifican en la información proporcionada alternativas de la misma categoría (rol y ficción de 70B) con datos verificables para comparar rendimiento.

## Limitaciones y advertencias

- Modelo etiquetado como uncensored: puede generar contenido sensible, ofensivo o inapropiado; requiere moderación adicional si se expone a usuarios finales.
- Riesgo de alucinación: inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad en la información disponible.
- Idioma limitado al inglés: no se declara soporte de castellano ni de otros idiomas, por lo que su uso en español no está garantizado.
- Licencia llama3.3: impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos de la licencia Llama 3.3 antes de desplegar en producción.
- Cuantizaciones de baja precisión (IQ1, IQ2, Q2_K) degradan notablemente la calidad; el propio autor las describe como "for the desperate" o "very low quality".
- Longitud de contexto no documentada: no se puede garantizar el manejo de conversaciones o documentos largos.
- Sin datos de benchmarks: no hay evidencia publicada de rendimiento en tareas estándar (MMLU, HumanEval, GSM8K, etc.).
- El repositorio ocupa 753,2 GB, lo que exige planificación de almacenamiento si se descargan varias cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Tiamat_70B-i1-GGUF
- Modelo base: https://huggingface.co/SicariusSicariiStuff/Tiamat_70B
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Tiamat_70B-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Tiamat_70B-i1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Instrucciones de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantización: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- GitHub de mradermacher: https://github.com/mradermacher
