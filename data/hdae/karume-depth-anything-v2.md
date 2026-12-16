# hdae/karume-depth-anything-v2

## Resumen

`hdae/karume-depth-anything-v2` es una conversión no oficial del modelo Depth Anything V2 Small (de depth-anything) al formato de contenedor del runtime de inferencia WebGPU Karume (`.krm`). El modelo original realiza estimación de profundidad monocular **relativa**: dado un mapa de píxeles RGB, devuelve un valor `f32` de profundidad por píxel a la misma resolución que la entrada, donde un valor mayor indica mayor cercanía.

La relevancia de esta conversión reside en que permite ejecutar el modelo directamente en el navegador, en Node (con una implementación de WebGPU) y en Deno, sin depender de Python ni de `transformers`. El pipeline incluye el preprocesado (redimensionado a 518×518 y normalización) y el postprocesado (reescalado del mapa a la resolución original), pero no la decodificación de PNG/JPEG, que queda a cargo del consumidor.

El modelo base es Depth Anything V2 Small (DINOv2 como backbone con cabeza DPT), entrenado con aproximadamente 600 000 imágenes sintéticas etiquetadas y 62 millones de imágenes reales sin etiquetar. Esta conversión no aplica cuantización ni reentrenamiento: los pesos son los valores `f32` originales del checkpoint Small. El repositorio ocupa 0,2 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv2 backbone + cabeza DPT (transformer para visión) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | f32 (único quant disponible; sin cuantización) |
| Idiomas soportados | no disponible (modelo de visión, sin entrada de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | Contenedor Karume (`.krm`, secuencia de partes con grafo y descriptores embebidos); no legible por `transformers` |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura de Depth Anything V2: un backbone DINOv2 seguido de una cabeza DPT (Dense Prediction Transformer) que produce un mapa de profundidad denso. El checkpoint Small es el único redistribuido en este repositorio; los checkpoints Base y Large del proyecto original están bajo licencia `cc-by-nc-4.0` y no se han convertido.

Según la model card del modelo original, el entrenamiento usa aproximadamente 600 000 imágenes sintéticas etiquetadas y 62 millones de imágenes reales sin etiquetar, con un modelo maestro de mayor capacidad para obtener predicciones más finas y robustas. No se especifica en la información disponible si hubo RLHF, DPO ni otras fases de ajuste.

La conversión a Karume se realizó con el exportador `karume/0.13.0` y el manifiesto `karume.json` (`karume/6`). Los cambios respecto al `forward` original son dos reescrituras de layout (el upsample de la última etapa de fusión recibe un tamaño de salida explícito en lugar de un factor de escala, y la interpolación de position embeddings se fija a la resolución de preentrenamiento donde es la identidad; ambas son bit-exactas) y una reescritura de módulo equivalente salvo redondeo en coma flotante: las convoluciones transpuestas de la etapa de reassemble de DPT se sustituyen por una convolución 1×1 seguida de pixel shuffle, con un error máximo medido de 6,1e-06 sobre valores de profundidad con RMS cercano a 1.

## Capacidades

- Estimación de profundidad monocular relativa: entrada de píxeles RGB y salida de un valor `f32` por píxel a la resolución original de la imagen.
- Preprocesado y postprocesado integrados: redimensionado a 518×518, normalización con las constantes del pipeline y reescalado del mapa de profundidad a la resolución de entrada.
- Ejecución en navegador mediante WebGPU, en Node con una implementación de WebGPU y en Deno.
- No incluye decodificación de imágenes: el consumidor debe aportar los píxeles RGB8 en orden row-major (3 bytes por píxel), por ejemplo con `createImageBitmap` en navegador.
- No devuelve una imagen normalizada a `[0, 1]`: entrega el mapa `f32` en bruto, y la normalización y el coloreado son responsabilidad del consumidor.
- No es un checkpoint de profundidad métrica: los valores no tienen unidad ni origen y no son comparables entre imágenes distintas.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al ser un modelo de visión puro.

## Casos de uso

- Efectos de desenfoque de fondo en aplicaciones web: el modelo se ejecuta en el navegador vía WebGPU y devuelve un mapa de profundidad por píxel que permite aplicar un desenfoque selectivo por distancia relativa sin enviar la imagen a un servidor.
- Estimación de profundidad en el cliente para realidad aumentada ligera: al ejecutarse en Deno o en navegador, se puede superponer contenido virtual con oclusión aproximada a partir del orden relativo de profundidad, sin infraestructura de backend.
- Procesamiento de imágenes en pipelines de Node/Deno: integración en servicios de edición de imagen que necesitan una máscara de profundidad para segmentación por planos o para generar mapas de paralaje en animaciones 2.5D.
- Generación de mapas de desplazamiento (displacement maps) para shaders: el mapa `f32` en bruto, a resolución original, sirve directamente como entrada para efectos de paralaje en WebGL/WebGPU.
- Prototipado e investigación en visión por computador sin Python: permite evaluar Depth Anything V2 Small en entornos JavaScript/TypeScript, útil para validar ideas antes de montar un pipeline con `transformers`.
- Herramientas de accesibilidad o previsualización en navegador: por ejemplo, resaltar regiones cercanas o lejanas en una foto para ayudar a interpretar escenas, aprovechando que el pipeline devuelve el mapa sin normalizar y el consumidor decide el coloreado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de esta conversión remite a la model card del modelo original (`depth-anything/Depth-Anything-V2-Small-hf`) para evaluaciones, y no se incluyen cifras en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,2 GB y los pesos se distribuyen en `f32` sin cuantizar, por lo que el modelo es pequeño para los estándares actuales.
- GPU recomendadas: no se especifican en la información disponible. Al ejecutarse sobre WebGPU, requiere un navegador o runtime con soporte de WebGPU (Chrome/Edge recientes, Deno con WebGPU, Node con una implementación de WebGPU).
- GPU de consumo: no hay datos concretos de compatibilidad; al ser un modelo Small en `f32` de 0,2 GB, es plausible que quepa en GPU de consumo con WebGPU, pero no se confirma en la documentación.
- Opciones de despliegue: runtime Karume (paquete `jsr:@karume/models/depth-anything`), con pipeline `depth-anything/1`; no es compatible con `transformers`, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hdae/karume-depth-anything-v2` (Small, conversión Karume) | no disponible (repo 0,2 GB, f32) | no aplica (visión) | no disponible | apache-2.0 | Hugging Face, runtime Karume (WebGPU/Node/Deno) |
| `depth-anything/Depth-Anything-V2-Small-hf` (original) | no disponible | no aplica (visión) | no disponible en esta ficha | apache-2.0 | Hugging Face, `transformers` |
| `depth-anything/Depth-Anything-V2-Base-hf` | no disponible | no aplica (visión) | no disponible en esta ficha | cc-by-nc-4.0 | Hugging Face, `transformers` |
| `depth-anything/Depth-Anything-V2-Large-hf` | no disponible | no aplica (visión) | no disponible en esta ficha | cc-by-nc-4.0 | Hugging Face, `transformers` |

La diferencia clave frente al checkpoint original Small es el formato de distribución y el runtime: la conversión Karume permite inferencia en navegador/Deno/Node con WebGPU, mientras que el original requiere `transformers` y Python. Los checkpoints Base y Large no están disponibles en este repositorio por su licencia no comercial.

## Limitaciones y advertencias

- Profundidad relativa, no métrica: los valores no tienen unidad ni origen y no son comparables entre imágenes; solo el orden relativo es significativo.
- La salida es un mapa `f32` en bruto, no una imagen normalizada; el consumidor debe decidir la normalización y el coloreado, con el riesgo de perder la escala si aplica min/max sin criterio.
- No incluye decodificación de imágenes: el consumidor debe proporcionar píxeles RGB8 row-major; un formato incorrecto produce resultados erróneos.
- Conversión no oficial: no está afiliada ni respaldada por depth-anything; los cambios respecto al `forward` original incluyen una reescritura de módulo con error de redondeo medido de hasta 6,1e-06.
- No es legible por `transformers`; requiere el runtime Karume y el pipeline `depth-anything/1`.
- Licencia Apache 2.0: permite uso comercial del checkpoint Small, pero los checkpoints Base y Large del proyecto original son `cc-by-nc-4.0` y no deben usarse comercialmente.
- La model card de esta conversión no restata capacidades, limitaciones ni evaluaciones del modelo original; remite a la model card de `depth-anything/Depth-Anything-V2-Small-hf`, que debe consultarse antes de usar el modelo.
- No hay datos publicados de sesgos, alucinación (en el sentido de errores de predicción de profundidad) ni rendimiento en esta información; el modelo base está entrenado mayoritariamente con datos sintéticos y reales sin etiquetar, lo que puede introducir sesgos de dominio no documentados aquí.
- Sin métricas de latencia ni throughput; el rendimiento real dependerá del soporte WebGPU del entorno.
- Repositorio sin descargas ni likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hdae/karume-depth-anything-v2
- Modelo base (Small): https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf
- Modelo base (Base): https://huggingface.co/depth-anything/Depth-Anything-V2-Base-hf
- Modelo base (Large): https://huggingface.co/depth-anything/Depth-Anything-V2-Large-hf
- Paper Depth Anything V2: https://arxiv.org/abs/2406.09414
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paquete Karume para Depth Anything: `jsr:@karume/models/depth-anything`
