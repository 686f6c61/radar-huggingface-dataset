# CardAnvilModels/Print-Dot-Remover

## Resumen

Print-Dot-Remover es un modelo de restauracion de imagen desarrollado por CardAnvilModels (proyecto Card Anvil) que elimina la trama de puntos de impresion (halftone) presente en escaneos de cartas coleccionables impresas, devolviendo la imagen limpia a la misma resolucion. Esta disenado especificamente para escaneos de cartas de Magic: The Gathering a unos 745 x 1040 px por carta (300 DPI), aunque admite hasta el doble de ese tamano. El modelo resuelve un problema concreto del coleccionismo y la digitalizacion: los escaneos de cartas impresas contienen puntos de semitono que degradan la imagen y que los upscalers interpretan como detalle real, amplificando el artefacto.

Tecnicamente es una U-Net de convoluciones 3x3 que predice una correccion aditiva sobre la imagen de entrada, con 13.775.939 parametros (55 MB en precision completa, 28 MB en fp16). Se distribuye en safetensors y ONNX (opset 17) y se acompana de una segunda etapa opcional de textura de 593.793 parametros (2,4 MB) que devuelve grano fino a la imagen limpiada, ademas de scripts de inferencia, configuracion para chaiNNer y codigo de entrenamiento. Su relevancia actual radica en que es un modelo pequeno, ligero y de licencia MIT, ejecutable en GPU de consumo (unos 41 ms por carta en una RTX 4070 Ti SUPER), con integraciones listas para ComfyUI y Stable Diffusion web UI (Forge).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net de convoluciones 3x3 que anade una correccion aditiva a la entrada (modelo remover); segunda etapa de textura opcional de 593.793 parametros |
| Parametros totales | 13.775.939 (remover); 593.793 adicionales en la etapa de textura |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen, entrada RGB de cualquier tamano con lados multiplos de 8) |
| Tipos de cuantizacion | fp32 y fp16 (safetensors y ONNX); no se documentan cuantizaciones de 8 o 4 bits |
| Idiomas soportados | No disponible (modelo de imagen, no de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (fp32 y fp16), ONNX opset 17 (fp32 y fp16), cadena .chn para chaiNNer |

## Arquitectura y entrenamiento

El remover es una U-Net formada por convoluciones 3x3 estandar que no reconstruye la imagen desde cero, sino que calcula una correccion residual que se suma a la entrada. La entrada y la salida son imagenes RGB normalizadas en el rango 0 a 1, de cualquier resolucion cuyos lados sean multiplos de 8. Para imagenes grandes, la inferencia se realiza por teselas de 512 px con solapamiento de 32 px y mezcla en las zonas comunes. La etapa de textura, opcional y separada, procesa imagenes de hasta 1120 px por lado en una pasada y las mayores en cuadrados de 1024 px con 48 px de margen en cada lado; su entrada incluye la imagen limpiada y un mapa de ruido normal estandar de un canal.

El entrenamiento emplea simuladores de prensa de impresion (incluidos en la carpeta `training/` del repositorio) para generar pares sinteticos de imagen original y su version impresa con trama de puntos. La version publicada es `qe_both`, fechada el 28 de diciembre de 2026, en el paso 294.516; las dos versiones anteriores corresponden a las etiquetas `ql_long` y `deep64` del repositorio. El repositorio incluye los scripts de entrenamiento de las dos etapas del remover y de la etapa de textura, asi como `scores.csv` con la puntuacion de cada carta de test. No se documenta en la informacion disponible el numero de tokens ni el uso de RLHF/DPO, por tratarse de un modelo de vision.

## Capacidades

- Eliminacion de trama de semitono (descreening) en escaneos de cartas impresas, devolviendo la imagen a la misma resolucion de entrada.
- Restauracion de imagen generica en formato image-to-image con entradas RGB de cualquier tamano multiplo de 8.
- Etapa opcional de textura que reintroduce grano fino en la imagen limpiada, con intensidad ajustable (por ejemplo, 0,5 para la mitad de textura).
- Agudizado configurable: 0,04 por defecto cuando se aplica textura, 0,12 si se omite la textura, o desactivable con `--sharpen 0`.
- Procesamiento por teselas con mezcla en los solapamientos, pensado para escaneos de gran tamano.
- Flujo recomendado para ampliacion: limpiar primero, ampliar despues sin agudizado ni textura, para evitar que el upscaler amplifique los puntos.
- Integracion con ComfyUI (nodo Remove Print Dots) y Stable Diffusion web UI Forge (seccion Remove print dots en la pestana Extras).
- Ejecucion en chaiNNer mediante los archivos ONNX y la cadena `print-dot-remover.chn`.
- Interfaz de linea de comandos y API Python (`remove_dots.py`: `load`, `clean`, `sharpen`, `load_texture`, `add_texture`).

## Casos de uso

- Digitalizacion de colecciones de Magic: The Gathering: escanear cartas a 300 DPI (745 x 1040 px), pasar cada imagen por el modelo y obtener arte limpio sin trama para catalogos, bases de datos de cartas o galerias web, gracias a que el modelo esta entrenado sobre simulaciones de prensa de este tipo de cartas.
- Preparacion previa a upscaling: limpiar el escaneo con el modelo y ampliar despues con un upscaler externo (el autor cita Topaz Gigapixel) sin agudizado ni textura; asi se evita que los puntos de semitono se interpreten como detalle y se amplifiquen.
- Restauracion en lote dentro de pipelines CI o scripts: la CLI (`python remove_dots.py scan.png --out cleaned`) y la API Python permiten procesar carpetas enteras de escaneos con una sola dependencia de inferencia y sin GPU dedicada obligatoria.
- Flujos de trabajo en ComfyUI: integracion como nodo Remove Print Dots en la categoria `image/restoration` para artistas y tecnicos que ya trabajan en grafos de ComfyUI y quieren limpiar arte de cartas antes de otras etapas de mejora.
- Uso en Stable Diffusion web UI Forge: la seccion Remove print dots en la pestana Extras aplica el modelo a imagenes cargadas en la interfaz, reutilizando los mismos ajustes que la CLI.
- Procesado en chaiNNer: con el paquete ONNX instalado, encadenar Load Image y Load Model en Upscale Image y guardar el resultado; util para usuarios que no programan y necesitan aplicar el modelo a imagenes individuales con salida a la carpeta `dots-removed`.
- Restauracion de arte para impresion o merchandising: al eliminar la trama de semitono de un escaneo se obtiene una imagen apta para reimprimir o para usarla como base de diseno, siempre respetando los derechos de la obra original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 13,8 M de parametros y pesos de 55 MB (fp32) o 28 MB (fp16), el modelo es muy ligero y cabe holgadamente en cualquier GPU de consumo. El procesado por teselas de 512 px limita el pico de memoria.
- GPU recomendadas: el autor reporta unos 41 ms por carta en una RTX 4070 Ti SUPER; no se documentan mediciones en A100, H100 u otras GPUs.
- GPU de consumo: si, cabe en cualquier GPU consumer moderna; el modelo pesa 28 MB en fp16.
- Opciones de despliegue: PyTorch (`remove_dots.py`), ONNX Runtime via los archivos `onnx/` y chaiNNer, add-on de ComfyUI (ComfyUI-Print-Dot-Remover) y add-on de Stable Diffusion web UI Forge (sd-webui-print-dot-remover). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI por ser un modelo de imagen.
- Latencia y throughput estimados: 41 ms por carta en RTX 4070 Ti SUPER (unica medicion publicada); throughput agregado no disponible.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye modelos comparables en la categoria de descreening o eliminacion de halftone.

## Limitaciones y advertencias

- El modelo esta entrenado y ajustado para escaneos de cartas de Magic: The Gathering a unos 745 x 1040 px (300 DPI); su comportamiento fuera de ese dominio (otras cartas, fotografias, documentos) no esta documentado.
- Entradas con lados no multiplos de 8 no son validas segun la especificacion del modelo.
- La etapa de textura anade ruido sintetico; no reconstruye textura real de la imagen original, por lo que puede introducir artefactos si se usa con intensidades altas.
- Riesgo de alucinacion de detalle: al ser un modelo generativo de correccion residual, puede alterar trazos finos o texto pequeno de la carta; el autor recomienda revisar los resultados.
- Advertencia del autor: no ampliar con upscaler antes de limpiar; los upscalers interpretan los puntos como detalle y los amplifican.
- El modelo no realiza ampliacion por si mismo; el ejemplo de la model card usa un upscaler externo (Topaz Gigapixel) como paso separado.
- Licencia MIT para pesos y scripts: permite uso comercial y modificacion con atribucion; la obra original escaneada (arte de las cartas) sigue sujeta a los derechos de sus autores.
- No se documentan sesgos de genero, raza o idioma por tratarse de un modelo de imagen sin componente textual; no obstante, no hay evaluacion publicada de sesgos.
- El repositorio tiene muy pocas descargas y likes (0 descargas, 1 like en el momento de la consulta), por lo que la validacion por parte de la comunidad es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CardAnvilModels/Print-Dot-Remover
- Organizacion Card Anvil en GitHub: https://github.com/Card-Anvil
- Add-on para ComfyUI: https://github.com/Card-Anvil/ComfyUI-Print-Dot-Remover
- Add-on para Stable Diffusion web UI (Forge): https://github.com/Card-Anvil/sd-webui-print-dot-remover
- Referencias citadas en los tags (papers arXiv): arxiv:2204.04676, arxiv:1907.05550, arxiv:2111.09881, arxiv:1801.03924, arxiv:2004.07728
