# mradermacher/ThakiEdu-1.7B-v0.1-GGUF

## Resumen

ThakiEdu-1.7B-v0.1 es un modelo de lenguaje de 1.720.574.976 parametros (aproximadamente 1,7 mil millones) especializado en el ambito educativo y orientado al idioma coreano. El modelo original fue desarrollado por ThakiCloud y esta disponible en Hugging Face bajo la referencia `ThakiCloud/ThakiEdu-1.7B-v0.1`. La ficha que nos ocupa corresponde a la version cuantizada en formato GGUF publicada por mradermacher, un conocido empaquetador de cuantizaciones para llama.cpp.

Segun las etiquetas de la model card, el modelo se ha construido mediante destilacion (distillation) y ajuste fino con LoRA sobre un modelo base no especificado, y se distribuye como una "research-preview", es decir, una version preliminar de investigacion no necesariamente lista para produccion. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales significativas.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo educativo coreano de ~1,7B parametros en hardware de consumo gracias a las cuantizaciones GGUF (desde 0,9 GB en Q2_K hasta 3,5 GB en f16). Sin embargo, la informacion tecnica publicada es muy limitada: no se detallan la arquitectura interna, la longitud de contexto, la composicion del dataset ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformers; detalles no publicados) |
| Parametros totales | 1.720.574.976 (~1,7B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la documentacion proporcionada. Las etiquetas de la model card indican que se trata de un modelo de tipo transformer (libreria `transformers`) construido mediante destilacion y ajuste fino con LoRA sobre un modelo base no identificado. El modelo figura como "research-preview", lo que sugiere que se trata de una version temprana de investigacion.

No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. Toda esta informacion debe considerarse no disponible a partir de las fuentes consultadas.

## Capacidades

- Generacion de texto conversacional en coreano, segun la etiqueta `conversational` y el pipeline declarado.
- Enfoque educativo: el modelo esta etiquetado como `education`, lo que sugiere un ajuste orientado a tareas de aprendizaje y ensenanza.
- Capacidad de destilacion: entrenado mediante distillation, presumiblemente para imitar el comportamiento de un modelo mayor.
- Ajuste fino con LoRA: el modelo base incorpora un adaptador LoRA segun las etiquetas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al coreano segun la etiqueta de idioma; no se documentan otros idiomas.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Tutoria educativa en coreano: el modelo puede emplearse para generar explicaciones, resolver dudas y proponer ejercicios en coreano dentro de plataformas de aprendizaje, aprovechando su ajuste especifico al dominio educativo.
- Generacion de material didactico: redaccion de resumenes, preguntas de comprension y guiones de clase en coreano para profesores que necesiten borradores rapidos.
- Asistente de estudio en local: al caber en GPU de consumo (1,2 GB en Q4_K_M), puede desplegarse en un portatil para estudiantes que quieran un asistente sin conexion.
- Prototipado de chatbots educativos: su tamano reducido permite iterar rapidamente en el desarrollo de asistentes conversacionales antes de escalar a modelos mayores.
- Investigacion sobre destilacion: util como caso de estudio para investigadores que analicen el rendimiento de modelos destilados de ~1,7B en dominios especificos.
- Despliegue en entornos con recursos limitados: su baja huella de memoria permite ejecutarlo en dispositivos edge o servidores modestos para tareas de generacion de texto en coreano.
- Filtrado y clasificacion de contenido educativo: puede emplearse para etiquetar o resumir textos academicos en coreano en pipelines de procesamiento por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,9 GB (Q2_K), 1,2 GB (Q4_K_M), 1,5 GB (Q6_K), 1,9 GB (Q8_0) y 3,5 GB (f16), sin contar el overhead del contexto y del runtime.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para cuantizaciones bajas; tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores pueden ejecutar holgadamente incluso la version f16.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna de consumo (incluidas integradas con suficiente memoria compartida para cuantizaciones bajas).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base puede servirse con transformers o vLLM si se dispone de los pesos originales.
- Latencia y throughput estimados: no disponibles; al tratarse de un modelo de ~1,7B, se espera una latencia baja en GPU de consumo, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThakiEdu-1.7B-v0.1 (esta ficha) | ~1,7B | no disponible | Apache 2.0 | GGUF en HF | Especializado en educacion y coreano |
| Qwen2.5-1.5B | 1,5B | 32K (tipico) | Apache 2.0 | HF, GGUF | Multilingue, mas documentado |
| Gemma-2-2B | 2,6B | 8K | Gemma license | HF, GGUF | Multilingue, requiere aceptacion de licencia |
| SmolLM2-1.7B | 1,7B | 8K | Apache 2.0 | HF, GGUF | Enfocado en ingles, bien documentado |

Nota: los datos de los modelos comparativos son orientativos y no provienen de la informacion proporcionada; deben verificarse en sus fichas oficiales.

## Limitaciones y advertencias

- Informacion tecnica muy escasa: no se publican arquitectura detallada, contexto, dataset ni benchmarks, lo que dificulta evaluar su calidad real.
- Modelo "research-preview": no esta garantizado para uso en produccion y puede presentar comportamientos inestables.
- Idiomas: segun la etiqueta, solo soporta coreano; su uso en castellano u otros idiomas no esta respaldado.
- Riesgo de alucinacion: como todo modelo de lenguaje de ~1,7B, es propenso a generar informacion incorrecta, especialmente en dominios factuales.
- Sesgos: no se documentan evaluaciones de sesgo; al estar entrenado para un dominio educativo coreano, puede reflejar sesgos culturales y linguisticos de ese contexto.
- Licencia Apache 2.0: permite uso comercial, pero el modelo se distribuye "tal cual", sin garantias.
- Cuantizaciones estaticas: las versiones GGUF son cuantizaciones estaticas (no imatrix), por lo que las de baja calidad (Q2_K, Q3_K_S) pueden degradar notablemente la coherencia.
- Sin soporte documentado de tool calling ni agentes: no debe asumirse su uso en pipelines que requieran function calling.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ThakiEdu-1.7B-v0.1-GGUF
- Modelo base: https://huggingface.co/ThakiCloud/ThakiEdu-1.7B-v0.1
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#ThakiEdu-1.7B-v0.1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Comparativa de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
