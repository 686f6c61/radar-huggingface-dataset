# mradermacher/gemma-3-12b-it-vl-HighIQ-Polaris-Heretic-Uncensored-Thinking-i1-GGUF

## Resumen

`mradermacher/gemma-3-12b-it-vl-HighIQ-Polaris-Heretic-Uncensored-Thinking-i1-GGUF` es una colección de cuantizaciones GGUF (formato para llama.cpp y derivados) del modelo `DavidAU/gemma-3-12b-it-vl-HighIQ-Polaris-Heretic-Uncensored-Thinking`, un fine-tune del Gemma 3 12B instruct con capacidades de visión de Google. El modelo base ha sido modificado mediante técnicas de "abliteration"/"heretic" para eliminar total o parcialmente los mecanismos de rechazo y censura del modelo original, y posteriormente afinado con el dataset `TeichAI/polaris-alpha-1000x` para potenciar escritura creativa y narración. El autor de las cuantizaciones es mradermacher, conocido por publicar versiones GGUF de modelos de la comunidad.

El modelo tiene 11.766.034.176 parámetros (aproximadamente 11,8B) y se distribuye bajo licencia Apache 2.0. Su relevancia radica en ofrecer una alternativa local, ejecutable en GPU de consumo, con capacidad de visión (VL = vision-language) y sin las restricciones de contenido del Gemma 3 original, orientada a escritura creativa, generación de tramas y ficción en inglés. La cuantización con imatrix (i1) permite reducir el peso desde ~24 GB en bfloat16 hasta ~3-7 GB según el nivel de cuantización, facilitando su despliegue en equipos con VRAM limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (Gemma 3, vision-language), fine-tune con abliteration |
| Parametros totales | 11.766.034.176 (~11,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el Gemma 3 base soporta hasta 128K, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | i1 (imatrix) en IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q4_0, Q4_1 (tambien disponibles cuantizaciones estaticas en el repo hermano `-GGUF`) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con archivo imatrix.gguf incluido para crear cuantizaciones propias) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 3 12B instruct con capacidades de visión (VL), una arquitectura transformer decoder-only de Google con un codificador visual acoplado. Sobre esa base, el autor `DavidAU` aplicó un proceso de "abliteration" (etiquetado como "heretic" y "abliterated") que modifica los pesos para suprimir la dirección de rechazo aprendida durante el alineamiento, reduciendo la censura del modelo. Posteriormente realizó un fine-tune con el dataset `TeichAI/polaris-alpha-1000x`, orientado a escritura creativa, ficción, generación de tramas y subtramas, y estilos narrativos "vivid prosing". El resultado se etiqueta como "Thinking", lo que sugiere que el modelo puede emitir etiquetas think en sus respuestas, aunque la model card no detalla el mecanismo.

No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO en el fine-tune. Las cuantizaciones i1 de mradermacher se generan con un archivo imatrix (importance matrix) para mejorar la calidad de las cuantizaciones de baja precisión, especialmente en el rango IQ1-IQ3. El repo incluye el archivo `imatrix.gguf` (0,1 GB) para que los usuarios puedan generar sus propias cuantizaciones.

## Capacidades

- Generación de texto en inglés con estilos narrativos y creativos (ficción, ciencia ficción, romance, todos los géneros).
- Generación de tramas, subtramas, continuación de escenas y storytelling.
- Capacidades de visión heredadas del Gemma 3 VL base (procesamiento de imágenes), aunque la model card no detalla el alcance exacto tras el fine-tune.
- Modo "thinking" (etiquetas think) según la nomenclatura del modelo, sin documentación detallada del comportamiento.
- Comportamiento "uncensored"/"abliterated": menor tendencia a rechazar solicitudes por contenido sensible.
- Conversacional (tag `conversational`).
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso en la información proporcionada.

## Casos de uso

- Escritura creativa y generación de ficción: el modelo está afinado específicamente con el dataset Polaris para producir prosa vívida, tramas y subtramas en inglés; adecuado para autores que necesitan borradores rápidos o generación de escenas.
- Continuación de escenas y storytelling interactivo: su orientación a "scene continue" permite usarlo en herramientas de escritura asistida donde el usuario aporta un fragmento y el modelo continúa la narración.
- Generación de guiones y tramas para videojuegos o rol: la capacidad de generar subtramas y todos los géneros lo hace útil para diseñadores narrativos que necesitan material de partida.
- Despliegue local en GPU de consumo: al estar cuantizado en GGUF (desde ~3 GB en IQ1_S hasta ~14+ GB en Q6_K), puede ejecutarse en tarjetas como RTX 3060 12GB, RTX 4070 o superiores mediante llama.cpp, Ollama o LM Studio.
- Investigación sobre abliteration y alineamiento: útil para estudiar el efecto de la supresión de la dirección de rechazo en modelos instruct, comparando comportamiento con el Gemma 3 original.
- Prototipado de aplicaciones multimodales en local: al conservar la base VL, permite experimentar con entrada de imagen y texto en entornos sin conexión a APIs externas.
- Generación de contenido sin filtros en entornos controlados: para casos donde las restricciones del modelo original bloquean contenido legítimo (ficción adulta, temas sensibles), siempre con revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización (tamaños de archivo del repo):
  - IQ1_S: ~3,0 GB; IQ1_M: ~3,3 GB; IQ2_XXS: ~3,6 GB; IQ2_XS: ~3,9 GB; IQ2_S: ~4,1 GB; IQ2_M: ~4,4 GB.
  - Q2_K_S: ~4,5 GB; Q2_K: ~4,9 GB; IQ3_XXS: ~4,9 GB; IQ3_XS: ~5,3 GB; IQ3_S: ~5,6 GB; Q3_K_S: ~5,6 GB; IQ3_M: ~5,8 GB; Q3_K_M: ~6,1 GB; Q3_K_L: ~6,6 GB.
  - IQ4_XS: ~6,7 GB; IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K: tamaños superiores no listados en el fragmento disponible (el repo total es de 138,6 GB con todas las variantes).
- GPU recomendadas: para cuantizaciones Q4_K_M o superiores se recomienda RTX 4090 (24 GB) o A100/H100 para mayor contexto y throughput; para cuantizaciones IQ3/IQ4 caben en RTX 3060 12GB, RTX 4070 12GB o RTX 4060 Ti 16GB.
- Cabe en GPU de consumo: sí, en cuantizaciones IQ1-IQ4 en tarjetas de 8-12 GB; las cuantizaciones Q5/Q6 requieren 16-24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. El repo incluye archivo imatrix para cuantización personalizada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-3-12b-it-vl-HighIQ-Polaris-Heretic-Uncensored-Thinking-i1-GGUF (este) | ~11,8B | no disponible | Escritura creativa, uncensored, VL, GGUF | Apache 2.0 | Hugging Face (mradermacher) |
| DavidAU/gemma-3-12b-it-vl-HighIQ-Polaris-Heretic-Uncensored-Thinking | ~11,8B | no disponible | Modelo base en safetensors/bfloat16 | Apache 2.0 | Hugging Face (DavidAU) |
| mradermacher/gemma-3-12b-it-vl-HighIQ-Polaris-Heretic-Uncensored-Thinking-GGUF | ~11,8B | no disponible | Cuantizaciones estáticas GGUF del mismo modelo | Apache 2.0 | Hugging Face (mradermacher) |
| Gemma 3 12B IT (Google, original) | ~12B | hasta 128K (según documentación de Google) | Modelo instruct multimodal oficial, alineado | Gemma Terms of Use | Hugging Face (google) |

La comparativa con modelos de otros autores (p. ej. Mistral, Qwen) no está disponible en la información proporcionada. Las alternativas más directas son el modelo base de DavidAU (sin cuantizar) y la versión GGUF estática del mismo autor de cuantizaciones.

## Limitaciones y advertencias

- El proceso de abliteration/"heretic" elimina o reduce los mecanismos de rechazo, lo que puede producir contenido ofensivo, sesgado o inapropiado sin aviso; requiere filtros y supervisión humana en producción.
- Riesgo de alucinación inherente a los modelos de 12B, especialmente en tareas factuales y de razonamiento complejo.
- Idioma limitado a inglés según los metadatos; el rendimiento en castellano no está garantizado.
- La longitud de contexto no está documentada en esta ficha; no asumir los 128K del Gemma 3 original sin verificar en el modelo base.
- Las cuantizaciones IQ1 e IQ2 tienen calidad degradada (el propio autor las etiqueta como "for the desperate" o "mostly desperate"); no recomendadas para producción.
- La licencia Apache 2.0 se aplica a esta distribución, pero el modelo base deriva de Gemma 3 de Google, cuyos términos originales pueden imponer restricciones adicionales; verificar compatibilidad para uso comercial.
- El fine-tune con un dataset específico de escritura creativa puede degradar capacidades generales (razonamiento, código, matemáticas) respecto al Gemma 3 original.
- No hay benchmarks publicados que avalen el rendimiento tras el fine-tune y la abliteration.
- El tamaño del repo (138,6 GB) implica que descargar todas las variantes es inviable; seleccionar solo la cuantización necesaria.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/mradermacher/gemma-3-12b-it-vl-HighIQ-Polaris-Heretic-Uncensored-Thinking-i1-GGUF
- Modelo base: https://huggingface.co/DavidAU/gemma-3-12b-it-vl-HighIQ-Polaris-Heretic-Uncensored-Thinking
- Cuantizaciones estáticas del mismo modelo: https://huggingface.co/mradermacher/gemma-3-12b-it-vl-HighIQ-Polaris-Heretic-Uncensored-Thinking-GGUF
- Página de resumen de cuantizaciones: https://hf.tst.eu/model#gemma-3-12b-it-vl-HighIQ-Polaris-Heretic-Uncensored-Thinking-i1-GGUF
- Dataset de fine-tune: https://huggingface.co/datasets/TeichAI/polaris-alpha-1000x
- Referencia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
