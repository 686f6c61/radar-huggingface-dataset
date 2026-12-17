# jashansinghTT/siglip-so400m-384-qb2-regen

## Resumen

`jashansinghTT/siglip-so400m-384-qb2-regen` es un paquete de despliegue (bundle de `tt-model-manager` v6) que permite ejecutar el modelo de visión-lenguaje SigLIP `google/siglip-so400m-patch14-384` sobre un único chip Tenstorrent Blackhole (QuietBox 2, p300c). No redistribuye pesos: descarga los pesos originales de Google desde una revisión fijada y los convierte en tiempo de carga a BFP8_b. El interés no está en un modelo nuevo, sino en una implementación en C++20 con firmware BRISC/TRISC embebido que prescinde de Python, PyTorch, tt-metal, ttnn y Docker en tiempo de ejecución, y que expone un servidor HTTP propio con endpoints compatibles con la API de OpenAI para embeddings y clasificación zero-shot.

El modelo base, SigLIP so400m-patch14-384, es un codificador de visión y texto con arquitectura transformer de dos torres, parches de 14x14 a resolución 384x384, unos 400 millones de parámetros en la torre de visión y un cabezal de atención por pooling (MAP). Se usa para clasificación zero-shot de imágenes, búsqueda multimodal y generación de embeddings de imagen y texto. La relevancia de esta variante es de infraestructura: demuestra que el modelo puede servirse íntegramente en aceleradores Tenstorrent con un rendimiento medido de 50,4 imágenes/s en batch 16, aunque con una fidelidad numérica inferior en las representaciones por parche.

El paquete está etiquetado como cualificado el 16 de diciembre de 2026 sobre un chip de un QuietBox 2 (p300c), con todas las puertas de precisión superadas y un throughput aproximado del 37 % respecto a la compilación ttnn del mismo modelo en el mismo chip (136 img/s en dispositivo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de dos torres (visión y texto), SigLIP con parches 14x14 y cabezal MAP de attention pooling; inferencia en C++20 con firmware Blackhole BRISC/TRISC sobre 120 núcleos Tensix |
| Parametros totales | no disponible (el modelo base se denomina so400m; no se detalla el recuento exacto en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (atención bidireccional con ventana por imagen o prompt; sin longitud de secuencia numérica publicada) |
| Tipos de cuantizacion | Pesos lineales en BFP8_b (RTN), convertidos en carga desde safetensors de HF; normas, sesgos y tablas de posición en F32/BF16; matmuls BFP8 x BF16 con acumulación FP32 y redondeo a par más cercano en la SFPU |
| Idiomas soportados | no disponible (el tokenizador es SentencePiece Unigram con la canonicalización de SiglipTokenizer) |
| Licencia | Apache-2.0 (pesos del modelo base y motor/firmware) |
| Formato de pesos | safetensors de Hugging Face descargados en tiempo de ejecución y convertidos internamente; bundle de `tt-model-manager` v6 (tamaño del repo: 0.0 GB, sin pesos redistribuidos) |

## Arquitectura y entrenamiento

El modelo base SigLIP so400m-patch14-384 es un transformer de dos torres entrenado con pérdida sigmoide sobre pares imagen-texto, con parches de 14x14 píxeles a 384x384 de resolución y un cabezal de attention pooling (MAP) en la torre de visión. En esta variante, ambas torres se ejecutan sobre los 120 núcleos Tensix de un único chip Blackhole: la atención usa flash attention bidireccional con ventana (una ventana por imagen o prompt) con 16 cabezales en un chip y precisión HiFi3, y las imágenes se colocan a 768 filas de distancia en el dispositivo para que cada tile de 64 filas quede alineado. El cabezal MAP se ejecuta como un bloque número 28, con la query de sondeo como sesgo Q constante. Las matmuls se hacen en BFP8 x BF16 con acumulación FP32 y multicast 2D sobre los 120 núcleos.

El preprocesado es propio: decodificación con stb_image y redimensionado bicúbico antialias equivalente a PIL hasta 384x384, con reescalado y normalización que coinciden con `SiglipImageProcessor` de transformers dentro de dos niveles de 8 bits (98,2 % de valores exactos). El tokenizador es SentencePiece Unigram con la canonicalización del `SiglipTokenizer` lento (263 de 263 cadenas de prueba idénticas a HF). No se documenta en la información disponible un entrenamiento adicional ni ajuste fino sobre el modelo base: el trabajo es de portabilidad e inferencia.

## Capacidades

- Generación de embeddings de imagen y de texto mediante `POST /v1/embeddings` con el formato de OpenAI; la entrada puede ser una cadena, una lista de cadenas o un objeto con imagen en data URL, base64 o URL HTTP(S).
- Clasificación zero-shot de imágenes mediante `POST /v1/classify`, con puntuación sigmoide y logit por etiqueta, etiqueta principal y plantilla configurable (por defecto `"a photo of {}."`).
- Pooling configurable: `pooled` (por defecto), `mean` y `patch`; `cls` devuelve 400 porque SigLIP no tiene token CLS.
- Caché de embeddings de etiquetas: tras el primer uso de un conjunto de etiquetas, etiquetar una imagen cuesta una sola pasada de imagen.
- Batching automático de peticiones concurrentes, hasta 16 imágenes por pasada de dispositivo.
- Invariancia de lote: los lotes de 1, 2, 4, 8 y 16 producen embeddings idénticos bit a bit.
- Servidor HTTP propio con `/health`, `/v1/models`, `/v1/embeddings` y `/v1/classify`; gestión del ciclo de vida con `tt serve`, `tt-model serve` y `tt model stop`.
- Selección de chip mediante `TT_VISIBLE_DEVICES` (por defecto chip 0).
- No se documentan capacidades de generación de texto, razonamiento, código, tool calling, agentes ni visión generativa: el modelo es exclusivamente de representación y clasificación.

## Casos de uso

- Clasificación zero-shot de catálogo: con `/v1/classify` y una lista de etiquetas por producto, el modelo asigna puntuaciones sigmoides sin reentrenamiento; la caché de embeddings de etiquetas hace que clasificar cada imagen nueva cueste una sola pasada de dispositivo, adecuado para volúmenes de decenas de imágenes por segundo.
- Etiquetado automático de activos multimedia: por lotes de hasta 16 imágenes por pasada y 50,4 img/s en dispositivo (43,2 img/s por HTTP con un cliente en batch 16), permite procesar archivos de imagen en pipelines internos sin dependencias de Python ni PyTorch.
- Búsqueda multimodal interna: los embeddings de imagen y texto en el mismo espacio permiten construir un índice vectorial para recuperación imagen-texto o imagen-imagen; la invariancia de lote garantiza que el mismo contenido produzca siempre el mismo vector independientemente del tamaño de lote.
- Moderación y filtrado de contenido visual: clasificación contra etiquetas definidas por política con plantilla configurable, con la ventaja de que el servicio corre en un solo chip sin stack Python, lo que reduce la superficie de dependencias en entornos aislados.
- Despliegue en borde o entornos sin GPU: al ejecutarse sobre un chip Tenstorrent Blackhole con motor C++20 y firmware embebido, encaja en despliegues donde no se quiere arrastrar CUDA, Docker ni PyTorch, con un arranque en frío de unos 10 s con pesos en caché y un RSS del servidor estable en 224 MB.
- Evaluación comparativa de precisión de portabilidad: el paquete incluye verificaciones de PCC frente a HF transformers en fp32 (PCC mínimo 0,99961 en embeddings de visión agrupados y 0,99993 en texto), útil como referencia para validar otras implementaciones en hardware Tenstorrent.
- Análisis de similitud entre imágenes por parches: con `pooling: patch` o `mean` se obtienen representaciones por token de parche (PCC mínimo 0,970 frente a la referencia), útiles para tareas de recuperación local, aunque menos fieles que el pooling agrupado.

## Benchmarks y rendimiento

Precisión medida sobre 16 imágenes COCO y 16 etiquetas ("a photo of a {}.") frente a HF transformers fp32 en CPU:

| Metrica | Valor |
|---|---|
| PCC de embedding agrupado de visión (dispositivo, píxeles de referencia) | mínimo 0,99961; media 0,99977 |
| PCC de embedding agrupado de texto | mínimo 0,99993 |
| Top-1 zero-shot, idéntico a la referencia | 16 de 16 |
| A través de la API (JPEG y resize en C++, luego dispositivo) | PCC agrupado mínimo 0,99953; `/v1/classify` top-1 16 de 16 |
| Último estado oculto por token de parche (`pooling: mean` / `patch`) | PCC mínimo 0,970; media 0,987 |
| Invariancia de lote | lotes 1, 2, 4, 8 y 16 con embeddings idénticos bit a bit |

Rendimiento (imágenes/s; dispositivo = `siglip-check --bench`, incluye preparación en host; HTTP = `/v1/embeddings` con JPEG en base64, incluye decodificación JPEG), con carga media del sistema inferior a 3:

| Lote | 1 | 2 | 4 | 8 | 16 |
|---|---|---|---|---|---|
| Dispositivo | 19,5 | 29,7 | 38,5 | 45,4 | 50,4 |
| HTTP, 1 cliente | 17,0 | - | 33,7 | 40,8 | 43,2 |
| HTTP, 4 clientes | 20,3 | - | 37,2 | 42,8 | 43,6 |

Latencia en dispositivo con lote 1: 51 ms. Texto: 16 prompts en 43 ms. Arranque en frío (carga, conversión de pesos, boot y calentamiento): unos 10 s con pesos en caché. Prueba de resistencia: 121 s de peticiones en lote 8 desde 8 clientes, 5.424 imágenes a 44,8 img/s, sin errores y con RSS del servidor estable en 224 MB. Como referencia, la implementación CPU (HF fp32, 8 hilos en esa máquina) rinde 1,0 img/s. La compilación ttnn del mismo modelo en el mismo chip alcanza 136 img/s en dispositivo, de modo que este motor rinde aproximadamente el 37 % de aquella.

Desglose del tiempo de dispositivo en lote 16: atención 42 % (flash attention alrededor del 26 %, reempaquetado QKV alrededor del 13 %), matmuls del MLP 17 %, proyecciones QKV y de salida 11 %, GELU 11 %, LayerNorm 9 %, sesgo y residual 5 %.

## Requisitos de hardware

- Acelerador: un único chip Tenstorrent Blackhole; cualificado en un chip de un QuietBox 2 (p300c). No se documenta ejecución en GPU NVIDIA, AMD ni CPU.
- VRAM: no disponible; el despliegue es sobre memoria del chip Blackhole, no sobre VRAM de GPU, y no se publica el consumo de memoria del dispositivo.
- GPU recomendadas: no aplica; no se soportan GPU en esta variante.
- Cabe en GPU de consumo: no, requiere hardware Tenstorrent Blackhole.
- Memoria de host: RSS del servidor estable en 224 MB durante la prueba de resistencia.
- Opciones de despliegue: `tt serve jashansinghTT/siglip-so400m-384-qb2-regen` (instala en el primer uso y sirve en el puerto 8000), `tt-model pull ... --with-weights` seguido de `tt-model serve`, y parada con `tt model stop`. El bundle es de `tt-model-manager` v6; no requiere Python, PyTorch, tt-metal, ttnn ni Docker en tiempo de ejecución. Selección de chip con `TT_VISIBLE_DEVICES`.
- Latencia y throughput: 51 ms por imagen en lote 1 en dispositivo; 50,4 img/s en lote 16 en dispositivo; 43,2 img/s por HTTP con un cliente y 43,6 img/s con cuatro clientes en lote 16; 16 prompts de texto en 43 ms; arranque en frío de unos 10 s con pesos en caché.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jashansinghTT/siglip-so400m-384-qb2-regen` (este) | so400m (recuento exacto no disponible) | no disponible | 50,4 img/s en dispositivo (lote 16), PCC mínimo 0,99961 en embeddings agrupados de visión | Apache-2.0 | Bundle de `tt-model-manager` v6; pesos descargados de Google en tiempo de ejecución |
| `google/siglip-so400m-patch14-384` (base) | so400m (recuento exacto no disponible) | no disponible | Referencia fp32 en CPU: 1,0 img/s en la máquina de prueba | Apache-2.0 | Hugging Face, safetensors; pensado para PyTorch/transformers |
| `siglip-metal` (compilación ttnn del mismo modelo) | so400m (recuento exacto no disponible) | no disponible | 136 img/s en dispositivo en el mismo chip | Apache-2.0 (pesos) | Requiere tt-metal/ttnn en tiempo de ejecución |
| Otros modelos de clasificación zero-shot de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación relevante es entre las tres primeras filas: mismo modelo base y misma licencia, con diferencias en el runtime (C++20 autónomo frente a PyTorch o tt-metal) y en el rendimiento (este bundle rinde alrededor del 37 % de la compilación ttnn en el mismo chip). No se dispone de datos de benchmarks de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Fidelidad reducida en representaciones por parche: con `pooling: mean` o `patch`, el PCC frente a la referencia baja a un mínimo de 0,970 y una media de 0,987, frente a más de 0,9996 en el pooling agrupado. No es adecuado para tareas que dependan de estados ocultos por token de parche con alta precisión numérica.
- Rendimiento inferior al stack ttnn: aproximadamente el 37 % del throughput de la compilación ttnn del mismo modelo en el mismo chip (50,4 frente a 136 img/s en dispositivo). El cuello de botella está en la atención (42 % del tiempo en lote 16), en concreto en el softmax de flash attention y el reempaquetado QKV.
- Dependencia de hardware propietario: solo se ha cualificado en un chip de un QuietBox 2 (p300c); no hay evidencia publicada de funcionamiento en otras configuraciones de Blackhole ni en GPU.
- Sin pesos en el repositorio: el repo ocupa 0,0 GB y los pesos se descargan de la revisión fijada de `google/siglip-so400m-patch14-384`; el despliegue requiere acceso a Hugging Face o a una réplica de los safetensors.
- Cobertura de validación limitada: las métricas de precisión se midieron sobre 16 imágenes COCO y 16 etiquetas, y la prueba de resistencia duró 121 s; no se publican evaluaciones a mayor escala ni sobre dominios distintos de COCO.
- Sin token CLS: la opción `pooling: cls` devuelve error 400 por diseño del modelo base.
- Idiomas: no se documenta la cobertura lingüística del tokenizador ni del modelo; la información disponible no permite afirmar soporte multilingüe.
- Sesgos y alucinación: no se documentan sesgos específicos ni tasas de error en la información proporcionada; al ser un modelo de clasificación y embeddings, el riesgo principal es la asignación errónea de etiquetas fuera de la distribución de entrenamiento, no la generación de texto.
- Licencia: Apache-2.0 tanto para los pesos como para el motor y el firmware, lo que permite uso comercial; el bundle no redistribuye los pesos, que se rigen por la licencia de Google.
- Estado de cualificación: el paquete se declara cualificado el 16 de diciembre de 2026 sobre un solo chip; no hay historial de versiones ni soporte comunitario documentado (0 descargas, 0 likes en el momento de la consulta).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jashansinghTT/siglip-so400m-384-qb2-regen
- Modelo base: https://huggingface.co/google/siglip-so400m-patch14-384
- Repositorio de referencia del que se bifurca el motor (regen): https://huggingface.co/moconnor/qwen3.8-27b-qb2-regen
- Código fuente del motor: incluido en el bundle, en `extra_code/siglip_regen/`
