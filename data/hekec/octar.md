# hekec/octar

## Resumen

OctAR es una familia de dos modelos transformer autorregresivos de aproximadamente 60 millones de parámetros desarrollados por el autor independiente hekec, especializados en generación de objetos 3D con color a partir de descripciones textuales. El sistema produce rejillas de vóxeles de 16×16×16 (`OctAR-16`) y 8×8×8 (`OctAR-8`) mediante una representación de octree de grueso a fino, lo que reduce drásticamente la longitud de secuencia frente a una generación densa de la rejilla completa. Ambos modelos incorporan un codificador de texto CLIP-B/32 congelado de 63,2 millones de parámetros.

La relevancia de OctAR reside en su eficiencia: con un tamaño muy reducido y pesos en bf16 de unos 120 MB por modelo, es capaz de generar objetos 3D coloreados en segundos sobre la CPU de un portátil (aproximadamente 5,5 s por objeto en `OctAR-16` y 1,5 s en `OctAR-8`). Esto lo sitúa en un nicho práctico para prototipado rápido, herramientas educativas y demostraciones interactivas, lejos de los grandes modelos generativos 3D que requieren GPUs de datacenter.

El modelo se publica bajo licencia MIT, con pesos en formato safetensors, código de muestreo independiente y un Space interactivo en Hugging Face. La model card reporta resultados de evaluación mediante un juez multimodal (Qwen3-VL-8B-Instruct) sobre 300 muestras, con una precisión del 46,3 % para `OctAR-16` y del 20,3 % para `OctAR-8`, por encima de la referencia pública `VoxelModel-v1` (28,7 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo de 12 capas, `d=640`, GQA 10Q/5KV, con octree de grueso a fino |
| Parametros totales | 60,2M (`OctAR-16`) / 60,0M (`OctAR-8`) + 63,2M del codificador CLIP-B/32 congelado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como valor nominal; longitud media de secuencia de ~584 tokens a 16³ y ~169 tokens a 8³ |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (bf16, ~120 MB por modelo) |
| Resolucion de salida | 16×16×16 (`OctAR-16`) / 8×8×8 (`OctAR-8`), color por vóxel con paleta OKLab de 255 entradas |
| Codificador de texto | CLIP-B/32 congelado (63,2M) |
| Formatos de exportacion | `.vox` (MagicaVoxel), `.obj`, `.png`, `.npz` |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

OctAR emplea una representación de octree de grueso a fino para evitar predecir el vacío de la rejilla densa. En una primera etapa genera 64 máscaras gruesas L1 que forman la silueta 8³; en `OctAR-16` cada vóxel 8³ ocupado se subdivide en una máscara hija 2×2×2 a 16³, y finalmente se colorea únicamente los vóxeles rellenos. Esta estrategia reduce la longitud media de secuencia de 4.096 celdas a aproximadamente 584 tokens a 16³ y 169 a 8³. El color se modela con una paleta OKLab de 255 entradas y embeddings sembrados en OKLab; como la geometría termina antes de empezar el color, se aplican escalas CFG independientes para forma y color (`cfg_geo=4.5`, `cfg_col=2.2` por defecto en `OctAR-16`).

La codificación posicional es un RoPE axial 3D aplicado sobre las coordenadas del vóxel objetivo (query) y del vóxel ya colocado (key), dejando un 25 % de las dimensiones de cabeza sin rotar para los tokens de texto de CLIP. El entrenamiento utiliza el optimizador Muon junto con AdamW, Kimi Block Attention Residuals, Qwen Gated Attention, Value Residual Learning, QK-RMSNorm, SwiGLU y un schedule Warmup-Stable-Decay. Los datos proceden de Cap3D depurado: 534.443 objetos tras filtrar mallas rotas, motas y bloques sólidos, ponderados por las puntuaciones de calidad de Objaverse++, con aumento de datos de 8× en yaw y espejo y recorte aleatorio de leyendas para aproximarse a prompts cortos. `OctAR-16` se entrenó 29.500 pasos (~7,1 épocas) en una RTX 5000 Ada; `OctAR-8`, 35.000 pasos (~8,4 épocas) en una RTX A4500.

## Capacidades

- Generación de objetos 3D con color por vóxel a partir de texto en inglés, en resoluciones 16³ y 8³.
- Representación de octree de grueso a fino con subdivisión adaptativa y coloreado selectivo de vóxeles ocupados.
- Salida en múltiples formatos: `.vox` para MagicaVoxel, `.obj` con colores por vértice, render isométrico `.png` y arrays `.npz` (`occupancy` booleano y `rgb` uint8, indexados `[z, y, x]` con `y` hacia arriba).
- Muestreo con guiado libre de clasificador (CFG) independiente para geometría y color.
- Estrategia best-of-8 con simetría por defecto en `OctAR-8` (`cfg_geo=5.5`, `cfg_col=2.5`).
- Inferencia en CPU de portátil y en GPU CUDA; en Apple Silicon usa CPU bf16 por defecto para evitar la sobrecarga de MPS.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; no es un modelo de lenguaje general.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Prototipado rápido de assets 3D: un diseñador escribe "a red sports car" o "a wooden chair" y obtiene en segundos un `.vox` importable en MagicaVoxel o un `.obj` para Blender, útil para bloques y maquetas de baja resolución.
- Demostraciones interactivas y educativas: el Space de Hugging Face y el visor 3D permiten mostrar generación texto-a-3D en tiempo real sin GPU, con latencias de 1,5 a 5,5 s por objeto en CPU.
- Generación de bloques para juegos voxel: la salida `.npz` con ocupación y color por vóxel se integra directamente en motores tipo Minecraft o en pipelines de contenido procedural.
- Herramientas de accesibilidad para creación 3D: usuarios sin experiencia en modelado pueden describir objetos y obtener mallas coloreadas para iterar sobre ellas.
- Investigación en generación 3D eficiente: el código independiente (`octar_model.py`, `sample.py`) y las ablaciones documentadas sirven como base reproducible para estudiar octrees, RoPE axial 3D y CFG separado por modalidad.
- Generación de datasets sintéticos de baja resolución: los objetos canónicos y limpios que produce el modelo pueden usarse para preentrenar o aumentar clasificadores 3D o pipelines de reconstrucción.
- Integración en flujos de previsualización: dado su reducido peso (~120 MB) y su ejecución en CPU, puede desplegarse como servicio ligero de previsualización 3D en entornos con recursos limitados.

## Benchmarks y rendimiento

Evaluación con juez ciego Qwen3-VL-8B-Instruct sobre 300 muestras (50 categorías, 3 estilos de prompt, 2 semillas), con render isométrico de dos caras:

| Modelo | Parametros | Precision (300) | Relleno medio |
|---|---:|---:|---:|
| `OctAR-16` (16³ con color) | 60,2M | 46,3 % | 11,7 % |
| `OctAR-8` (8³ con color) | 60,0M | 20,3 % | 23,3 % |
| `bench-labs/VoxelModel-v1` (32³ sin color) | ~40M | 28,7 % | 4,5 % |
| Referencia real Cap3D 16³ | - | 35,7 % | 10,1 % |
| Referencia real Cap3D 8³ | - | 13,7 % | 20,3 % |

Nota: `VoxelModel-v1` genera 32³ sin color, mientras que OctAR genera menor resolución con color por vóxel; los objetos reales de Cap3D incluyen escaneos parciales y orientaciones no alineadas, mientras que OctAR produce formas canónicas más limpias.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los pesos en bf16 ocupan ~120 MB por modelo más ~63,2M parámetros del CLIP congelado, por lo que cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU CUDA moderna; el entrenamiento se realizó en RTX 5000 Ada y RTX A4500. Para inferencia basta una GTX 1650, RTX 3060 o superior.
- Cabe en GPU consumer: sí, en todas las gamas actuales; también funciona en CPU.
- Opciones de despliegue: el repositorio incluye `sample.py` (CLI y API Python) y `octar_model.py` con sampler por lotes y KV-cache; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Latencia estimada: ~5,5 s por objeto en CPU de portátil para `OctAR-16` y ~1,5 s para `OctAR-8`; en GPU CUDA la latencia es menor, aunque no se publica una cifra concreta.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Color | Precision (300) | Licencia | Disponibilidad |
|---|---:|---|---|---:|---|---|
| `OctAR-16` | 60,2M | 16³ | Sí (OKLab 255) | 46,3 % | MIT | Hugging Face, GitHub, Space |
| `OctAR-8` | 60,0M | 8³ | Sí (OKLab 255) | 20,3 % | MIT | Hugging Face, GitHub, Space |
| `bench-labs/VoxelModel-v1` | ~40M | 32³ | No | 28,7 % | no disponible | Hugging Face (público) |
| Referencia real Cap3D 16³ | - | 16³ | no disponible | 35,7 % | - | Dataset de referencia |

OctAR-16 supera en precisión de categoría a `VoxelModel-v1` pese a generar menor resolución, a costa de incorporar color por vóxel y de un relleno medio mayor (11,7 % frente a 4,5 %). No se dispone de comparación con otros modelos texto-a-3D de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Objetos con detalles de un solo vóxel o siluetas orgánicas pequeñas fallan a 16³ y 8³: bicicletas, gatos, peces, teteras y paraguas obtienen 0 de 6 muestras correctas en `OctAR-16`; los objetos reales de Cap3D reducidos a 16³ fallan en las mismas formas.
- La resolución máxima es 16³, insuficiente para geometrías finas, superficies curvas suaves o detalles internos.
- Solo admite prompts en inglés; no se documenta soporte multilingüe.
- Riesgo de alucinación geométrica: el modelo puede generar formas plausibles pero incorrectas para categorías poco representadas o prompts ambiguos.
- Sesgos de datos: entrenado sobre Cap3D/Objaverse++, con posibles sesgos de distribución hacia objetos comunes y orientaciones canónicas; los objetos generados son más limpios que los escaneos reales, lo que puede inflar la evaluación frente a datos reales.
- Licencia MIT: permite uso comercial y modificación, pero el codificador CLIP-B/32 congelado conserva su propia licencia, que debe verificarse por separado.
- En producción, la salida `.obj` incluye caras visibles con colores por vértice, no una malla cerrada watertight; puede requerir post-procesado para impresión 3D o simulación.
- No es un modelo de lenguaje: no debe emplearse para generación de texto, código, razonamiento ni tareas de agente.

## Enlaces

- Hugging Face: https://huggingface.co/hekec/octar
- Space interactivo: https://huggingface.co/spaces/hekec/octar
- Write-up y visor 3D: https://hekecc.com/projects/octar
- Código en GitHub: https://github.com/1234igor/octar
- Dataset Cap3D: https://huggingface.co/datasets/tiange/Cap3D
- Paper Muon: https://arxiv.org/abs/2502.16982
- Paper Kimi Block Attention Residuals: https://arxiv.org/abs/2603.15031
- Paper Qwen Gated Attention: https://arxiv.org/abs/2505.06708
- Paper Value Residual Learning: https://arxiv.org/abs/2410.17897
