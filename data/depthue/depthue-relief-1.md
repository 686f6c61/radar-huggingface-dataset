# depthue/depthue-relief-1

## Resumen

Depthue Relief 1 es un modelo de estimación de profundidad monoocular desarrollado por Depthue, un fine-tuning de Depth Anything V2 Small (24,8 millones de parámetros) especializado en fotografías de objetos que ya son un relieve: monedas, medallas, placas, sellos y tallas. El problema que resuelve es concreto: los modelos de profundidad generales, entrenados con escenas de interiores, calles y objetos, tienden a devolver una única protuberancia suave sobre una moneda y a interpretar la tinta impresa como altura, lo que arruina el mecanizado posterior en láser o CNC.

El modelo se entrenó exclusivamente con renders sintéticos (11.336 pares imagen-profundidad a 640 px, generados en Blender Cycles a partir de 1.420 modelos 3D) con ground truth exacta, de modo que una superficie plana permanece plana y solo se eleva lo que realmente está en relieve. Mantiene la misma arquitectura y tamaño que su modelo base, con licencia Apache 2.0, y se distribuye en formatos safetensors y ONNX (fp32, fp16 y 8 bits) para su uso tanto en Python como en navegador mediante Transformers.js.

Su relevancia actual radica en que cubre un nicho de producción industrial (generación de heightmaps para grabado láser y CNC) con una mejora medida de casi 10 veces en la reducción de relieve falso sobre impresiones planas respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de estimación de profundidad monoocular basada en Depth Anything V2 Small (encoder ViT + decoder DPT) |
| Parametros totales | 24.785.089 (24,8 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen redimensionada a 518 px por defecto, 770 px recomendado) |
| Tipos de cuantizacion | fp32, fp16 (WebGPU) y 8 bits (WASM) en la carpeta `onnx/` |
| Idiomas soportados | No disponible (modelo de visión, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (fp32, fp16, 8 bits) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Depth Anything V2 Small: un backbone transformer de tipo ViT con un decodificador DPT que produce un mapa de disparidad relativa (valores mayores indican mayor cercanía). No se modificó la red, solo los pesos mediante fine-tuning, por lo que el número de parámetros (24,8 M) y la interfaz de inferencia coinciden con los del modelo base.

El entrenamiento se realizó con 11.336 pares imagen-profundidad a 640 px, renderizados en Blender Cycles a partir de 1.420 modelos 3D: 1.400 escaneos y modelos procedentes de Sketchfab a través de Objaverse 1.0 (licencias CC BY 4.0 y CC0) y 20 modelos CC0 de Poly Haven, iluminados con 90 posiciones de luz. No se utilizó ninguna subida de clientes. La ground truth es la profundidad exacta del renderizador, lo que permite supervisar de forma precisa la planitud de las superficies y la elevación del relieve. Todos los modelos 3D empleados están acreditados en `CREDITS.md`.

## Capacidades

- Estimación de profundidad monoocular orientada a superficies en relieve (monedas, medallas, placas, sellos, tallas).
- Preservación de superficies planas: reduce drásticamente el relieve inventado sobre impresiones planas (de 0,078 a 0,008 en la métrica de relieve falso).
- Captura de detalle fino: letras, cuentas, cabello y bordes, especialmente con entrada de 770 px.
- Salida de disparidad relativa (mayor valor = más cercano), compatible con el postprocesado del modelo base.
- Ejecución en navegador mediante Transformers.js con WebGPU (fp16) o WASM (8 bits), sin subida de datos.
- Inferencia en Python con `transformers` (`AutoModelForDepthEstimation`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Generación de heightmaps para grabado láser: el modelo produce un mapa de disparidad que, tras eliminar el plano de mejor ajuste y estirar el rango, sirve directamente como heightmap para grabar monedas, medallas o placas con láser. La reducción del relieve falso evita que la tinta impresa se grabe como si fuera altura.
- Mecanizado CNC de relieves: para fresado de placas y sellos, la salida del modelo a 770 px captura letras y bordes con suficiente detalle para generar trayectorias de herramienta, algo que el modelo base no logra en monedas y placas.
- Digitalización de patrimonio numismático: con fotografías de museo (el conjunto de 57 imágenes de `depthue/relief-photo-set-1`), el modelo extrae el relieve de monedas y sellos para catalogación, documentación o reproducción 3D.
- Herramienta web sin servidor: integrado vía Transformers.js con WebGPU, permite a usuarios finales generar mapas de profundidad de sus propias fotos en el navegador sin enviar imágenes a un servidor, útil en flujos de trabajo con datos sensibles o de clientes.
- Control de calidad en fabricación aditiva o grabado: comparar el heightmap generado con el diseño original para detectar desviaciones en piezas ya fabricadas antes de un segundo mecanizado.
- Preprocesado en pipelines de visión por computador: como etapa de extracción de estructura de superficie en aplicaciones de inspección industrial de piezas grabadas o acuñadas, donde la planitud de la base es crítica.
- Docencia e investigación en visión 3D: modelo pequeño (24,8 M) y de licencia permisiva que sirve como referencia para estudiar fine-tuning de modelos de profundidad en dominios sintéticos con ground truth exacta.

## Benchmarks y rendimiento

Evaluación sobre 500 imágenes de test renderizadas (100 por familia) con modelos 3D no vistos en entrenamiento. Antes de comparar se elimina el plano de mejor ajuste sobre el objeto, tanto en predicción como en ground truth. "Relief match" es la correlación entre relieve predicho y real (1 = perfecto); "fine detail" es la misma métrica tras restar un desenfoque de 3 px; "false relief" es el relieve inventado sobre una tarjeta impresa plana como fracción del rango de profundidad de la escena (menor es mejor).

| Modelo, tamano de entrada | Monedas: relief match | Monedas: detalle fino | Placas: relief match | Placas: detalle fino | Escaneos: relief match | Objetos: relief match | Impresiones planas: relieve falso |
|---|---:|---:|---:|---:|---:|---:|---:|
| Depth Anything V2 Small (base), 518 px | 0,57 | 0,35 | 0,78 | 0,50 | 0,55 | 0,81 | 0,074 |
| Depth Anything V2 Small (base), 770 px | 0,59 | 0,43 | 0,80 | 0,60 | 0,59 | 0,83 | 0,078 |
| Depth Anything 3 Mono Large (334 M) | 0,61 | 0,41 | 0,86 | 0,61 | 0,59 | 0,80 | 0,072 |
| Depthue Relief 1, 518 px | 0,80 | 0,54 | 0,93 | 0,64 | 0,61 | 0,85 | 0,006 |
| Depthue Relief 1, 770 px | 0,83 | 0,63 | 0,94 | 0,72 | 0,63 | 0,87 | 0,008 |

Cambios clave a 770 px: relief match en monedas pasa de 0,59 a 0,83; en placas de 0,80 a 0,94; el relieve falso en tarjetas planas baja de 0,078 a 0,008 (unas diez veces menos); los objetos ordinarios mejoran ligeramente (0,83 a 0,87); los escaneos de relieve ganan menos (0,59 a 0,63). Marigold v1-0 (10 pasos) y Depth Anything 3 Base, con sus ajustes por defecto, obtuvieron puntuaciones inferiores al modelo base en este test (monedas 0,15 y 0,03) y se incluyen en `benchmark.json` pero no en la tabla. El autor advierte que las imágenes de test provienen del mismo renderizador que las de entrenamiento (con modelos 3D distintos), por lo que la tabla valida el entrenamiento pero no garantiza el rendimiento sobre fotos reales del usuario.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 24,8 M de parámetros; en fp32 ocupa aproximadamente 100 MB de pesos y en fp16 unos 50 MB. Con activaciones y buffers de imagen a 770 px, la inferencia cabe holgadamente en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU con soporte WebGPU o CUDA; funciona en GPUs de consumo como RTX 3060, RTX 4090 o incluso GPUs integradas con WebGPU. Para lotes grandes o pipelines de producción, A100 o H100 son innecesarias por el tamaño del modelo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna, y también en CPU y en navegador (WASM con cuantización de 8 bits o WebGPU con fp16).
- Opciones de despliegue: Transformers.js (WebGPU/WASM) en navegador, `transformers` en Python con PyTorch, y los archivos ONNX de la carpeta `onnx/` para runtimes compatibles (ONNX Runtime). No se mencionan integraciones específicas con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de visión de este tipo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Relief match monedas (770 px) | Relieve falso | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Depthue Relief 1 | 24,8 M | Imagen, 518/770 px | 0,83 | 0,008 | Apache 2.0 | Hugging Face, ONNX, Transformers.js |
| Depth Anything V2 Small (base) | 24,8 M | Imagen, 518 px por defecto | 0,59 | 0,078 | Apache 2.0 | Hugging Face |
| Depth Anything 3 Mono Large | 334 M | Imagen | 0,61 | 0,072 | No disponible | Hugging Face |
| Marigold v1-0 (10 pasos) | No disponible | Imagen | 0,15 | No disponible | No disponible | Hugging Face |

Depthue Relief 1 iguala en tamaño al modelo base pero mejora sustancialmente en monedas, placas y detalle fino, con una reducción de relieve falso de un orden de magnitud. Frente a Depth Anything 3 Mono Large, que tiene 13,5 veces más parámetros, el modelo especializado obtiene mejor correlación de relieve en monedas (0,83 frente a 0,61) y menor relieve falso (0,008 frente a 0,072), aunque Depth Anything 3 Mono Large supera al modelo base en placas (0,86 frente a 0,80) y en escaneos (0,59 frente a 0,55).

## Limitaciones y advertencias

- Los benchmarks provienen de imágenes renderizadas con el mismo renderizador que el entrenamiento (sobre modelos 3D distintos), por lo que no garantizan el rendimiento sobre fotografías reales; el autor recomienda validar con el conjunto de 57 fotografías de museo de `depthue/relief-photo-set-1`.
- En escaneos de relieve el margen de mejora es pequeño (de 0,59 a 0,63), por lo que el modelo rinde peor en ese dominio que en monedas y placas.
- La salida es disparidad relativa, no profundidad métrica; para mecanizado es necesario eliminar el plano de mejor ajuste y estirar el rango, como hace la herramienta de Depthue.
- El detalle fino depende del tamaño de entrada: a 518 px las letras y bordes se pierden parcialmente; se recomienda 770 px para grabado.
- Al ser un modelo puramente visual, no tiene capacidades lingüísticas, de tool calling ni de agentes.
- Riesgo de alucinación visual: aunque se reduce el relieve falso sobre impresiones planas, el modelo puede inventar estructura en superficies con texturas complejas o iluminación atípica.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero los modelos 3D usados en el entrenamiento tienen sus propias licencias (CC BY 4.0 y CC0) acreditadas en `CREDITS.md`; conviene revisarlas si se redistribuye el modelo.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/depthue/depthue-relief-1
- Modelo base: https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf
- Herramienta web (modo "Coin or relief"): https://depthue.com/tools/depth-map-generator/
- Sitio de Depthue: https://depthue.com
- Conjunto de fotografías de museo: https://huggingface.co/datasets/depthue/relief-photo-set-1
- Documentación de Transformers.js: https://huggingface.co/docs/transformers.js
- Archivos de benchmark: `benchmark.json` (incluido en el repositorio del modelo)
- Créditos de modelos 3D: `CREDITS.md` (incluido en el repositorio del modelo)
