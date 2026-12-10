# masterofaudio2077/sana-manga-coloring-onnx-int8

## Resumen

Sana manga coloring ONNX int8 es una versión cuantizada a int8 y exportada a ONNX del modelo de difusión Sana-manga-coloring, desarrollado por el usuario masterofaudio2077. Su función es colorear páginas de manga en blanco y negro a partir del line art, manteniendo la estética original de la página y permitiendo controlar el resultado mediante etiquetas de ambiente, momento del día y paleta de color. Se trata de un modelo de imagen a imagen (image-to-image) basado en la arquitectura Sana, un transformer de difusión con VAE.

La relevancia de esta variante concreta reside en su empaquetado: al estar exportada a ONNX con cuantización dinámica int8 de los pesos del transformer, puede ejecutarse en CPU con solo `onnxruntime`, `numpy` y `Pillow`, sin necesidad de PyTorch ni de GPU. Esto la hace adecuada para entornos con recursos limitados, despliegues en servidor sin acelerador o aplicaciones de escritorio.

El repositorio ocupa 4,1 GB y se distribuye bajo licencia Apache 2.0. El modelo base es masterofaudio2077/sana-manga-coloring, del que esta versión es una cuantización. No se especifican parámetros totales ni longitud de contexto en la información disponible, ya que se trata de un modelo de difusión para imágenes y no de un modelo de lenguaje.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de difusión Sana con VAE (encoder y decoder) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantización | int8 dinámica con escalas por canal en el transformer; fp32 en VAE y convoluciones feed-forward |
| Idiomas soportados | no disponible (no aplica; el control es mediante etiquetas en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`.onnx` con ficheros `.data` asociados) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Sana, un transformer de difusión condicionado que opera en el espacio latente de un VAE. La inferencia se divide en cinco componentes ONNX: un encoder que combina el VAE de Sana con un encoder de características de línea en blanco y negro (fp32, se ejecuta una vez por página), tres partes del transformer (`head.onnx`, `blocks.onnx` y `out.onnx`, con pesos int8, ejecutadas en cada paso de muestreo) y un decoder que reconstruye la imagen y reincorpora el line art original sobre los colores (fp32, una vez por página). El transformer se divide en tres ficheros para permitir que la caché de pasos omita los bloques intermedios.

La cuantización aplicada es dinámica int8 con escalas por canal sobre las 258 matrices de pesos de las capas lineales del transformer: atención, cross-attention sobre las etiquetas, condicionamiento temporal, inyecciones de características en blanco y negro y proyección de salida. Las activaciones se cuantizan en tiempo de ejecución. Se mantienen en fp32 las convoluciones 1×1 del feed-forward del transformer, porque su cuantización provocaba derivas de color de hasta ΔE 4,8 y resultaba además unas 2 veces más lenta en ONNX Runtime, y el VAE completo, cuya cuantización dañaba el detalle fino. El muestreo utiliza un sampler Euler de flujo con 20 pasos por defecto y classifier-free guidance con escala 2,0.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens de imagen, ni si hubo ajuste fino con RLHF o DPO en la información proporcionada.

## Capacidades

- Coloreado de páginas de manga en blanco y negro a partir del line art, preservando las líneas originales sobre el resultado coloreado.
- Control mediante etiquetas de estilo: ambiente (`mood`), momento del día (`time_of_day`) y paleta de color (`palette`), entre otras disponibles en la model card del modelo base.
- Generación condicionada por ruido controlable mediante semilla, lo que permite reproducibilidad.
- Inferencia en CPU sin PyTorch, usando únicamente `onnxruntime`, `numpy` y `Pillow`.
- Caché de pasos opcional (idea TeaCache/FBCache) que omite hasta 11-12 de los 20 pasos, con una aceleración aproximada de 1,6 veces.
- Procesamiento de páginas completas con el lado corto redimensionado a 512 píxeles.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües en el sentido de modelos de lenguaje.

## Casos de uso

- Digitalización de manga para editoriales: colorear páginas escaneadas en blanco y negro antes de su publicación o maquetación, con control de paleta para mantener coherencia cromática entre páginas de un mismo capítulo.
- Escaneo y restauración de archivos: procesar lotes de páginas antiguas o de baja calidad en un servidor sin GPU, aprovechando que la inferencia solo requiere CPU y ONNX Runtime.
- Herramientas de escritorio para aficionados: integrar el modelo en aplicaciones locales de coloreado de manga o cómics sin depender de servicios en la nube ni de hardware gráfico dedicado.
- Prototipado rápido de estilos visuales: generar variantes de color de una misma página cambiando las etiquetas de ambiente y paleta, útil para explorar direcciones artísticas antes de un coloreado manual.
- Pipelines de previsualización en webs de cómics: colorear automáticamente páginas de muestra para vistas previas o catálogos, con latencia aceptable en CPU y sin coste de GPU.
- Investigación en cuantización de modelos de difusión: servir como referencia reproducible para estudiar el impacto de la cuantización int8 dinámica con escalas por canal en la fidelidad de color, dado que la model card documenta ΔE y PSNR frente al modelo original.
- Educación y demostraciones: ejecutar el modelo en entornos de aula o portátiles modestos donde no hay acceso a GPU, gracias a la instalación mínima de dependencias.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de color frente al modelo original en PyTorch (bfloat16 calculado en float32) sobre 10 páginas, con idéntico input, etiquetas y ruido. ΔE es la diferencia de color CIE76 en Lab (por debajo de 2,3 se considera imperceptible).

| Página | ΔE medio | ΔE percentil 99 | PSNR |
|---|---|---|---|
| 1 | 0,36 | 1,0 | 52,6 dB |
| 2 | 0,44 | 1,3 | 50,7 dB |
| 3 | 0,56 | 1,5 | 48,6 dB |
| 4 | 0,52 | 1,2 | 49,5 dB |
| 5 | 0,58 | 1,2 | 47,8 dB |
| 6 | 0,38 | 1,0 | 52,4 dB |
| 7 | 0,45 | 1,5 | 51,0 dB |
| 8 | 0,34 | 1,4 | 53,1 dB |
| 9 | 0,48 | 1,3 | 51,4 dB |
| 10 | 0,45 | 1,1 | 52,0 dB |

Estos resultados corresponden a la caché de pasos desactivada. El export ONNX en fp32 previo a la cuantización coincide exactamente con PyTorch a 8 bits de salida (ΔE 0,00, PSNR superior a 83 dB), por lo que toda la diferencia procede de la cuantización int8. Con la caché de pasos activada a 0,15, el ΔE medio frente al modelo original sin caché se sitúa entre 1,5 y 4,0, un rango similar al que muestra el modelo original en PyTorch con la misma caché (1,6-3,9).

No se han publicado resultados de benchmarks estándar de generación de imagen (FID, CLIP score, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en su modo principal, ya que está diseñado para ejecutarse en CPU. El repositorio ocupa 4,1 GB en disco.
- GPU recomendadas: no se especifican; el modelo no está pensado para GPU, aunque ONNX Runtime podría ejecutarse con proveedores de ejecución para GPU si se configuran.
- Cabe en GPU de consumo: no es el objetivo del modelo; su razón de ser es la inferencia en CPU.
- Opciones de despliegue: ONNX Runtime (principal), con el script `run_onnx.py` incluido; requiere `onnxruntime`, `numpy` y `Pillow`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: la model card indica que la caché de pasos a 0,15 ofrece aproximadamente 1,6 veces más velocidad, pero no se publican tiempos absolutos de inferencia por página en la información disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Cuantización | Licencia | Ejecución en CPU |
|---|---|---|---|---|---|
| sana-manga-coloring-onnx-int8 (este) | Difusión Sana para coloreado de manga | ONNX | int8 dinámica | Apache 2.0 | Sí, sin PyTorch |
| sana-manga-coloring (modelo base) | Difusión Sana para coloreado de manga | PyTorch | bfloat16/float32 | Apache 2.0 | No documentado |
| Export ONNX fp32 del modelo base | Difusión Sana para coloreado de manga | ONNX | fp32 | Apache 2.0 | Sí, pero sin las ventajas de int8 |

No se dispone de información sobre otros modelos comparables de coloreado de manga en la documentación proporcionada; los datos de la tabla se limitan a las variantes del mismo modelo base.

## Limitaciones y advertencias

- La cuantización int8 introduce una diferencia de color pequeña pero medible frente al modelo original (ΔE medio de hasta 0,58, PSNR mínimo de 47,8 dB); no es una reproducción bit a bit.
- La caché de pasos, aunque acelera la inferencia, incrementa la diferencia de color (ΔE medio de 1,5 a 4,0), por lo que debe valorarse según la tolerancia del caso de uso.
- El modelo está especializado en manga y cómics en blanco y negro; su comportamiento en otros tipos de ilustración o line art no está documentado.
- No se especifican sesgos conocidos ni riesgos de alucinación en la información disponible; al ser un modelo de imagen, el riesgo principal es la deriva de color o la pérdida de detalle en zonas complejas.
- Las etiquetas de control están en inglés y sus valores válidos se documentan en la model card del modelo base; no se indica soporte multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la procedencia de los datos de entrenamiento del modelo base, no documentada en esta ficha.
- El modelo requiere mantener el fichero `config.json` junto a los ficheros ONNX, ya que el Hub lo usa también como fichero de seguimiento de descargas.
- No se proporcionan tiempos de inferencia absolutos ni requisitos mínimos de CPU, lo que dificulta planificar despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masterofaudio2077/sana-manga-coloring-onnx-int8
- Modelo base: https://huggingface.co/masterofaudio2077/sana-manga-coloring
- Sección de controles del modelo base: https://huggingface.co/masterofaudio2077/sana-manga-coloring#controls
- Demo Space: https://huggingface.co/spaces/masterofaudio2077/Sana-Manga-Coloring
