# junpyungk/Animagine-XL-4.0-INT8

## Resumen

Animagine-XL-4.0-INT8 es una versión compacta de un modelo de generación de imágenes derivado de cagliostrolab/animagine-xl-4.0, publicado por el usuario junpyungk. Se trata de un modelo de difusión del tipo Stable Diffusion XL, especializado en ilustración de estilo anime, cuyos pesos del UNet han sido cuantizados parcialmente a INT8 para reducir el espacio de almacenamiento.

La conversión afecta a 700 pesos Linear de los bloques transformer del UNet, que pasan de FP16 a INT8 con cuantización por canal de salida. El resto de los pesos del UNet permanece en FP16 y no hubo reentrenamiento. El resultado es un repositorio de 3,0 GB que requiere cargadores específicos del proyecto Kitshot para su uso.

La relevancia de esta ficha es limitada: se trata de una conversión técnica de terceros sobre un modelo ya existente, sin benchmarks publicados, con licencia OpenRAIL++ (con restricciones de uso en el anexo A) y con un formato propietario que solo funciona con versiones concretas de una herramienta en desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión latente, UNet de Stable Diffusion XL (con bloques transformer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo texto-a-imagen) |
| Tipos de cuantizacion | INT8 por canal de salida en 700 pesos Linear del UNet; FP16 en el resto de pesos del UNet |
| Idiomas soportados | no disponibles (modelo de imagen con prompts, idioma no especificado) |
| Licencia | OpenRAIL++ (CreativeML Open RAIL++-M, con restricciones del Attachment A) |
| Formato de pesos | safetensors (weights.safetensors por componente, con config.json y manifest.json) |

## Arquitectura y entrenamiento

El modelo base es cagliostrolab/animagine-xl-4.0, un SDXL fine-tuneado para ilustración de estilo anime. Esta derivada conserva la arquitectura de difusión latente de SDXL: UNet con bloques transformer, codificación textual (dos text encoders), VAE y scheduler; sin embargo, únicamente el UNet está incluido en este repositorio, mientras que los componentes restantes (scheduler, tokenizers, text encoders y VAE) deben obtenerse del snapshot fijado de cagliostrolab/animagine-xl-4.0 (revisión `2b7c1b397761bf5bd3cc42e5b39ec99314a75a96`).

No hay reentrenamiento ni ajuste fino posterior a la cuantización. La conversión convierte 700 pesos Linear de los bloques transformer del UNet a INT8 por canal de salida, conserva los sesgos y redondea las escalas por canal a FP16 antes de cuantizar. El formato resultante (format version 1) requiere un cargador compatible con Kitshot 1.2.0 (árbol de desarrollo basado en el commit 3a2c58c) con las features FEAT-037, sobre Windows con torch 2.15.0+cu132 y diffusers 0.42.1. Las comprobaciones de píxeles RGB con semilla fija y de calidad coincidieron con la conversión en tiempo de ejecución en una RTX 4080; otras GPUs y versiones de software no están verificadas.

## Capacidades

- Generación de imágenes a partir de prompts de texto (pipeline texto-a-imagen).
- Estilo anime e ilustración, heredado del modelo base animagine-xl-4.0.
- Uso con prompts negativos y parámetros de muestreo del pipeline SDXL.
- Compatibilidad con redibujado de referencia mediante IP-Adapter, siempre que se usen las dependencias IP-Adapter sin cambios.
- No ofrece tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo de imagen, no de lenguaje).
- No se documentan capacidades de visión, audio ni edición de imagen más allá del flujo estándar de difusión.
- Requiere un cargador específico (Kitshot 1.2.0 dev tree) para interpretar el formato compacto de pesos.

## Casos de uso

- Generación de ilustraciones de personajes anime: el modelo acepta prompts de estilo anime y produce imágenes con la estética de animagine-xl-4.0, sirviendo como base para prototipos de arte conceptual.
- Redibujado guiado por imagen de referencia: con las dependencias IP-Adapter intactas, puede usarse para variaciones o redibujados condicionados por una imagen, útil en flujos de dirección de arte.
- Investigación sobre cuantización de modelos de difusión: el repositorio documenta el procedimiento de conversión (exporter y codec con SHA-256) y permite reproducir el experimento con el script `python -m scripts.export_quantized_models animagine SNAPSHOT NEW_DIRECTORY --device cuda`, lo que lo hace adecuado para estudiar el impacto de INT8 en el UNet de SDXL.
- Despliegue en entornos con presupuesto de VRAM reducido: al comprimir 700 pesos Linear a INT8, el modelo puede caber en GPUs de gama media como la RTX 4080 usada en la verificación del autor, siempre que se disponga del cargador Kitshot.
- Prototipado de pipelines de imagen en local: el repositorio de 3,0 GB es manejable para descarga y experimentación en una máquina de desarrollo, frente al tamaño del SDXL completo en FP16.
- Evaluación de calidad frente al modelo base: al conservar el resto de componentes en FP16 y solo cuantizar una parte del UNet, permite medir diferencias perceptivas (píxeles RGB con semilla fija) frente a cagliostrolab/animagine-xl-4.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la documentación; el repo ocupa 3,0 GB en disco y requiere además los componentes del snapshot upstream (text encoders, VAE, scheduler), lo que incrementa el consumo en memoria.
- GPU recomendadas: RTX 4080 (única verificada por el autor para comprobaciones de píxeles y calidad). Otras GPUs no están verificadas.
- Cabe en consumer GPU: sí, al menos en una RTX 4080 según la model card; no se confirma compatibilidad con GPUs de gama inferior.
- Opciones de despliegue: Kitshot 1.2.0 (árbol de desarrollo basado en 3a2c58c, con FEAT-037), Windows, torch 2.15.0+cu132 y diffusers 0.42.1. No se indican soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de difusión).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Animagine-XL-4.0-INT8 (junpyungk) | SDXL cuantizado parcialmente INT8 | no disponible (700 pesos Linear a INT8) | no aplica | sin benchmarks publicados | OpenRAIL++ | Hugging Face, repo 3,0 GB |
| cagliostrolab/animagine-xl-4.0 | SDXL completo FP16 | no disponible | no aplica | referencia del autor (sin cifras) | OpenRAIL++ | Hugging Face |
| Otros SDXL fine-tune anime | SDXL completo | no disponible | no aplica | no disponible | variable | Hugging Face |

No se dispone de datos numéricos de benchmarks ni de parámetros exactos para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Licencia OpenRAIL++ (CreativeML Open RAIL++-M) con restricciones de uso del Attachment A: es obligatorio notificar las restricciones a usuarios posteriores e incluirlas como cláusulas exigibles en cualquier acuerdo de distribución o uso del modelo o sus derivados. Leer LICENSE y TERMS.md antes de usar o redistribuir.
- El modelo solo contiene el UNet cuantizado; no es autocontenido: requiere el snapshot fijado de cagliostrolab/animagine-xl-4.0 para scheduler, tokenizers, text encoders y VAE, y las dependencias IP-Adapter sin cambios para redibujados de referencia.
- Formato propietario (format version 1) dependiente de Kitshot 1.2.0 development tree; versiones anteriores no lo soportan. El procedimiento exige Windows, torch 2.15.0+cu132 y diffusers 0.42.1.
- Verificación limitada a una RTX 4080; otras GPUs y versiones de software no están verificadas, por lo que puede haber diferencias de calidad o fallos de carga.
- Sin reentrenamiento tras la cuantización: existe riesgo de degradación de calidad frente al modelo FP16 original, no medido públicamente.
- Sin benchmarks publicados ni documentación de sesgos del modelo base en esta ficha.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.
