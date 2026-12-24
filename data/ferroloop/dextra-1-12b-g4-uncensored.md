# FerroLoop/Dextra-1-12B-G4-Uncensored

## Resumen
Dextra-1-12B-G4-Uncensored es un modelo de lenguaje y visión (image-text-to-text) desarrollado por FerroLoop, obtenido mediante ajuste fino del modelo google/gemma-4-12B-it (a su vez pasado por trohrbaugh/gemma-4-12b-it-heretic). Está orientado a tareas de "pure-vision", gui-grounding y computer-use, con soporte para trayectorias de cursor, lo que lo hace relevante para agentes que operan interfaces gráficas. La variante "uncensored" o "abliterated" implica que se han eliminado o reducido los mecanismos de rechazo del modelo base.

El modelo cuenta con 11.959.730.224 parámetros totales (aproximadamente 12B), se distribuye en formato safetensors con un repositorio de 24,0 GB y está publicado bajo licencia apache-2.0. El acceso está restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de la descarga. La información disponible es limitada: no se detallan datos de entrenamiento, contexto, benchmarks ni idiomas soportados más allá de la etiqueta "en".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta "gemma4_unified", transformer multimodal de la familia Gemma 4) |
| Parametros totales | 11.959.730.224 (~12B) |
| Parametros activos | no disponible (no se indica modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tag "en") |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento
La arquitectura se etiqueta como "gemma4_unified", perteneciente a la familia Google Gemma 4, un modelo multimodal de tipo visión-lenguaje capaz de procesar imagen y texto (pipeline image-text-to-text). El ajuste fino parte de google/gemma-4-12B-it, con la variante intermedia trohrbaugh/gemma-4-12b-it-heretic, lo que sugiere un proceso de "abliteration" o reducción de rechazos, si bien la model card no detalla el método concreto ni los parámetros de entrenamiento.

No se dispone de datos sobre número de tokens, composición del dataset, uso de RLHF o DPO, ni innovaciones técnicas específicas como decodificación especulativa o attention lineal. Las etiquetas indican especialización en gui-grounding, computer-use y cursor-trajectory, lo que implica entrenamiento o ajuste orientado a tareas de control de interfaz.

## Capacidades
- Generación de texto conversacional (etiqueta "conversational").
- Comprensión de imagen y texto (image-text-to-text), con foco en "pure-vision".
- Grounding de interfaces gráficas (gui-grounding) y control de cursor.
- Soporte para trayectorias de cursor (cursor-trajectory), orientado a computer-use y agentes.
- Variante uncensored/abliterated que reduce los rechazos del modelo base.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Idiomas: etiqueta "en" (inglés); otros no disponibles.

## Casos de uso
- Control de escritorio mediante agentes de computer-use: el modelo puede recibir capturas de pantalla y decidir acciones de cursor utilizando sus capacidades de gui-grounding.
- Automatización de pruebas de interfaz: generar trayectorias de cursor para scripts de QA visual.
- Asistentes de navegación por aplicaciones: interpretar pantallas y localizar elementos de UI.
- Análisis de capturas de pantalla con descripción en lenguaje natural (image-text-to-text).
- Aplicaciones de investigación en seguridad de modelos "abliterated", estudiando cómo varían los rechazos.
- Generación de texto creativo sin filtros, empleando la variante uncensored para escenarios editoriales o de ficción.
- Prototipos de agentes multimodales en entornos controlados (no recomendado en producción sin validación previa, dado que faltan datos de rendimiento).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: por peso (≈12B parámetros), en fp16 requeriría alrededor de 24 GB; en cuantizaciones de 8 bits unos 12–14 GB; en 4 bits unos 7–8 GB (estimación basada en el tamaño de parámetros, no en pruebas oficiales).
- GPU recomendadas: A100/H100 para fp16; L40S o RTX 6000 para fp16/8 bits; RTX 4090 para 8 bits o cuantizaciones bajas.
- Cabe en consumer GPU: posible en RTX 4090 con cuantización 8 bits o 4 bits; en GPU de 12 GB solo con cuantizaciones agresivas (no verificado).
- Despliegue: transformers (librería indicada por el autor); no se documentan soportes para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Dextra-1-12B-G4-Uncensored | ~12B | no disponible | apache-2.0 | gated en HF |
| google/gemma-4-12B-it | ~12B (base) | no disponible | Gemma terms (no disponible en detalles) | público |
| trohrbaugh/gemma-4-12b-it-heretic | ~12B | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Al ser una variante "uncensored/abliterated", puede generar contenido sensible o inapropiado; el uso en producción exige filtros adicionales.
- Riesgo de alucinación en descripciones de imagen o decisiones de grounding no verificadas.
- Sin datos de benchmarks ni de contexto máximo, no es posible garantizar rendimiento.
- Acceso restringido (gated): requiere aceptar condiciones antes de su uso.
- Idiomas e información multilingüe no disponibles; la etiqueta indica inglés.
- La licencia apache-2.0 no exime de las condiciones de la licencia del modelo base de Google.

## Enlaces
- Hugging Face: https://huggingface.co/FerroLoop/Dextra-1-12B-G4-Uncensored
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Modelo intermedio: https://huggingface.co/trohrbaugh/gemma-4-12b-it-heretic (según metadatos del Hub)
