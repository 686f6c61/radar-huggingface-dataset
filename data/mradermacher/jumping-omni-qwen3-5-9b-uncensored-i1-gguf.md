# mradermacher/Jumping-Omni-Qwen3.5-9B-Uncensored-i1-GGUF

## Resumen

Jumping-Omni-Qwen3.5-9B-Uncensored-i1-GGUF es una colección de cuantizaciones GGUF (generadas con imatrix) del modelo multimodal Jumping-Omni-Qwen3.5-9B-Uncensored, publicado por el usuario master-is-six. El trabajo de cuantización lo firma mradermacher, un conocido autor de cuantizaciones del ecosistema llama.cpp. El modelo base parte de la familia Qwen3.5 (9B parámetros, aproximadamente 9.197 millones según los metadatos del Hub), con capacidades de visión (VLM) y un post-entrenamiento orientado a eliminar rechazos y restricciones de contenido, etiquetado como "uncensored", "abliterated" y "zero-refusal".

El interés de esta ficha reside en que empaqueta un modelo de 9B multimodal en formato GGUF con un amplio abanico de niveles de cuantización (desde IQ1_S de 3,3 GB hasta Q6_K), lo que permite ejecutarlo en hardware de consumo. Está pensado para desarrolladores que necesitan un VLM ligero, sin filtros de rechazo, ejecutable localmente con llama.cpp u Ollama. La licencia declarada es Apache 2.0 y los idiomas indicados en la model card son inglés y chino.

Conviene señalar que la información pública disponible es escasa: la model card del cuantizador se limita a describir el proceso de cuantización y no aporta detalles sobre arquitectura interna, datos de entrenamiento, contexto o benchmarks. Por tanto, varios campos de esta ficha se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base etiquetado como Qwen3.5, multimodal/VLM) |
| Parametros totales | 9.197.093.888 (aprox. 9,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-Q3_K_S, i1-IQ3_XS, i1-IQ3_M, i1-IQ3_S, i1-Q3_K_M, i1-Q3_K_L, i1-Q4_K_S, i1-IQ4_XS, i1-Q4_0, i1-IQ4_NL, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S (y superiores hasta Q6_K) |
| Idiomas soportados | en, zh (según model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones con imatrix); pesos originales en el repo base |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base en la documentación proporcionada. Las etiquetas indican que deriva de la familia Qwen3.5, que es multimodal (VLM) y que ha pasado por un proceso de "abliteration" y post-entrenamiento orientado a eliminar rechazos ("zero-refusal", "dual-mode-uncensored"). El proceso de abliteration consiste habitualmente en identificar y neutralizar las direcciones de activación asociadas a la negativa a responder, de modo que el modelo deja de rechazar peticiones.

El trabajo de esta ficha concreta es la cuantización: mradermacher ha generado cuantizaciones ponderadas con matriz de importancia (imatrix), que mejoran la calidad frente a cuantizaciones estáticas del mismo tamaño. La model card indica que los ficheros mmproj (necesarios para la parte de visión) se encuentran en el repositorio estático asociado. No se especifican número de tokens de entrenamiento, composición del dataset ni detalles de RLHF/DPO.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Capacidades multimodales de visión (el modelo se etiqueta como VLM; requiere fichero mmproj para la torre visual).
- Modo "uncensored" / "zero-refusal": ausencia deliberada de rechazos ante contenido sensible.
- Razonamiento y generación de código: no confirmado explícitamente en la documentación, pero plausible por herencia de la familia Qwen.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas a inglés y chino según la model card.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo sirve para estudiar el comportamiento de sistemas "abliterated" y comparar tasas de rechazo frente al modelo original, en entornos controlados.
- Procesamiento de imágenes en local: al ser un VLM cuantizado, permite describir o analizar imágenes en máquinas sin GPU de datacenter, usando llama.cpp con el fichero mmproj correspondiente.
- Generación de texto creativo sin filtros: escritura de ficción o guiones donde el modelo base rechazaría contenido sensible, aprovechando el modo zero-refusal.
- Prototipado de asistentes conversacionales bilingües inglés-chino: con cuantizaciones Q4_K_M (~6 GB) cabe en GPU de consumo y permite iterar rápido.
- Evaluación de cuantizaciones: útil para comparar la degradación de calidad entre niveles IQ1/IQ2/IQ3/IQ4 en un mismo modelo, dado el amplio catálogo publicado.
- Despliegue en entornos air-gapped: al ser GGUF y ejecutable con llama.cpp, permite inferencia totalmente offline en estaciones de trabajo sin conexión.
- Fine-tuning o destilación sobre respuestas sin filtro: como generador de datos sintéticos en dominios donde los filtros de seguridad interfieren.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: desde ~3,3 GB (i1-IQ1_S) hasta ~7-8 GB (Q6_K) para los pesos; añadir overhead de contexto y, en su caso, la torre visual (mmproj).
- Cuantización recomendada por el autor: i1-Q4_K_M (~6,0 GB), descrita como "fast, recommended".
- GPU de consumo: cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080 y RTX 4090; también en GPUs de 8 GB con cuantizaciones IQ2/IQ3.
- GPU de datacenter: A100/H100 no son necesarias para un 9B; útiles solo para servir muchas peticiones concurrentes.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. Para visión, requiere el fichero mmproj del repositorio estático.
- Latencia y throughput: no disponibles en la documentación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Notas |
|---|---|---|---|---|---|
| Jumping-Omni-Qwen3.5-9B-Uncensored (i1-GGUF) | ~9,2B | no disponible | Sí (VLM) | apache-2.0 | Sin filtros, cuantizaciones imatrix |
| Qwen2.5-VL-7B (referencia de familia) | ~7B | hasta 128K en versiones estándar | Sí | Apache 2.0 (mayoría de variantes) | Con filtros de seguridad; benchmarks públicos |
| Llava 1.6 / Mistral-based 7B | ~7B | 4K-32K según variante | Sí | Apache 2.0 / otros | Ecosistema GGUF maduro |
| MiniCPM-V 2.6 (8B) | ~8B | variable | Sí | modelo abierto con condiciones | Buen rendimiento en OCR y documentos |

Nota: los datos de los modelos comparativos son orientativos y pueden variar según la variante concreta; no se dispone de benchmarks del modelo de esta ficha para una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- La ausencia deliberada de filtros ("zero-refusal") implica riesgo elevado de generar contenido dañino, ilegal o inexacto; no apto para producción orientada al público sin moderación adicional.
- Riesgo de alucinación: no disponible información específica, pero es esperable en modelos de 9B, especialmente en cuantizaciones de baja precisión (IQ1/IQ2).
- Las cuantizaciones IQ1 e IQ2 degradan notablemente la calidad; el autor las describe como "for the desperate" o "very low quality".
- Idiomas limitados a inglés y chino según la model card; el rendimiento en castellano no está garantizado.
- Longitud de contexto no documentada; conviene verificarla empíricamente antes de usarla en tareas de contexto largo.
- Licencia Apache 2.0 declarada, pero la cadena de derivación (modelo base "uncensored" de un tercero) conviene revisarla para uso comercial.
- El repositorio es muy grande (117,7 GB) por incluir todas las cuantizaciones; descargar solo el fichero necesario.
- No hay likes ni pipeline declarado en el Hub, lo que sugiere poca validación comunitaria del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Jumping-Omni-Qwen3.5-9B-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored
- Cuantizaciones estáticas (incluye mmproj): https://huggingface.co/mradermacher/Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF
- Página de resumen del cuantizador: https://hf.tst.eu/model#Jumping-Omni-Qwen3.5-9B-Uncensored-i1-GGUF
- README de referencia sobre uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
