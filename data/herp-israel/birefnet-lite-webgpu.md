# herp-israel/birefnet-lite-webgpu

## Resumen

BiRefNet_lite-webgpu es una exportación ONNX de BiRefNet_lite (un modelo de segmentación de imágenes para eliminación de fondos basado en Swin Transformer) reescrita por el usuario herp-israel para que pueda ejecutarse íntegramente en el backend WebGPU de ONNX Runtime Web dentro del navegador. El modelo original procede de ZhengPeng7/BiRefNet y la conversión a ONNX de onnx-community/BiRefNet_lite-ONNX; este repositorio no modifica los pesos, solo la topología del grafo para evitar limitaciones del backend WebGPU.

El problema que resuelve es concreto: en determinadas GPU (medido en Intel Iris Xe con Chrome), el grafo original fallaba por tres motivos: nodos Concat/Split con hasta 1024 entradas o 32 salidas que excedían el límite de storage buffers por shader de WebGPU (17 frente a un máximo de 16), cadenas de índices int64 en la convolución deformable (WebGPU no soporta int64 y caían a CPU) y la ausencia de kernel `Sum` en WebGPU, que forzaba sumas de tensores fp16 grandes en CPU y provocaba `std::bad_alloc` al superar el límite de 4 GB del navegador.

Es relevante porque permite eliminación de fondos de alta calidad (modelo BiRefNet_lite, familia conocida por su precisión en matting de alta resolución) totalmente en cliente, sin servidor, con salida bit-idéntica al original (los 1.048.576 valores de salida coincidieron en una imagen de prueba con onnxruntime-node en CPU). El repo ocupa 0,1 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin Transformer (BiRefNet_lite, segmentación de imágenes / matting) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | fp16 (ONNX); el modelo base onnx-community/BiRefNet_lite-ONNX puede ofrecer otras variantes, no detalladas aquí |
| Idiomas soportados | no disponible (modelo de imagen, sin componente lingüístico) |
| Licencia | MIT |
| Formato de pesos | ONNX (`onnx/model_fp16.onnx`) |
| Libreria | transformers.js |
| Pipeline | image-segmentation |
| Tamano del repo | 0,1 GB |
| Modelo base | onnx-community/BiRefNet_lite-ONNX |
| Backend objetivo | WebGPU (ONNX Runtime Web) |

## Arquitectura y entrenamiento

El modelo subyacente es BiRefNet_lite, una variante ligera de BiRefNet (Bilateral Reference Network), una arquitectura de segmentación de imágenes basada en Swin Transformer diseñada para tareas de matting y eliminación de fondos de alta resolución. BiRefNet emplea referencias bilaterales para refinar los bordes y la separación figura-fondo. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF/DPO (no aplica a un modelo de segmentación).

La innovación técnica de este repositorio concreto no está en los pesos sino en la reescritura del grafo ONNX para WebGPU: (1) cada Concat o Split sobredimensionado se sustituye por un árbol del mismo operador con un máximo de 8 buffers por shader (el mínimo garantizado por WebGPU); (2) las cadenas de índices int64 de la convolución deformable se convierten a int32 con un cast a int64 justo antes de cada `GatherND`; (3) cada `Sum` se reemplaza por una cadena de `Add`. El resultado es bit-idéntico al original según la model card.

## Capacidades

- Segmentación de imágenes y eliminación de fondos (background removal) a partir de una imagen de entrada.
- Generación de máscara de segmentación / recorte de primer plano con bordes refinados (matting de alta resolución).
- Ejecución íntegra en el navegador mediante WebGPU (ONNX Runtime Web), sin backend servidor.
- Integración con Transformers.js mediante `AutoModel`, `AutoProcessor` y `RawImage`.
- Salida compatible con el modelo base (mismos pesos, grafo reescrito).
- No dispone de capacidades de texto, tool calling, agentes, razonamiento multilingüe ni visión general más allá de la segmentación.

## Casos de uso

- Eliminación de fondos en aplicaciones web de edición de fotos: el modelo se carga en el navegador con Transformers.js y `device: "webgpu"`, procesando la imagen del usuario localmente sin subirla a un servidor, lo que reduce costes de infraestructura y mejora la privacidad.
- Herramientas de creación de contenido (miniaturas, avatares, stickers): el modelo produce máscaras de alta calidad con bordes refinados, adecuadas para recortes de personas y objetos en flujos de diseño en cliente.
- Procesamiento por lotes en el navegador para catálogos de producto: al ejecutarse en WebGPU, se pueden segmentar varias imágenes en cliente sin depender de API externas.
- Integración en extensiones de navegador o PWA: el tamaño del repo (0,1 GB) y el formato ONNX permiten empaquetar el modelo para uso offline o cacheado.
- Pipelines de visión en el edge con ONNX Runtime Web: útil cuando se requiere segmentación de primer plano en dispositivos con GPU integrada (el autor lo validó en Intel Iris Xe con Chrome).
- Prototipado rápido con Transformers.js: el snippet de la model card permite cargar el modelo y procesar una imagen en pocas líneas, adecuado para demos y pruebas de concepto de segmentación en navegador.
- Sustitución de dependencias de servidor en flujos de recorte automático: al ser bit-idéntico al original, se puede migrar de la versión ONNX genérica a esta sin cambios en los resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica aportada por la model card es la verificación de equivalencia numérica: los 1.048.576 valores de salida coincidieron con el modelo original en una imagen de prueba ejecutada con onnxruntime-node en CPU.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo pesa 0,1 GB en fp16, por lo que el modelo cabe holgadamente en GPU integradas.
- GPU recomendadas: el autor validó el funcionamiento en Intel Iris Xe (GPU integrada) con Chrome; en principio cualquier GPU con soporte WebGPU (integrada o dedicada) es candidata.
- Cabe en consumer GPU: sí, al ser un modelo lite en fp16 de ~0,1 GB; también en GPU integradas.
- Opciones de despliegue: Transformers.js con backend WebGPU (`device: "webgpu"`), ONNX Runtime Web; también ejecutable con onnxruntime-node en CPU (usado para la verificación de equivalencia).
- Latencia y throughput estimados: no disponible en la información proporcionada.
- Restricción relevante: WebGPU tiene un límite de 4 GB de memoria en el navegador; la reescritura del grafo evita superarlo en el caso medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| herp-israel/birefnet-lite-webgpu | no disponible | no aplica (visión) | bit-idéntico a BiRefNet_lite-ONNX | MIT | Hugging Face, Transformers.js |
| onnx-community/BiRefNet_lite-ONNX | no disponible | no aplica (visión) | referencia original | no disponible en la información | Hugging Face |
| ZhengPeng7/BiRefNet_lite | no disponible | no aplica (visión) | modelo original en PyTorch | no disponible en la información | GitHub / Hugging Face |

La diferencia clave frente a las alternativas es la compatibilidad total con WebGPU en navegador, manteniendo pesos y salida idénticos al modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo de segmentación hereda los sesgos del dataset de entrenamiento de BiRefNet_lite, no detallado aquí.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí puede producir máscaras incorrectas en imágenes fuera de distribución.
- Limitaciones de contexto o idioma: no aplica (modelo de visión sin componente lingüístico).
- Restricciones de licencia: MIT, permite uso comercial; se mantiene el aviso de copyright original según exige la licencia.
- Caveat importante para producción: el rendimiento depende del soporte WebGPU del navegador y la GPU del usuario; el autor solo validó en Intel Iris Xe con Chrome. No se han publicado métricas de latencia ni throughput.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente y sin validación comunitaria amplia.
- No se detallan variantes de cuantización distintas de fp16 en este repo.

## Enlaces

- Hugging Face: https://huggingface.co/herp-israel/birefnet-lite-webgpu
- Modelo base ONNX: https://huggingface.co/onnx-community/BiRefNet_lite-ONNX
- Repositorio original BiRefNet: https://github.com/ZhengPeng7/BiRefNet
- Transformers.js: https://github.com/huggingface/transformers.js
