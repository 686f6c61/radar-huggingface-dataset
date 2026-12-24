# melchzd/RobotDLSS

## Resumen

RobotDLSS es un renderizador de difusión de un solo paso (one-step diffusion) para simulación robótica, desarrollado por investigadores de Ai2 (Allen Institute for AI) junto con la Universidad de Tecnología de Núremberg, la Universidad de Stanford y la Universidad Nacional de Singapur. Su función es convertir fotogramas de vídeo simulados en imágenes fotorrealistas que permanecen alineadas píxel a píxel con la simulación, tomando la apariencia de un conjunto reducido de fotos de referencia de la escena, el robot y los objetos reales.

El modelo resuelve el problema del sim-to-real en robótica: permite entrenar políticas sobre datos simulados que transfieran mejor a robots reales, o evaluar políticas reales dentro del simulador con imágenes realistas. Se apoya en dos componentes preentrenados: un backbone de 1,0B parámetros con codificador de parches DINOv3 ViT-L/16 y 18 bloques de atención, y una cabeza de renderizado basada en FLUX.2 [klein] 4B congelada y adaptada mediante LoRA. El checkpoint liberado contiene 1.213.187.162 parámetros entrenados y ocupa 5,3 GB en safetensors.

Es relevante ahora porque combina difusión de un solo paso (baja latencia) con condicionamiento por referencias visuales y geometría de escena (profundidad, identificadores de instancia y poses de cámara), lo que evita la brecha de apariencia típica entre renderizado sintético y fotografía real sin necesidad de reconstruir el simulador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone transformer (DINOv3 ViT-L/16 + 18 bloques de atención) con cabeza de difusión one-step basada en FLUX.2 [klein] 4B congelada con LoRA |
| Parametros totales | 1.213.187.162 entrenados (backbone ~1,0B); la cabeza FLUX.2 [klein] 4B y su VAE se descargan aparte y permanecen congelados |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen a imagen; sin ventana de contexto textual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ninguno: no lee ni produce lenguaje natural; el prompt de texto de la cabeza FLUX.2 no se utiliza |
| Licencia | dinov3-license (licencia DinoV3); uso de investigación y educativo según las Responsible Use Guidelines de Ai2 |
| Formato de pesos | safetensors (repositorio de 5,3 GB) |

## Arquitectura y entrenamiento

RobotDLSS consta de dos partes. La primera es un backbone transformer formado por un codificador de parches DINOv3 ViT-L/16 (preentrenado por Meta y ajustado junto con el resto del modelo) más 18 bloques de atención entrenados desde cero, con aproximadamente 1,0B parámetros; su función es que cada parche del fotograma simulado lea su apariencia a partir de las imágenes de referencia. La segunda es una cabeza de renderizado construida sobre FLUX.2 [klein] 4B de Black Forest Labs, cuyos pesos y VAE permanecen congelados y se adaptan con adaptadores LoRA y módulos adicionales pequeños; la cabeza convierte las características del backbone en el fotograma de salida en un único paso de difusión.

El entrenamiento es supervisado, de imagen a imagen sobre renders emparejados, y el modelo acepta como entrada fotogramas RGB simulados de una o varias cámaras, unas pocas fotos de referencia de la escena real y, opcionalmente, profundidad, identificadores de instancia y poses de cámara. El número de tokens de entrenamiento, la composición del dataset y si se empleó RLHF o DPO no están disponibles en la información proporcionada. El modelo se distribuye como una etapa de un pipeline de datos de simulación y se acompaña del dataset RobotDLSS-MolmoSpaces.

## Capacidades

- Renderizado neuronal fotorrealista de vídeo simulado a partir de imágenes de referencia.
- Alineación geométrica píxel a píxel con el fotograma simulado de entrada.
- Condicionamiento opcional por profundidad, identificadores de instancia y poses de cámara.
- Soporte de múltiples cámaras o vistas en una misma llamada (`View` por cámara con nombre).
- Difusión de un solo paso, orientada a baja latencia en lugar de muestreo iterativo.
- Entrada y salida exclusivamente de imagen (RGB); sin entrada ni salida de texto.
- Sin soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- Sin capacidades multilingües: el prompt textual de la cabeza FLUX.2 no se usa.

## Casos de uso

- Aumento de datos para entrenamiento de políticas: renderizar demostraciones simuladas a imágenes fotorrealistas usando fotos de referencia de la escena real, de modo que el dataset de entrenamiento reduzca la brecha de apariencia respecto al robot físico.
- Evaluación de políticas reales en simulación: sustituir las imágenes del simulador por fotogramas realistas manteniendo la geometría, para medir el comportamiento de una política entrenada en el robot real dentro de un entorno reproducible.
- Generación de vídeo multi-cámara alineado: alimentar varias vistas simultáneas (por ejemplo, cámara frontal y cenital) con sus poses y obtener secuencias coherentes por vista, útil para entrenar políticas con observaciones multivista.
- Pipeline de datos sim-to-real: integrar el modelo como etapa posterior al simulador, tomando RGB, profundidad e identificadores de instancia del simulador y devolviendo fotogramas listos para el consumidor de entrenamiento.
- Dominio aleatorizado con apariencia controlada: variar las fotos de referencia (iluminación, materiales, aspect de objetos) para generar múltiples estilos realistas sobre la misma trayectoria simulada sin re-renderizar la física.
- Validación de percepción geométrica: usar la alineación píxel a píxel para comprobar que un modelo de percepción entrenado con imágenes realistas se comporta igual sobre los fotogramas renderizados, aprovechando las poses de cámara y la profundidad disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint entrenado ocupa 5,3 GB y requiere además descargar la cabeza FLUX.2 [klein] 4B congelada y su VAE, por lo que el peso total en memoria supera con holgura los 5,3 GB.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño de la cabeza FLUX.2 4B más el backbone de ~1,0B, se requiere una GPU con memoria suficiente para cargar ambos componentes simultáneamente.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: librería `robotdlss` (clase `RobotDLSS` con `from_pretrained` y método `render`); no se indican integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; el diseño one-step reduce el número de pasos de difusión a uno, pero no se publican cifras de FPS ni latencia. El ejemplo de la model card usa `fps=15` como parámetro de salida de vídeo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RobotDLSS (melchzd/RobotDLSS) | 1,213B entrenados + FLUX.2 [klein] 4B congelado | Imagen a imagen; RGB, profundidad, ids, poses; sin texto | Sim-to-real neural rendering | dinov3-license | Hugging Face, GitHub, paper |
| FLUX.2 [klein] 4B (modelo base de la cabeza) | 4B | Difusión texto-a-imagen / imagen-a-imagen con prompt textual | Generación de imagen | No disponible en esta ficha | Hugging Face (black-forest-labs) |
| DINOv3 ViT-L/16 (codificador de parches) | ViT-L/16 | Codificador de imagen | Representaciones visuales | Licencia DinoV3 | Hugging Face (facebook) |

No se han identificado en la información proporcionada otros renderizadores de difusión sim-to-real comparables con los que establecer una comparativa cuantitativa de rendimiento.

## Limitaciones y advertencias

- El modelo no procesa ni genera lenguaje natural: no admite prompts textuales ni instrucciones, a pesar de estar construido sobre una cabeza FLUX.2 que sí los soporta.
- Depende de imágenes de referencia: la calidad de la apariencia realista está condicionada por las fotos de referencia de la escena, el robot y los objetos.
- Licencia dinov3-license restringida a uso de investigación y educativo según las Responsible Use Guidelines de Ai2; el uso comercial requiere revisar los términos de la licencia y de los modelos base (FLUX.2 [klein] 4B de Black Forest Labs y DINOv3 de Meta).
- El checkpoint liberado no es autocontenido: hay que descargar aparte la cabeza FLUX.2 [klein] 4B y su VAE, con el impacto en almacenamiento y memoria que implica.
- No hay datos publicados de sesgos, tasa de alucinación visual, ni de comportamiento con escenas fuera de distribución; el modelo está orientado a escenas robóticas.
- La ficha del repositorio `melchzd/RobotDLSS` referencia enlaces y metadatos de `allenai/RobotDLSS`; conviene verificar que el contenido coincide con el repositorio oficial antes de integrarlo en producción.
- No se dispone de cuantizaciones publicadas ni de cifras de latencia, por lo que la planificación de despliegue en producción debe medirse empíricamente.

## Enlaces

- Hugging Face: https://huggingface.co/melchzd/RobotDLSS
- Repositorio oficial en Hugging Face (referenciado en la model card): https://huggingface.co/allenai/RobotDLSS
- Paper: https://arxiv.org/abs/2612.14021
- Web del proyecto: https://allenai.github.io/RobotDLSS
- Código: https://github.com/allenai/RobotDLSS
- Dataset: https://huggingface.co/datasets/allenai/RobotDLSS-MolmoSpaces
- Modelo base de la cabeza: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Modelo base del codificador: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Licencia DinoV3: https://github.com/facebookresearch/dinov3?tab=License-1-ov-file
- Responsible Use Guidelines de Ai2: https://allenai.org/responsible-use
