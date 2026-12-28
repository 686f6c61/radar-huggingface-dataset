# Honkware/Muse-Glimmer-1.5-30B-exl3-SC-3.0bpw

## Resumen
Muse-Glimmer-1.5-30B-exl3-SC-3.0bpw es una cuantización de terceros del modelo multimodal Muse-Glimmer-1.5-30B (original de meta-models), desarrollada por Honkware con el formato ExLlamaV3 (EXL3) en una modalidad auto-calibrada (SC, self-calibrated) a 3,0 bits por peso. El modelo base está orientado a tareas de imagen-texto, y esta versión está pensada para inferencia local o en GPU de consumo con elRuntime exllamav3.

La cuantización se ha generado con la herramienta pack-llama aplicando asignación de bits sensible a la sensibilidad de los capas, calibrada sobre las propias salidas del modelo (self-generation). El artefacto ocupa 14,6 GB en disco y requiere aproximadamente 9,7 GiB de VRAM, lo que lo sitúa en una categoría intermedia accesible para GPUs con 12-16 GB.

Su relevancia actual radica en que permite ejecutar un modelo multimodal de aproximadamente 7,27 mil millones de parámetros en hardware consumer reduciendo el peso original (indicado como 30B en el nombre, aunque los metadatos del Hub reportan 7.272.270.208 parámetros de pesos completos) con una pérdida de calidad medida del +3,74 % en perplejidad sobre wiki2 y +4,34 % sobre trazas auto-generadas. La ficha incluye métricas de ingeniería comparativas entre distintos niveles de bpw, lo que facilita la selección del equilibrio entre calidad y recursos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto), detalles internos no disponibles |
| Parámetros totales | 7.272.270.208 (metadatos del Hub); el nombre del repo indica 30B |
| Parámetros activos | no disponible (no es MoE según la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | EXL3-SC a 3,0 bpw (H5); otras variantes publicadas de 2,0 a 6,0 bpw |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (ExLlamaV3, EXL3) |

## Arquitectura y entrenamiento
El modelo base es Muse-Glimmer-1.5-30B, de meta-models, orientado a tareas image-text-to-text con pipeline conversacional. La información disponible no detalla la arquitectura interna del modelo original (número de capas, dimensión de hidden, mecanismo de atención ni procesador visual) ni los datos de entrenamiento, por lo que se indica "no disponible" en estos apartados.

Lo destacable en esta versión es el proceso de cuantización: EXL3-SC (self-calibrated) emplea pack-llama para asignar bits de forma sensible a la sensibilidad, usando como calibración las propias salidas del modelo en lugar de un dataset genérico. El resultado es una cuantización H5 a 3,0 bpw con KL de 0,0518 frente a referencia BF16 (wiki2) y 0,0442 sobre trazas self-gen, con perplejidad resultante de 6,81 (+3,74 %) y 1,61 (+4,34 %) respectivamente. Para decodificación especulativa se ofrecen drafters DFlash-2 (2,8 a 4,0 bpw, 1,3-1,6 GB) que alcanzan factores de aceptación τ en torno a 4,1, aproximadamente 100 % respecto a la referencia BF16.

## Capacidades
- Generación de texto multimodal: entrada de imagen y texto, salida textual (pipeline image-text-to-text).
- Conversación multi-turno (tag conversational en el Hub).
- Aplicable a tareas de razonamiento y descripción visual inferidas por el pipeline, aunque la información proporcionada no detalla benchmarks específicos de razonamiento.
- Soporte de decodificación especulativa mediante drafters DFlash-2 integrables en ExLlamaV3 >= 1.7.6 y TabbyAPI.
- Capacidad de cuantización selectiva por capas con calibración basada en auto-generación.
- Tool calling, agentes, matemáticas y código: no se especifica en la información disponible.

## Casos de uso
- Inferencia local de modelos multimodales en GPU de consumo: con 9,7 GiB de VRAM estimada, el modelo puede ejecutarse en GPUs como RTX 4080/4090 o RTX 3090 para tareas de descripción de imágenes y VQA, evitando el coste de un despliegue en la nube.
- Análisis de documentos con imagen y texto: el pipeline image-text-to-text permite describir figuras, extraer texto de capturas o resumir contenido visual acompañado de consultas en lenguaje natural.
- Asistentes conversacionales con entrada multimodal: la característica "conversational" del modelo base lo hace adecuado para sistemas que alternan preguntas de texto y referencias a imágenes enviadas por el usuario.
- Servidores personales con TabbyAPI: al estar en formato exl3, puede cargarse en servidores OpenAI-compatible para uso doméstico o en equipos de desarrollo.
- Generación acelerada con drafters: mediante DFlash-2 y decodificación especulativa se reduce la latencia en tareas de generación de descripciones largas a partir de imágenes.
- Prototipado de pipeline multimodal en entornos con recursos limitados: permite evaluar capacidades del modelo base antes de decidir el despliegue en una versión de mayor precisión o en servidor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks clásicos (MMLU, HumanEval, GSM8K) en la información disponible. Sí se ofrecen métricas de calidad de cuantización frente a BF16:

| Variante | Tamaño | VRAM estimada | KL wiki2 | PPL wiki2 | KL self-gen | PPL self-gen |
|---|---|---|---|---|---|---|
| SC 2.0 bpw | 11,4 GB | 6,7 GiB | 0,2161 | 7,78 (+18,47 %) | 0,1855 | 1,86 (+20,00 %) |
| SC 2.5 bpw | 13,1 GB | 8,3 GiB | 0,1019 | 7,08 (+7,90 %) | 0,0874 | 1,68 (+8,73 %) |
| SC 3.0 bpw (esta) | 14,6 GB | 9,7 GiB | 0,0518 | 6,81 (+3,74 %) | 0,0442 | 1,61 (+4,34 %) |
| SC 3.5 bpw | 16,2 GB | 11,2 GiB | 0,0263 | 6,68 (+1,82 %) | 0,0230 | 1,58 (+2,15 %) |
| SC 4.0 bpw | 17,8 GB | 12,7 GiB | 0,0151 | 6,63 (+0,97 %) | 0,0127 | 1,56 (+1,12 %) |
| SC 5.0 bpw | 20,9 GB | 15,6 GiB | 0,0049 | 6,59 (+0,40 %) | 0,0045 | 1,55 (+0,44 %) |
| SC 6.0 bpw | 24,1 GB | 18,5 GiB | 0,0013 | 6,58 (+0,20 %) | 0,0013 | 1,55 (+0,10 %) |

Referencia BF16: PPL wiki2 = 6,56; PPL self-gen = 1,55.

## Requisitos de hardware
- VRAM estimada para inferencia: 9,7 GiB en esta variante SC 3.0 bpw (según la model card).
- GPU recomendadas: RTX 3080/3080 Ti (10-12 GB), RTX 4070 Ti Super (16 GB), RTX 4080/4090 (16-24 GB), RTX 3090 (24 GB), A4000/A5000, A6000. Para uso en servidor, L4 o A10G resultan suficientes.
- Cabe en GPU consumer: sí, con al menos 12 GB de VRAM; GPUs con 10 GB quedan muy justas por los overheads de ExLlamaV3.
- Opciones de despliegue: ExLlamaV3 (librería principal), TabbyAPI (servidor compatible con OpenAI), y en combinación con drafters DFlash-2 para decodificación especulativa. No está pensado para llama.cpp/Ollama por el formato EXL3.
- Latencia y throughput: no disponibles en la información proporcionada; los drafters DFlash-2 alcanzan factores τ ≈ 4,1 (99-100 % respecto a BF16), lo que indica aceleración productiva en decodificación especulativa.

## Comparativa con modelos similares
No se dispone de modelos comparables concretos en la información proporcionada. La comparativa interna entre variantes del mismo modelo se recoge en la sección de benchmarks.

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-exl3-SC-3.0bpw | 7.272.270.208 | no disponible | apache-2.0 | EXL3 (safetensors) |
| Muse-Glimmer-1.5-30B-exl3-SC-2.5bpw | 7.272.270.208 | no disponible | apache-2.0 | EXL3 (safetensors) |
| Muse-Glimmer-1.5-30B-exl3-SC-4.0bpw | 7.272.270.208 | no disponible | apache-2.0 | EXL3 (safetensors) |

Alternativas externas de la misma categoría: no disponibles.

## Limitaciones y advertencias
- La model card marca `inference: false`: el repositorio no define por sí mismo el proceso de inferencia y requiere configuración manual en ExLlamaV3 o TabbyAPI.
- El nombre del repositorio indica "30B" mientras que los metadatos del Hub reportan 7.272.270.208 parámetros: existe ambigüedad sobre el tamaño real del modelo base; no se aclara en la información proporcionada.
- Al ser una cuantización a 3,0 bpw, hay una pérdida medible de calidad (+3,74 % PPL en wiki2), que puede ser crítica en tareas sensibles a la precisión como OCR fino, matemáticas o razonamiento complejo.
- No se especifican sesgos conocidos ni riesgos de alucinación específicos del modelo; al ser multimodal, existe riesgo de errores de grounding visual en imágenes ambiguas o de baja calidad.
- La longitud de contexto no está indicada, lo que impide planificar cargas con secuencias largas sin verificación empírica.
- La licencia apache-2.0 permite uso comercial, pero la información no aclara si existen restricciones adicionales heredadas del modelo base.
- Se recomienda validar la variante self-calibrated frente a la general-calibrated (colección Standard EXL3) si el uso real difiere del dominio de calibración.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-3.0bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Colección All Variants: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-sc-6b273f9fa3e4fc79afbf9046
- Colección Standard EXL3: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-6b25bb4c2d51fcef685abb9c
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- pack-llama: https://github.com/Honkware/pack-llama
- Variantes SC: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-2.0bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-2.5bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-3.5bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-4.0bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-5.0bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-6.0bpw
- Drafters DFlash-2: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-2.8bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw
