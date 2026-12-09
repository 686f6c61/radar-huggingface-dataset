# lynnir9009/2d-to-3d-ai-converter

## Resumen

2d-to-3d-ai-converter es una implementación de referencia publicada por el usuario lynnir9009 en Hugging Face que convierte una única imagen 2D en una malla 3D exportable (GLB, OBJ, PLY o STL). No se trata de un modelo generativo de nueva factura, sino de un pipeline que combina un modelo de estimación de profundidad monocular (Depth Anything V2 Small, exportado a ONNX en cuantización int8) con una retroproyección pinhole y una reconstrucción de malla por rejilla. El resultado es un relieve texturizado con la geometría que la cámara pudo observar, no un activo 3D completo de 360 grados.

El repositorio está pensado para ejecutarse en CPU sin dependencias pesadas: un único fichero Python, un modelo ONNX de unos 26 MB y un comando. El autor reporta 2-4 segundos por imagen y un pico de memoria de aproximadamente 300 MB en una máquina de 2 vCPU y 1 GB de RAM. La licencia es MIT y el idioma declarado es inglés.

Su relevancia práctica está en ofrecer una alternativa ligera y auditable a los servicios comerciales de "2D a 3D": preserva textura, iluminación y encuadre originales sin alucinar geometría, a costa de no poder inferir las caras ocultas del objeto. Para caras ocultas o activos completos el propio autor remite a modelos generativos como TripoSR, TRELLIS o Hunyuan3D.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline de reconstrucción: Depth Anything V2 Small (transformer de estimación de profundidad monocular) exportado a ONNX + retroproyección pinhole + mallado por rejilla |
| Parámetros totales | No disponible (el modelo ONNX ocupa ~26 MB en int8; el número de parámetros no se declara) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de texto) |
| Tipos de cuantización | int8 (pesos ONNX del modelo de profundidad) |
| Idiomas soportados | en (etiqueta declarada; la tarea es visual, no lingüística) |
| Licencia | MIT |
| Formato de pesos | ONNX (inferencia con onnxruntime); salidas de malla en GLB, OBJ, PLY y STL |

## Arquitectura y entrenamiento

El pipeline consta de dos etapas. La primera redimensiona la imagen de entrada a un múltiplo de 14 con lado largo 518 píxeles y ejecuta Depth Anything V2 Small en formato ONNX con pesos int8 sobre el proveedor CPU de onnxruntime, obteniendo un mapa de profundidad inversa relativa (1.0 corresponde al punto más cercano). La segunda etapa convierte esa disparidad en coordenadas Z mediante `Z = 1/(0.3·d + 0.7)`, reescala el relieve para que su extensión total sea una fracción fija del ancho del encuadre (controlada por `--depth-range`) y retroproyecta cada píxel con un modelo de cámara pinhole (`X = (u−cx)·Z/f`, `Y = −(v−cy)·Z/f`, con `f = 0.5·W / tan(fov/2)`).

La malla se genera con dos triángulos por celda de rejilla, con resolución desacoplada de la red (la profundidad se estima a 518 px y se remuestrea bilinealmente a la rejilla pedida con `--max-side`). Dos detalles determinan la calidad: el aplanado de la curva de disparidad, que evita relieves en forma de aguja, y el recorte de siluetas (`trim_discontinuities()`), que descarta triángulos cuyos vértices difieren en Z más de `--jump` veces la mediana de Z. Los colores de vértice se toman directamente de los píxeles de origen. No se documenta entrenamiento propio ni ajuste fino: el modelo de profundidad es el preentrenado de Depth Anything V2 Small.

## Capacidades

- Estimación de profundidad monocular a partir de una sola imagen, con salida de mapa de profundidad en PNG gris opcional (`--depth-out`).
- Reconstrucción de malla 3D con vértices, triángulos y colores de vértice, exportable a GLB, OBJ, PLY y STL.
- Preservación exacta de textura, iluminación y encuadre originales, sin repintado ni upscaling generativo.
- Control de perspectiva mediante campo de visión vertical asumido (`--fov`, por defecto 50 grados).
- Control del relieve (`--depth-range`, de 0.2 para bajorrelieve sutil a 1.0 para diorama profundo).
- Recorte de siluetas ajustable (`--jump`) y opción `--solid` para añadir una placa trasera y paredes laterales que hacen la malla imprimible (la parte trasera es inventada, no observada).
- Render de previsualización de tres vistas (`--preview`) y estadísticas JSON de tiempos, vértices y caras (`--stats`).
- Inferencia exclusiva en CPU, sin CUDA.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es una herramienta de visión y geometría, no un modelo de lenguaje.

## Casos de uso

- Prototipado rápido de activos para videojuegos o escenas web: a partir de una foto de producto o ilustración se obtiene un GLB con colores de vértice que se abre directamente en Blender o Three.js, útil para maquetas y pruebas de composición sin modelado manual.
- E-commerce y catálogos: generar vistas 3D ligeras de productos (calzado, menaje, arte plano) desde las fotos existentes del catálogo, con la ventaja de que la textura y el encuadre originales se conservan sin alteraciones.
- Bajorrelieves e impresión 3D: con `--depth-range` bajo y `--solid` activado se producen relieves imprimibles de arte plano o fotografías, adecuados para llaveros, placas y medallas donde la cara trasera no importa.
- Digitalización de obras de arte y superficies texturadas: el pipeline preserva la textura original, por lo que cuadros con empaste o fotografías de superficies funcionan como mapas de relieve para visualización museística o documentación.
- Educación y demostraciones de visión por computador: el autotest con una esfera sintética de geometría conocida (disparidad en centro 0.980, borde 0.647, fondo 0.096, orden monótono verificado) sirve como ejemplo didáctico de retroproyección y mallado.
- Procesamiento por lotes en entornos sin GPU: con 2-4 segundos por imagen y ~300 MB de pico de memoria en 2 vCPU, es viable procesar lotes de imágenes en servidores modestos, contenedores o dispositivos de borde.
- Integración en pipelines de previsualización: el flag `--preview` genera renders de tres vistas que pueden servirse como miniaturas en una interfaz web antes de que el usuario descargue la malla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K y similares no aplican a este tipo de herramienta). El autor sí reporta mediciones de rendimiento del pipeline:

| Ejemplo | Rejilla | Vértices | Caras | Tiempo profundidad | Tiempo malla | Total | Pico RSS |
|---|---|---|---|---|---|---|---|
| 01-sneakers (960×640) | 320×213 | 68.160 | 135.119 | 2,63 s | 0,44 s | No disponible (truncado en la model card) | No disponible (truncado en la model card) |

Máquina de medida: 2 vCPU, 1 GB de RAM, sin GPU, onnxruntime 1.32 con proveedor CPU y pesos int8. El autotest sintético verifica el orden de profundidad de una esfera (centro más cercano que borde, borde más cercano que fondo).

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia es exclusivamente en CPU.
- RAM: el autor reporta un pico de aproximadamente 300 MB de RSS para el ejemplo medido, en una máquina de 1 GB.
- CPU: funciona en 2 vCPU; el cuello de botella es la inferencia del modelo de profundidad (2,63 s frente a 0,44 s del mallado en el ejemplo).
- GPU recomendadas: no aplica; no se documenta soporte CUDA.
- ¿Cabe en GPU de consumo? No aplica al pipeline tal como está publicado (ONNX CPU). Podría portarse a otros proveedores de onnxruntime, pero no se documenta.
- Opciones de despliegue: onnxruntime (proveedor CPU), script Python `img23d.py` con dependencias en `requirements.txt`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 2-4 segundos por imagen según el autor; el throughput por lotes no se declara.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Ejecución | Observaciones |
|---|---|---|---|---|---|---|
| 2d-to-3d-ai-converter | Reconstrucción por profundidad + mallado | 1 imagen | Malla GLB/OBJ/PLY/STL con colores de vértice | MIT | CPU, onnxruntime | Preserva textura y encuadre; no infiere caras ocultas |
| TripoSR | Generativo image-to-3D | 1 imagen | Malla 3D completa | No disponible en la información | GPU (típicamente CUDA) | Citado por el autor como alternativa para activos de 360 grados |
| TRELLIS | Generativo image-to-3D | 1 imagen | Activo 3D completo | No disponible en la información | GPU | Citado por el autor como alternativa generativa |
| Hunyuan3D | Generativo image-to-3D | 1 imagen | Activo 3D completo | No disponible en la información | GPU | Citado por el autor como alternativa generativa |

No se dispone de parámetros, contexto ni benchmarks comparables de las alternativas en la información proporcionada; la comparación se limita a la categoría funcional y al modo de ejecución.

## Limitaciones y advertencias

- La profundidad monocular aporta "una dimensión y media", no tres: el modelo no puede conocer lo que hay detrás del objeto. La opción `--solid` inventa una placa trasera, no observada.
- Estructuras finas (pelo, cables, barrotes de valla), superficies transparentes y superficies especulares se aplanan o se rompen; ningún modelo de profundidad resuelve esto desde una sola vista.
- No es un modelo generativo text-to-3D ni image-to-3D: no produce un activo de 360 grados con caras ocultas plausibles.
- El campo de visión se asume (`--fov`, por defecto 50 grados); una suposición incorrecta distorsiona la perspectiva de la malla.
- El recorte de siluetas depende de `--jump`; un valor mal ajustado puede dejar puentes entre primer plano y fondo o cortar geometría válida.
- La licencia MIT permite uso comercial, pero el modelo de profundidad subyacente (Depth Anything V2 Small) tiene su propia licencia que conviene verificar antes de un despliegue comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño declarado es 0.0 GB; se trata de una publicación reciente y sin validación comunitaria.
- El idioma declarado es inglés y la documentación está en inglés; no hay soporte multilingüe.
- Riesgo de alucinación geométrica limitado por diseño (no repinta la imagen), pero la geometría inferida puede ser incorrecta en escenas ambiguas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lynnir9009/2d-to-3d-ai-converter
- Depth Anything V2 (modelo base de profundidad): no se proporciona enlace en la información disponible
- TripoSR, TRELLIS y Hunyuan3D (alternativas generativas citadas): no se proporcionan enlaces en la información disponible
