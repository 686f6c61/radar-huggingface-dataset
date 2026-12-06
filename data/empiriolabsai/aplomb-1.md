# empiriolabsai/aplomb-1

## Resumen

Aplomb-1 es un modelo de decisión multimodal desarrollado por Empirio Labs AI, construido sobre el modelo base Qwen/Qwen3.5-4B y especializado en clasificación zero-shot con probabilidades calibradas. A diferencia de un LLM generativo convencional, su propósito es emitir decisiones discretas acompañadas de una distribución de probabilidad calibrada, lo que lo hace adecuado para tareas de enrutamiento, selección de herramientas y clasificación de contenido en pipelines de producción.

El modelo integra entradas multimodales (texto, imagen, vídeo y audio) y declara soporte para un amplio conjunto de idiomas, aunque la model card solo etiqueta el inglés como idioma oficial. Con 5.295.891.968 parámetros totales según los safetensors del repositorio y un tamaño de repo de 14,0 GB, se posiciona en la franja de modelos de tamaño medio que pueden desplegarse en infraestructura de inferencia estándar.

Su relevancia actual radica en la combinación de tres factores poco habituales: clasificación zero-shot con calibración explícita, soporte multimodal y una arquitectura derivada de Qwen3.5, lo que facilita su integración en stacks existentes basados en transformers. El acceso está restringido (gated) y sujeto a la licencia propietaria empiriolabs-model-license-1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivada de Qwen3.5 (tag qwen3_5); detalles internos no disponibles |
| Parametros totales | 5.295.891.968 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (tag long-context, sin cifra publicada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (oficial); tags de idioma adicionales: af, am, ar, az, bn, cy, da, de, el, es, fa, fi, fr, he, hi, hu, hy, id, is, it, ja, jv, ka, km, kn, ko, lv, ml, mn, ms, my, nb, nl, pl, pt, ro, ru, sl, sq, sv, sw, ta, te, th, tl, tr, ur, vi, zh |
| Licencia | empiriolabs-model-license-1.0 (acceso gated) |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | zero-shot-classification |
| Modelo base | Qwen/Qwen3.5-4B |
| Tamano del repo | 14,0 GB |
| Modalidades de entrada | texto, imagen, video, audio |

## Arquitectura y entrenamiento

Aplomb-1 se presenta como un modelo de decisión construido sobre Qwen/Qwen3.5-4B, un transformer de la familia Qwen3.5. Los tags del repositorio confirman soporte para image-text-to-text, vision, video y audio, lo que implica componentes de codificación multimodal además del backbone lingüístico. El recuento de parámetros en safetensors (5,30 mil millones) supera ligeramente los 4B del modelo base declarado, lo que sugiere la incorporación de cabeceras o módulos adicionales para la tarea de clasificación y calibración.

No se dispone de información publicada sobre el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). La model card solo indica que el modelo está orientado a classification y calibrated-probabilities, lo que apunta a un entrenamiento supervisado específico para producir distribuciones de probabilidad bien calibradas en lugar de texto libre. Cualquier detalle adicional sobre el proceso de entrenamiento debe considerarse no disponible.

## Capacidades

- Clasificación zero-shot: asigna etiquetas a entradas sin ejemplos previos, devolviendo probabilidades calibradas.
- Modelo de decisión: diseñado para seleccionar acciones o categorías discretas (decision-model, tool-selection).
- Entrada multimodal: procesa texto, imagen, vídeo y audio (tags vision, video, audio).
- Selección de herramientas: tag tool-selection, orientado a enrutamiento en pipelines de agentes.
- Contexto largo: tag long-context, aunque sin cifra publicada de ventana.
- Multilingüe: etiquetas para más de 40 idiomas, si bien el único idioma declarado oficialmente es el inglés.
- Salida con probabilidades calibradas: apta para umbrales de confianza y abstención.
- No se documentan capacidades de generación de texto libre, razonamiento multi-paso ni function calling generativo.

## Casos de uso

- Enrutamiento de consultas en atención al cliente: el modelo clasifica el mensaje entrante en categorías (facturación, soporte técnico, cancelación) con probabilidad calibrada, permitiendo derivar al agente o cola adecuada y activar abstención cuando la confianza es baja.
- Selección de herramientas en agentes: dado un objetivo del usuario y un catálogo de herramientas, el modelo emite la herramienta más probable con su confianza, integrándose como paso de decisión previo a la ejecución.
- Moderación de contenido multimodal: clasificación de imágenes, vídeo o audio junto a texto asociado en categorías de riesgo, con umbrales ajustables gracias a la calibración.
- Triaje de documentos en pipelines RAG: clasificación zero-shot de documentos entrantes por temática o sensibilidad antes de indexarlos, sin necesidad de reentrenar el clasificador.
- Control de calidad en producción de vídeo: etiquetado automático de clips por categoría o defecto, usando la entrada de vídeo y las probabilidades para priorizar revisión humana.
- Filtrado de audio en centros de contacto: clasificación de grabaciones por tipo de incidencia o sentimiento operativo, con salida probabilística para decidir escalado.
- Enrutamiento multilingüe: aunque el inglés es el idioma oficial, las etiquetas multilingües permiten experimentar con clasificación en otros idiomas, validando siempre la calibración por idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye el tag eval-results, pero no se han proporcionado las cifras asociadas.

## Requisitos de hardware

- VRAM estimada para inferencia: con 5,30 mil millones de parámetros, en FP16 se requieren aproximadamente 10,6 GB solo para pesos; en BF16, similar. En cuantización de 8 bits, unos 5,3 GB; en 4 bits, unos 2,7 GB (estimaciones teóricas, no confirmadas por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para FP16 con contexto largo y lote amplio; L40S o A10G para despliegues de producción en FP16 con lotes moderados.
- GPU de consumo: cabe en RTX 4090 (24 GB) en FP16 con margen para lotes pequeños; en RTX 3090/4080 (16-24 GB) en cuantización de 8 bits; en GPUs de 8-12 GB solo con cuantización de 4 bits, si está disponible.
- Opciones de despliegue: transformers (librería declarada); vLLM, TGI, llama.cpp u Ollama no están confirmados por el autor y requerirían validación, especialmente por las entradas multimodales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Acceso |
|---|---|---|---|---|---|
| Aplomb-1 | 5,30 B | no disponible (tag long-context) | texto, imagen, video, audio | empiriolabs-model-license-1.0 | gated |
| Qwen3.5-4B (base) | ~4 B | no disponible en esta ficha | texto (segun modelo base) | segun Qwen | publico |
| Clasificadores zero-shot tipo NLI (p. ej. DeBERTa NLI) | ~0,1-0,4 B | 512 tokens tipicamente | texto | MIT/Apache en muchos casos | publico |

La comparación con clasificadores zero-shot clásicos es relevante porque Aplomb-1 ofrece multimodalidad y calibración explícita a costa de un tamaño mucho mayor y una licencia propietaria. No se dispone de datos de rendimiento comparativo para establecer una ventaja cuantitativa.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face; no es descargable de forma anónima.
- Licencia propietaria empiriolabs-model-license-1.0: es imprescindible revisar los términos antes de cualquier uso comercial; no se garantiza permiso de uso comercial.
- Idioma oficial solo inglés: el resto de idiomas aparecen como etiquetas, sin evidencia publicada de calidad o calibración.
- Riesgo de calibración deficiente fuera de la distribución de entrenamiento, especialmente en dominios especializados o idiomas no ingleses.
- Riesgo de alucinación en la asignación de etiquetas cuando las categorías son ambiguas o solapadas.
- Sin datos publicados de benchmarks: no es posible verificar el rendimiento frente a alternativas.
- Contexto máximo no documentado: el tag long-context no sustituye una cifra verificable.
- Soporte de cuantización no confirmado: las estimaciones de VRAM en 4/8 bits son teóricas.
- Modelo de decisión, no generativo: no debe emplearse como LLM conversacional general.
- Fecha de creación y actualización del repositorio (2026) y métricas de adopción bajas (85 descargas, 8 likes): madurez limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/empiriolabsai/aplomb-1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado en la información proporcionada papers, blogs, repositorios adicionales ni demos.
