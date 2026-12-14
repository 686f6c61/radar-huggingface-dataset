# ipsilondev/painterly-style-nets-onnx

## Resumen

painterly-style-nets-onnx es una colección de cinco redes de transferencia de estilo neuronal rápida (fast neural style) exportadas a formato ONNX, publicadas por el desarrollador ipsilondev. Cada red aplica un estilo pictórico concreto (oil-classic, watercolor-wash, baroque-dark, pastel-soft e ink-wash) a una imagen de entrada de cualquier resolución. El modelo no es un modelo generativo de propósito general: es un conjunto de transformadores de imagen a imagen pensados para un único consumidor, la aplicación Android PetRegal (com.ipsilondev.petregal).

La arquitectura sigue el trabajo de Johnson, Alahi y Fei-Fei (2016) sobre fast neural style, con una red TransformerNet y una pérdida perceptual basada en VGG16, tomando como referencia la implementación de los ejemplos de PyTorch (BSD-3-Clause). Las redes son de entrenamiento propio del autor y se distribuyen como cinco ficheros ONNX de 3,39 MB cada uno (16,93 MB en total), con pesos almacenados como inicializadores fp16 convertidos a float32 dentro del grafo, de modo que cualquier build de ONNX Runtime en CPU puede ejecutarlas sin kernels fp16.

La relevancia práctica es acotada pero clara: ofrece inferencia de transferencia de estilo ligera, determinista y portable (opset 17, entrada [1, 3, H, W] con H y W dinámicos múltiplos de 4) que cabe en dispositivos móviles y en CPU de escritorio. La model card indica que el estado es "full-recipe GPU-trained nets (r5)" y que quedan abiertas verificaciones de dos revisores y de latencia en teléfono de referencia, por lo que no debe considerarse una release final validada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TransformerNet (fast neural style, Johnson et al. 2016) con pérdida perceptual VGG16 |
| Parametros totales | no disponible (cinco ficheros de 3.385.209 bytes cada uno; el número de parámetros no se declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen a imagen; H y W dinámicos, múltiplos de 4) |
| Tipos de cuantizacion | pesos fp16 como inicializadores convertidos a float32 dentro del grafo ONNX; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX (opset 17); cinco ficheros .onnx |

## Arquitectura y entrenamiento

Cada red es una TransformerNet de estilo rápido: una red convolucional que transforma directamente la imagen de entrada en la imagen estilizada en una sola pasada, sin optimización por imagen en tiempo de inferencia. El entrenamiento usa la pérdida perceptual estándar de los ejemplos de PyTorch: una VGG16 preentrenada calcula pérdida de contenido y de estilo, con pesos de contenido 1e5 y de estilo 1e10 (los valores por defecto del ejemplo, mantenidos para los cinco estilos). El contrato ONNX es entrada `input` [1, 3, H, W] float32 RGB 0-255 y salida `output` [1, 3, H, W] float32 0-255, con H y W dinámicos múltiplos de 4.

Los datos de entrenamiento son COCO train2017 (118.287 imágenes), redimensionadas a 320 px de lado corto y recortadas al centro, con 59.000 iteraciones por estilo, batch 4, recortes aleatorios de 256 px con volteos (236.000 recortes), optimizador Adam con lr 1e-3 durante la primera mitad y decaimiento lineal hasta 1e-5, semilla 42 y unas 2,1 h por estilo en una RTX 3060. Las imágenes de estilo son cinco pinturas de dominio público (Starry Night, The Blue Boat, The Night Watch, Le Moulin de la Galette y The Great Wave off Kanagawa). La model card documenta dos incidencias: watercolor-wash se reanudó desde el checkpoint de 30.000 iteraciones tras un fallo en la 35.000, y los loaders de contenido cambian de memmap a FileCache a partir de baroque-dark sin alterar los recortes.

## Capacidades

- Transferencia de estilo pictórico imagen a imagen con cinco estilos predefinidos: oil-classic, watercolor-wash, baroque-dark, pastel-soft e ink-wash.
- Entrada de resolución dinámica (H y W múltiplos de 4), lo que permite procesar desde recortes pequeños hasta imágenes de 1024 px o más.
- Inferencia en CPU con ONNX Runtime sin necesidad de kernels fp16, gracias a la conversión interna de los inicializadores a float32.
- Ejecución determinista y ligera: cinco grafos de 3,39 MB cada uno, adecuados para integración en apps móviles y pipelines de imagen.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, visión semántica ni audio; es exclusivamente un transformador de imagen a imagen.

## Casos de uso

- Filtros de estilo en aplicaciones móviles: integración directa en apps Android como PetRegal, ejecutando los grafos ONNX en CPU con latencia de alrededor de 1 s en escritorio a 1024 x 724 y un objetivo de 12 s en teléfono de referencia.
- Procesamiento por lotes de retratos de mascotas: la model card cita 22 entradas de mascotas para evaluar la pérdida retenida, lo que encaja con un uso de generación de variantes estilizadas de un mismo retrato.
- Generación de avatares y contenido para redes: aplicar uno de los cinco estilos a fotos de usuario para producir imágenes listas para publicar sin dependencia de servicios en la nube.
- Previsualización de estilos en herramientas de edición: al ser grafos pequeños y rápidos, permiten mostrar varias propuestas de estilo sobre la misma imagen casi en tiempo real.
- Pipelines de imagen en servidor sin GPU: ONNX Runtime en CPU con 4 hilos ofrece alrededor de 0,96-1,0 s por imagen a 1024 x 724, suficiente para tareas de baja concurrencia.
- Investigación y docencia sobre transferencia de estilo: el código de entrenamiento (`training/train_style.py`), los ficheros de pérdida y la procedencia de las imágenes permiten reproducir el pipeline con licencias claras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, por no ser un modelo de lenguaje. La model card sí aporta métricas internas de pérdida y de fidelidad de la exportación:

| Metrica | oil-classic | watercolor-wash | baroque-dark | pastel-soft | ink-wash |
|---|---|---|---|---|---|
| Pérdida final contenido | 310546 | 183774 | 193586 | 230053 | 354214 |
| Pérdida final estilo | 104495 | 84080 | 81323 | 87217 | 140403 |
| Diff ORT vs PyTorch fp32, media | 0.0117 | 0.0108 | 0.0050 | 0.0106 | 0.0136 |
| Diff ORT vs PyTorch fp32, máx | 0.119 | 0.121 | 0.092 | 0.086 | 0.465 |
| Pérdida retenida vs r3 | 0.929 (-7,1 %) | 0.911 (-8,9 %) | 0.915 (-8,5 %) | 0.920 (-8,0 %) | 0.962 (-3,8 %) |

Además, la model card indica que la latencia en escritorio (ONNX Runtime CPU, 4 hilos, 1024 x 724) es de aproximadamente 0,96-1,0 s, dentro de ±3 % respecto a la versión r3, y que la deriva de color frente a r3 es de dE76 entre 0,26 y 0,57 en las medias del conjunto.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; en GPU, los grafos de 3,39 MB ocupan una fracción mínima de memoria, aunque no se documenta un requisito formal.
- GPU recomendadas: el entrenamiento se realizó en una RTX 3060; para inferencia no se especifica GPU concreta y la ruta validada es ONNX Runtime en CPU.
- Cabe en GPU de consumo: sí, con margen amplio, dado el tamaño de los ficheros; también en CPU de escritorio y, según el objetivo de latencia declarado, en teléfonos de referencia.
- Opciones de despliegue: ONNX Runtime (CPU validado); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: alrededor de 0,96-1,0 s por imagen a 1024 x 724 en CPU de escritorio con 4 hilos; el objetivo de latencia en teléfono de referencia (≤ 12 s a 1024 px) sigue abierto según la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Estilos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| painterly-style-nets-onnx | Fast neural style ONNX | 5 x 3,39 MB | 5 | BSD-3-Clause | Hugging Face |
| Ejemplos fast_neural_style de PyTorch | Fast neural style PyTorch | no disponible | según checkpoint | BSD-3-Clause | GitHub |
| Alternativas de style transfer en ONNX | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con otras alternativas de la misma categoría no está disponible en la información proporcionada; la referencia más directa es la implementación de los ejemplos de PyTorch, de la que este proyecto toma la arquitectura y la pérdida.

## Limitaciones y advertencias

- Modelo de nicho: la model card declara que la app PetRegal es su único consumidor, por lo que no está pensado ni validado como servicio general.
- Estado no final: la release r5 tiene pendientes la revisión de dos evaluadores (criterio "looks painted, fur and eyes readable" ≥ 80 % sobre 20 retratos CC0 distintos) y la comprobación de latencia en teléfono de referencia; la evaluación actual usó 4 fotos distintas, 22 entradas derivadas y un solo revisor.
- Sin benchmarks estándar ni validación externa; las métricas publicadas son internas y comparan contra la versión r3 del propio autor.
- Solo cinco estilos fijos; no admite estilos arbitrarios ni ajuste por imagen en tiempo de inferencia.
- No procesa texto, audio ni razonamiento; no dispone de tool calling ni capacidades de agente.
- Riesgo de artefactos y deriva de color en entradas muy distintas de las de entrenamiento (retratos de mascotas), aunque la deriva medida frente a r3 es pequeña.
- Licencia BSD-3-Clause: permite uso comercial con atribución y conservación del aviso de copyright; las imágenes de estilo son de dominio público, pero las imágenes de contenido COCO tienen licencias Flickr por imagen bajo los términos de COCO y no se incluyen en el repositorio.
- El repositorio figura con 0 descargas y 0 likes, sin señales de adopción ni mantenimiento por parte de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/ipsilondev/painterly-style-nets-onnx
- Ejemplos de fast neural style de PyTorch (referencia de arquitectura y pérdida): https://github.com/pytorch/examples/tree/main/fast_neural_style
- Paper de referencia (Johnson, Alahi, Fei-Fei 2016): no disponible en la información proporcionada
- Dataset COCO train2017: http://images.cocodataset.org
- Aplicación PetRegal (com.ipsilondev.petregal): no disponible enlace en la información proporcionada
