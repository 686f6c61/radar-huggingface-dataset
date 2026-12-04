# Julian04DK/Knivholder-ai

## Resumen

Knivholder-ai es una versión comprimida y cuantizada del modelo MoGe-2 ViT-S (normal) de Microsoft Research, empaquetada en formato ONNX para su ejecución en el navegador mediante onnxruntime-web. El modelo original, MoGe-2, resuelve el problema de la estimación de geometría monocular: a partir de una única imagen RGB predice un mapa de profundidad, un mapa de normales de superficie, una nube de puntos 3D con escala métrica y una máscara de validez. La versión publicada por Julian04DK mantiene la funcionalidad del original pero reduce el tamaño del archivo de 141 MB a 38 MB mediante cuantización int8 por canal, lo que permite desplegarlo en el cliente sin enviar imágenes a ningún servidor.

El modelo está pensado para aplicaciones web interactivas donde la privacidad y la latencia son críticas, como la herramienta "Se i dit køkken" (mira en tu cocina) mencionada en la model card. Al ejecutarse íntegramente en el navegador del usuario, la imagen nunca abandona el dispositivo. La licencia MIT del modelo base se preserva en esta redistribución.

La relevancia actual de esta ficha radica en que ejemplifica una tendencia creciente: llevar modelos de visión de propósito general a entornos de inferencia en el borde (edge) mediante cuantización agresiva y formatos portables como ONNX, manteniendo una precisión aceptable para tareas de geometría 3D aproximada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-S) con cabecera de geometría monocular (MoGe-2) |
| Parametros totales | no disponible (el original ViT-S ronda los 22 M, pero no se confirma en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | int8 por canal en MatMul/Conv/ConvTranspose con DequantizeLinear; cómputo en float32 |
| Idiomas soportados | no disponible (modelo de visión, sin componente textual) |
| Licencia | MIT |
| Formato de pesos | ONNX (optimizado para onnxruntime-web) |

## Arquitectura y entrenamiento

El modelo base MoGe-2 emplea un backbone Vision Transformer de tamaño pequeño (ViT-S) seguido de una cabecera específica que predice simultáneamente profundidad métrica, normales de superficie, puntos 3D y una máscara de validez. La innovación principal de MoGe-2 respecto a versiones anteriores es la capacidad de estimar escala métrica absoluta a partir de una sola imagen, así como producir detalles afilados en los bordes de los objetos. El entrenamiento y la composición exacta del dataset no se detallan en la información proporcionada.

La versión Knivholder-ai no reentrena el modelo: aplica cuantización post-entrenamiento (PTQ) guardando los pesos de las capas MatMul, Conv y ConvTranspose como int8 por canal, con una operación DequantizeLinear previa a cada cómputo, que se ejecuta en float32. Según la model card, la desviación respecto al original es inferior al 1 % en los puntos y inferior a 0,5° en las normales. La entrada es un tensor `image` de forma [1, 3, H, W] en RGB normalizado a 0–1, junto con un parámetro `num_tokens` entero de 1200 a 3600 que controla la resolución de la malla de tokens. Las salidas son `points`, `normal`, `mask` y `scale`.

## Capacidades

- Estimación de profundidad monocular a partir de una imagen RGB.
- Predicción de normales de superficie por píxel.
- Generación de nube de puntos 3D con escala métrica absoluta.
- Producción de máscara de validez para descartar regiones no fiables.
- Inferencia en el navegador del cliente mediante onnxruntime-web, sin envío de datos a servidores.
- Control de la resolución de tokens de salida (1200–3600) para equilibrar calidad y coste computacional.
- No soporta tool calling, agentes, texto ni multimodalidad lingüística: es un modelo puramente de visión geométrica.

## Casos de uso

- Reconstrucción 3D en el navegador para aplicaciones de interiorismo: el usuario fotografía su cocina y el modelo genera una nube de puntos y normales que permiten superponer muebles virtuales con escala métrica real, todo sin subir la imagen a un servidor.
- Escaneo de espacios para realidad aumentada web: integrado en una página con WebXR, el modelo proporciona profundidad y normales en tiempo de ejecución para anclar objetos virtuales sobre superficies reales.
- Herramientas de medición aproximada: a partir de la escala métrica predicha, se pueden estimar dimensiones de objetos en una foto (por ejemplo, el ancho de una encimera) directamente en el cliente.
- Privacidad en aplicaciones médicas o domésticas: al ejecutarse localmente, cumple con requisitos de no exfiltración de imágenes en entornos sensibles.
- Previsualización de modelos 3D en comercio electrónico: el usuario captura una foto de su habitación y ve cómo quedaría un producto a escala antes de comprar.
- Procesamiento por lotes en el borde para drones o dispositivos IoT con navegador embebido: la cuantización int8 reduce el uso de memoria y permite inferencia en hardware modesto.
- Educación en visión por computador: sirve como ejemplo didáctico de despliegue de un modelo de geometría monocular en ONNX Runtime Web con cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta la desviación respecto al modelo original: menos del 1 % en los puntos y menos de 0,5° en las normales, sin cifras absolutas de métricas como RMSE de profundidad o error angular medio.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo corre en el navegador sobre CPU o GPU integrada mediante WebGPU/WebGL a través de onnxruntime-web. El archivo ONNX ocupa 38 MB, por lo que la memoria necesaria en el cliente es del orden de decenas de MB.
- GPU recomendadas: cualquier GPU integrada moderna o discreta con soporte de WebGPU; no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, y también en dispositivos móviles y portátiles sin GPU dedicada.
- Opciones de despliegue: onnxruntime-web (principal), ONNX Runtime nativo, potencialmente conversión a otros runtimes ONNX.
- Latencia y throughput: no disponibles en la información proporcionada; dependerá del hardware del cliente y de `num_tokens`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Formato | Licencia | Ejecución en navegador |
|---|---|---|---|---|---|
| Knivholder-ai (este) | no disponible (ViT-S) | imagen RGB, 1200–3600 tokens | ONNX int8 | MIT | Sí (onnxruntime-web) |
| Ruicheng/moge-2-vits-normal-onnx | ViT-S (~22 M, no confirmado) | imagen RGB | ONNX float | MIT | Sí, pero 141 MB |
| MoGe-2 original (PyTorch) | ViT-S | imagen RGB | PyTorch | MIT | No directamente |
| Depth Anything V2 (ViT-S) | ~24 M (no confirmado) | imagen RGB | PyTorch/ONNX | Apache 2.0 / otras | Posible con conversión |

La comparativa con Depth Anything V2 se ofrece solo como referencia de categoría; no se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Modelo puramente de visión: no procesa texto, no soporta instrucciones ni agentes.
- La cuantización int8 introduce una desviación pequeña pero no nula (hasta 1 % en puntos y 0,5° en normales), que puede acumularse en aplicaciones de medición de precisión.
- La escala métrica predicha es aproximada y depende de la calibración del modelo original; no debe usarse para mediciones legales o de ingeniería.
- No se especifican sesgos del dataset de entrenamiento; al ser un modelo de geometría, los sesgos se manifestarían en el rendimiento desigual según tipos de escena, iluminación o materiales.
- Riesgo de alucinación geométrica en superficies reflectantes, transparentes o con texturas repetitivas.
- El rendimiento depende del soporte de WebGPU/WebGL del navegador del cliente; en navegadores antiguos puede degradarse o no funcionar.
- Aunque la licencia es MIT, se recomienda conservar el aviso de copyright y la atribución a Microsoft Research y a Ruicheng Wang.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Julian04DK/Knivholder-ai
- Modelo base ONNX: https://huggingface.co/Ruicheng/moge-2-vits-normal-onnx
- Repositorio oficial de MoGe: https://github.com/microsoft/MoGe
- Paper MoGe-2: Wang et al., "MoGe-2: Accurate Monocular Geometry with Metric Scale and Sharp Details" (Microsoft Research, 2025)
