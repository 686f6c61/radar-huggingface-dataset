# KevinXu02/four-depth-heads

## Resumen

Four Depth Heads es un conjunto de tres cabezales de estimación de profundidad desarrollados por el usuario KevinXu02 sobre backbones congelados de terceros (VGGT-Omega, LoopMap y Depth Pro 2 H+). Su función concreta es resolver la ambigüedad en los bordes de los objetos: cuando un píxel cae en la transición entre un objeto y su fondo, el modelo predice cuatro posibles profundidades y selecciona una superficie por píxel, registrando además las probabilidades de cada componente.

La relevancia del proyecto es de tipo experimental: no es un modelo de propósito general, sino un añadido quirúrgico de 664.000 parámetros FP32 que se acopla a un backbone congelado sin alterar sus predicciones de cámara. Sobre 27 escenas de ScanNet++ v2, el porcentaje de píxeles de borde situados en la zona intermedia de un salto de profundidad baja del 22,00 % al 9,44 % en VGGT-Omega, del 8,00 % al 3,24 % en LoopMap y del 16,13 % al 13,38 % en Depth Pro 2 H+.

El proyecto está orientado a investigación, con licencias por componente (FAIR no comercial y Apple Machine Learning Research Model License) y un enfoque claro en reconstrucción 3D y estimación de profundidad monocular a partir de múltiples vistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezal de predicción de profundidad (mezcla de cuatro componentes) sobre backbone transformer congelado (VGGT-Omega, LoopMap o Depth Pro 2 H+) |
| Parametros totales | 664.000 parámetros entrenados FP32 por archivo de cabezal; el backbone se obtiene por separado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos de los cabezales se publican en FP32) |
| Idiomas soportados | Inglés (campo `language: en`; entrada esencialmente visual) |
| Licencia | `other` / `research-only-per-component` (detallada por componente en NOTICES.md) |
| Formato de pesos | `safetensors` (archivos `omega.safetensors`, `loopmap.safetensors`, `dp2.safetensors`) |

## Arquitectura y entrenamiento

Cada cabezal es un módulo ligero que se acopla a la salida de un backbone visual congelado. El módulo predice cuatro valores de profundidad por píxel y una probabilidad por componente; la inferencia selecciona una superficie y devuelve tanto `depth` (estimación seleccionada) como `raw_depth` (referencia del backbone). El modelo base declarado combina `facebook/VGGT-Omega`, `facebook/loopmap` y `apple/DepthPro2`, y la envoltura nativa preserva las salidas de cámara y la confianza original de VGGT-Omega.

El entrenamiento emplea destilación: el profesor recibe RGB nítido y el estudiante una mezcla de entradas nítidas, degradadas 2× y 4×. La función objetivo combina verdad de referencia alineada y una distribución MDA (`sy000/MDA`), más pérdidas de gradiente y de normales de superficie en regiones suaves. En la etapa final de Depth Pro 2 se duplica el peso de los píxeles de borde. Los pasos de entrenamiento seleccionados son 6.048 (omega), 11.520 (loopmap) y 7.000 (dp2). La inferencia no requiere profesor ni verdad de referencia.

## Capacidades

- Estimación de profundidad por píxel con cuatro componentes de profundidad y probabilidad por componente, pensada para resolver transiciones en bordes de objetos.
- Reconstrucción 3D y predicción de cámara heredadas del backbone congelado (VGGT-Omega y LoopMap).
- Preservación estructural: el wrapper nativo devuelve las tensoras de confianza y cámara originales del backbone.
- Entrada multítesis en VGGT-Omega y LoopMap (16 vistas en la evaluación publicada) y una sola imagen en Depth Pro 2 con la rejilla centrada 2×.
- Robustez ante entradas degradadas (entrenamiento con degradaciones 2× y 4×).
- Mapa de confianza por píxel disponible únicamente en el camino de VGGT-Omega; LoopMap y Depth Pro 2 no exponen un mapa de confianza entrenado en su interfaz original.
- Sin capacidades de texto, generación lingüística, tool calling, agentes, visión semántica ni audio.

## Casos de uso

- Reconstrucción 3D de interiores con bordes limpios: usar LoopMap con el cabezal `loopmap.safetensors` para escenas multítesis donde los objetos aparecen contra paredes, reduciendo los píxeles de borde con profundidad intermedia del 8,00 % al 3,24 %.
- Segmentación asistida por profundidad: obtener una frontera objeto-fondo más definida antes de aplicar un modelo de segmentación, útil en pipelines de etiquetado de interiores.
- Filtrado por confianza en VGGT-Omega: ordenar las predicciones refinadas por la confianza original para quedarse con el top 80 %, lo que reduce el error relativo medio del 4,35 % al 3,69 % en la evaluación publicada.
- Investigación en destilación de estimadores de profundidad: el código de entrenamiento (TRAINING.md) permite reproducir la mezcla de degradaciones 2×/4× y las pérdidas de gradiente y normales sobre regiones suaves.
- Evaluación comparativa de backbones: el mismo conjunto de cabezales, con formas idénticas y bases de características distintas, sirve para comparar VGGT-Omega, LoopMap y Depth Pro 2 H+ bajo un protocolo común.
- Prototipado de reconstrucción monocular con Depth Pro 2: añadir `dp2.safetensors` sobre la rejilla nativa 2× con un coste de latencia medido de 19,96 ms frente a 18,63 ms sin cabezal en RTX PRO 6000 Blackwell.
- Análisis de métricas de borde en datasets propios: ejecutar el recetario sobre imágenes propias y medir la fracción de píxeles de borde en la zona intermedia del salto de profundidad.

## Benchmarks y rendimiento

Porcentaje de píxeles de borde evaluados que caen en el 60 % central de un salto de profundidad (27 escenas de ScanNet++ v2, entradas nítidas, comparación pareada por fila):

| Backbone | Original | Con cabezal |
|---|---:|---:|
| VGGT-Omega | 22,00 % | 9,44 % |
| LoopMap | 8,00 % | 3,24 % |
| Depth Pro 2 H+ | 16,13 % | 13,38 % |

Latencia mediana en milisegundos con una entrada 512 × 336 ya en GPU (RTX PRO 6000 Blackwell Server Edition; 5 calentamientos y 30 mediciones sincronizadas):

| Modelo | Nativo | Con cabezal |
|---|---:|---:|
| VGGT-Omega | 23,76 | 24,92 |
| LoopMap | 61,06 | 62,27 |
| Depth Pro 2 H+ | 18,63 | 19,96 |

Diagnóstico de filtrado por confianza en VGGT-Omega (27 clips, escala mediana fija por escena): error relativo medio del 4,35 % en todos los píxeles válidos y del 3,69 % en el 80 % superior por confianza original.

## Requisitos de hardware

- Los cabezales suman 664.000 parámetros FP32 por archivo, es decir, unos 2,7 MB de pesos; el requisito real de VRAM lo determina el backbone, no el cabezal.
- GPU medidas en la evaluación: RTX PRO 6000 Blackwell Server Edition, con latencias medianas de 24,92 ms (VGGT-Omega), 62,27 ms (LoopMap) y 19,96 ms (Depth Pro 2 H+) con cabezal.
- No se han publicado requisitos de VRAM ni curvas de consumo para GPUs de consumo como RTX 4090.
- Opciones de despliegue documentadas: el recetario propio `omega_recipe` (instalación e inferencia vía `python -m omega_recipe.infer`), con dependencias de PyTorch y los checkpoints originales de LoopMap y VGGT-Omega. No se documentan integraciones con llama.cpp, vLLM, Ollama ni TGI.
- Throughput no disponible; solo se publican latencias medianas por inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros del módulo | Contexto / entrada | Métrica de borde (antes → después) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Four Depth Heads (VGGT-Omega) | 664.000 FP32 | 16 vistas | 22,00 % → 9,44 % | Solo investigación (FAIR NC) | HF, pesos separados del backbone |
| Four Depth Heads (LoopMap) | 664.000 FP32 | 16 vistas | 8,00 % → 3,24 % | Solo investigación (FAIR NC) | HF, pesos separados del backbone |
| Four Depth Heads (Depth Pro 2 H+) | 664.000 FP32 | Imagen única, rejilla 2× centrada | 16,13 % → 13,38 % | Apple ML Research + FAIR NC | HF, pesos separados del backbone |
| VGGT-Omega original | No aplica | 16 vistas | 22,00 % (referencia) | Términos FAIR | HF (`facebook/VGGT-Omega`) |
| LoopMap original | No aplica | 16 vistas | 8,00 % (referencia) | Términos FAIR | HF (`facebook/loopmap`) |
| Depth Pro 2 H+ original | No aplica | Imagen única | 16,13 % (referencia) | Apple ML Research Model License | HF (`apple/DepthPro2`) |

No se han publicado comparaciones frente a otros estimadores de profundidad monocular o multivista ajenos a los tres backbones usados.

## Limitaciones y advertencias

- Licencia restringida a investigación científica no comercial; hay que revisar NOTICES.md y los acuerdos incluidos antes de usar o redistribuir. La licencia es específica por componente: FAIR no comercial para omega y loopmap, y Apple Machine Learning Research Model License más FAIR no comercial para el derivado de Depth Pro 2.
- Los archivos de cabezal no son autónomos: requieren descargar por separado el backbone y sus pesos bajo los términos de acceso de origen.
- Cada archivo tiene formas idénticas pero bases de características aprendidas distintas; usar un cabezal con el backbone equivocado no es válido.
- Las probabilidades de los cuatro componentes describen profundidades alternativas dentro de un píxel y no miden la fiabilidad global de la reconstrucción.
- La métrica de borde puede mejorar cuando un punto sobrepasa una superficie o salta al lado incorrecto; las estructuras finas pueden desaparecer.
- El error relativo medio empeoró ligeramente para VGGT-Omega y LoopMap tras aplicar el cabezal.
- Las escenas de ScanNet++ v2 se reutilizaron durante el desarrollo, por lo que la evaluación no es estrictamente de generalización.
- La calibración de la confianza de VGGT-Omega puede cambiar en otros conjuntos de datos.
- LoopMap y Depth Pro 2 no disponen de mapa de confianza entrenado por píxel en su interfaz original.
- El aviso del autor recomienda evitar usos críticos para la seguridad.
- Solo se declara inglés como idioma; la entrada es visual, pero la documentación y los términos están en inglés.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/KevinXu02/four-depth-heads
- Código y configuración: https://github.com/KevinXu02/four-depth-heads
- Guía de inferencia: https://github.com/KevinXu02/four-depth-heads/blob/main/INFERENCE.md
- Guía de entrenamiento: https://github.com/KevinXu02/four-depth-heads/blob/main/TRAINING.md
- Detalles de evaluación y tiempos de ejecución: https://github.com/KevinXu02/four-depth-heads/blob/main/RESULTS.md
- Términos por componente: https://huggingface.co/KevinXu02/four-depth-heads/blob/main/NOTICES.md
- Modelo base VGGT-Omega: https://huggingface.co/facebook/VGGT-Omega
- Modelo base LoopMap: https://huggingface.co/facebook/loopmap
- Modelo base Depth Pro 2: https://huggingface.co/apple/DepthPro2
- Distribución MDA citada: https://huggingface.co/sy000/MDA
