# merdified/danganguard

## Resumen

danganguard es un clasificador de imágenes en formato ONNX desarrollado por el usuario merdified, diseñado específicamente para detectar spoilers visuales del videojuego Danganronpa 2x2 / Goodbye Despair. El modelo resuelve un problema muy concreto: filtrar capturas de pantalla y medios del juego que contengan contenido revelador antes de que lleguen al usuario, ejecutándose de forma local en el navegador mediante `onnxruntime-web` dentro de la extensión danganguard-extension, sin que ninguna imagen salga del dispositivo.

Se trata de un modelo de visión de tipo student destilado a partir de `timm/convnext_tiny.fb_in22k_ft_in1k` (Apache 2.0), con `google/siglip-so400m-patch14-384` como teacher. El repositorio ocupa 0,1 GB y contiene dos variantes: una FP16 de 60,58 MB para WebGPU y una INT8 de 30,65 MB para CPU/WASM. La entrada es una imagen RGB de 288×288 píxeles en formato NCHW y la salida es una probabilidad calibrada de spoiler en el rango [0, 1].

Su relevancia radica en que demuestra un caso de uso práctico de clasificación de imágenes de nicho desplegada íntegramente en cliente, con licencia Apache 2.0 y sin dependencia de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (ConvNeXt-Tiny, destilado desde SigLIP-SO400M) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 288×288) |
| Tipos de cuantizacion | FP16 (WebGPU) e INT8 (CPU/WASM) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (FP16 e INT8) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de clasificación de imágenes basada en ConvNeXt-Tiny (`timm/convnext_tiny.fb_in22k_ft_in1k`), utilizada como student en un proceso de destilación cuyo teacher es el modelo de visión-lenguaje `google/siglip-so400m-patch14-384`. Ambos modelos base tienen licencia Apache 2.0. El pipeline es de clasificación binaria: recibe un tensor `pixel_values` de forma `[B, 3, 288, 288]` y devuelve `prob` en `[0, 1]`.

El preprocesado es estándar: conversión a RGB, redimensionado a 288×288, escalado a [0, 1] y normalización con la media y desviación de ImageNet (`mean = [0.485, 0.456, 0.406]`, `std = [0.229, 0.224, 0.225]`). La salida `prob` ya viene calibrada mediante escalado de Platt, por lo que no debe aplicarse sigmoide adicional. No se dispone de información sobre el número de tokens o imágenes de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO (no aplica en un clasificador de visión).

## Capacidades

- Clasificación binaria de imágenes para detección de spoilers del juego Danganronpa 2x2 / Goodbye Despair.
- Inferencia local en navegadores Chromium mediante `onnxruntime-web`, sin envío de imágenes a servidores externos.
- Ejecución en dos modos: WebGPU con pesos FP16 y CPU/WASM multihilo (6 hilos) con pesos INT8.
- Salida de probabilidad calibrada (Platt) directamente utilizable con un umbral configurable (el umbral por defecto del preset Balanced es 0,5903).
- Integración con la extensión danganguard-extension, que combina este clasificador visual con un filtro de palabras clave para spoilers de solo texto.
- No dispone de generación de texto, razonamiento, código, tool calling ni capacidades multilingües.

## Casos de uso

- Filtrado de spoilers en redes sociales: la extensión puede analizar imágenes de un feed (por ejemplo, X/Twitter) antes de mostrarlas y bloquear aquellas cuya probabilidad de spoiler supere el umbral configurado, evitando que el usuario vea contenido revelador del juego.
- Navegación segura en comunidades de fans: integrado en foros o agregadores de contenido, el modelo puede ocultar automáticamente capturas de pantalla del juego en hilos etiquetados como "no spoilers".
- Moderación de contenido en Discord o chats: un bot o cliente podría invocar el modelo localmente para marcar imágenes antes de reenviarlas a usuarios que aún no han terminado el juego.
- Herramienta de accesibilidad o curaduría personal: un usuario que esté jugando puede activar el filtro para revisar su propio archivo de capturas y localizar imágenes potencialmente spoiler antes de compartirlas.
- Investigación sobre destilación de modelos de visión: el par student/teacher y las métricas publicadas (AUC, recall a distintos umbrales) sirven como referencia reproducible para experimentos de destilación en clasificación binaria de nicho.
- Despliegue edge sin conectividad: al ejecutarse en WASM/CPU con pesos INT8 de 30,65 MB, puede integrarse en aplicaciones de escritorio o extensiones que operen completamente offline.
- Evaluación de pipelines ONNX en navegador: como ejemplo práctico de integración de `onnxruntime-web` con WebGPU y fallback a CPU para aplicaciones de visión en cliente.

## Benchmarks y rendimiento

Evaluado sobre un benchmark held-out de feed de X (`x_real_bench_v1`, sin solapamiento con datos de entrenamiento o destilación):

| Modelo | Strict | Balanced (default) | Relaxed | AUC_off | AUC_hard | R@1% | R@2% | R@5% |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| danganguard (FP16) | 0,5205 | 0,5903 | 0,6450 | 0,9439 | 0,9354 | 77,8% | 81,0% | 87,3% |
| danganguard-cpu (INT8) | 0,5133 | 0,6041 | 0,6502 | 0,9423 | 0,9336 | 77,8% | 77,8% | 87,3% |

No se han publicado resultados comparativos frente a otros modelos en la información disponible. Las métricas AUC_off y AUC_hard superan 0,93 en ambas variantes, y el recall a 5% de falsos positivos alcanza el 87,3%.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los pesos FP16 ocupan 60,58 MB y los INT8 30,65 MB, por lo que la huella de memoria es mínima.
- GPU recomendadas: cualquier GPU con soporte WebGPU en Chromium para la variante FP16; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en cualquier GPU consumer y también en CPU: la variante INT8 está pensada para ejecutarse en WASM con 6 hilos de CPU.
- Opciones de despliegue: `onnxruntime-web` (WebGPU y WASM/CPU) en navegadores Chromium; también puede ejecutarse en Python con `onnxruntime` como muestra el ejemplo de la model card.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se trata de un clasificador de nicho específico para un videojuego concreto, por lo que no hay alternativas directamente equivalentes documentadas en la ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| danganguard (FP16/INT8) | no disponible | no aplica (imagen 288×288) | AUC_off 0,9439 / AUC_hard 0,9354 | Apache 2.0 | ONNX en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo detecta spoilers visuales; los spoilers de solo texto quedan fuera del alcance del modelo y se gestionan mediante un filtro de palabras clave en la extensión.
- Menor recall en fanart estilizado, memes muy recortados o filtrados, y fotogramas oscuros o abstractos, en comparación con sprites y capturas oficiales.
- El arte de anime o novelas visuales de otros títulos del mismo artista puede activar falsos positivos en el preset Strict.
- El rendimiento en el preset Strict (0,5205 en FP16) es notablemente inferior al de Balanced y Relaxed, por lo que se recomienda el preset Balanced por defecto.
- No se especifican sesgos conocidos ni riesgos de alucinación (es un clasificador binario, no un modelo generativo).
- El repositorio solo contiene los pesos entrenados con licencia Apache 2.0; no incluye recursos del juego ni medios extraídos.
- No se dispone de información sobre latencia, throughput ni requisitos de hardware detallados más allá del tamaño de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/merdified/danganguard
- Extensión danganguard-extension: https://github.com/merdified/danganguard-extension
- Checksums: https://huggingface.co/merdified/danganguard/blob/main/v1/checksums.sha256
- Modelo base student (ConvNeXt-Tiny): https://huggingface.co/timm/convnext_tiny.fb_in22k_ft_in1k
- Modelo base teacher (SigLIP-SO400M): https://huggingface.co/google/siglip-so400m-patch14-384
