# bonsaiai/DA3METRIC-LARGE

## Resumen

DA3METRIC-LARGE for NPUs es una conversión del modelo Depth Anything 3 Metric Large, desarrollado originalmente por el equipo Depth Anything, empaquetada por bonsaiai para su ejecución sobre unidades de procesamiento neuronal (NPU) en hardware de consumo. El modelo resuelve estimación de profundidad monocular métrica: a partir de una única imagen RGB y un parámetro de focal o campo de visión, devuelve un mapa de profundidad en metros reales, incluyendo la detección de la región de cielo. Es relevante porque permite llevar un modelo de profundidad de gran tamaño a NPUs integradas en portátiles y equipos de sobremesa, sin necesidad de GPU dedicada ni de conversión previa por parte del usuario.

El repositorio no contiene pesos en formato transformers, GGUF ni ONNX: son artefactos compilados específicamente para el runtime bonsaiai, que los carga directamente sobre la NPU (AMD XDNA2 en Ryzen AI Strix Point y posteriores, o Apple Neural Engine en macOS 27 y posteriores). La licencia es Apache 2.0, heredada del modelo base. El tamaño total del repositorio es de 12,3 GB, aunque la descarga efectiva por máquina es mucho menor (6,59 GB en AMD, 6,01 GB en Apple).

Esta ficha describe tanto el modelo base (Depth Anything 3 Metric Large) como el paquete de despliegue en NPU, dado que el repositorio solo contiene la conversión y remite a la model card original para detalles de capacidades y rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de estimación de profundidad; la conversión no documenta la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | cuantización propietaria del runtime bonsaiai (pesos derivados del modelo base); no se especifica el esquema exacto |
| Idiomas soportados | no aplica (entrada de imagen; sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | artefactos compilados para NPU: IRON para AMD XDNA2 (`amd-xdna2/`) y Core AI para Apple Neural Engine (`coreai/`, `coreai-<chip>/`) |

## Arquitectura y entrenamiento

El modelo base Depth Anything 3 Metric Large es un estimador de profundidad monocular que produce profundidad métrica (en metros) condicionada por la longitud focal o el campo de visión de la cámara, además de segmentar la región de cielo. La información proporcionada no detalla la arquitectura interna del modelo base (tipo de backbone, número de parámetros, composición del dataset de entrenamiento ni si se empleó RLHF o ajuste fino supervisado). El repositorio de bonsaiai no incluye esos datos y remite explícitamente a la model card original para conocer qué hace el modelo y con qué calidad.

La innovación técnica de este repositorio no está en el modelo, sino en el pipeline de despliegue: se han generado exportaciones compiladas para dos familias de NPU. Para AMD se ofrece un export IRON único (`amd-xdna2/da3metric-large.amd-npu2/v2`, 6,59 GB) válido en Linux y Windows vía XRT. Para Apple se ofrecen exportaciones Core AI (0,67 GB cada una) en nueve resoluciones de entrada: 280x504, 322x504, 336x504, 378x504, 504x280, 504x322, 504x336, 504x378 y 504x504, además de variantes precompiladas por chip (`coreai-h13g` M1, `h14g` M2, `h15g` M3, `h16g` M4, `h17g` M5 y sus variantes c/s/d). En Macs sin carpeta específica de chip, el runtime compila `coreai` en el primer uso.

## Capacidades

- Estimación de profundidad monocular métrica: devuelve distancias en metros a partir de una imagen y un parámetro de focal (`--focal`) o campo de visión (`--fov`).
- Segmentación de cielo: identifica la región de cielo en la imagen de entrada.
- Ejecución sobre NPU: inferencia acelerada en AMD Ryzen AI (XDNA2) y Apple Neural Engine, sin GPU dedicada.
- Selección automática de artefactos: el runtime bonsaiai descarga solo la carpeta correspondiente a la NPU de la máquina.
- Múltiples resoluciones de entrada en la variante Apple: nueve relaciones de aspecto y tamaños entre 280 y 504 píxeles por lado.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: es un modelo puramente visual de profundidad.

## Casos de uso

- Reconstrucción 3D en portátiles sin GPU: un desarrollador puede generar mapas de profundidad métrica en un Ryzen AI o un Mac con Neural Engine para alimentar pipelines de fotogrametría o nubes de puntos, aprovechando la NPU y liberando la CPU.
- Realidad aumentada en movilidad: la profundidad métrica con focal conocida permite anclar objetos virtuales a distancias reales en aplicaciones AR ejecutadas en hardware de consumo con NPU.
- Edición fotográfica con desenfoque de profundidad: el mapa de profundidad en metros y la máscara de cielo permiten aplicar desenfoques selectivos realistas en herramientas de retoque que corren en local.
- Robótica y drones de bajo consumo: la inferencia en NPU integrada reduce el consumo energético frente a GPU, adecuado para percepción de profundidad a bordo en plataformas con Ryzen AI o Apple Silicon.
- Automatización de escaneo de interiores: combinando la profundidad métrica con la focal de la cámara se pueden estimar dimensiones de habitaciones y objetos en aplicaciones de inmobiliaria o inventario.
- Procesamiento por lotes en macOS: las exportaciones Core AI por chip permiten desplegar el modelo en flotas de Macs con compilación anticipada, útil para catalogar imágenes con profundidad en estudios de postproducción.
- Prototipado rápido con el runtime bonsaiai: el comando `bonsaiai-image depth -m DA3METRIC-LARGE` descarga y ejecuta el modelo sin pasos de conversión manual, adecuado para pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio de bonsaiai remite a la model card de `depth-anything/DA3METRIC-LARGE` para conocer la calidad del modelo, pero no incluye métricas propias ni comparativas de latencia o throughput en NPU.

## Requisitos de hardware

- Memoria mínima de máquina: 8 GB (tanto para AMD XDNA2 como para Apple Neural Engine).
- Memoria en ejecución: 1,4 GB en AMD Ryzen AI; 0,9 GB en Apple Neural Engine.
- Descarga por máquina: 6,59 GB en AMD; 6,01 GB en Apple.
- NPU AMD: Ryzen AI con XDNA2 (Strix Point y posteriores). Linux verificado; Windows a través de XRT aún no verificado.
- NPU Apple: cualquier Mac con Core AI, macOS 27 o posterior. Chips soportados con compilación anticipada: M1 (h13g), M2 (h14g), M3 (h15g), M4 (h16g), M5 (h17g) y variantes c/s/d.
- GPU dedicada: no necesaria; el modelo está pensado para ejecutarse en NPU.
- Opciones de despliegue: exclusivamente el runtime bonsaiai (no compatible con transformers, llama.cpp, ONNX, vLLM, TGI ni Ollama).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Despliegue |
|---|---|---|---|---|---|
| DA3METRIC-LARGE for NPUs (bonsaiai) | Profundidad monocular métrica | Imagen + focal/FOV | Profundidad en metros + cielo | Apache 2.0 | Solo runtime bonsaiai en NPU |
| depth-anything/DA3METRIC-LARGE (original) | Profundidad monocular métrica | Imagen + focal/FOV | Profundidad en metros + cielo | Apache 2.0 | Frameworks de deep learning estándar (GPU/CPU) |
| Otros estimadores de profundidad monocular | Profundidad relativa o métrica | Imagen | Mapa de profundidad | Variable | Variable |

La comparación relevante es con el modelo base original: misma funcionalidad y licencia, pero distinto soporte de hardware. El paquete de bonsaiai sacrifica portabilidad (solo funciona con su runtime) a cambio de ejecución nativa en NPU sin conversión previa. No se dispone de datos de benchmarks para comparar calidad numérica entre ambos.

## Limitaciones y advertencias

- Dependencia total del runtime bonsaiai: los archivos no funcionan con transformers, llama.cpp, ONNX ni otras herramientas estándar; el `config.json` incluido es una lista de contenidos de bonsaiai, no una configuración de transformers.
- Solo se ejecuta en NPU concretas: AMD XDNA2 (Strix Point y posteriores) o Apple Neural Engine con macOS 27 o posterior. No hay soporte para GPU NVIDIA, CPU genérica ni NPUs de otras marcas.
- El soporte en Windows para AMD está marcado como no verificado; solo Linux ha sido comprobado.
- El repositorio no documenta la arquitectura, el número de parámetros ni el esquema de cuantización, lo que dificulta evaluar la pérdida de precisión frente al modelo base.
- No hay benchmarks publicados en este repositorio; la calidad debe contrastarse con la model card del modelo original.
- Posibles sesgos y errores del modelo base (por ejemplo, en escenas con poca textura, superficies reflectantes o condiciones de iluminación adversas) no se detallan en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones del runtime bonsaiai y del modelo base por separado.
- El tamaño del repositorio (12,3 GB) incluye todos los artefactos; el usuario debe descargar solo la carpeta de su NPU para evitar transferencias innecesarias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bonsaiai/DA3METRIC-LARGE
- Modelo base: https://huggingface.co/depth-anything/DA3METRIC-LARGE
- Runtime bonsaiai: https://github.com/shibukawa/bonsaiai
- Commit del modelo base referenciado: `4010e39f3634a45bc60553321fb49fb760bd594e`
