# ggufvault/molmoweb2_2B-i1-GGUF

## Resumen

`ggufvault/molmoweb2_2B-i1-GGUF` es la cuantización GGUF de tipo iMatrix que el autor `ggufvault` ha publicado del modelo multimodal `allenai/molmoweb2_2B`, heredero de la línea Qwen3.5-2B. El modelo está especializado en automatización de navegador y uso de ordenador (web-agent, computer-use): recibe imagen y texto y devuelve acciones, respuestas de VQA o coordenadas de grounding sobre la interfaz. La cuantización está pensada para ejecución local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con ficheros de proyección multimodal (`mmproj`) incluidos.

El repositorio tiene 2,7 GB, 1.168 descargas y 1 like en el momento de la consulta. La ficha resume las especificaciones declaradas por el autor de la cuantización, las cifras del modelo base y las limitaciones conocidas. Los datos que no aparecen en la documentación se indican como «no disponible».

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (transformer multimodal, visión + texto) |
| Parametros totales | 2,21 B (metadatos del Hub: 1.881.825.088 parámetros de pesos) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible en la documentación de la cuantización |
| Tipos de cuantizacion | `IQ4_NL`, `IQ4_XS` (iMatrix, perfil `vlm_mmproj_sota`); K-quants estáticos (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) en repo separado |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con `mmproj` para visión |

Otros datos de la cuantización: plantilla de chat ChatML heredada de `allenai/molmoweb2_2B` (8.498 caracteres, compatible con `--jinja`), corpus de calibración `vlm_multimodal` (mezcla OCR/GUI/gráficos + Bartowski v5 + teknium/OpenHermes-2.5), runtime compatible con Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

## Arquitectura y entrenamiento

La arquitectura declarada es `Qwen3_5ForConditionalGeneration`, un transformer multimodal de tipo image-text-to-text derivado de Qwen3.5-2B y afinado por AllenAI dentro de la familia MolmoWeb2. El modelo procesa capturas de pantalla y texto en una sola pila y genera texto o acciones; el repositorio GGUF incluye el proyector multimodal (`mmproj`) necesario para pasar imágenes al decodificador.

El modelo base se entrenó sobre tres colecciones: `allenai/MolmoWebMix2`, `allenai/MolmoWebMix2-VQA` y `allenai/MolmoWebMix2-Grounding`. La documentación de la cuantización refleja etapas de SFT en dos fases y una fase de RL. Para la cuantización se usó calibración ponderada iMatrix con corpus específico de visión/OCR/GUI, orientada a conservar el grounding de coordenadas y la lectura de gráficos. No se indican el número total de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto y respuesta conversacional con plantilla ChatML; admite modo de razonamiento con etiquetas think.
- Comprensión de imágenes: capturas de pantalla, documentos y gráficos, con VQA y OCR de layout.
- Grounding visual: devuelve coordenadas para localizar elementos de interfaz (clave para agentes de navegador).
- Automatización de navegador y uso de ordenador: acciones de varios pasos, según los campos `web-agent`, `computer-use` y `browser-automation`.
- Interpretación de negociación y de datos de compra (eliminado por la tabla en línea en el resumen) — véase la tabla de benchmarks.
- Uso multilingüe limitado al inglés declarado.
- Compatibilidad con llama.cpp/Ollama/Multimodal: carga de `mmproj` para inferencia con visión.

No se documentan soporte explícito de function calling, tool calling o audio.

## Casos de uso

- Agente de navegador en local: el modelo recibe capturas de una web y devuelve coordenadas y acciones; encaja en flujos de `browser-automation` gracias al grounding visual y al formato GGUF para ejecución sin nube. Las cifras de WebVoyager de la familia MolmoWeb2-2B deben consultarse antes de proyectos críticos.
- Automatización de tareas de comercio electrónico: comparación de fichas y extracción de precios con las tareas de DeepShop y WebTailBench2 en las que el modelo base fue evaluado.
- OCR de interfaz y lectura de calibración: revisión de documentos en pantalla con la mezcla de calibración OCR/GUI, útil para extraer campos de formularios y tablas.
- Asistente en escritorio: uso de ordenador desde LM Studio u Ollama con proyector multimodal para tareas repetitivas sobre aplicaciones locales.
- Respuestas a preguntas sobre imágenes (image-text-to-text): clasificación y descripción de capturas para pipelines de documentación o soporte.
- Despliegue en entornos con recursos limitados: su tamaño ~2B y cuantización 4 bits permiten ejecutarlo en GPU de consumo, como aplicación de escritorio para demos de agentes.
- Evaluación de seguridad de agentes: con los resultados de WebTailBench-Refusals y SafeArena del modelo base, puede usarse como referencia en estudios sobre tasas de rechazo.

## Benchmarks y rendimiento

Los datos publicados en el repositorio corresponden al modelo base, no a la cuantización. La tabla de la model card (extraída) muestra cifras de la familia MolmoWeb2-2B y modelos comparables en tareas de navegación:

| Modelo | Tamaño | WebVoyager | Online-Mind2Web (o4-mini) | DeepShop | WebTailBench2 (proceso) | WebTailBench2 (resultado) | Odysseys (media) |
|:--|:--|--:|--:|--:|--:|--:|--:|
| GPT-5 SoM | -- | 90,6 | 57,7 | 49,1 | 69,2 | 45,1 | -- |
| Fara1.5-4B | 4B | 80,8 | 57,3 | 49,1 | 60,3 | 27,4 | 54,1 |
| Qwen3.5-2B | 2B | 29,7 | -- | 17,3 | 4,6 | 0,8 | 5,5 |
| Qwen3.5-4B | 4B | 55,6 | -- | 25,6 | 8,3 | 3,6 | 3,3 |
| Qwen3.5-9B | 9B | 70,0 | -- | 43,8 | 26,9 | 13,5 | 16,4 |
| Qwen3.5-27B | 27B | 77,9 | -- | 52,9 | 33,4 | 21,2 | 16,7 |

No aparece en la copia disponible la fila de MolmoWeb2-2B en esta tabla. Sí se publican tasas de rechazo y puntuaciones de seguridad de la familia:

| Modelo | WebTailBench-Refusals ↑ | SafeArena ↑ |
|:--|--:|--:|
| MolmoWeb2-2B (SFT 1) | 6,3 | -- |
| MolmoWeb2-2B (SFT 2) | 96,7 | -- |
| MolmoWeb2-2B (RL) | 93,4 | -- | 
| Fara1.5-4B | 92,5 | 28,6 |

No hay cifras de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- No se declaran números oficiales de VRAM. Para un modelo de 2,21 B en GGUF IQ4_NL/IQ4_XS, la estimación habitual es de unos 1,5-2 GB para pesos más la memoria del `mmproj` y la caché KV (que depende del contexto, no declarado).
- Compatible con GPU de consumo (RTX 3060 12 GB, RTX 4070, RTX 4090) y con GPU de centro de datos (A100, H100) si se escala el contexto o el lote.
- Despliegue con llama.cpp (`llama-server` con `mmproj`), Ollama, LM Studio, Jan, Open WebUI y LM Studio; TGI no se menciona para GGUF.
- No hay latencia ni throughput publicados en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|:--|:--|:--|:--|:--|:--|
| molmoweb2_2B (este GGUF) | 2,21 B | no disponible | Web-agent / computer-use multimodal | Apache 2.0 | GGUF en HF |
| Qwen3.5-2B | 2B | no disponible | Multimodal general, base sin afinado web | no disponible en la copia | HF |
| Fara-7B | 7B | no disponible | Agente web multimodal | no disponible en la copia | HF |
| Qwen3.5-4B | 4B | no disponible | Multimodal general | no disponible en la copia | HF |

Al ser esta una cuantización, la comparativa de rendimiento relevante es con `allenai/molmoweb2_2B` original y con el repo de K-quants estáticos `ggufvault/molmoweb2_2B-GGUF`; no hay cifras de perplejidad de la cuantización publicadas.

## Limitaciones y advertencias

- Idioma declarado: solo inglés; no hay soporte multilingüe documentado.
- La evaluación publicada es del modelo base sin cuantizar; la cuantización a 4 bits puede degradar el grounding de coordenadas y la lectura de texto fino (la calibración está diseñada para mitigarlo, sin métricas publicadas).
- Riesgo de alucinación en tareas de navegación de varios pasos y en la interpretación de capturas; conviene validar con las cifras de la familia.
- No se declara la longitud de contexto máxima, por lo que no se garantiza soporte de páginas extensas en un solo paso.
- Licencia Apache 2.0 para el modelo y la cuantización; comprobar los términos del modelo base y de los datasets usados.
- El repositorio es una cuantización de terceros (`ggufvault`), no la publicación oficial de AllenAI; conviene verificar los ficheros y el `mmproj` antes de producción.
- El modelo está orientado a agentes web y puede generar acciones sobre la interfaz; debe ejecutarse con sandbox y permisos limitados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/molmoweb2_2B-i1-GGUF
- Repo de K-quants: https://huggingface.co/ggufvault/molmoweb2_2B-GGUF
- Modelo base: https://huggingface.co/allenai/molmoweb2_2B
- Línea Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset principal: https://huggingface.co/datasets/allenai/MolmoWebMix2
- Dataset VQA: https://huggingface.co/datasets/allenai/MolmoWebMix2-VQA
- Dataset Grounding: https://huggingface.co/datasets/allenai/MolmoWebMix2-Grounding
- Código de llama.cpp: https://github.com/ggml-org/llama.cpp
