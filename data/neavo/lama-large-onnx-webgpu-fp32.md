# neavo/LaMa-Large-ONNX-WebGPU-FP32

## Resumen

LaMa-Large-ONNX-WebGPU-FP32 es una exportación a ONNX del modelo de inpainting de imágenes AnimeMangaInpainting (dreMaz), pensada para la eliminación de texto y elementos en páginas de manga y cómic. El autor, neavo, no reentrena ni cuantiza los pesos originales: únicamente reexporta el grafo a un único fichero ONNX de 204,5 MB que funciona tanto en CPU como en WebGPU, con dos entradas (`image` y `mask`) y una salida (`inpainted`).

La relevancia del modelo está en su empaquetado: un solo artefacto FP32 que cubre ejecución en servidor y en navegador, con optimizaciones específicas en el cálculo de Fourier y en operaciones repetidas de forma, orientadas a acelerar la carga y la inferencia en CPU. Está validado con dimensiones dinámicas entre 64 y 1024 píxeles, incluyendo rectángulos horizontales y verticales, lo que lo hace útil para pipelines de traducción de manga donde los bocadillos tienen geometrías muy variadas.

La arquitectura subyacente es LaMa (Large Mask Inpainting), una red convolucional con módulo de atención basado en transformada de Fourier rápida, adecuada para rellenar regiones grandes y coherentes con la textura del dibujo. No es un modelo de lenguaje: no genera texto ni razona, y su ámbito es exclusivamente la edición de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LaMa (Large Mask Inpainting), red convolucional con atención por FFT |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible; el artefacto publicado es FP32 sin cuantizar |
| Idiomas soportados | no aplica (modelo de imagen, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | ONNX (fichero único `lama-large-fp32-unified-webgpu.onnx`, 204,5 MB) |

## Arquitectura y entrenamiento

El modelo base es AnimeMangaInpainting de dreMaz, un fine-tuning de LaMa orientado a ilustración y manga. LaMa emplea una red generativa convolucional con módulos de atención que operan en el dominio de la frecuencia mediante FFT, lo que permite propagar estructura y textura a través de máscaras grandes sin depender de un discriminador adversarial durante la inferencia. El resultado es una predicción densa por píxel que se compone únicamente dentro de la máscara.

Esta exportación no introduce reentrenamiento ni ajuste fino: neavo reexporta los pesos originales a ONNX y optimiza el grafo (cálculo de Fourier y operaciones de forma repetidas) para mejorar la carga y la velocidad en CPU. El autor declara una validación en 30 escenarios comparando CPU y WebGPU frente a la implementación original en PyTorch, con un error máximo por canal de aproximadamente 0,0342/255, aunque advierte de que no se garantiza una equivalencia bit a bit en hardware distinto. No se dispone de datos sobre volumen de entrenamiento, composición del dataset ni uso de técnicas de alineación.

## Capacidades

- Inpainting de imagen: rellena regiones marcadas por una máscara binaria con contenido coherente con el entorno.
- Eliminación de texto en páginas de manga y cómic, tarea para la que el modelo base fue ajustado.
- Soporte de dimensiones dinámicas: entradas de 64 a 1024 píxeles, incluyendo rectángulos horizontales y verticales.
- Composición selectiva: solo se sustituyen los píxeles dentro de la máscara; el resto de la imagen se conserva intacto.
- Ejecución unificada en CPU y WebGPU desde un único fichero ONNX, con dos entradas (`image` en float32 `[1,3,H,W]` normalizada 0–1 y `mask` en float32 `[1,1,H,W]` binaria).
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües ni generación de texto.

## Casos de uso

- Traducción de manga y cómic: el modelo borra el texto original de los bocadillos antes de que un pipeline de OCR y traducción inserte el texto nuevo, gracias a su ajuste específico sobre ilustración.
- Limpieza de scanlations: eliminación de rótulos, onomatopeyas y marcas de agua incrustadas en la página, con composición limitada a la máscara para no alterar el dibujo.
- Herramientas de edición en navegador: al ejecutarse en WebGPU desde un único ONNX, permite integrar un botón de "borrar objeto" en aplicaciones web sin backend de GPU dedicado.
- Preprocesado por lotes en servidor: con `onnxruntime` en CPU se puede procesar un volumen alto de páginas en pipelines de CI o scripts de conversión de bibliotecas.
- Restauración de ilustraciones digitales: relleno de zonas dañadas o con anotaciones en dibujos de línea y tramados, un dominio donde los modelos de inpainting fotográfico suelen fallar.
- Prototipado rápido en local: el tamaño reducido del artefacto (204,5 MB) y la ausencia de dependencias pesadas facilitan probar el modelo en portátiles sin GPU.
- Integración en editores gráficos de escritorio: mediante `onnxruntime-node` se puede añadir una herramienta de retoque por máscara en aplicaciones Electron.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta una validación de equivalencia numérica frente a PyTorch: 30 escenarios comparados en CPU y WebGPU, con un error máximo por canal de aproximadamente 0,0342/255.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el fichero FP32 ocupa 204,5 MB y el consumo en WebGPU depende de la resolución de entrada (hasta 1024×1024).
- GPU recomendadas: cualquier GPU con soporte WebGPU para el modo navegador; en servidor, GPU con soporte de `onnxruntime` (por ejemplo A100, H100 o RTX 4090) si se busca throughput alto, aunque el modelo es lo bastante pequeño para no requerirlas.
- GPU de consumo: cabe holgadamente en cualquier GPU de consumo reciente, e incluso en iGPU con WebGPU, dado el reducido tamaño del artefacto.
- Despliegue: `onnxruntime-node` (versión recomendada 1.31.1) con execution provider `cpu` o `webgpu`; también es utilizable desde `onnxruntime` en Python u otros bindings.
- Latencia y throughput: no disponibles. El autor solo indica que las optimizaciones priorizan la velocidad de carga e inferencia en CPU, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|
| LaMa-Large-ONNX-WebGPU-FP32 (este) | LaMa exportado a ONNX, FP32 | 204,5 MB (ONNX) | MIT | Hugging Face, ONNX |
| dreMaz/AnimeMangaInpainting | LaMa ajustado a manga, pesos originales | no disponible | MIT según la model card citada | Hugging Face |
| LaMa original (saicinpainting) | LaMa genérico | no disponible en la información disponible | no disponible | Repositorio original de referencia |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de imagen: no procesa texto, no responde a prompts y no tiene capacidades de razonamiento ni de agente.
- Dominio restringido: el ajuste está orientado a manga e ilustración; su comportamiento en fotografía real no está documentado.
- Equivalencia numérica no garantizada: el autor advierte de que la salida puede diferir ligeramente de PyTorch según el hardware, pese al error máximo declarado de 0,0342/255.
- Dependencia de versión: se recomienda `onnxruntime-node 1.31.1`; otras versiones pueden alterar el comportamiento de WebGPU o del fallback a CPU.
- Riesgo de artefactos en máscaras muy grandes o geometrías extremas fuera del rango validado (64–1024 píxeles).
- Licencia MIT heredada del modelo base según la model card original; conviene verificar los términos del modelo de origen antes de un uso comercial a gran escala.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que reduce la validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neavo/LaMa-Large-ONNX-WebGPU-FP32
- Modelo base: https://huggingface.co/dreMaz/AnimeMangaInpainting
- Implementación de referencia de la exportación (BallonsTranslator): https://github.com/dmMaze/BallonsTranslator
