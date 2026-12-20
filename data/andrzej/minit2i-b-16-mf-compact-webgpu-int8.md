# andrzej/MiniT2I-B-16-MF-compact-webgpu-int8

## Resumen

MiniT2I-B-16-MF-compact-webgpu-int8 es una conversión a ONNX e int8 del modelo de generación de imágenes MiniT2I-B-16-MF-compact, un text-to-image compacto basado en Mean Flow (una formulación de flow matching que permite generar imágenes en muy pocos pasos). El modelo original lo desarrolla lox9973 a partir de la arquitectura MiniT2I de Xianbang Wang, Hanhong Zhao, Yiyang Lu, Kangyang Zhou, Linrui Ma y Kaiming He. Esta versión concreta es un espejo (mirror) no modificado de la conversión publicada por cfahlgren1, orientada a ejecutarse íntegramente en el navegador mediante onnxruntime-web con el backend WebGPU.

El interés de esta variante radica en que empaqueta el codificador de texto (T5) y los cuatro pasos de Mean Flow en un único grafo ONNX, con pesos almacenados en int8 que se descomprimen a fp16 dentro del grafo. Esto reduce el tamaño de descarga a unos 0,3 GB y permite generar una imagen de 512 × 512 píxeles en aproximadamente 0,55 segundos en Chrome sobre un Apple M3 Max, sin servidor ni GPU dedicada en la nube.

La licencia es MIT, lo que facilita su integración en aplicaciones web comerciales. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se dispone de información sobre idiomas soportados ni de resultados de benchmarks publicados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de difusión con Mean Flow (text-to-image), empaquetado como grafo ONNX único con codificador T5 incluido |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de texto tokenizada con T5, secuencia de 256 tokens según el ejemplo de inferencia) |
| Tipos de cuantización | int8 (pesos) con dequantización a fp16 dentro del grafo; T5 en fp32 por rango dinámico |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (`minit2i.onnx` + `minit2i.onnx.data`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MiniT2I, un text-to-image basado en Mean Flow, una variante de flow matching que aprende un campo de velocidad medio y permite muestrear en muy pocos pasos (en esta conversión se fijan cuatro pasos). El grafo ONNX integra el codificador de texto T5 y el transformer de imagen, de modo que la inferencia recibe `input_ids`, `attention_mask` y un tensor de ruido gaussiano estándar multiplicado por 2, y devuelve directamente la imagen en el rango [-1, 1].

La conversión aplica varias decisiones técnicas destacables: cuantización int8 por columna de salida en todos los pesos de matmul y en la tabla de embeddings de T5, seguida de `DequantizeLinear` y cast a fp16; precisión mixta con T5 en fp32 (sus estados ocultos alcanzan ~286.000, por encima del límite de fp16 de 65.504) y el transformer de imagen en fp16 con RMSNorm a prueba de desbordamiento; tablas precalculadas (ángulos RoPE, embeddings de posición, sesgo de posición de T5 y tokens fijos de timestep y guidance) incrustadas como constantes; y ajustes fijos de guidance scale 12, intervalo de guidance [0.2, 0.8] y cuatro pasos, coincidiendo con el modelo original. La diferencia de precisión frente al pipeline PyTorch en fp32 es de 8–13 niveles sobre 255 por píxel en Chrome WebGPU, y el int8 añade 2,9 de media. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre el dataset utilizado.

## Capacidades

- Generación de imágenes text-to-image a 512 × 512 píxeles a partir de una descripción textual.
- Inferencia en un único grafo ONNX: el codificador de texto T5 y los cuatro pasos de Mean Flow están incluidos, sin necesidad de orquestar varios modelos.
- Ejecución en navegador mediante onnxruntime-web con backend WebGPU.
- Pesos int8 con dequantización interna a fp16, lo que reduce el tamaño de descarga sin penalizar la velocidad según el autor.
- Ajustes de muestreo fijos (guidance scale 12, intervalo [0.2, 0.8], cuatro pasos), lo que simplifica la API pero limita el control fino sobre el proceso de generación.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión de entrada ni audio.

## Casos de uso

- Generación de imágenes en el navegador sin backend: el modelo se carga con onnxruntime-web y WebGPU, de modo que una aplicación web puede producir imágenes 512 × 512 en ~0,55 s en un Apple M3 Max sin enviar datos a un servidor, lo que resulta adecuado para privacidad y para reducir costes de infraestructura.
- Herramientas de creación de prototipos y demos interactivas: al caber en un grafo de ~0,3 GB, se puede incrustar en una Space de Hugging Face o en una página estática para que el usuario escriba un prompt y vea el resultado al instante.
- Generación de miniaturas y assets para interfaces: la resolución fija de 512 × 512 y la latencia subsegundo en hardware consumer permiten producir ilustraciones de apoyo, avatares o fondos en flujos de diseño.
- Aplicaciones educativas y de experimentación con modelos generativos: el formato ONNX único y la licencia MIT facilitan su uso en cursos y talleres para explicar flow matching y cuantización int8 sin requerir GPU dedicada.
- Edición asistida por prompt en clientes ligeros: integrado en una app de escritorio o web (Electron, PWA), el modelo puede generar variaciones de una imagen a partir de descripciones textuales sin depender de APIs externas.
- Pruebas de concepto de pipelines text-to-image en producción: sirve como baseline cuantizado para comparar calidad y latencia frente a modelos mayores antes de escalar a infraestructura con GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta métricas de rendimiento y precisión de la conversión: ~0,55 s por imagen en Chrome sobre un Apple M3 Max, diferencia de 8–13 niveles sobre 255 por píxel frente al pipeline PyTorch fp32 en Chrome WebGPU, y 2,9 niveles adicionales de media atribuibles a la cuantización int8.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo pesa 0,3 GB y el grafo se ejecuta en WebGPU, por lo que el consumo de memoria depende del navegador y de la GPU. Como referencia, el modelo original en fp16 ocuparía aproximadamente el doble.
- GPU recomendadas: el autor reporta funcionamiento en Apple M3 Max con Chrome; no se especifican requisitos mínimos ni pruebas en GPUs NVIDIA o AMD.
- Compatibilidad con GPU consumer: sí, siempre que el navegador y el sistema operativo soporten WebGPU; no se detallan modelos concretos.
- Opciones de despliegue: onnxruntime-web con backend WebGPU (documentado); al ser un grafo ONNX estándar, también podría ejecutarse con onnxruntime en otros entornos, aunque no se documenta.
- Latencia y throughput estimados: ~0,55 s por imagen de 512 × 512 en Chrome sobre Apple M3 Max; no se dispone de datos de throughput en otras plataformas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniT2I-B-16-MF-compact-webgpu-int8 (este) | no disponible | texto tokenizado T5, 256 tokens | ~0,55 s/imagen en M3 Max; 4 pasos fijos | MIT | ONNX en HF, ejecución en navegador |
| lox9973/MiniT2I-B-16-MF-compact | no disponible | texto tokenizado T5 | no disponible | MIT (según el modelo base) | HF |
| cfahlgren1/MiniT2I-B-16-MF-compact-webgpu-int8 | no disponible | texto tokenizado T5 | ~0,55 s/imagen en M3 Max | MIT | HF (origen del espejo) |
| Otros text-to-image compactos (p. ej. SD-Turbo, SDXL-Turbo) | no disponible en la información proporcionada | prompts de texto | no disponible | licencias variables | HF |

No se dispone de datos suficientes para comparar parámetros, contexto y rendimiento con alternativas de la misma categoría; la comparativa se limita a las variantes del propio MiniT2I.

## Limitaciones y advertencias

- Resolución fija de 512 × 512 píxeles; no se documenta soporte para otras resoluciones.
- Ajustes de muestreo fijos (guidance scale 12, intervalo [0.2, 0.8], cuatro pasos), lo que impide ajustar la fidelidad al prompt o el número de pasos sin reexportar el grafo.
- La cuantización int8 introduce una degradación media de 2,9 niveles sobre 255 por píxel frente a fp16, y la ejecución en WebGPU añade 8–13 niveles frente al pipeline fp32 de PyTorch.
- El codificador T5 se ejecuta en fp32 por el rango dinámico de sus estados ocultos, lo que limita el ahorro de memoria en esa parte del grafo.
- No se dispone de información sobre sesgos, idiomas soportados ni calidad en prompts fuera del inglés.
- Riesgo de alucinación visual y de interpretación errónea de prompts ambiguos, inherente a los modelos text-to-image; no se documentan evaluaciones al respecto.
- Licencia MIT: permite uso comercial, pero el aviso de licencia original está en `LICENSE-MiniT2I.txt` y debe conservarse.
- Repositorio espejo con 0 descargas y 0 likes; conviene verificar la integridad frente al repositorio original de cfahlgren1 antes de usarlo en producción.
- Dependencia de WebGPU: navegadores o dispositivos sin soporte WebGPU no podrán ejecutar el grafo con el backend documentado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/andrzej/MiniT2I-B-16-MF-compact-webgpu-int8
- Repositorio original (espejo): https://huggingface.co/cfahlgren1/MiniT2I-B-16-MF-compact-webgpu-int8
- Modelo compacto base: https://huggingface.co/lox9973/MiniT2I-B-16-MF-compact
- Paper de MiniT2I: https://peppaking8.github.io/minit2i/
- Demo en el navegador (Space): https://huggingface.co/spaces/cfahlgren1/imagine
- Documentación de onnxruntime-web: https://onnxruntime.ai/docs/tutorials/web/
- Perfil del autor del modelo compacto: https://huggingface.co/lox9973
