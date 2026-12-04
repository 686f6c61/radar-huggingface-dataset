# mradermacher/Warabe-Yomi-4B-GGUF

## Resumen

Warabe-Yomi-4B-GGUF es la versión cuantizada en formato GGUF del modelo Warabe-Yomi-4B, desarrollado originalmente por el usuario midorin-Linux y empaquetado por mradermacher, un conocido creador de cuantizaciones para la comunidad. Se trata de un modelo especializado en una tarea muy concreta: la generación de lecturas (yomi) en hiragana para texto japonés, es decir, la conversión de kanji y otra escritura japonesa a su lectura fonética en hiragana.

El modelo parte de una base de aproximadamente 4.022 millones de parámetros y ha sido afinado mediante SFT (supervised fine-tuning) sobre el dataset Miwa-Keita/zenz-v2.5-dataset, utilizando las librerías Unsloth y TRL. Su relevancia radica en que aborda una necesidad específica del procesamiento del lenguaje natural japonés: la lectura automática de texto para aplicaciones de accesibilidad, síntesis de voz, furigana y análisis lingüístico.

Esta versión GGUF facilita el despliegue local del modelo en hardware de consumo mediante llama.cpp y herramientas compatibles, ofreciendo múltiples niveles de cuantización que van desde 1,8 GB (Q2_K) hasta 8,2 GB (f16). La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se especifica variante concreta en la informacion disponible) |
| Parametros totales | 4.022.468.096 (aproximadamente 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (version cuantizada); safetensors en el modelo base |
| Tamano del repo | 36,4 GB |
| Modelo base | midorin-Linux/Warabe-Yomi-4B |
| Dataset de entrenamiento | Miwa-Keita/zenz-v2.5-dataset |
| Librerias de entrenamiento | Unsloth, TRL (SFT) |

## Arquitectura y entrenamiento

El modelo base Warabe-Yomi-4B es un transformer de aproximadamente 4.000 millones de parámetros, afinado mediante supervisión (SFT) sobre el dataset Miwa-Keita/zenz-v2.5-dataset. El entrenamiento se realizó empleando las librerías Unsloth y TRL, lo que sugiere un proceso de fine-tuning eficiente en memoria. No se dispone de información detallada sobre el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO adicionales.

La tarea principal del modelo es la conversión de texto japonés a su lectura en hiragana (yomi), una labor que requiere un conocimiento profundo de las lecturas de los kanji en contexto. Esta versión GGUF ha sido generada por mradermacher mediante cuantización estática a partir de los pesos originales en safetensors, con el objetivo de reducir el tamaño y facilitar la inferencia local. No se han publicado cuantizaciones ponderadas/imatrix para este modelo según la model card.

## Capacidades

- Generación de lecturas (yomi) en hiragana a partir de texto japonés con kanji.
- Conversión de texto japonés a furigana y lectura fonética.
- Procesamiento especializado de escritura japonesa (kanji, hiragana, katakana).
- Fine-tuning específico para la tarea de lectura, lo que le permite resolver lecturas ambiguas de kanji en contexto.
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al japonés.
- No se ha documentado modo thinking, visión ni audio.

## Casos de uso

- Generación automática de furigana: el modelo puede anotar texto japonés con las lecturas en hiragana sobre los kanji, útil para materiales educativos y textos para estudiantes de japonés.
- Síntesis de voz (TTS) en japonés: la conversión previa de kanji a hiragana permite a los sistemas TTS pronunciar correctamente textos con kanji complejos o nombres propios.
- Accesibilidad para lectores con dificultades: la transcripción a hiragana facilita la lectura a personas con baja competencia en kanji o con discapacidades visuales que usan lectores de pantalla.
- Preprocesamiento para pipelines de NLP japonés: la normalización de texto a lectura fonética puede servir como paso previo en tareas de búsqueda, indexación o análisis morfológico.
- Anotación lingüística y corpus: investigadores pueden usar el modelo para generar lecturas de referencia en corpus japoneses a gran escala.
- Aplicaciones de diccionario y aprendizaje de idiomas: integración en herramientas que muestren la lectura de palabras o frases japonesas al instante.
- Despliegue local en hardware de consumo: gracias a las cuantizaciones GGUF (desde 1,8 GB), puede ejecutarse en portátiles y equipos sin GPU dedicada mediante llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: aproximadamente 2 GB (Q2_K), 2,5-3 GB (Q4_K_S/Q4_K_M), 3,4 GB (Q6_K), 4,4 GB (Q8_0) y 8,2 GB (f16).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para las versiones de mayor precisión.
- Cabe en GPU de consumo: sí, prácticamente cualquier GPU moderna con 4-8 GB de VRAM puede ejecutar las cuantizaciones Q4 a Q8.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. La model card menciona compatibilidad con endpoints.
- Latencia y throughput: no disponibles. Al tratarse de un modelo de 4B en cuantización Q4, se espera una inferencia fluida en GPU de consumo, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| Warabe-Yomi-4B-GGUF | ~4B | No disponible | Lectura japonesa (yomi) | Apache 2.0 | GGUF |
| zenz-v2.5 (familia) | No disponible | No disponible | Lectura japonesa (yomi) | No disponible | No disponible |
| Modelos LLM japoneses generalistas (p. ej. Sarashina, llm-jp) | Variable (1B-13B+) | Variable | Generacion de texto general | Variable | safetensors, GGUF |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. La comparativa se limita a la categoría y disponibilidad, sin cifras de benchmarks.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en la tarea de lectura japonesa (yomi); no es un modelo generalista y no debe esperarse que responda a instrucciones generales, genere código o mantenga conversaciones.
- Solo soporta japonés; no se ha documentado capacidad multilingüe.
- Riesgo de alucinación en lecturas de kanji poco frecuentes, nombres propios o neologismos, donde puede generar lecturas incorrectas.
- No se dispone de información sobre la longitud de contexto, lo que limita la planificación para textos largos.
- La cuantización puede degradar ligeramente la calidad en comparación con los pesos originales en safetensors; se recomienda Q6_K o Q8_0 para máxima fidelidad.
- No se han publicado cuantizaciones ponderadas/imatrix para este modelo.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base y del dataset de entrenamiento.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido ampliamente validado por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Warabe-Yomi-4B-GGUF
- Modelo base: https://huggingface.co/midorin-Linux/Warabe-Yomi-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/Miwa-Keita/zenz-v2.5-dataset
- Página de overview del cuantizador: https://hf.tst.eu/model#Warabe-Yomi-4B-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Referencia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
