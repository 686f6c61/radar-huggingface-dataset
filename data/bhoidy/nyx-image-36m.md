# Bhoidy/nyx-image-36m

## Resumen

Nyx Image 36M (también denominado Nyx-2) es un modelo de difusión texto-a-imagen de pesos abiertos desarrollado por Bhoid y Sednium Technologies, especializado en la generación nativa de sprites pixel art de 32×32 píxeles en formato RGBA. A diferencia de los modelos de difusión convencionales, que operan en un espacio latente comprimido mediante un VAE, Nyx-2 modela directamente los cuatro canales de color (R, G, B, A) en el espacio de píxeles, lo que preserva los bordes nítidos característicos del pixel art y garantiza máscaras de transparencia binarias limpias.

El modelo emplea una arquitectura transformer de difusión en forma de reloj de arena (U-ViT asimétrica) denominada `NyxRGBAHourglassDiT`, con formulación de Rectified Flow continuo y tan solo 35,99 millones de parámetros. Está entrenado sobre el dataset `azyg0s/pixelart-172k`, compuesto por 172.000 iconos de pixel art de 32×32 en RGBA, y se distribuye en formatos safetensors (137,3 MB), ONNX (140,1 MB) y pesos FP16 (68,7 MB), lo que lo hace apto para despliegue en entornos edge y WebGPU.

Su relevancia actual reside en su extrema ligereza y su enfoque de dominio específico: ofrece una alternativa eficiente y de licencia permisiva (Apache-2.0) para pipelines de generación de assets de videojuegos, frente a modelos de difusión generalistas mucho más grandes y costosos de ejecutar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `NyxRGBAHourglassDiT`: U-ViT asimétrica 2+8+2 con pixel stem y fusiones skip multiescala |
| Parámetros totales | 35.989.840 (35,99 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (condicionamiento de texto de 32 tokens de secuencia + vector pooled de 768 dim) |
| Tipos de cuantización | FP16 (68,7 MB); no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (137,3 MB), ONNX (opset 18, 140,1 MB), FP16 PyTorch (68,7 MB) |

## Arquitectura y entrenamiento

Nyx-2 se basa en una U-ViT asimétrica con un pixel stem convolucional de dos bloques residuales que opera a resolución nativa de 32×32 con 64 canales. La red desciende mediante convoluciones de stride 2 a un codificador externo de 16×16 (2 bloques con SwiGLU y 2D-RoPE), un cuello de botella de 8×8 (8 bloques con SwiGLU y cross-attention) y un decodificador simétrico, con conexiones skip multiescala que fusionan las features de 32×32 y 16×16. La cabeza de salida es una convolución 3×3 que predice el campo de velocidad `v = ε - x0` sobre los cuatro canales RGBA en el rango [-1,0, 1,0].

El condicionamiento textual se realiza mediante SigLIP Base Patch16-224, que aporta un vector de frase pooled de 768 dimensiones más una secuencia de 32 tokens. El entrenamiento empleó difusión por Rectified Flow continuo con 90.000 pasos (aproximadamente 133,7 épocas) sobre el dataset `azyg0s/pixelart-172k`, con un schedule Warmup-Stable-Decay (WSD) y un 15% de cooldown. La inferencia utiliza el solver ODE de Heun de segundo orden con 30 pasos y CFG de escala 4,0 aplicada en t ∈ [0,0, 0,75]. El prompt se plantilla como `"pixel art icon of a <prompt>"` para alinearse con la distribución de captions de entrenamiento. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generación de imágenes texto-a-imagen en formato nativo de 32×32 píxeles con cuatro canales RGBA.
- Producción de sprites de pixel art con transparencia binaria garantizada (alfa +1,0 opaco, alfa -1,0 transparente con RGB a 0,0).
- Preservación de bordes nítidos y eliminación del banding por cuantización de paleta, al operar en espacio de píxeles continuo.
- Condicionamiento textual en inglés mediante SigLIP Base.
- Inferencia en entornos edge y navegador gracias a la exportación ONNX y al espacio WebGPU publicado.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Generación de assets para videojuegos indie: el modelo produce sprites de 32×32 con transparencia binaria directamente utilizables en motores 2D, eliminando el postprocesado de recorte de fondo.
- Prototipado rápido de iconos de inventario: con prompts como "pixel art icon of a sword", se obtienen iconos coherentes en resolución nativa para maquetas de UI.
- Creación de tilesets y elementos decorativos: la resolución fija de 32×32 encaja con rejillas de tile estándar en juegos retro.
- Generación en el navegador: el grafo ONNX (140,1 MB) y el espacio WebGPU permiten ejecutar el modelo del lado del cliente sin servidor, útil para herramientas de creación colaborativa.
- Automatización de contenido en pipelines de CI/CD: su reducido tamaño (137,3 MB en safetensors) permite incluirlo en flujos de generación por lotes de assets con bajo coste de cómputo.
- Aplicaciones educativas y de demostración: su ligereza y licencia Apache-2.0 lo hacen adecuado para enseñar difusión en espacio de píxeles y Rectified Flow en entornos con hardware limitado.
- Generación de avatares e iconos de perfil pixelados: la transparencia binaria y el tamaño pequeño facilitan su integración en foros y aplicaciones con restricciones de tamaño.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Métrica | Valor | Conjunto |
|---|---|---|
| Validation Flow Loss | 0,08327 MSE | Split de validación de `azyg0s/pixelart-172k` |
| Unseen Split Loss | 0,10225 MSE | Split de sujetos no vistos |
| Parámetros | 35.989.840 | Recuento exacto vía state dictionary |

No se han publicado resultados de benchmarks comparativos (FID, CLIP score u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16 (pesos de 68,7 MB más activaciones de 32×32), holgadamente por debajo de cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte FP16, incluidas GTX 1650, RTX 3060, RTX 4090; también CPU y aceleradores edge.
- Cabe en cualquier GPU consumer e incluso en dispositivos integrados; el espacio WebGPU oficial demuestra ejecución en navegador.
- Opciones de despliegue: PyTorch (safetensors), ONNX Runtime (opset 18), WebGPU; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (orientados a LLM).
- Latencia y throughput: no disponibles en la información proporcionada; el muestreo requiere 30 pasos de Heun con CFG.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución nativa | Formulación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nyx Image 36M | 35,99 M | 32×32 RGBA | Rectified Flow en píxeles | Apache-2.0 | Hugging Face, ONNX, WebGPU |
| Stable Diffusion 1.5 | ~860 M (UNet) | 512×512 (latente) | Difusión latente | CreativeML OpenRAIL-M | Hugging Face |
| Pixelart diffusion genéricos | No disponible | Variable | Difusión latente | Variable | Variable |

No se dispone de datos de benchmarks comparativos directos con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: solo genera pixel art de 32×32 en RGBA; no es un modelo de imagen generalista.
- Idioma: condicionamiento únicamente en inglés; prompts en castellano pueden degradar la calidad.
- Riesgo de alucinación visual: como modelo generativo, puede producir sprites incoherentes o con detalles no solicitados.
- Sesgos: no se documentan análisis de sesgo; el dataset `azyg0s/pixelart-172k` puede contener sesgos temáticos o estilísticos no caracterizados.
- Licencia Apache-2.0 permisiva para uso comercial, pero el autor no ofrece garantías sobre la originalidad de los assets generados ni sobre posibles derechos de terceros en el dataset de entrenamiento.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente.
- El muestreo requiere 30 pasos con CFG, lo que condiciona la latencia; no se documentan optimizaciones como destilación o pocos pasos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bhoidy/nyx-image-36m
- Espacio WebGPU: https://huggingface.co/spaces/Bhoidy/nyx-image-36m
- Sitio del autor: https://bhoid.sednium.com
- Sednium Technologies: https://sednium.com
- Dataset de entrenamiento: https://huggingface.co/datasets/azyg0s/pixelart-172k
