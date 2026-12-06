# hekec/octar

## Resumen

OctAR es una familia de dos modelos generativos de texto a vóxeles desarrollada por el autor independiente hekec. Concretamente, `octar16` y `octar8` generan objetos 3D coloreados a resoluciones de 16×16×16 y 8×8×8 respectivamente, representados como octrees de grueso a fino. Cada modelo tiene aproximadamente 60 millones de parametros y se apoya en un codificador de texto CLIP-B/32 congelado de 63,2 millones de parametros. El objetivo es ofrecer generacion de activos 3D volumetricos de forma rapida y ligera, ejecutable en segundos sobre la CPU de un portatil.

La relevancia de OctAR reside en su enfoque de eficiencia: en lugar de predecir una rejilla densa de vóxeles, explota la sparsidad del espacio 3D prediciendo primero una mascara de ocupacion gruesa de 8³ y subdividiendo solo las celdas ocupadas hasta 16³, reduciendo la longitud media de secuencia de 4096 celdas a unos 584 tokens. Ademas, incorpora color por vóxel mediante una paleta de 255 entradas en espacio OKLab y utiliza guiado sin clasificador (CFG) separado para geometria y color.

El modelo se distribuye bajo licencia MIT, con pesos en formato safetensors en bf16 (unos 120 MB por variante), y esta entrenado exclusivamente con datos del dataset Cap3D filtrado. Su publico objetivo son desarrolladores e investigadores que necesitan prototipado rapido de generacion 3D en entornos con recursos limitados, sin depender de GPU de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo de 12 capas (`d=640`, GQA 10Q/5KV) sobre secuencias de octree |
| Parametros totales | 60,2M (`octar16`) / 60,0M (`octar8`) + 63,2M congelados de CLIP-B/32 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (secuencias de octree de longitud variable, ~584 tokens medios a 16³ y ~169 a 8³) |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (bf16, ~120 MB por variante) |

## Arquitectura y entrenamiento

OctAR emplea un transformer autoregresivo de 12 capas con dimension oculta de 640 y atencion con query grouping (GQA) de 10 cabezas de query y 5 de clave/valor. La innovacion central es la representacion en octree de grueso a fino: el modelo predice 64 mascaras de ocupacion de 8³, subdivide unicamente las celdas ocupadas hasta 16³ (`octar16`) y despues colorea solo los vóxeles rellenos, todo ello sin autoencoder. El color se modela con una paleta de 255 entradas en OKLab y embeddings sembrados en OKLab. Como las secuencias de octree varian en longitud, la atencion usa RoPE axial 3D sobre las coordenadas de vóxel objetivo/observado, dejando un 25% de las dimensiones sin rotar para los tokens de texto de CLIP. La geometria termina antes de que empiece el color, lo que permite usar escalas CFG separadas (`cfg_geo=4.5`, `cfg_col=2.2`).

El entrenamiento se realizo sobre 534.443 objetos del dataset Cap3D tras filtrar mallas defectuosas (negras, motas, losas solidas), ponderados por las puntuaciones de calidad de Objaverse++ y con aumento de 8x en rotacion y espejo, ademas de un 20% de acortamiento de subtitulos. `octar16` se entreno durante 29.500 pasos (~7,1 epocas) en una RTX 5000 Ada, y `octar8` durante 35.000 pasos (~8,4 epocas) en una RTX A4500. Se usaron el optimizador Muon con escalado RMS combinado con AdamW, Kimi Block Attention Residuals, Qwen Gated Attention, Value Residual Learning, QK-RMSNorm, SwiGLU y un schedule Warmup-Stable-Decay.

## Capacidades

- Generacion de objetos 3D volumetricos coloreados a partir de descripciones de texto en ingles.
- Salida en multiples formatos: `.vox` (MagicaVoxel con paleta OKLab de 255 colores), `.obj` (caras de cubo visibles con color por vertice), `.png` (render isometrico de dos caras) y `.npz` (ocupacion booleana y RGB uint8 indexados `[z, y, x]`).
- Generacion de grueso a fino en tres etapas: ocupacion 8³, subdivision a 16³ y coloreado.
- Soporte de muestreo con guiado sin clasificador separado para geometria y color.
- Reordenamiento por simetria (`best_of=8`) disponible, especialmente util en `octar8`.
- Ejecucion en CPU de portatil: ~5,5 s/objeto en `octar16` y ~1,5 s/objeto en `octar8`.
- Uso de CUDA cuando esta disponible y CPU bf16 por defecto en macOS para evitar la sobrecarga de MPS.
- Capacidades multilingues: solo ingles.
- No soporta tool calling, function calling ni razonamiento multi-paso; no es un modelo de lenguaje general.

## Casos de uso

- Prototipado rapido de activos 3D para videojuegos indie: el modelo genera en segundos mallas volumetricas coloreadas exportables a `.vox` y `.obj`, ideales para bloques de construccion o decoracion en etapas tempranas de diseno.
- Generacion de assets para entornos voxel estilo Minecraft: la salida `.vox` con paleta OKLab se integra directamente en editores como MagicaVoxel, permitiendo iterar sobre descripciones de texto sin modelado manual.
- Docencia y demostraciones de IA generativa 3D: al ejecutarse en CPU de portatil en ~1,5-5,5 s por objeto, permite mostrar el pipeline completo de texto a 3D en aulas sin GPU.
- Generacion de mobiliario y objetos cotidianos para previsualizacion arquitectonica: `octar16` obtiene un 49,5% de acierto en categorias voluminosas, adecuado para sillas, mesas y vehiculos en maquetas rapidas.
- Aumento de datos 3D sinteticos: la API de Python (`load`, `generate`) permite generar lotes de objetos coloreados con semilla controlada para entrenar o evaluar otros modelos de vision 3D.
- Benchmarking de pipelines text-to-3D: su tamano reducido (60M parametros) y su evaluacion publica con 50 categorias lo convierten en una linea base ligera para comparar metodos de generacion volumetrica.
- Creacion de iconos y sprites 3D para interfaces: el render isometrico `.png` de dos caras sirve directamente como ilustracion para documentacion o tiendas de aplicaciones.

## Benchmarks y rendimiento

La evaluacion clasifica ciegamente renders isometricos en 50 categorias usando Qwen3-VL-8B-Instruct (4-bit, MLX), con 300 muestras por ejecucion (50 categorias x 3 estilos de prompt x 2 semillas; el azar es del 2% y el error estandar de ~2,9 puntos).

| Modelo y modo | Parametros | Las 50 | 14 finas | 36 voluminosas | Relleno medio |
|---|---:|---:|---:|---:|---:|
| `octar16` (una pasada, por defecto) | 60,2M | 46,3% | 38,1% | 49,5% | 11,7% |
| `octar16` (best-of-8 simetria) | 60,2M | 44,7% | 39,3% | 46,8% | 12,0% |
| `octar8` (best-of-8 simetria, por defecto) | 60,0M | 21,0% | 21,4% | 20,8% | 26,1% |
| `octar8` (una pasada) | 60,0M | 20,3% | 15,5% | 22,2% | 23,3% |
| `bench-labs/VoxelModel-v1` (publico, 32³ sin color) | ~40M | 28,7% | 27,4% | 29,2% | 4,5% |
| Referencia real Cap3D 16³ | - | 35,7% | 27,4% | 38,9% | 10,1% |
| Referencia real Cap3D 8³ | - | 13,7% | 6,0% | 16,7% | 20,3% |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los pesos en bf16 ocupan ~120 MB por variante mas ~63,2M parametros de CLIP-B/32 congelado. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte CUDA; el autor entreno en RTX 5000 Ada y RTX A4500, pero la inferencia funciona en GPUs mucho menores.
- Cabe en GPU consumer: si, en cualquier RTX o equivalente; tambien funciona en CPU.
- Opciones de despliegue: script `sample.py` incluido en el repositorio, API de Python (`load`, `generate`), PyTorch, Transformers, safetensors, huggingface_hub. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~5,5 s/objeto en CPU de portatil para `octar16` y ~1,5 s/objeto para `octar8`. No se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Color | Licencia | Contexto | Rendimiento (50 categorias) |
|---|---|---|---|---|---|---|
| `octar16` | 60,2M | 16³ | Si (OKLab) | MIT | No disponible | 46,3% |
| `octar8` | 60,0M | 8³ | Si (OKLab) | MIT | No disponible | 21,0% |
| `bench-labs/VoxelModel-v1` | ~40M | 32³ | No | No disponible | No disponible | 28,7% |
| Referencia real Cap3D 16³ | - | 16³ | Si | - | - | 35,7% |

`octar16` supera a `VoxelModel-v1` en precision de categoria (46,3% frente a 28,7%) pese a su menor resolucion, aunque este ultimo genera rejillas mas finas (32³) sin color. Frente a la referencia de objetos reales Cap3D a 16³, `octar16` mejora el acierto global (46,3% frente a 35,7%), aunque la comparacion es orientativa porque los objetos reales incluyen escaneos parciales y angulos atipicos.

## Limitaciones y advertencias

- Detalles finos de un solo vóxel y formas organicas pequenas siguen siendo dificiles a 16³ y 8³: bicicletas, gatos, peces, teteras y paraguas obtienen 0/6 en `octar16`.
- El reordenamiento por simetria (`best_of=8`) mejora `octar8` (+0,7 puntos globales, +5,9 en formas finas) pero perjudica a `octar16` (-1,6 puntos) porque ya es naturalmente simetrico (~90%).
- Solo admite prompts en ingles.
- Resolucion maxima de 16³, insuficiente para activos 3D de produccion que requieran detalle.
- Riesgo de alucinacion en la forma generada: el modelo puede producir objetos plausibles pero incorrectos para categorias ambiguas o poco representadas.
- Sesgos derivados del dataset Cap3D y Objaverse++, que puede sobrerrepresentar ciertas categorias y estilos.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre la originalidad o derechos de los objetos generados.
- No es un modelo de lenguaje: no soporta razonamiento, codigo, matematicas ni tool calling.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/hekec/octar
- Write-up e visor 3D interactivo: https://hekecc.com/projects/octar
- Codigo: https://github.com/1234igor/octar
- Paper Muon: https://arxiv.org/abs/2502.16982
- Paper Kimi Block Attention Residuals: https://arxiv.org/abs/2603.15031
- Paper Qwen Gated Attention: https://arxiv.org/abs/2505.06708
- Paper Value Residual Learning: https://arxiv.org/abs/2410.17897
- Dataset Cap3D: https://huggingface.co/datasets/tiange/Cap3D
