# mobilint/swinv2_small_window8_256_ms_in1k

## Resumen

`mobilint/swinv2_small_window8_256_ms_in1k` es un modelo de clasificacion de imagenes basado en Swin Transformer V2 (variante small, ventana de atencion de 8 y resolucion de entrada de 256 px), originalmente entrenado por timm sobre ImageNet-1k y republicado por Mobilint en formato MXQv7 para su toolchain de despliegue. No es un modelo generativo: su unica tarea es asignar una de las 1000 clases de ImageNet a una imagen.

La relevancia de esta publicacion es practica: Mobilint empaqueta el checkpoint en su formato propietario MXQ con un informe de verificacion reproducible (release check 1.5.1) que documenta una precision top-1 de 0,83754 sobre las 50.000 imagenes de validacion de ImageNet. El repositorio ocupa 0,1 GB y el artefacto principal pesa 70.362.419 bytes.

El modelo esta pensado para inferencia en el runtime de Mobilint (etiqueta `aries-rb`) con soporte para los modos `single`, `multi`, `global4` y `global8`. La licencia declarada es MIT, con la salvedad de que el codigo de timm del que procede esta bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin Transformer V2 (small, window 8, 256 px) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (artefacto en formato MXQv7) |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | MIT (checkpoint); codigo timm Apache-2.0 |
| Formato de pesos | MXQv7 (`aries-rb/`), 70.362.419 bytes |

## Arquitectura y entrenamiento

Swin Transformer V2 es una arquitectura de vision jerarquica basada en atencion por ventanas desplazadas. La variante `small` con `window8` aplica mecanismos de self-attention locales sobre ventanas de 8x8 parches y los desplaza entre capas para permitir comunicacion entre vecinos, reduciendo el coste cuadratico de la atencion global. La resolucion de entrada es de 256 px y la variante `ms_in1k` indica entrenamiento multi-escala sobre ImageNet-1k.

El modelo original proviene de `pytorch-image-models` (timm) y su checkpoint upstream es `timm/swinv2_small_window8_256.ms_in1k`. Mobilint no ha reentrenado el modelo: lo ha compilado y empaquetado en su formato MXQv7 mediante su toolchain (hash `2ce0bc8a4676`), con un esquema de inferencia `all` y cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`). No se documentan detalles sobre el dataset de entrenamiento mas alla de ImageNet-1k, ni sobre regularizacion, aumentos de datos o tecnicas de destilacion.

## Capacidades

- Clasificacion de imagenes en las 1000 clases de ImageNet-1k.
- Inferencia optimizada para el runtime de Mobilint (`aries-rb`) en cuatro modos de ejecucion.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision generativa.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, audio ni video.

## Casos de uso

- Clasificacion de imagenes en produccion sobre hardware Mobilint: el modelo se ejecuta en el runtime `aries-rb` con modos `single`/`multi`/`global4`/`global8` para ajustar el equilibrio entre latencia y rendimiento segun el despliegue.
- Etiquetado automatico de datasets: con una precision top-1 de 0,83754 sobre ImageNet-1k, es adecuado para pre-etiquetar grandes volumenes de imagenes antes de una revision humana.
- Filtrado de contenido en pipelines de moderacion: clasificacion rapida de imagenes en categorias de ImageNet como filtro de primera pasada en sistemas de moderacion.
- Sistemas de recuperacion visual: generacion de etiquetas de clase para indexar y buscar imagenes en bases de datos internas.
- Control de calidad en linea de produccion: deteccion de categorias de producto o defectos visuales cuando las clases relevantes coinciden con las de ImageNet.
- Benchmarking de hardware de inferencia: el informe de release check con SHA-256 y metricas reproducibles lo convierte en una referencia para validar el rendimiento del runtime `aries-rb` en tareas de clasificacion.
- Prototipado de aplicaciones de vision en entornos con recursos limitados: al pesar 70 MB, es viable en dispositivos con poca memoria.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto |
|---|---|---|---|
| ImageNet-1k | top-1 accuracy | 0,83754 | val, 50.000 muestras |
| ImageNet-1k | retencion top-1 | 99,895 % | release check 1.5.1 |

Datos del release check 1.5.1 (run `20261205T111608Z-ac496d11`, toolchain `2ce0bc8a4676`). No se han publicado resultados adicionales de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto MXQv7 ocupa 70.362.419 bytes, por lo que la huella en memoria es del orden de decenas de MB mas las activaciones.
- GPU recomendadas: no disponible; el modelo esta orientado al runtime `aries-rb` de Mobilint.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: runtime de Mobilint (`aries-rb`) con los modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Formato |
|---|---|---|---|---|---|
| mobilint/swinv2_small_window8_256_ms_in1k | no disponible | no aplica | 0,83754 | MIT | MXQv7 |
| timm/swinv2_small_window8_256.ms_in1k | no disponible | no aplica | no disponible en la informacion | MIT | safetensors (upstream) |
| Otras variantes Swin V2 de timm | no disponible | no aplica | no disponible en la informacion | MIT / Apache-2.0 | safetensors |

La comparativa se limita al checkpoint upstream de timm, del que este modelo es una recompilacion. No se dispone de datos de benchmarks de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo clasifica imagenes en las 1000 clases de ImageNet-1k; no generaliza a categorias fuera de ese conjunto.
- Riesgo de alucinacion de clase: siempre asigna una de las 1000 etiquetas, incluso ante imagenes fuera de distribucion.
- No se documentan sesgos conocidos del modelo ni del dataset de entrenamiento.
- La licencia del checkpoint es MIT, pero el codigo de timm del que procede esta bajo Apache-2.0; ambas condiciones deben respetarse en uso comercial.
- El formato MXQv7 es propietario de Mobilint y requiere su toolchain y runtime (`aries-rb`); no es directamente cargable en frameworks estandar como PyTorch o ONNX Runtime.
- No se han registrado terminos de uso del dataset de entrenamiento (ImageNet-1k) en el onboarding, lo que puede afectar a usos comerciales.
- El modelo se publico con 0 descargas y 0 likes; no hay evidencia de uso en produccion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/swinv2_small_window8_256_ms_in1k
- Checkpoint upstream (timm): https://huggingface.co/timm/swinv2_small_window8_256.ms_in1k/blob/db3a0c7e5d97487e7e874c943838569b84fe8e54/README.md
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/swinv2_small_window8_256_ms_in1k
