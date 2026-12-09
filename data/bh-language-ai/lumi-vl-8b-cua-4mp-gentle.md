# BH-Language-AI/lumi-vl-8b-cua-4mp-gentle

## Resumen

Lumi VL 8B CUA 4MP Gentle es un adaptador LoRA experimental publicado por BH-Language-AI sobre el modelo base Qwen/Qwen3.5-9B. Está especializado en GUI grounding, es decir, en localizar elementos de interfaz (botones, iconos, campos de texto) a partir de una captura de pantalla y una instrucción en lenguaje natural, una capacidad central para agentes de computer use (CUA). El adaptador se distribuye como pesos PEFT en safetensors, con un tamaño de repositorio de 0,5 GB, y se apoya en la naturaleza multimodal del modelo base (visión y texto).

El modelo forma parte de una cadena de entrenamiento por etapas documentada por el autor: base 2,5 %, Stage-1 39 %, Stage-2 a 2 MP 51,25 % y Stage-2 a 4 MP 64,5 % sobre ScreenSpot-Pro (400 muestras). Esta versión "gentle" corresponde al Stage-6, con 150 pasos y learning rate 3e-6, y su objetivo declarado es demostrar que la degradación observada en etapas anteriores se debía a un learning rate demasiado alto y no a los datos: a 3e-6 el rendimiento se mantiene idéntico al de Stage-2 (64,5 %, 258/400).

Es relevante ahora porque los agentes que operan interfaces gráficas necesitan modelos capaces de hacer grounding preciso en resoluciones altas, y el autor publica resultados con predicciones por ítem y un scorer reproducible. No obstante, el propio autor marca el modelo como experimental y no recomendado para producción, remitiendo a Stage-2 (`BH-Language-AI/lumi-vl-8b-cua`) como versión de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión + texto) del modelo base Qwen3.5-9B; adaptador LoRA (PEFT) |
| Parámetros totales | 9,41 B (modelo base); el adaptador LoRA añade un número no disponible de parámetros |
| Parámetros activos | no disponible (no es MoE según la información proporcionada) |
| Longitud de contexto | 262 144 tokens (modelo base) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base en bf16 ocupa aproximadamente 18,8 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-9B, un transformer multimodal de 9,41 B de parámetros, 32 capas, dimensión oculta 4096 y ventana de contexto de 262 144 tokens, que procesa tanto imágenes como texto. El adaptador LoRA se entrena específicamente para GUI grounding: dada una captura de pantalla y una instrucción, el modelo debe predecir un punto que caiga dentro del bounding box del elemento objetivo, sin tolerancia.

El entrenamiento se organiza en etapas. Esta versión es el Stage-6, una continuación "gentle" de 150 pasos con learning rate 3e-6 sobre el modelo base, diseñada para comprobar la hipótesis de que la degradación previa provenía de un learning rate excesivo. La evaluación se realiza sobre ScreenSpot-Pro en resolución nativa y a 4 MP, con predicciones por ítem publicadas en el repositorio `BH-Language-AI/gama-cascade-sspro`. No se detalla en la información disponible la composición del dataset de entrenamiento, el número de tokens utilizados ni si hubo RLHF o DPO.

## Capacidades

- GUI grounding: localización de elementos de interfaz (texto e iconos) sobre capturas de pantalla, devolviendo coordenadas de un punto dentro del bounding box objetivo.
- Comprensión de imágenes: heredada del modelo base multimodal Qwen3.5-9B.
- Generación de texto y razonamiento: capacidades del modelo base, no evaluadas específicamente en esta ficha.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: orientado a pipelines de computer use, aunque el adaptador se centra en el paso de grounding.
- Capacidades multilingües: no disponibles; el ejemplo de uso de la model card está en serbocroata.
- Capacidad especial: funcionamiento a resolución de 4 MP para mejorar el grounding en pantallas de alta densidad.

## Casos de uso

- Automatización de pruebas de interfaz: el adaptador puede localizar botones y campos en capturas de una aplicación para generar o validar scripts de test end-to-end, aprovechando su grounding a 4 MP en pantallas de alta resolución.
- Agentes de computer use: integrado en un pipeline junto con un modelo de planificación, el adaptador resuelve el paso de "dónde hacer clic" a partir de una instrucción y una captura, que es exactamente la tarea para la que fue entrenado.
- Asistentes de accesibilidad: localización de controles de interfaz para usuarios que operan el escritorio mediante voz o instrucciones en lenguaje natural.
- Automatización de tareas de back office: rellenado de formularios y navegación de aplicaciones internas donde el modelo identifica campos de texto y botones a partir de una descripción.
- Extracción de datos de aplicaciones legacy: dado que el grounding funciona sobre píxeles, puede operar sobre aplicaciones sin API ni acceso al DOM.
- Investigación en grounding visual: como punto de partida reproducible para estudiar el efecto del learning rate y la resolución en el ajuste fino de adaptadores LoRA para GUI grounding, con predicciones por ítem publicadas.
- Evaluación comparativa de modelos CUA: servir como baseline dentro de una cascada o como componente individual frente a los resultados agregados de sistemas multi-modelo.

## Benchmarks y rendimiento

| Benchmark | Configuración | Resultado |
|---|---|---|
| ScreenSpot-Pro (400 muestras) | 4 MP | 64,5 % (258/400) |
| ScreenSpot-Pro (1.581 ítems) | resolución nativa | 64,71 % (1.023/1.581) |
| ScreenSpot-Pro, subconjunto texto | resolución nativa | 76,05 % (743/977) |
| ScreenSpot-Pro, subconjunto icono | resolución nativa | 46,36 % (280/604) |
| ScreenSpot-Pro (400 muestras) | 4 MP, reejecución independiente | 64,25 % (257/400) |

Cadena de entrenamiento reportada por el autor: base 2,5 % → Stage-1 39 % → Stage-2 a 2 MP 51,25 % → Stage-2 a 4 MP 64,5 %. La cifra de 85,71 % (1.355/1.581) corresponde a una cascada de tres modelos (27B + Indeed-UI-32B + KV-Ground-8B), no a este modelo. El criterio de evaluación exige que el punto predicho caiga dentro del bounding box, sin tolerancia.

## Requisitos de hardware

- El modelo base en bf16 ocupa aproximadamente 18,8 GB, por lo que la inferencia requiere al menos esa cantidad de VRAM más el overhead del adaptador y de las activaciones.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 6000 Ada para bf16 con margen; en GPUs consumer de 24 GB (RTX 3090/4090) el modelo base en bf16 no cabe con holgura y requeriría cuantización.
- En GPUs consumer de 16 GB o menos sería necesaria cuantización del modelo base; no se especifican en la información disponible los formatos de cuantización soportados.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con transformers y PEFT; para servir en producción serían aplicables vLLM o TGI con soporte de adaptadores LoRA, aunque no se documenta en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ScreenSpot-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lumi VL 8B CUA 4MP Gentle (este) | 9,41 B (base) + LoRA | 262 144 | 64,5 % (400 muestras, 4 MP) | Apache-2.0 | Hugging Face, experimental |
| Lumi VL 8B CUA (Stage-2) | 9,41 B (base) + LoRA | 262 144 | 64,5 % (400 muestras, 4 MP) | Apache-2.0 | Hugging Face, versión de producción |
| GAMA-Cascade (sistema de tres modelos) | 27B + Indeed-UI-32B + KV-Ground-8B | no disponible | 85,71 % (1.581 ítems, nativo) | no disponible | Hugging Face (`gama-cascade-sspro`) |

No se dispone en la información proporcionada de datos comparables de otros modelos de grounding de la misma categoría.

## Limitaciones y advertencias

- Modelo marcado explícitamente como experimental y no recomendado para producción; el autor remite a Stage-2 (`BH-Language-AI/lumi-vl-8b-cua`) para uso productivo.
- Rendimiento notablemente inferior en iconos (46,36 %) que en texto (76,05 %), lo que limita su uso en interfaces dominadas por iconografía.
- Diferencia de 1 ítem entre la cifra reportada en la model card (258/400) y la reejecución independiente (257/400), documentada por el propio autor.
- El adaptador no incluye el modelo base: hay que descargar Qwen/Qwen3.5-9B por separado.
- Los repos espejo en GitCode, CSDN y similares no se actualizan; pueden contener versiones desactualizadas (por ejemplo, el tokenizer anterior al 2026-12-05).
- No se documentan sesgos conocidos, riesgo de alucinación específico ni limitaciones idiomáticas en la información disponible.
- Las cifras de la cascada (85,71 %) no deben atribuirse a este modelo.
- Licencia Apache-2.0 en el adaptador y en el modelo base, lo que permite uso comercial, pero la naturaleza experimental desaconseja su despliegue sin validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua-4mp-gentle
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Versión de producción Stage-2: https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua
- Cascada y predicciones por ítem: https://huggingface.co/BH-Language-AI/gama-cascade-sspro
- Predicciones nativas (1.581 ítems): https://huggingface.co/BH-Language-AI/gama-cascade-sspro/blob/main/predictions/8b_native_1581.clean.jsonl
- Predicciones a 4 MP (400 ítems): https://huggingface.co/BH-Language-AI/gama-cascade-sspro/blob/main/predictions/8b_4mp_400.jsonl
- Benchmark CUA, DOI: https://doi.org/10.5281/zenodo.24732632
- Repositorio del benchmark: https://github.com/gamai-io/cua
- Evidencia de acciones firmadas (gama-mandate), DOI: https://doi.org/10.5281/zenodo.24732646
