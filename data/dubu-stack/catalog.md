# dubu-stack/catalog

## Resumen

`dubu-stack/catalog` no es un modelo de lenguaje en sentido estricto, sino un repositorio de catálogo publicado por el usuario dubu-stack en Hugging Face bajo la librería `dubu`. Su contenido es una tabla Markdown que enumera 12 repositorios de modelos derivados (con sufijo `-DUBU`), cada uno etiquetado con uno o varios "perfiles" de despliegue expresados en gigabytes (por ejemplo `20gb`, `28gb`, `42gb`, `180gb` o `200gb-2node`).

El catálogo agrupa versiones empaquetadas de modelos de terceros de distintos tamaños, desde aproximadamente 30 000 millones de parámetros (Gemma 4 31B, Muse Glimmer 1.5 30B) hasta configuraciones MoE de gran escala como NemoChonk Flash 422B A24B o DeepSeek V4.1 Flash 1214, además de variantes etiquetadas como "Uncensored". El repositorio sirve como punto de entrada para localizar comandos de instalación, sumas de comprobación y términos de licencia de cada modelo empaquetado.

Es relevante ahora porque centraliza en un único índice la oferta de un formato de distribución propio (`dubu`) orientado a perfiles de memoria predefinidos, lo que facilita seleccionar una variante según el hardware disponible. No obstante, el repositorio no aporta información técnica sobre arquitectura, entrenamiento ni resultados de evaluación de los modelos listados: toda esa información debe consultarse en cada repositorio enlazado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio es un catálogo, no un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se listan perfiles de despliegue en GB: 20gb, 28gb, 42gb, 56gb, 84gb, 180gb, 200gb-2node) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card indica que los términos de licencia están en cada repositorio de modelo) |
| Formato de pesos | no disponible (formato propio de la librería `dubu`, sin detalle en el catálogo) |

## Arquitectura y entrenamiento

El repositorio `dubu-stack/catalog` no contiene pesos ni documentación de arquitectura: es un índice con `library_name: dubu` y las etiquetas `dubu` y `model-catalog`. La model card únicamente presenta una tabla de 12 repositorios con sus perfiles de despliegue asociados.

Los modelos referenciados pertenecen a familias diversas (Gemma, Muse Glimmer, Qwen, NemoChonk, DeepSeek, Hy, Ling), con configuraciones densas y MoE según la nomenclatura de sus nombres (por ejemplo, `35B-A3B` indica 35 000 millones de parámetros totales con 3 000 millones activos; `422B-A24B`, 422 000 millones totales con 24 000 millones activos). No se dispone de datos sobre tokens de entrenamiento, composición de datasets, métodos de alineación (RLHF, DPO) ni innovaciones técnicas de ninguno de ellos en la información proporcionada.

## Capacidades

- El repositorio actúa como catálogo de selección de modelos empaquetados en formato `dubu`.
- Enumera 12 repositorios: Gemma 4 31B, Muse Glimmer 1.5 30B, Qwen4 35B A3B, NemoChonk Nano 95B A7B Preview, NemoChonk Flash 422B A24B Preview, DeepSeek V4.1 Flash 1214, Hy4.1 Flash y Ling-3.3-flash, más cuatro variantes etiquetadas como "Uncensored" (Qwen4 35B A3B, Muse Glimmer 1.5 30B, NemoChonk Nano 95B A7B y DeepSeek V4.1 Flash 1214).
- Asocia a cada modelo uno o varios perfiles de memoria: `20gb`, `28gb`, `42gb`, `56gb`, `84gb`, `180gb` y `200gb-2node`.
- Dirige a cada repositorio para obtener comandos de configuración, sumas de comprobación y licencia.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo en el catálogo.

## Casos de uso

- Selección de modelo según presupuesto de memoria: consultar los perfiles (`20gb`, `42gb`, `84gb`, `200gb-2node`) para elegir la variante que encaje en el hardware disponible antes de descargar pesos.
- Auditoría de licencias: usar la tabla como índice para revisar los términos de licencia de cada repositorio antes de un despliegue comercial.
- Verificación de integridad: localizar en cada repositorio las sumas de comprobación para validar descargas en pipelines de aprovisionamiento.
- Gestión de flotas de inferencia: mapear modelos a nodos con memoria conocida (por ejemplo, perfiles `200gb-2node` para despliegues multi-nodo).
- Comparación de variantes alineadas frente a "Uncensored": el catálogo permite localizar pares equivalentes (Qwen4 35B A3B y su variante Uncensored, Muse Glimmer 1.5 30B y la suya) para evaluar diferencias de comportamiento.
- Documentación interna: emplear la tabla como inventario de referencia en un repositorio de infraestructura de IA.
- Automatización de instalación: parsear la tabla para generar scripts que descarguen y configuren cada repositorio con sus comandos de instalación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El catálogo no describe requisitos de GPU, solo perfiles de memoria en gigabytes por modelo:
  - Gemma 4 31B: 20gb, 28gb.
  - Muse Glimmer 1.5 30B: 20gb, 28gb, 42gb.
  - Qwen4 35B A3B: 20gb, 42gb.
  - NemoChonk Nano 95B A7B Preview: 42gb, 56gb.
  - NemoChonk Flash 422B A24B Preview: 180gb, 200gb-2node.
  - DeepSeek V4.1 Flash 1214: 200gb-2node.
  - Hy4.1 Flash: 84gb.
  - Ling-3.3-flash: 200gb-2node.
  - Variantes Uncensored: Qwen4 35B A3B (20gb, 42gb), Muse Glimmer 1.5 30B (20gb, 28gb, 42gb), NemoChonk Nano 95B A7B (42gb, 56gb), DeepSeek V4.1 Flash 1214 (200gb-2node).
- Modelos con perfil de 20gb: compatibles con GPUs de consumo de gama alta con 24 GB de VRAM (por ejemplo, RTX 4090) si el perfil es el mínimo; no confirmado.
- Perfiles de 180gb y 200gb-2node: requieren despliegue multi-nodo; GPU recomendadas no disponibles.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; la librería indicada es `dubu`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Criterio | dubu-stack/catalog | Repositorio de modelo individual (p. ej. dubu-stack/Qwen4-35B-A3B-DUBU) | Catálogo de modelos estándar (no disponible) |
|---|---|---|---|
| Tipo | Índice de catálogo | Modelo empaquetado | no disponible |
| Parámetros | no disponible | 35B totales / 3B activos (según nombre) | no disponible |
| Contexto | no disponible | no disponible | no disponible |
| Licencia | no disponible | no disponible (consultar en el repo) | no disponible |
| Disponibilidad | Pública en Hugging Face | Pública en Hugging Face | no disponible |

No se dispone de información sobre modelos comparables alternativos en la documentación proporcionada.

## Limitaciones y advertencias

- El repositorio es un índice; no contiene pesos, arquitectura ni documentación técnica de los modelos listados.
- No se especifican licencias en el catálogo: cada repositorio individual debe revisarse antes de cualquier uso comercial.
- Los perfiles de memoria en gigabytes no indican cuantización, precisión ni formato de pesos concretos.
- Los modelos etiquetados como "Uncensored" pueden carecer de salvaguardas de seguridad; deben evaluarse con cautela en producción.
- Los modelos marcados como "Preview" (NemoChonk Nano 95B A7B, NemoChonk Flash 422B A24B) sugieren versiones no finales.
- Las variantes "Flash", "Nano" y "Ling" no tienen detalle técnico en el catálogo; no pueden compararse sin consultar sus repositorios.
- Riesgo de alucinación, sesgos e idiomas soportados: no disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Repositorio del catálogo: https://huggingface.co/dubu-stack/catalog
- Gemma 4 31B: https://huggingface.co/dubu-stack/gemma-4-31b-it-DUBU
- Muse Glimmer 1.5 30B: https://huggingface.co/dubu-stack/Muse-Glimmer-1.5-30B-DUBU
- Qwen4 35B A3B: https://huggingface.co/dubu-stack/Qwen4-35B-A3B-DUBU
- NemoChonk Nano 95B A7B Preview: https://huggingface.co/dubu-stack/NemoChonk-Nano-95B-A7B-Preview-DUBU
- NemoChonk Flash 422B A24B Preview: https://huggingface.co/dubu-stack/NemoChonk-Flash-422B-A24B-Preview-DUBU
- DeepSeek V4.1 Flash 1214: https://huggingface.co/dubu-stack/DeepSeek-V4.1-Flash-1214-DUBU
- Hy4.1 Flash: https://huggingface.co/dubu-stack/Hy4.1-flash-DUBU
- Ling-3.3-flash: https://huggingface.co/dubu-stack/Ling-3.3-flash-DUBU
- Qwen4 35B A3B Uncensored: https://huggingface.co/dubu-stack/Qwen4-35B-A3B-Uncensored-DUBU
- Muse Glimmer 1.5 30B Uncensored: https://huggingface.co/dubu-stack/Muse-Glimmer-1.5-30B-Uncensored-DUBU
- NemoChonk Nano 95B A7B Uncensored: https://huggingface.co/dubu-stack/NemoChonk-Nano-95B-A7B-Uncensored-DUBU
- DeepSeek V4.1 Flash 1214 Uncensored: https://huggingface.co/dubu-stack/DeepSeek-V4.1-Flash-1214-Uncensored-DUBU
