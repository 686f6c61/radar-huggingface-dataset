# armstrong64/Wicked-Starwisp-26B-A4B

## Resumen

Wicked-Starwisp-26B-A4B es un modelo de lenguaje multimodal (image-text-to-text) obtenido mediante la fusión de tres modelos derivados de la familia Gemma 4 26B-A4B: ReadyArt/Wicked-Stuff-26B-A4B-Final, Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B y TheDrummer/Orion-26B-A4B-v1.1. Lo publica el usuario armstrong64 en Hugging Face y está orientado a escritura creativa y conversación, según las etiquetas de la model card.

La fusión se realizó con el método Karcher Mean (implementado en mergekit) sobre la hiperesfera unitaria, con pesos iguales de 1/3 para cada modelo fuente, en precisión FP32 y posterior conversión a bfloat16. El aspecto técnico más destacable es el tratamiento del cabezal de salida no atado (untied head) de Irrlicht: en lugar de promediarlo, se injertó el 85 % de su residuo sobre la tabla de embeddings compartida, lo que según el autor elimina clichés de fraseo con un coste de +0,11 de perplejidad en ficción creativa de 4K tokens.

El modelo está pensado para despliegue con transformers y es compatible con endpoints; el repositorio ocupa 53,1 GB y contiene 1.014 tensores en safetensors. No se dispone de información sobre licencia, idiomas soportados ni resultados de benchmarks estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Gemma 4, con torre de visión y cabezal de salida no atado) |
| Parámetros totales | 26B (según el nombre del modelo; recuento no verificado) |
| Parámetros activos | 4B (según el sufijo A4B del nombre; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (la model card recomienda Q8_0 o Q6_K para `output.weight` en GGUF) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16); conversión a GGUF documentada mediante `convert_hf_to_gguf.py` |

## Arquitectura y entrenamiento

El modelo es una fusión de tres checkpoints de Gemma 4 26B-A4B, una arquitectura de mezcla de expertos (MoE) con torre de visión y embeddings de texto. Todas las capas del cuerpo (atención, routers, MLPs densos compartidos, expertos MoE, normalizaciones, torre de visión y embeddings de entrada) se fusionaron en FP32 con Karcher Mean sobre la hiperesfera unitaria y pesos de 1/3, y después se convirtieron a bfloat16.

La innovación principal está en el cabezal de salida. Los tres modelos fuente comparten embeddings de entrada bit a bit idénticos (diferencia L2 = 0,0), pero Irrlicht tiene un `lm_head.weight` no atado entrenado por separado (diferencia L2 = 4,2447 respecto a los embeddings). Un promedio Karcher estándar diluiría ese entrenamiento al 33 %. El autor evaluó variantes en BF16 sobre ficción creativa de 4K tokens retenida: el promedio plano obtuvo una perplejidad de 16,8245, el injerto del 85 % de Irrlicht 16,9362 y el 100 % de Irrlicht 16,9885. Se seleccionó el 85 % por eliminar clichés de fraseo con solo +0,11 de perplejidad respecto al baseline, mediante la fórmula `lm_head.weight = embed_tokens.weight + 0.85 * (lm_head_irrlicht - embed_tokens_irrlicht)`. El modelo tiene `tie_word_embeddings: false` en `config.json` y en `text_config`, e incluye la plantilla de chat oficial `chat_template.jinja` de Gemma 4.

## Capacidades

- Generación de texto y conversación multi-turno, con plantilla de chat oficial de Gemma 4 incluida.
- Escritura creativa: es el caso de uso principal declarado en las etiquetas del modelo.
- Procesamiento de imagen y texto (pipeline image-text-to-text), gracias a la torre de visión heredada de Gemma 4.
- Mezcla de expertos con 4B de parámetros activos sobre 26B totales, lo que reduce el coste computacional por token.
- Capacidad de razonamiento y código: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Escritura creativa y ficción: el modelo está específicamente ajustado y fusionado para reducir clichés de fraseo, como demuestra la evaluación de perplejidad sobre ficción de 4K tokens; sería adecuado para generación de relatos, diálogos y continuaciones narrativas.
- Asistentes conversacionales con entrada de imagen: el pipeline image-text-to-text permite describir imágenes, responder preguntas sobre capturas o generar texto a partir de ilustraciones en aplicaciones de chat.
- Generación de descripciones y guiones a partir de material visual: útil en flujos de creación de contenido donde se parte de una imagen y se necesita texto coherente y estilísticamente cuidado.
- Despliegue en endpoints gestionados: la etiqueta `endpoints_compatible` indica que el modelo puede servirse en plataformas de inferencia gestionada sin cambios de configuración.
- Cuantización y ejecución local con llama.cpp: la conversión a GGUF está documentada y preserva el `output.weight` no atado, lo que facilita ejecutar versiones cuantizadas en hardware de consumo.
- Experimentación en investigación sobre fusiones de modelos: el repositorio documenta el método Karcher Mean y la técnica de injerto de cabezal no atado, y sirve como referencia reproducible para estudiar el efecto de la fusión en modelos MoE multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de rendimiento proporcionado es la evaluación de perplejidad sobre ficción creativa de 4K tokens retenida:

| Variante del cabezal de salida | Perplejidad en ficción 4K | Notas |
|---|---:|---|
| Promedio Karcher plano (33 % Irrlicht) | 16,8245 | Señal anti-cliché diluida; vuelve a fraseo estereotipado |
| Injerto del 85 % de Irrlicht (seleccionado) | 16,9362 | Elimina clichés de fraseo con +0,11 de PPL sobre el baseline |
| 100 % Irrlicht | 16,9885 | Salida casi idéntica al 85 %, con +0,16 de PPL |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio ocupa 53,1 GB en bfloat16; con 26B de parámetros totales y 4B activos, la memoria necesaria depende de la cuantización elegida, pero no se han publicado cifras concretas.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; la documentación de conversión a GGUF sugiere que el modelo puede cuantizarse para ejecución local, pero no se especifican modelos de GPU.
- Opciones de despliegue: transformers (librería declarada), llama.cpp mediante `convert_hf_to_gguf.py` (conversión documentada con 659 tensores GGUF), y endpoints gestionados (etiqueta `endpoints_compatible`). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wicked-Starwisp-26B-A4B | 26B totales / 4B activos | no disponible | PPL 16,9362 en ficción 4K | no disponible | Hugging Face (0 descargas, 0 likes) |
| ReadyArt/Wicked-Stuff-26B-A4B-Final | 26B / 4B (según nombre) | no disponible | no disponible | no disponible | Hugging Face |
| Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B | 26B / 4B (según nombre) | no disponible | no disponible | no disponible | Hugging Face |
| TheDrummer/Orion-26B-A4B-v1.1 | 26B / 4B (según nombre) | no disponible | no disponible | no disponible | Hugging Face |

Los tres modelos fuente son las alternativas directas de la misma familia y tamaño; no se dispone de datos de rendimiento ni de licencia de ninguno de ellos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser una fusión de modelos Gemma 4, hereda los sesgos de sus fuentes, pero no se documentan.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad ni de tasas de alucinación.
- Limitaciones de contexto o idioma: no se especifican la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: la licencia no está disponible, por lo que no puede confirmarse el uso comercial; conviene verificar la licencia de los modelos base de Gemma 4 antes de desplegarlo en producción.
- El recuento de parámetros (26B / 4B activos) procede del nombre del modelo y no está verificado; no debe usarse para estimar VRAM sin comprobación previa.
- El modelo tiene un historial mínimo en Hugging Face (0 descargas, 0 likes, creado en diciembre de 2026) y no cuenta con validación externa.
- La fusión se evaluó únicamente con perplejidad sobre ficción creativa de 4K tokens; no hay evidencia de su comportamiento en tareas de razonamiento, código o matemáticas.
- Para cuantizaciones GGUF se recomienda mantener `output.weight` en Q8_0 o Q6_K; cuantizarlo a menor precisión puede degradar el cabezal no atado injertado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/armstrong64/Wicked-Starwisp-26B-A4B
- Modelo base ReadyArt/Wicked-Stuff-26B-A4B-Final: https://huggingface.co/ReadyArt/Wicked-Stuff-26B-A4B-Final
- Modelo base Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B: https://huggingface.co/Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B
- Modelo base TheDrummer/Orion-26B-A4B-v1.1: https://huggingface.co/TheDrummer/Orion-26B-A4B-v1.1
- Paper del método Karcher Mean: https://arxiv.org/abs/2603.04972
- Repositorio mergekit: https://github.com/arcee-ai/mergekit
