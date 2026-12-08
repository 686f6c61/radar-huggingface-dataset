# cipherxsnier/ocean-blue-blue3-vision

## Resumen

Ocean Blue: Blue-3 Vision es un ajuste fino (LoRA) del modelo multimodal Qwen2.5-VL-7B-Instruct, desarrollado por el usuario cipherxsnier, especializado en la interpretación de imágenes satelitales de disco completo en color GeoColor procedentes de los satélites geoestacionarios NOAA GOES-19 (Este) y GOES-18 (Oeste). El modelo toma una imagen de satélite y responde a preguntas sobre qué satélite la capturó, la hora UTC aproximada y si es de día o de noche en el centro del disco terrestre.

El problema que aborda es concreto: extraer metadatos verificables (satélite, hora, día/noche) directamente de la imagen, sin depender de fuentes externas. Según la model card, el ajuste eleva la precisión global en un conjunto de test reservado (las últimas 36 horas, nunca vistas en entrenamiento) del 64,7 % al 99,4 %, con mejoras especialmente marcadas en la estimación de la hora UTC (del 36,8 % al 98,5 %) y la clasificación día/noche (del 56,7 % al 100 %).

El modelo se distribuye como adaptador LoRA sobre Qwen2.5-VL-7B-Instruct, con licencia Apache-2.0 y un total de 8.292.166.656 parámetros (heredados del modelo base). Es relevante para quienes trabajan con observación de la Tierra y quieren un componente ligero que aporte contexto temporal y de procedencia a imágenes satelitales dentro de un pipeline mayor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2.5-VL), ajuste fino LoRA sobre Qwen2.5-VL-7B-Instruct |
| Parametros totales | 8.292.166.656 (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-VL-7B-Instruct) |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-7B-Instruct, un transformer multimodal que procesa pares imagen-texto, y se adapta mediante LoRA (Low-Rank Adaptation). El ajuste se realizó sobre 1150 fotogramas de disco completo en GeoColor de los satélites NOAA GOES-19 (Este) y GOES-18 (Oeste); de ellos, 284 fueron notarizados por Omega TV y verificados con SHA-256. Las etiquetas se calcularon de forma determinista: el satélite y la hora UTC se derivan del propio fotograma, y la condición día/noche en el centro del disco se obtiene a partir de geometría solar. El conjunto de test reservado son las 36 horas más recientes, no utilizadas en entrenamiento.

La innovación principal no reside en la arquitectura, sino en la metodología de etiquetado: al ser etiquetas computadas y no anotadas manualmente, se reduce el ruido y se permite verificar la procedencia de los datos. No se documentan detalles sobre número de tokens de entrenamiento, composición completa del dataset ni uso de RLHF/DPO.

## Capacidades

- Interpretación de imágenes satelitales de disco completo en GeoColor de GOES-19 y GOES-18.
- Identificación del satélite de origen de la imagen (GOES-19 Este o GOES-18 Oeste).
- Estimación de la hora UTC a partir de la imagen (con tolerancia de 1 hora según la evaluación).
- Clasificación día/noche en el centro del disco terrestre.
- Generación de texto conversacional en formato image-text-to-text.
- Compatibilidad declarada con text-generation-inference y endpoints_compatible.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, audio): no disponible en la información proporcionada.

## Casos de uso

- Enriquecimiento de metadatos satelitales: dado un fotograma GeoColor sin cabecera, el modelo puede inferir el satélite de origen y la hora UTC aproximada, útil para catalogar archivos históricos o imágenes descontextualizadas.
- Verificación de procedencia en pipelines de observación de la Tierra: como componente de control que comprueba si una imagen etiquetada como GOES-19 corresponde realmente a ese satélite y a una franja horaria coherente.
- Filtrado día/noche en flujos de análisis: clasificar automáticamente imágenes en diurnas o nocturnas para enrutarlas a algoritmos distintos (detección de nubes diurna, análisis de luces nocturnas, etc.).
- Etiquetado asistido en investigación atmosférica: ayudar a investigadores a organizar grandes volúmenes de fotogramas GOES con contexto temporal y de origen sin revisión manual.
- Auditoría de datasets: validar que un conjunto de imágenes satelitales mantiene coherencia entre la hora declarada y la geometría solar visible, detectando errores de etiquetado.
- Demostraciones y prototipos de asistentes geoespaciales: integrar el modelo en un chatbot que responda preguntas sobre imágenes de satélite aportadas por el usuario, aprovechando su naturaleza conversacional.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test reservado (últimas 36 horas, no vistas en entrenamiento):

| Tarea (held-out) | Antes (base) | Después (Blue-3 Vision) |
|---|---|---|
| Qué satélite | 99,2 % | 100,0 % |
| Hora UTC (dentro de 1 h) | 36,8 % | 98,5 % |
| Día o noche en el centro del disco | 56,7 % | 100,0 % |
| Global | 64,7 % | 99,4 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; al derivar de un modelo de ~8,3 mil millones de parámetros, requiere del orden de 16-20 GB en precisión FP16/BF16, y menos con cuantización (no se listan variantes cuantizadas en el repo).
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría esperar A100, H100 o RTX 4090 para inferencia en FP16.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) en FP16; en GPUs con menos VRAM requeriría cuantización, no documentada.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference y endpoints_compatible según los tags. No se confirma soporte de vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ocean Blue: Blue-3 Vision | 8,29 B (base Qwen2.5-VL-7B) | no disponible | Ajuste LoRA para metadatos GOES | Apache-2.0 | Hugging Face (47 descargas) |
| Qwen2.5-VL-7B-Instruct | ~8,3 B | no disponible en esta ficha | Multimodal generalista | Apache-2.0 | Hugging Face |
| Otros ajustes satelitales de Qwen2.5-VL | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables específicos de interpretación de metadatos GOES en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en imágenes GeoColor de disco completo de GOES-19 y GOES-18; su rendimiento fuera de ese dominio (otros satélites, otras bandas, otras proyecciones) no está documentado y probablemente sea deficiente.
- La estimación de hora UTC tiene una tolerancia de 1 hora según la evaluación; no debe usarse como fuente de tiempo de precisión.
- Riesgo de alucinación inherente a los modelos generativos: podría producir respuestas plausibles pero incorrectas ante imágenes fuera de distribución.
- Sesgos conocidos: no documentados; el dataset se limita a dos satélites y a un periodo acotado, lo que puede introducir sesgos temporales o estacionales.
- Idiomas soportados no documentados; la model card está en inglés y no se especifica comportamiento multilingüe.
- La licencia Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen2.5-VL-7B-Instruct (también Apache-2.0).
- La model card incluye enlaces a servicios de pago y de verificación externos (aioceanblue.com); no forman parte del modelo y deben evaluarse por separado.
- El repositorio tiene muy pocas descargas (47) y ningún "like", lo que indica escasa validación por parte de la comunidad; conviene verificar el comportamiento en producción antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/cipherxsnier/ocean-blue-blue3-vision
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Verificación de prueba (según model card): https://aioceanblue.com/agentproof/prove/
- Pilot de pago (según model card): https://buy.stripe.com/fZu6oG7UH9Nr0cPdosa7E3j
- Fuente de imágenes: NOAA/NESDIS STAR (dominio público)
