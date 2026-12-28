# chanind-goodfire/bsf-llama-3.1-8b

## Resumen
`chanind-goodfire/bsf-llama-3.1-8b` no es un modelo generativo, sino una colección de block-sparse featurizers (BSF), es decir, sparse autoencoders con estructura de bloques entrenados sobre el residual stream de `meta-llama/Llama-3.1-8B` para tareas de interpretabilidad mecanística. Los publica el usuario `chanind-goodfire` en Hugging Face, con la librería `saelens` y compatibilidad desde la versión 6.61.0 de SAELens.

El recurso resuelve el problema de extraer representaciones dispersas y estructuradas (bloques de latentes activados conjuntamente) en puntos intermedios del transformer de Llama 3.1 8B: capas 2, 8, 16 y 23, en los hook points `hook_resid_post`. Cada variante se parametriza por número de bloques (16 384, 32 768 o 65 536), tamaño de bloque (4, 8 o 12 latentes) y nivel de dispersión (L0 de 8 o 32 bloques), lo que da un espacio de búsqueda amplio para estudios de features y circuitos.

Es relevante ahora porque la interpretabilidad de modelos abiertos de 8B parámetros se ha convertido en una línea activa de investigación, y disponer de 40 configuraciones BSF preentrenadas con métricas de reconstrucción (FVU, dCE, bloques muertos e inertes) publicadas permite comparar directamente el compromiso entre dispersión, tamaño de bloque y fidelidad de reconstrucción sin reentrenar desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block-sparse featurizer (sparse autoencoder con estructura de bloques) |
| Parametros totales | No disponible como cifra; el repo ocupa 429,6 GB y alberga 40 configuraciones distintas |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base Llama 3.1 8B tiene 128 000 tokens, pero la ficha no lo documenta) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (el campo de licencia no figura en los metadatos; el modelo base Llama 3.1 8B tiene licencia Llama 3.1 Community) |
| Formato de pesos | Pesos compatibles con `sae_lens` (formato interno de SAELens; el detector no reporta safetensors/GGUF) |

## Arquitectura y entrenamiento
Cada BSF es un sparse autoencoder con activaciones agrupadas en bloques de tamaño 4, 8 o 12 latentes, entrenado sobre activaciones del residual stream en `blocks.{2,8,16,23}.hook_resid_post` de Llama 3.1 8B. La nomenclatura de cada carpeta indica la capa, el número de bloques totales (`blocks_16k`, `blocks_32k`, `blocks_65k`), el tamaño de bloque (`size_4`, `size_8`, `size_12`) y el número esperado de bloques activos por token (`l0_8`, `l0_32`). El número de latentes totales es el producto de bloques por tamaño de bloque, de 65 536 hasta 393 216 latentes.

La model card publica métricas de reconstrucción y salud de features por configuración: FVU (fracción de varianza no explicada), dCE (cambio en cross-entropy en nats) y recuento de bloques muertos e inertes. Por ejemplo, `layer_2/blocks_16k_size_4/l0_8` alcanza FVU 0,212 y dCE 0,089 nats con 13 bloques muertos y 28 inertes, mientras que `layer_2/blocks_32k_size_12/l0_32` llega a FVU 0,101 y dCE 0,024 nats con 65 bloques muertos y 102 inertes. En capas más profundas la salud empeora: `layer_16/blocks_65k_size_4/l0_8` registra 12 524 bloques muertos y 13 846 inertes. No se documentan detalles del dataset de entrenamiento, el número de tokens vistos ni el esquema de entrenamiento (sin evidencia de RLHF/DPO, que no aplica a este tipo de artefacto).

## Capacidades
- Extracción de features interpretables en el residual stream de Llama 3.1 8B en cuatro capas (2, 8, 16 y 23).
- Activaciones dispersas a nivel de bloque: se activan bloques completos de 4, 8 o 12 latentes por token, con L0 medido entre 7,97 y 32,10 bloques.
- Reconstrucción de la activación del transformer con FVU tan bajo como 0,101 y dCE tan bajo como 0,024 nats en las configuraciones más grandes de la capa 2.
- Soporte nativo en `sae_lens` mediante `SAE.from_pretrained("chanind-goodfire/bsf-llama-3.1-8b", "<carpeta>")`, requiriendo SAELens 6.61.0 o superior.
- Diagnóstico de salud de features integrado (recuentos de bloques muertos e inertes por configuración).
- No es un modelo de generación de texto: no ofrece tool calling, agentes, visión, audio ni capacidades multilingües propias.

## Casos de uso
- Análisis de features en capa temprana: usar `layer_2/blocks_32k_size_12/l0_32` (FVU 0,101, dCE 0,024) como diccionario de alta fidelidad para estudiar cómo se codifican los tokens en las primeras capas del transformer.
- Monitorización de alucinaciones y comportamientos indeseados: los BSF de capa 23, cerca de la salida, permiten anotar activaciones con features interpretables y correlacionarlas con respuestas incorrectas en tareas de evaluación.
- Estudio de circuitos y atribución: con L0 de solo 8 o 32 bloques por token, el trazado de features entre capas es computacionalmente más barato que con SAEs de neuronas independientes, lo que facilita construir grafos de atribución.
- Comparación metodológica de sparse autoencoders: las 40 configuraciones permiten medir el efecto del tamaño de bloque (4 vs 8 vs 12) y del número de bloques (16k vs 32k vs 65k) sobre FVU, dCE y mortalidad de features bajo un mismo pipeline de entrenamiento.
- Detección de features muertas e inertes como control de calidad: los recuentos publicados (desde 3 hasta 12 524 bloques muertos) sirven para fijar umbrales de aceptación en la formación de nuevos SAE/BSF en proyectos de interpretabilidad.
- Ingeniería de steering en steering vector studies: al disponer de features agrupadas en bloques de 4 a 12 latentes, resulta viable intervenir bloques concretos y medir el efecto en la salida de Llama 3.1 8B sin afectar a latentes aislados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Las únicas métricas publicadas son de reconstrucción del propio sparse autoencoder, recogidas en la tabla siguiente (extracto representativo de capas 2 y 16):

| Configuracion | Capa | Bloques | Tam. bloque | Latentes | L0 bloques | L0 latentes | FVU | dCE (nats) | Muertos | Inertes |
|---|---|---|---|---|---|---|---|---|---|---|
| `layer_2/blocks_16k_size_4/l0_8` | 2 | 16 384 | 4 | 65 536 | 7,98 | 31,9 | 0,212 | 0,089 | 13 | 28 |
| `layer_2/blocks_32k_size_12/l0_32` | 2 | 32 768 | 12 | 393 216 | 31,96 | 383,5 | 0,101 | 0,024 | 65 | 102 |
| `layer_8/blocks_32k_size_12/l0_32` | 8 | 32 768 | 12 | 393 216 | 31,98 | 383,7 | 0,216 | 0,037 | 16 | 35 |
| `layer_16/blocks_32k_size_12/l0_32` | 16 | 32 768 | 12 | 393 216 | 32,04 | 384,5 | 0,168 | 0,059 | 752 | 885 |
| `layer_16/blocks_65k_size_4/l0_8` | 16 | 65 536 | 4 | 262 144 | 8,02 | 32,1 | 0,328 | 0,312 | 12 524 | 13 846 |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la ficha; depende de la configuración seleccionada. El repositorio completo ocupa 429,6 GB, por lo que no es viable cargarlo entero en una GPU consumer.
- Los diccionarios mayores (393 216 latentes, por ejemplo `blocks_32k_size_12`) requieren mucha más memoria que los de 65 536 latentes (`blocks_16k_size_4`); se recomienda descargar y cargar una única variante con `SAE.from_pretrained(ruta_repo, "carpeta")`.
- GPU recomendadas: no especificadas por el autor. La carga de una única variante grande con el modelo base Llama 3.1 8B en paralelo exige GPUs de datacenter (A100/H100) para trabajo fluido; las variantes pequeñas pueden razonablemente ejecutarse en RTX 4090 o A6000.
- Cabeza en GPU consumer: no confirmado por el autor; probablemente sí para configuraciones `blocks_16k_size_4` analizando activaciones por lotes pequeños.
- Opciones de despliegue: no es un modelo de inferencia de texto; el pipeline estándar es `sae_lens` (>= 6.61.0) junto con `HuggingFaceTB/SmolLM`-style hooks sobre Llama 3.1 8B. vLLM, llama.cpp, Ollama o TGI no aplican.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Tipo | Configuraciones | Métricas publicadas | Licencia | Disponible en HF |
|---|---|---|---|---|---|---|
| `chanind-goodfire/bsf-llama-3.1-8b` | Llama 3.1 8B | BSF (SAE con bloques) | 40 | FVU, dCE, muertos, inertes | No disponible | Sí |
| SAEs de Llama 3.1 8B en `sae_lens` / Goodfire | Llama 3.1 8B | SAE estándar | No disponible | Varía por release | Varía | Sí |
| Matryoshka SAEs (publicaciones de Bricken et al.) | Varios | SAE anidado | No disponible | FVU, dCE | Varía | Parcial |

No se dispone de cifras detalladas de los modelos alternativos en la información proporcionada para una comparación numérica rigurosa; la ventaja documentada de esta colección es la estructura en bloques y el conjunto amplio de configuraciones con métricas homogéneas.

## Limitaciones y advertencias
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes; usarlo como sustituto de Llama 3.1 8B sería un error de categoría.
- Licencia no declarada en los metadatos; el modelo base (`meta-llama/Llama-3.1-8B`) tiene licencia Llama 3.1 Community, con restricciones de uso comercial, por lo que conviene aclarar la licencia antes de un uso productivo.
- Salud de features muy variable: en capas 16 y 23 hay configuraciones con miles de bloques muertos e inertes (hasta 12 524 y 13 846 en `layer_16/blocks_65k_size_4/l0_8`), lo que limita su utilidad interpretativa.
- La mortalidad de features crece con el tamaño del diccionario (32k, 65k), por lo que configuraciones más grandes no implican necesariamente mejor calidad interpretativa.
- No se documentan sesgos, composición del dataset de entrenamiento ni cobertura idiomática; estas propiedades heredan del modelo base y no han sido caracterizadas por el autor.
- Requiere SAELens 6.61.0 o superior; versiones anteriores no cargarán las carpetas correctamente.
- Riesgo de alucinación: no aplica al BSF en sí, pero cualquier downstream que use las features reconstruidas para analizar respuestas de Llama 3.1 8B hereda las alucinaciones del modelo base.

## Enlaces
- Hugging Face: https://huggingface.co/chanind-goodfire/bsf-llama-3.1-8b
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Librería SAELens (requerida, >= 6.61.0): no disponible el enlace en la información proporcionada
- Paper de block-sparse featurizers / BSF: no disponible el enlace en la información proporcionada
- Repositorio de código del autor: no disponible el enlace en la información proporcionada
