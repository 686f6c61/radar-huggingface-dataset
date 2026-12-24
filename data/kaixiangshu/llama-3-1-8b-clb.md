# Kaixiangshu/Llama-3.1-8B-CLB

## Resumen
Llama-3.1-8B-CLB es el artefacto de interpretabilidad mecanística que acompaña al paper "Words as Coordinates: Replacing Sparse Autoencoders with Counterfactual Lexical Bases", desarrollado por Kaixiang Shu y publicado en Hugging Face el 7 de diciembre de 2026. No es un modelo generativo entrenado de nuevo, sino una base léxica contrafactual (Counterfactual Lexical Basis, CLB) ajustada sobre el checkpoint Llama-3.1-8B de Meta: contiene tablas de direcciones indexadas por palabras y un backbone lineal ajustado para reconstruir representaciones internas del modelo base.

El problema que resuelve es la interpretación de representaciones de modelos de lenguaje sin recurrir a autoencoders dispersos (SAE): en lugar de aprender diccionarios de características latentes no etiquetadas, CLB define coordenadas léxicas mediante sustitución contrafactual de palabras y las refina con un ajuste lineal posterior. La propuesta se evalúa en las capas 2, 10, 20 y 30 (numeración uno-based, tras el bloque y antes de la normalización final) con 16 donantes propios y 16 donantes de contexto.

Es relevante porque ofrece un formato reproducible y ligero (6,1 GB en el repositorio, con configuraciones por capa que solo descargan el fichero de tensores correspondiente) para analizar el espacio de activaciones de Llama-3.1-8B, incluyendo shards opcionales de reproducción con las muestras congeladas de entrenamiento derivadas de FineWeb-Edu.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Base léxica contrafactual (tablas de direcciones indexadas por palabras + backbone lineal) ajustada sobre un transformer denso Llama 3.1 |
| Parametros totales | Modelo base: 8B; el bundle CLB no declara un recuento propio (no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Heredada de Llama-3.1-8B: 131 072 tokens (no redefinida en la model card) |
| Tipos de cuantizacion | No disponible (tablas en FP32 y backbone en FP64 en el bundle) |
| Idiomas soportados | No disponible |
| Licencia | CLB with Llama 3.1 terms: tablas y backbone bajo Apache 2.0 en la medida de los derechos del autor, más Llama 3.1 Community License y Acceptable Use Policy para el material heredado |
| Formato de pesos | Safetensors (tamaño del repo: 6,1 GB) |

Presets publicados en el catálogo:

| Preset | Referencia | Capa | Donantes propios / de contexto |
|---|---|---:|---|
| paper-8x | adjacent | 2 | 16 / 16 |
| paper-8x | adjacent | 10 | 16 / 16 |
| paper-8x | adjacent | 20 | 16 / 16 |
| paper-8x | adjacent | 30 | 16 / 16 |
| paper-8x | input | 30 | 16 / 16 |

## Arquitectura y entrenamiento
CLB sustituye el diccionario aprendido por un SAE con dos tablas de direcciones indexadas por palabras (una por donante propio y otra por donante de contexto, 16 de cada tipo por preset) más un backbone lineal ajustado que combina ambas. Las capas se numeran en base uno y corresponden al estado posterior al bloque y anterior a la normalización final; el paper publica configuraciones en las capas 2, 10, 20 y 30, que representan distintos niveles de abstracción del transformer. Las tablas conservan sus valores en FP32 y el backbone en FP64, lo que fija la precisión del ajuste publicado.

Las direcciones se obtienen mediante contrafactuales léxicos: se perturba una palabra en contexto y se registran los cambios de activación, de modo que cada palabra queda asociada a un vector interpretable. Los presets `adjacent` usan como referencia el contexto adyacente y el preset `input` la representación de entrada. Los datos de origen son pasajes muestreados y tokenizados de FineWeb-Edu (crawl `CC-MAIN-2013-20`), incluidos en los shards `reproduction/` para reconstruir los diccionarios; no se declara número de tokens de entrenamiento ni etapas de RLHF o DPO, y el ajuste no modifica los pesos del Llama-3.1-8B original.

## Capacidades
- Interpretación mecanística de activaciones de Llama-3.1-8B por capa (2, 10, 20 y 30).
- Proyección de estados ocultos sobre coordenadas léxicas mediante las tablas de direcciones y el backbone lineal.
- Análisis contrafactual: medir cómo responde una dimensión a la sustitución de una palabra por otra en contexto.
- Reconstrucción de los diccionarios a partir de los shards de reproducción (muestras congeladas de FineWeb-Edu).
- Carga selectiva por capa: la librería `counterfactual-lexical-basis` descarga solo catálogo, configuración, vocabulario y fichero de tensores de la capa solicitada.
- Fijado de versiones por commit con `revision=` para citar experimentos.
- No genera texto ni soporta tool calling, agentes, visión o audio: no es un modelo instruido, sino un artefacto de análisis.

## Casos de uso
- Análisis de sesgos léxicos: aplicar `CLB.from_pretrained(..., preset="paper-8x", layer=30, reference="adjacent")` sobre prompts médicos o jurídicos y localizar qué direcciones de palabra dominan en las activaciones para auditar asociaciones estereotipadas.
- Ingeniería de representaciones: sustituir contrafactualmente una palabra en un prompt y medir el desplazamiento de la activación en una capa concreta, útil para identificar direcciones de control y diseñar experimentos de edición de activaciones.
- Evaluación de seguridad: comparar la respuesta de las capas 2 y 30 ante términos sensibles para detectar en qué profundidad aparece la representación de un concepto antes de que el modelo lo verbalice.
- Reproducción de investigación: reajustar diccionarios con los shards `reproduction/` y comparar con las tablas publicadas, gracias a que las tablas conservan FP32 y el backbone FP64.
- Trazabilidad de experimentos: fijar el commit del Hub con `revision=` y documentar presets y capas usados, para que otros equipos repitan exactamente el mismo análisis.
- Docencia y divulgación en interpretabilidad: usar la carga selectiva por capa (descarga solo catálogo, configuración, vocabulario y tensores) para demostrar en un servidor modesto cómo se descompone una activación en coordenadas de palabras.
- Integración en pipelines de interpretabilidad comparada: ejecutar el análisis CLB junto a SAEs de Llama 3.1 sobre los mismos prompts para medir solapamiento entre características latentes y direcciones léxicas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- El bundle publicado ocupa 6,1 GB en disco, pero la carga es por capa: cada preset solo requiere su catálogo, configuración, vocabulario y fichero de tensores, por lo que el espacio en disco y la memoria son muy inferiores a los del modelo completo.
- La interpretabilidad exige ejecutar Llama-3.1-8B con el prompt: en BF16/FP16 se estiman del orden de 16-18 GB de VRAM incluyendo activaciones y KV cache para contextos moderados; en cuantización de 8 bits, unos 9-10 GB, y en 4 bits, unos 6-7 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para análisis con lotes grandes; RTX 4090 (24 GB) permite el modelo en BF16 y los presets CLB en la misma máquina.
- Cabe en GPU de consumo en cuantización de 8 o 4 bits (RTX 3090, 4080, 4090), aunque los cuantizados no están documentados por el autor y el backbone FP64 añade memoria de precisión doble.
- Despliegue: librería Python `counterfactual-lexical-basis` (módulo `clb`) junto a llama.cpp, vLLM, TGI o Ollama para ejecutar el modelo base; los shards `reproduction/` admiten ajuste local.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Tipo | Capas / cobertura | Licencia | Disponibilidad |
|---|---|---|---|---|
| Llama-3.1-8B-CLB | Base léxica contrafactual, 5 presets | Capas 2, 10, 20, 30 | CLB with Llama 3.1 terms (Apache 2.0 + Llama 3.1) | Hugging Face, repo de 6,1 GB |
| SAEs de Llama-3.1-8B (diccionarios dispersos) | Autoencoders entrenados | Depende del release | Variable según autor | No se cita un release concreto en la información disponible |
| Modelo base meta-llama/Llama-3.1-8B | Transformer generativo | N/A | Llama 3.1 Community License | Hugging Face, pesos en safetensors |

No se advierten otros artefactos CLB de fichas equivalentes en la información disponible; la comparación con SAEs se apoya en el título del paper, no en una ficha concreta con métricas.

## Limitaciones y advertencias
- No es un modelo generativo: no produce texto ni funciona como asistente; cualquier uso de "modelo" debe entenderse como artefacto de análisis.
- Riesgo de sobreinterpretación: las direcciones provienen de perturbaciones contrafactuales sobre contextos muestreados de FineWeb-Edu (crawl `CC-MAIN-2013-20`), con sesgos heredados de Common Crawl y de la web de esa fecha.
- La calidad de la descomposición depende del preset, la capa y la referencia; los resultados no son intercambiables entre configuraciones.
- Licencia compuesta: la parte del autor se ofrece bajo Apache 2.0 dentro de los límites de sus derechos, pero el uso comercial queda sujeto a la Llama 3.1 Community License y a la Acceptable Use Policy, con umbrales de usuarios activos mensuales.
- Los shards `reproduction/` contienen textos de terceros sujetos a sus propios términos y a ODC-By 1.0; no deben redistribuirse sin esas atribuciones.
- No hay datos de idiomas soportados, cuantizaciones ni benchmarks en la información disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria publicada.
- El formato de checkpoint del modelo base está fijado a un commit concreto (`d04e592bb4f6aa9cfee91e2e20afa771667e1d4b`); usar otro revision de Llama-3.1-8B puede invalidar la correspondencia de capas y direcciones.

## Enlaces
- Hugging Face: https://huggingface.co/Kaixiangshu/Llama-3.1-8B-CLB
- Paper (arXiv): https://arxiv.org/abs/2612.09835
- Página del paper en Hugging Face: https://huggingface.co/papers/2612.09835
- Código (GitHub): https://github.com/k-Jayus/CLB
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Checkpoint fijado de Llama-3.1-8B: https://huggingface.co/meta-llama/Llama-3.1-8B/tree/d04e592bb4f6aa9cfee91e2e20afa771667e1d4b
- Dataset: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- FineWeb-Edu data card fijada: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu/blob/87f09149ef4734204d70ed1d046ddc9ca3f2b8f9/README.md
- Licencia Apache 2.0: https://opendatacommons.org/licenses/by/1-0/ y https://www.apache.org/licenses/LICENSE-2.0
- ODC-By 1.0: https://opendatacommons.org/licenses/by/1-0/
- Términos de Common Crawl: https://commoncrawl.org/terms-of-use
