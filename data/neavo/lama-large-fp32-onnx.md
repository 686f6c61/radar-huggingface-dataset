# neavo/lama-large-fp32-onnx

## Resumen

LaMa-large-fp32-onnx es una exportación a formato ONNX del modelo de inpainting para manga y anime AnimeMangaInpainting, desarrollado originalmente por dreMaz. El trabajo de exportación lo firma el usuario neavo y no implica reentrenamiento ni cuantización: se parte de los pesos originales en FP32 y se optimizan las operaciones de cálculo de Fourier y las manipulaciones de formas repetidas para acelerar la carga y la inferencia en CPU, manteniendo además compatibilidad con WebGPU a través de un único fichero unificado.

El modelo resuelve la tarea de image inpainting: dado un par de tensores de entrada (imagen RGB y máscara binaria), predice el contenido de las regiones enmascaradas. Está especializado en ilustración y viñetas de manga, lo que lo hace relevante para herramientas de traducción y limpieza de globos de texto, restauración de escaneos y edición asistida de páginas.

La relevancia actual reside en su formato de despliegue: un solo archivo ONNX de 204,5 MB que funciona tanto en CPU como en WebGPU mediante `onnxruntime-node`, lo que permite integrar inpainting de calidad en aplicaciones de escritorio y web sin depender de PyTorch ni de GPU dedicada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | red de inpainting basada en LaMa (no disponible el detalle exacto de capas en la información proporcionada) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada `[1,3,H,W]`) |
| Tipos de cuantización | ninguno; exportación en FP32 sin cuantizar |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | ONNX (`lama-large-fp32-unified-webgpu.onnx`, 204,5 MB) |

## Arquitectura y entrenamiento

El modelo es una exportación ONNX de los pesos originales de dreMaz/AnimeMangaInpainting, un modelo de inpainting orientado a manga y anime. No se ha reentrenado ni ajustado: la intervención del autor de esta ficha se limita a la conversión de formato y a la optimización de dos áreas concretas del grafo, el cálculo de Fourier y las operaciones repetidas sobre formas, con el objetivo de mejorar los tiempos de carga e inferencia en CPU.

La red opera con dos entradas: `image` en float32 con forma `[1,3,H,W]` y rango 0–1, y `mask` en float32 con forma `[1,1,H,W]` donde el valor 1 indica la región a reparar. La salida `inpainted` es un tensor float32 `[1,3,H,W]`. Se admite tamaño dinámico: las dimensiones se rellenan hasta múltiplos de 64, se infiere y se recorta al tamaño original, sintetizando únicamente los píxeles dentro de la máscara y conservando intacto el resto de la imagen. El autor indica haber validado dimensiones entre 64 y 1024, incluyendo rectángulos horizontales y verticales. El flujo de exportación se apoya en la implementación de referencia de BallonsTranslator.

## Capacidades

- Image inpainting sobre ilustración, manga y anime: reconstruye regiones enmascaradas a partir del contexto visual circundante.
- Entrada de máscara binaria explícita, lo que permite control preciso de qué píxeles se regeneran.
- Tamaños de entrada dinámicos entre 64 y 1024 píxeles, con soporte de rectángulos horizontales y verticales.
- Ejecución en CPU y en WebGPU desde un único fichero ONNX, con retroceso a CPU para operaciones auxiliares de coeficientes y formas.
- Composición selectiva: solo se sustituyen los píxeles dentro de la máscara, preservando el original fuera de ella.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un modelo de visión para inpainting.

## Casos de uso

- Limpieza de globos de texto en traducción de manga: se enmascara el texto original y el modelo rellena el fondo de la viñeta, dejando espacio limpio para rotular la traducción; es el flujo para el que se diseñó el modelo base y el que motiva la integración en BallonsTranslator.
- Restauración de escaneos con ruido o marcas: se enmascaran manchas, sellos de agua o artefactos de digitalización y el modelo reconstruye la ilustración subyacente respetando trazos y tramas.
- Edición asistida en aplicaciones de escritorio: al ejecutarse en CPU con `onnxruntime-node`, puede incorporarse a un editor local sin requerir GPU ni dependencias de PyTorch.
- Herramientas web de retoque: el modo WebGPU permite inpainting interactivo en el navegador con el mismo archivo que se usa en servidor o escritorio.
- Eliminación de objetos en ilustración digital: el usuario pinta una máscara sobre un elemento no deseado y el modelo rellena con el estilo y la textura del entorno.
- Preparación de datasets de visión: eliminación automatizada de texto superpuesto o anotaciones en imágenes de entrenamiento antes de reutilizarlas.
- Limpieza por lotes en pipelines de prepublicación: procesar páginas escaneadas para eliminar marcas de imprenta o numeración antes del montaje final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta una validación de fidelidad numérica frente a la implementación original en PyTorch: en 30 escenarios comparados en CPU y WebGPU, la diferencia máxima por canal fue de aproximadamente 0,0342 sobre 255. Se advierte de que no se garantiza una coincidencia bit a bit en hardware distinto.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el fichero pesa 204,5 MB en FP32 y el consumo en GPU depende de la resolución de entrada, que puede llegar a 1024 píxeles por lado.
- GPU recomendadas: no se especifican modelos concretos; el autor valida el modo WebGPU, por lo que cualquier GPU con soporte WebGPU en el navegador o en el runtime debería servir.
- CPU: el modelo está optimizado explícitamente para inferencia en CPU, que es el modo por defecto en los ejemplos del autor.
- GPU de consumo: no hay datos publicados sobre modelos concretos (RTX 4090, etc.); al tratarse de un modelo de 204,5 MB, es razonable esperar que quepa en cualquier GPU de consumo, pero no se ha confirmado en la información disponible.
- Despliegue: `onnxruntime-node` (versión recomendada 1.31.1), con execution providers `cpu` o `webgpu`. No hay indicios de soporte probado en vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| neavo/lama-large-fp32-onnx | Inpainting manga/anime | 204,5 MB (FP32) | ONNX | MIT | Exportación optimizada para CPU y WebGPU |
| dreMaz/AnimeMangaInpainting | Inpainting manga/anime | no disponible | PyTorch (pesos originales) | MIT según la model card original | Modelo base del que deriva esta exportación |
| LaMa original (SAI-ML) | Inpainting general | no disponible en la información proporcionada | PyTorch | no disponible en la información proporcionada | Referencia arquitectónica; no se dispone de datos comparativos verificados |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: está entrenado para manga y anime; su comportamiento en fotografía real o ilustración de otro estilo no está documentado.
- Riesgo de artefactos en regiones grandes o con estructura compleja (tramas, líneas finas, texto denso), inherente a los modelos de inpainting.
- El autor no garantiza resultados idénticos bit a bit entre hardware distintos; la validación numérica se hizo sobre 30 escenarios concretos.
- No es un modelo de lenguaje: no procesa texto, no admite instrucciones en lenguaje natural ni tool calling.
- Tamaño de entrada validado entre 64 y 1024 píxeles; fuera de ese rango el comportamiento no está confirmado.
- Licencia MIT, que permite uso comercial, pero la model card remite a la licencia del modelo original y al código de referencia de BallonsTranslator; conviene verificar las condiciones de esas fuentes antes de un despliegue comercial.
- El repositorio no incluye pipeline declarado ni idiomas; la integración debe hacerse manualmente con `onnxruntime`.
- El modelo se publicó con 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/neavo/lama-large-fp32-onnx
- Modelo base: https://huggingface.co/dreMaz/AnimeMangaInpainting
- Implementación de referencia (BallonsTranslator): https://github.com/dmMaze/BallonsTranslator
