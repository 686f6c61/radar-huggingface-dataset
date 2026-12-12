# ahmadsy/arabic-ocr-nano

## Resumen

arabic-ocr-nano es un sistema de OCR especializado en texto impreso en árabe, desarrollado por el usuario ahmadsy. Resuelve el problema de digitalizar páginas impresas en árabe devolviendo el texto en orden de lectura junto con las cajas delimitadoras de cada línea. Su propuesta principal es la eficiencia extrema: todo el sistema suma 1,85 millones de parámetros (7,5 MB) y procesa una página en aproximadamente 0,6 segundos sobre una CPU convencional usando ONNX Runtime.

El sistema se compone de dos modelos entrenados desde cero: un detector de líneas basado en U-Net (0,93M parámetros) que predice el núcleo de cada línea y deriva las cajas a partir de la máscara de texto, y un reconocedor CRNN-CTC (0,92M parámetros) que opera sobre recortes de línea de 32 píxeles de alto con un vocabulario de 642 tokens que cubre letras árabes con harakat, dígitos, puntuación y caracteres latinos. El orden de lectura (columnas, versos, tablas simples) se resuelve mediante reglas aplicadas sobre las cajas de línea.

Es relevante ahora por su orientación a despliegue en CPU y en dispositivos edge: el autor declara un CER inferior al de Tesseract 5.4 y PP-OCRv5 en todos los conjuntos impresos externos evaluados en sus pruebas de held-out, manteniendo un tamaño de descarga mínimo y sin dependencia de PyTorch en el modo ONNX. La licencia de los pesos (CC BY-SA 4.0) permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: detector U-Net (líneas) + reconocedor CRNN-CTC (conv trunk + BiLSTM) |
| Parametros totales | 1,85M (0,93M detector + 0,92M reconocedor) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a texto, no autoregresivo) |
| Tipos de cuantizacion | ONNX fp32, ONNX int8 (pesos dinámicos) |
| Idiomas soportados | árabe (ar); el vocabulario incluye además caracteres latinos |
| Licencia | pesos CC BY-SA 4.0; código MIT |
| Formato de pesos | safetensors (PyTorch state dicts), ONNX fp32, ONNX int8 |

## Arquitectura y entrenamiento

El sistema sigue un diseño en cascada clásico de OCR. La primera etapa es un detector U-Net que recibe la imagen de página en escala de grises (tinta = 1, es decir `(255 - gray) / 255`), con altura y anchura múltiplos de 16, y produce un mapa de logits con la mitad de resolución que, tras aplicar sigmoid, representa el núcleo de cada línea de texto; las cajas se derivan de la máscara resultante. La segunda etapa es un reconocedor CRNN-CTC que toma recortes de línea normalizados a 32 píxeles de alto y anchura múltiplo de 4, y emite logits `[B, W/2, 642]` que se decodifican con CTC voraz (blank 0) leyendo los frames de derecha a izquierda, coherente con la dirección de escritura árabe.

Ambos modelos se entrenaron desde cero según indica el autor, aunque la información disponible no detalla el número de tokens ni la composición exacta del dataset de entrenamiento. El vocabulario de 642 tokens incluye letras árabes con harakat, dígitos, puntuación y caracteres latinos, y se distribuye como `vocab.json` para permitir la decodificación en otros lenguajes de programación. El orden de lectura no lo aprende el modelo, sino que se resuelve con reglas sobre las cajas de línea (columnas, versos y tablas simples). No se menciona uso de RLHF ni DPO, algo esperable en un modelo discriminativo de OCR.

## Capacidades

- Reconocimiento de texto impreso en árabe a nivel de página completa, devolviendo texto en orden de lectura.
- Detección de líneas de texto con cajas delimitadoras por línea (coordenadas izquierda, superior, derecha, inferior).
- Manejo de letras árabes con harakat, dígitos, puntuación y caracteres latinos presentes en el vocabulario.
- Orden de lectura para disposiciones complejas: columnas, versos y tablas simples mediante reglas sobre las cajas.
- Inversión automática de imágenes con texto claro sobre fondo oscuro.
- Inferencia en CPU sin PyTorch mediante ONNX Runtime, y también en GPU (onnxruntime-gpu).
- Exportación y ejecución multiplataforma: Python, C++, C#, Java, JS y móvil a través del contrato ONNX.
- Ajuste fino (fine-tuning) del reconocedor sobre datos propios usando los pesos safetensors.
- No dispone de tool calling, razonamiento multi-paso ni capacidades multimodales más allá de la lectura de imágenes.

## Casos de uso

- Digitalización masiva de archivos impresos en árabe: el sistema procesa páginas a ~0,6 s por página en CPU, lo que permite digitalizar lotes grandes en servidores sin GPU y con un consumo de memoria mínimo.
- Digitalización en dispositivos edge y móviles: con pesos int8 de 0,96 MB por componente, puede integrarse en aplicaciones móviles o embebidas que necesiten OCR árabe sin conectividad.
- Procesamiento de documentos escaneados en pipelines ETL: la salida JSONL con texto y cajas por línea facilita la indexación en motores de búsqueda o bases de datos documentales.
- Extracción de texto de PDF renderizados y capturas de pantalla: el modelo acepta cualquier imagen de página en escala de grises, incluyendo renders de PDF y screenshots.
- Digitalización de prensa histórica o literatura con disposición en columnas y versos, donde las reglas de orden de lectura resuelven la secuencia correcta.
- Procesamiento de tablas simples y documentos administrativos: la detección de líneas y el orden por reglas permiten extraer filas de texto estructuradas.
- Preprocesamiento para modelos de lenguaje: usar el OCR como primera etapa para convertir documentos árabes en texto que alimente pipelines de RAG o análisis posteriores.
- Ajuste fino para dominios específicos (por ejemplo, formularios o tipografías concretas) usando los pesos safetensors del reconocedor.

## Benchmarks y rendimiento

Resultados declarados por el autor (CER en %, marcas diacríticas eliminadas; no verificados de forma independiente):

| Conjunto de datos (held-out) | CER (%) |
|---|---|
| SARD (held-out) | 1,6 |
| KITAB-Bench hindawi (held-out) | 11,5 |
| Misraj documentos reales (held-out) | 24,0 |

Rendimiento por backend medido por el autor sobre las primeras 30 páginas de cada conjunto (portátil i7-10850H / Quadro RTX 3000):

| Backend | CER misraj | CER hindawi | CER SARD | s/página en CPU |
|---|---|---|---|---|
| PyTorch (GPU, fp16) | 15,42 | 8,77 | 1,50 | 0,19–0,35 en GPU |
| PyTorch (CPU, fp32) | 15,40 | 8,76 | 1,50 | 0,88–1,11 |
| ONNX fp32 (CPU) | 15,40 | 8,76 | 1,50 | 0,56–0,68 |
| ONNX int8 (CPU) | 15,90 | 8,77 | 1,52 | 0,95–1,08 |

El autor indica que ONNX fp32 iguala el CER de PyTorch y que los ficheros int8, aunque son 4 veces más pequeños, no resultaron más rápidos en su CPU y añaden hasta 0,5 puntos de CER.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño (1,85M parámetros, 7,5 MB) es despreciable incluso en GPU.
- GPU recomendadas: cualquier GPU compatible con onnxruntime-gpu o PyTorch; el autor midió con una Quadro RTX 3000. No requiere GPU de gama alta.
- Cabe en cualquier GPU de consumo e incluso en CPU: el modo ONNX fp32 en CPU rinde a 0,56–0,68 s por página.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, Java, JS, móvil), PyTorch (CPU/GPU) para inferencia y fine-tuning; el paquete se instala con extras `[onnx]` o `[torch]`.
- Latencia y throughput: ~0,6 s por página en CPU con ONNX fp32; 0,19–0,35 s por página en GPU con PyTorch fp16 según el autor.
- Memoria: los pesos int8 ocupan 0,96 MB por componente, lo que permite despliegues en entornos con restricciones severas de almacenamiento.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | CER en impresos (según autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| arabic-ocr-nano | OCR pipeline (U-Net + CRNN-CTC) | 1,85M | no aplica | inferior a Tesseract 5.4 y PP-OCRv5 en los conjuntos evaluados por el autor | CC BY-SA 4.0 (pesos), MIT (código) | Hugging Face |
| Tesseract 5.4 | OCR clásico | no disponible | no aplica | superior según el autor | Apache 2.0 | open source |
| PP-OCRv5 | OCR pipeline (PaddleOCR) | no disponible | no aplica | superior según el autor | Apache 2.0 | open source |
| Modelos VLM de OCR de gran tamaño | Vision-language models | cientos de millones a miles de millones | variable | el autor indica que son más precisos | variable | variable |

El autor señala que los modelos VLM de OCR de gran tamaño siguen siendo más precisos que arabic-ocr-nano, por lo que la comparativa se orienta a eficiencia y despliegue en CPU/edge frente a Tesseract y PP-OCRv5.

## Limitaciones y advertencias

- Solo cubre texto impreso; no se declara soporte para escritura manuscrita.
- El CER en documentos reales (Misraj) es del 24,0 % en la evaluación del autor, notablemente superior al de conjuntos más limpios (SARD, 1,6 %), lo que indica degradación en escaneos reales.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false`).
- El orden de lectura depende de reglas heurísticas sobre las cajas, por lo que disposiciones complejas (tablas anidadas, maquetación irregular) pueden producir secuencias incorrectas.
- El vocabulario está limitado a 642 tokens; caracteres fuera de ese conjunto (símbolos especiales, otras escrituras) no se reconocerán correctamente.
- La licencia CC BY-SA 4.0 de los pesos es copyleft: las obras derivadas deben distribuirse bajo la misma licencia, lo que puede condicionar su integración en productos propietarios; el código es MIT.
- No dispone de tool calling, agentes ni razonamiento multi-paso; es un componente de OCR puro.
- El modo int8 añade hasta 0,5 puntos de CER y no aporta velocidad en la CPU medida por el autor.
- Riesgo de alucinación bajo en un modelo discriminativo CTC, pero pueden aparecer errores de sustitución en tipografías o escaneos de baja calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmadsy/arabic-ocr-nano
- Demo (Space): https://huggingface.co/spaces/ahmadsy/arabic-ocr-nano-demo
- README en árabe: https://huggingface.co/ahmadsy/arabic-ocr-nano/blob/main/README.ar.md
- Conjunto SARD (referenciado en benchmarks): no disponible en la información proporcionada
- KITAB-Bench (referenciado en benchmarks): no disponible en la información proporcionada
- Misraj (referenciado en benchmarks): no disponible en la información proporcionada
