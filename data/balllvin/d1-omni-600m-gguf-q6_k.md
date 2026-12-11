# balllvin/d1-omni-600M-GGUF-Q6_K

## Resumen

d1-omni-600M-GGUF-Q6_K es una cuantización en formato GGUF (Q6_K) del modelo LiquidAI/d1-omni-600M, publicada por el usuario balllvin. El modelo base lo desarrolla Liquid AI, empresa conocida por sus arquitecturas de tipo "liquid neural network" y modelos compactos orientados a decisión y extracción de características. Aunque el nombre comercial sugiere 600M, el recuento real de parámetros en safetensors es de 380.732.161, es decir, aproximadamente 381 millones de parámetros.

La ficha del repositorio etiqueta el pipeline como image-text-to-text, lo que indica que el modelo base es multimodal (procesa imagen y texto), y añade etiquetas como "decision-model" y "feature-extraction". Esto apunta a un uso orientado a tareas de decisión y representación más que a generación abierta de texto largo. La cuantización Q6_K está pensada para ejecutarse en llama.cpp, lo que permite desplegarlo en hardware modesto.

El repositorio tiene un tamaño de 0,8 GB y solo 4 descargas en el momento de la consulta, con acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face para descargarlo. La licencia del modelo base es LFM1.0, una licencia propia de Liquid AI con condiciones específicas de uso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/d1-omni-600M; etiquetas "liquid" y "decision-model") |
| Parámetros totales | 380.732.161 (~381M) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q6_K (GGUF); el modelo base no especifica otras en la información disponible |
| Idiomas soportados | inglés (en) |
| Licencia | LFM1.0 (licencia propia de Liquid AI, marcada como "other") |
| Formato de pesos | GGUF (Q6_K); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base en la información proporcionada. Las etiquetas del repositorio incluyen "liquid" y "decision-model", lo que sugiere que LiquidAI/d1-omni-600M emplea alguna variante de las arquitecturas de redes neuronales líquidas (LNN) de Liquid AI, aunque no se confirma ni se detalla la composición exacta (transformer, SSM, híbrida, etc.). El pipeline declarado es image-text-to-text, lo que implica un codificador visual integrado, pero no se especifican ni la resolución de imagen soportada ni el número de tokens visuales.

Tampoco se dispone de datos sobre el corpus de entrenamiento (número de tokens, composición, proporción de datos multimodales), ni sobre si se aplicaron fases de RLHF, DPO u otras técnicas de alineación. La información disponible se limita a los metadatos del repositorio de la cuantización, que no documenta el proceso de entrenamiento.

## Capacidades

- Procesamiento de imagen y texto (pipeline image-text-to-text): el modelo acepta entradas multimodales según la etiqueta del repositorio.
- Tareas de decisión: la etiqueta "decision-model" indica un diseño orientado a clasificación o selección de opciones más que a generación libre.
- Extracción de características: la etiqueta "feature-extraction" sugiere uso como encoder para obtener representaciones vectoriales.
- Idiomas: únicamente inglés declarado.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponibles en la información proporcionada.

## Casos de uso

- Clasificación de imágenes con contexto textual: usar el modelo como clasificador multimodal en pipelines de moderación de contenido, aprovechando la etiqueta "decision-model" para obtener etiquetas o puntuaciones en lugar de texto generado.
- Extracción de embeddings para búsqueda visual: emplear la capacidad de feature-extraction para generar representaciones de pares imagen-texto y alimentar un índice vectorial de búsqueda multimodal.
- Filtrado previo en pipelines de datos: desplegar el modelo en llama.cpp para descartar o etiquetar pares imagen-texto de baja calidad antes de entrenar modelos mayores, gracias a su tamaño reducido (~381M parámetros) y su cuantización Q6_K de menos de 1 GB.
- Prototipado en local: validar flujos multimodales en un portátil o equipo sin GPU dedicada usando llama.cpp, ya que el fichero GGUF Q6_K ocupa del orden de 0,8 GB.
- Enrutamiento de consultas en un sistema mayor: usar el modelo como clasificador ligero que decida qué componente de un sistema multi-modelo debe atender una entrada imagen-texto.
- Evaluación educativa o de investigación: reproducir experimentos con arquitecturas de tipo liquid en entornos con recursos limitados, al ser una cuantización accesible de un modelo pequeño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero Q6_K ocupa aproximadamente 0,8 GB, por lo que la inferencia requiere del orden de 1-2 GB de memoria, incluyendo overhead de contexto y del codificador visual (estimación, no dato oficial).
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM es suficiente en principio; también es viable en CPU.
- Cabe en GPU consumer: sí, en modelos como GTX 1650, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: llama.cpp (formato nativo GGUF); Ollama y otros runners basados en llama.cpp son compatibles en principio, aunque no se confirman en la información disponible. vLLM y TGI no soportan GGUF de forma general.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| balllvin/d1-omni-600M-GGUF-Q6_K | ~381M | no disponible | sí (image-text-to-text) | LFM1.0 | GGUF |
| LiquidAI/d1-omni-600M (base) | ~381M | no disponible | sí | LFM1.0 | safetensors |
| Alternativas de ~500M multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con alternativas concretas de la misma categoría; los datos de rendimiento del modelo base no están publicados en la información disponible.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar las condiciones en Hugging Face antes de la descarga.
- Licencia LFM1.0: es una licencia propia de Liquid AI con posibles restricciones para uso comercial; es necesario revisar sus términos antes de desplegar en producción.
- Solo inglés: no hay soporte multilingüe declarado, lo que limita su uso en castellano u otros idiomas.
- Modelo de decisión, no de generación abierta: las etiquetas sugieren un uso orientado a clasificación y extracción de características; no debe esperarse calidad de chat o generación long-form.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo pequeño, la fiabilidad en tareas abiertas es incierta.
- Sesgos: no documentados en la información disponible.
- Cuantización Q6_K: introduce una pérdida de precisión respecto al modelo base en safetensors; para tareas sensibles conviene validar contra el original.
- Repositorio no oficial: la cuantización la publica un tercero (balllvin), no Liquid AI, por lo que no hay garantía de mantenimiento ni de fidelidad al modelo original.
- Contexto y límites de imagen: no documentados; conviene probar con entradas reales antes de integrarlo.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/balllvin/d1-omni-600M-GGUF-Q6_K
- Modelo base: https://huggingface.co/LiquidAI/d1-omni-600M
- Sitio de Liquid AI: https://www.liquid.ai
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
