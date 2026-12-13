# allenai/RobotDLSS

## Resumen

RobotDLSS es un renderizador neuronal de un solo paso desarrollado por Ai2 (Allen Institute for AI) junto con investigadores de la Universidad de Tecnología de Núremberg, Stanford, NUS y otros centros. Resuelve el problema del gap sim-to-real en robótica: dado un vídeo generado por un simulador físico y unas pocas fotografías de referencia de la escena real, produce fotogramas fotorrealistas que mantienen la alineación de píxeles con la simulación original. Esto permite entrenar políticas sobre datos simulados que transfieran mejor al robot físico, o evaluar políticas reales dentro del simulador.

Arquitectura en dos etapas: un backbone transformer de aproximadamente 1.0B parámetros (encoder de parches DINOv3 ViT-L/16 más 18 bloques de atención) que hace que cada parche del fotograma simulado lea su apariencia de las imágenes de referencia, y una cabeza de renderizado basada en FLUX.2 [klein] 4B congelado, adaptado mediante LoRA y módulos adicionales, que genera el fotograma final en un único paso de difusión. El checkpoint publicado contiene 1.213.187.162 parámetros entrenados (1,19B); el transformer FLUX.2 y su VAE se descargan por separado.

Es relevante ahora porque propone un enfoque de renderizado neuronal condicionado por referencias que evita el coste de pipelines de difusión multi-paso y mantiene la geometría exacta del simulador, algo crítico para pipelines de datos sintéticos a escala en robótica. No procesa lenguaje natural: es puramente imagen a imagen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: backbone transformer (DINOv3 ViT-L/16 + 18 bloques de atención) + cabeza de difusión de un paso sobre FLUX.2 [klein] 4B congelado con LoRA |
| Parámetros totales | 1.213.187.162 (checkpoint liberado); el backbone FLUX.2 4B y el VAE se descargan aparte |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto; opera por fotograma y secuencia de vídeo) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica: no lee ni produce lenguaje natural; la entrada de texto de FLUX.2 no se usa |
| Licencia | dinov3-license (uso de investigación y educativo según las Responsible Use Guidelines de Ai2) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo combina dos componentes. El backbone es un transformer de parches que parte de DINOv3 ViT-L/16 (encoder preentrenado por Meta, afinado junto al resto del modelo) y añade 18 bloques de atención entrenados desde cero, sumando alrededor de 1.0B parámetros. Su función es que cada parche del fotograma simulado agregue información de apariencia a partir de las imágenes de referencia de la escena, el robot y los objetos. La cabeza de renderizado se construye sobre FLUX.2 [klein] 4B, cuyos pesos y VAE permanecen congelados; se entrenan adaptadores LoRA y pequeños módulos añadidos que transforman las características del backbone en el fotograma de salida en un único paso de difusión.

El entrenamiento es aprendizaje supervisado imagen a imagen sobre pares de renders (simulación y realidad), con el objetivo de mantener la alineación de píxeles con la entrada simulada. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset más allá de la existencia del dataset asociado RobotDLSS-MolmoSpaces. La innovación principal es el renderizado de un solo paso condicionado por referencias, que evita la decodificación iterativa típica de los modelos de difusión y preserva la geometría del simulador (RGB, profundidad, identificadores de instancia y poses de cámara opcionales).

## Capacidades

- Renderizado fotorrealista de fotogramas simulados a partir de vídeo de simulación y fotografías de referencia.
- Alineación de píxeles con la entrada simulada, conservando la geometría de la escena.
- Condicionamiento por múltiples cámaras (vistas con nombre, p. ej. "front").
- Uso opcional de profundidad, identificadores de instancia y poses de cámara como entradas auxiliares.
- Generación de vídeo a una tasa de fotogramas configurable (el ejemplo de la model card usa 15 fps).
- Difusión de un solo paso para el renderizado, lo que reduce el coste computacional frente a pipelines multi-paso.
- Transferencia de apariencia desde referencias reales (escena, robot, objetos).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no hay entrada ni salida de texto.

## Casos de uso

- Generación de datos de entrenamiento para políticas: se renderizan demostraciones simuladas a imágenes fotorrealistas que sirven para entrenar políticas que luego se ejecutan en robots reales, aprovechando que el modelo conserva la geometría del simulador.
- Evaluación de políticas reales en simulación: se sustituyen las imágenes del simulador por renders realistas para evaluar políticas entrenadas en el mundo real dentro del entorno simulado de forma controlada.
- Aumento de datasets sintéticos: se amplía la variedad de apariencias (iluminación, texturas, materiales) a partir de unas pocas fotos de referencia sin volver a simular la física.
- Cierre del gap visual sim-to-real: se alinean visualmente los dominios para reducir la discrepancia de distribución entre datos simulados y reales antes del entrenamiento.
- Prototipado rápido de escenas: con unas pocas referencias se obtienen renders realistas de una escena simulada para inspección visual o validación de diseño.
- Pipelines de datos a escala: al ser un renderizador de un solo paso, se integra como una etapa del pipeline de simulación para procesar grandes volúmenes de fotogramas con menor coste que la difusión iterativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo ocupa 10,0 GB y requiere además descargar el transformer FLUX.2 [klein] 4B y su VAE, por lo que el consumo total será superior al del checkpoint liberado.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No disponible.
- Opciones de despliegue: la librería oficial `robotdlss` (con `RobotDLSS.from_pretrained`); no se indican integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible; el renderizado es de un solo paso de difusión, lo que en principio reduce el coste frente a pipelines multi-paso, pero no se aportan cifras.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye modelos comparables de la misma categoría (renderizado neuronal sim-to-real condicionado por referencias).

## Limitaciones y advertencias

- El modelo no procesa ni genera lenguaje natural; el prompt de texto de la cabeza FLUX.2 no se utiliza.
- Requiere fotografías de referencia de la escena, el robot y los objetos; la calidad del render depende de esas referencias.
- Está orientado a investigación y uso educativo según las Responsible Use Guidelines de Ai2; la licencia dinov3-license puede restringir el uso comercial.
- Hereda las limitaciones de sus modelos base (FLUX.2 [klein] 4B y DINOv3 ViT-L/16), incluidos posibles sesgos visuales de los datos de preentrenamiento.
- Riesgo de artefactos o alucinaciones visuales en regiones con poca información de referencia o geometría ambigua.
- No se documentan métricas de fidelidad, sesgo ni robustez en la información disponible.
- La alineación de píxeles depende de que las entradas auxiliares (profundidad, identificadores, poses) sean correctas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/allenai/RobotDLSS
- Paper: https://arxiv.org/abs/2612.14021
- Web del proyecto: https://allenai.github.io/RobotDLSS
- Código: https://github.com/allenai/RobotDLSS
- Dataset: https://huggingface.co/datasets/allenai/RobotDLSS-MolmoSpaces
- Modelo base (cabeza de renderizado): https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Modelo base (encoder de parches): https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Licencia DINOv3: https://github.com/facebookresearch/dinov3?tab=License-1-ov-file
- Responsible Use Guidelines de Ai2: https://allenai.org/responsible-use
- Ai2: https://allenai.org
