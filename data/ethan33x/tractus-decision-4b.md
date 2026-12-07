# Ethan33X/Tractus-decision-4B

## Resumen

Tractus-decision-4B es un modelo de decisión de pase único desarrollado por Ethan33X (Xie Shaocong) y post-entrenado a partir de Qwen/Qwen3.5-4B-Base. Su propósito no es la generación de texto libre, sino la evaluación de opciones candidatas: dado un estado de entrada (texto, JSON estructurado, tablas o contexto multimodal) y un conjunto de alternativas, devuelve probabilidades calibradas sobre cada opción en una sola pasada hacia delante, sin generar tokens. Esto lo sitúa en la categoría de modelos "system-one": rápidos, deterministas y orientados a clasificación, enrutamiento y toma de decisiones.

El modelo forma parte de la familia Tractus, presentada en el paper arXiv:2611.40633, que propone modelos de decisión con deliberación guiada por temperatura. La variante de 4B cuenta con 4.841.450.496 parámetros reales según safetensors y un repositorio de 9,7 GB. Está pensado para integrarse en pipelines donde la latencia importa y donde se necesita una señal de confianza calibrada más que una respuesta en lenguaje natural.

Su relevancia actual radica en la combinación de tres factores: un coste de inferencia muy bajo (cero tokens generados), una calibración explícita medida con ECE y una interfaz tipada de decisiones que facilita el enrutamiento y la automatización. La licencia es "modified-mit", lo que exige revisar los términos antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3.5), post-entrenado como modelo de decisión de pase único |
| Parametros totales | 4.841.450.496 (4,21B según la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 262.144 tokens en las evaluaciones del paper (contexto nativo de la familia Qwen3.5) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en); evaluado en Global-MMLU-Lite con 12 idiomas no ingleses |
| Licencia | Modified MIT (license: other) |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Modelo base | Qwen/Qwen3.5-4B-Base |
| Tamano del repo | 9,7 GB |
| Descargas | 465 |
| Fecha de creacion | 2026-11-02 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-Base, un transformer decoder-only, y se post-entrena como cabecera de decisión sobre opciones candidatas. En lugar de decodificar texto, el modelo produce una distribución calibrada sobre las alternativas presentadas, lo que elimina la latencia de generación y los fallos de parseo asociados a respuestas en formato libre. La model card menciona "Thermostasis" como mecanismo de calibración de temperatura y una modalidad dual (Tractus Dual) que combina decisión directa con escalado a razonamiento de sistema 2 cuando la confianza es insuficiente; la variante "GO" usa enrutamiento Gap-Only.

El entrenamiento se apoya en el dataset Decision Index 0.3 y en JevBench-231, y el paper describe un modo dual con deliberación guiada por temperatura. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO. El modelo declara capacidades multimodales y de clasificación, así como calibración y enrutamiento como ejes centrales del post-entrenamiento.

## Capacidades

- Toma de decisiones tipadas: devuelve probabilidades calibradas sobre un conjunto de opciones candidatas en una sola pasada.
- Clasificación y enrutamiento: útil para seleccionar herramientas, rutas o categorías con una señal de confianza explícita.
- Razonamiento causal: evaluado en JevBench-231 con un 76,19% de precisión en modo de pase único.
- Procesamiento de entradas estructuradas: texto, JSON y tablas.
- Contexto multimodal: la model card declara soporte multimodal y evaluación en Mind2Web Multimodal y New Yorker Caption.
- Capacidades multilingües: evaluado en Global-MMLU-Lite con 12 idiomas no ingleses, aunque el idioma declarado es solo inglés.
- Integración con endpoints: etiqueta endpoints_compatible.
- Sin modo thinking explícito en la variante de decisión; la deliberación se delega en las variantes Dual/GO de la familia.

## Casos de uso

- Enrutamiento de consultas en atención al cliente: dado un mensaje y un conjunto de intents, el modelo devuelve la probabilidad de cada uno en una sola pasada, lo que permite derivar al agente o al flujo adecuado con latencia de milisegundos.
- Clasificación de tickets y triaje: con contexto largo (hasta 262.144 tokens) puede procesar hilos completos de conversación y asignar categoría y prioridad con una confianza calibrada.
- Selección de herramientas en agentes: como cabecera de decisión entre funciones disponibles, sustituye la generación de JSON de tool calling por una distribución de probabilidad directa, reduciendo fallos de parseo.
- Moderación y filtrado: clasificación de contenido en categorías predefinidas con umbrales ajustables gracias a la calibración ECE declarada.
- Búsqueda y re-ranking: evaluación de candidatos recuperados (por ejemplo, en Amazon ESCI) para reordenar resultados con una señal de relevancia calibrada.
- Decisión multimodal en automatización de interfaces: evaluación de acciones candidatas sobre capturas o contexto visual, como en Mind2Web Multimodal.
- Enrutamiento de modelos en producción: decidir si una consulta se resuelve con un modelo pequeño o se escala a uno mayor, usando la confianza de la decisión como criterio.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el model-index:

| Benchmark | Metrica | Valor |
|---|---|---|
| Decision Index 0.3 | Balanced Skill | 41,31 |
| Decision Index 0.3 | Balanced Raw Accuracy | 55,56 |
| JevBench 231 | Overall Accuracy (Single-Pass) | 76,19 |

En la comparativa unificada del paper (prompt único, sin ajuste de calibración), Tractus-decision-4B obtiene un 76,19% en JevBench (231 items), frente al 88,31% de Tractus-4B Dual y el 92,2% de Gemini Decision 1. En Amazon ESCI (Macro-F1) el dato disponible aparece truncado en la información proporcionada. El ECE agrupado Top-1 con Thermostasis sin ajuste es de 0,0145 para la variante de decisión 4B.

## Requisitos de hardware

- VRAM estimada: en BF16, los 4,84B parámetros ocupan aproximadamente 9,7 GB de pesos, por lo que se necesitan unos 11-12 GB de VRAM para inferencia con overhead. En cuantización de 8 bits bajaría a unos 5-6 GB y en 4 bits a unos 3-4 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: A100, H100 o L40S para despliegues de producción con contexto largo; RTX 4090 (24 GB) para desarrollo y pruebas en BF16.
- GPU de consumo: cabe en RTX 4090 y, con cuantización, en GPUs de 8-12 GB como RTX 4070 o RTX 3060 de 12 GB.
- Despliegue: transformers de forma nativa; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y al no generar tokens el beneficio de motores de decodificación es limitado.
- Latencia: el paper reporta 47,4 ms de mediana por item en la variante 9B de decisión con batch=1 en GPU comparable; para el 4B se espera una latencia igual o inferior, aunque no se publica un dato específico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | JevBench (231) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tractus-decision-4B | 4,84B | 262.144 | 76,19% | Modified MIT | Hugging Face |
| Tractus-4B (Dual) | 4,84B | 262.144 | 88,31% | Modified MIT | Hugging Face |
| Qwen3.5-4B (Think) | 4B | 262.144 | 89,18% | No disponible | Hugging Face |
| Gemini Decision 1 | No disponible | No disponible | 92,2% | Propietaria | API comercial |

La comparativa muestra que la variante de decisión pura sacrifica precisión frente a las variantes con deliberación a cambio de latencia muy inferior y cero tokens generados.

## Limitaciones y advertencias

- El modelo declara únicamente inglés; su rendimiento en castellano no está documentado y el uso multilingüe es experimental.
- Es un modelo de decisión, no de generación: no produce texto libre ni explicaciones, lo que limita su uso en tareas conversacionales.
- Los benchmarks son declarados por el autor y no están verificados (verified: false); deben tomarse con cautela.
- La licencia "modified-mit" no es MIT estándar; es imprescindible revisar el archivo LICENSE antes de un uso comercial.
- Riesgo de alucinación reducido al no generar texto, pero persiste el riesgo de calibración incorrecta fuera de la distribución de entrenamiento.
- La información sobre cuantizaciones oficiales, composición del dataset y proceso de entrenamiento es escasa.
- El contexto de 262.144 tokens se documenta en las evaluaciones del paper, no necesariamente como límite nativo garantizado de esta variante.
- El modelo tiene 0 likes y 465 descargas, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ethan33X/Tractus-decision-4B
- Paper: https://arxiv.org/abs/2611.40633
- Repositorio GitHub: https://github.com/XieShaocong33Ethan/Tractus
- Dataset Decision Index 0.3: https://huggingface.co/datasets/Ethan33X/tractus-decision-index-0.3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Referencia de scores comerciales (DataCamp): https://www.datacamp.com/blog/gemini-decision-1
