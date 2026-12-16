# BRADY99/ParForce

## Resumen

ParForce es un conjunto de adaptadores y modelos de generación de vídeo condicionada por física, desarrollado por Liang Dong, Haowen Xu, Tieyue Yin, Yunfeng Wu, Jun Sun, Songhua Liu y Yingtian Zou (Shanghai Jiao Tong University, Carnegie Mellon University, Nanjing University y The University of Hong Kong). El proyecto propone un método de "particle forcing": en lugar de condicionar la generación únicamente con texto o con mapas de movimiento, se construyen secuencias de partículas proyectadas en perspectiva y mapas de profundidad de superficie que guían la dinámica temporal y la oclusión del vídeo generado.

El repositorio publica adaptadores LoRA/ControlNet para cuatro backbones de vídeo (MiniMax-H3 FL2VA, Wan2.1-Fun-1.3B, Wan2.2-Fun-A14B y CogVideoX-Fun-5B), además de un estudiante destilado de cuatro pasos (ParForce Student) que genera vídeo a partir de un primer fotograma y un prompt sin necesidad de condiciones físicas explícitas. La relevancia del trabajo radica en que aborda una debilidad conocida de los modelos de vídeo actuales: la incoherencia física en colisiones, fluidos y caídas, mejorando métricas como Physics-IQ frente a H3 Turbo.

El repositorio ocupa 20,2 GB y se distribuye como archivos safetensors de un solo fichero para la librería `diffusion-single-file`, con pipeline `image-to-video`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores (LoRA/ControlNet) sobre backbones de difusión vídeo (MiniMax-H3 FL2VA, Wan2.1-Fun, Wan2.2-Fun, CogVideoX-Fun) más estudiante destilado de 4 pasos |
| Parametros totales | No disponible (depende del backbone: 1.3B en Wan2.1-Fun, 5B en CogVideoX-Fun, 14B en Wan2.2-Fun; H3 no especificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no aplica; se trata de modelos de difusión de vídeo) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (condicionamiento por prompt de texto, idioma no especificado) |
| Licencia | No disponible |
| Formato de pesos | safetensors (un solo fichero por variante) |

## Arquitectura y entrenamiento

ParForce se estructura en tres componentes: un constructor de condiciones físicas, un profesor (ParForce Teacher) y un estudiante destilado (ParForce Student). El constructor de condiciones toma el primer fotograma y la acción descrita, y produce secuencias de estados de partículas proyectadas en perspectiva junto con mapas de profundidad de superficie visible; para escenas rígidas emplea percepción de actores preparada. El profesor recibe primer fotograma, prompt, partículas y profundidad, y genera vídeo RGB con movimiento controlado. El estudiante se destila del profesor para generar vídeo a partir únicamente del primer fotograma y el prompt, en cuatro llamadas al denoiser.

Los adaptadores publicados cubren cuatro backbones: MiniMax-H3 FL2VA con ControlNet Union 2.0, Wan2.1-Fun-V1.1-1.3B-Control, Wan2.2-Fun-A14B-Control (con variantes high y low) y CogVideoX-Fun-V1.1-5b-Control. También se incluyen dos variantes de ablación sim-to-real sobre Wan2.1. No se proporcionan en la información disponible datos sobre el número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de vídeo image-to-video condicionada por un primer fotograma y un prompt de texto.
- Control de movimiento guiado por partículas proyectadas en perspectiva y mapas de profundidad de superficie (variantes condicionadas).
- Generación rápida en cuatro pasos de denoising mediante el estudiante destilado.
- Modelado de dinámica física: colisiones, caídas, fluidos (vino, leche), telas, dominó y objetos rígidos.
- Compatibilidad con múltiples backbones de vídeo (H3, Wan2.1, Wan2.2, CogVideoX).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo, por tratarse de un modelo de generación de vídeo.

## Casos de uso

- Generación de vídeo publicitario con control de movimiento: usando el profesor con partículas y profundidad se puede dirigir la trayectoria de objetos (por ejemplo, vertidos de líquidos) para escenas de producto con física creíble.
- Simulación visual de fenómenos físicos para educación: el modelo puede generar demostraciones de caídas, colisiones y fluidos coherentes con las leyes de la física, útiles en material didáctico.
- Prototipado rápido de storyboards animados: el estudiante de cuatro pasos permite convertir un fotograma y un prompt en un clip en pocas llamadas al denoiser, adecuado para iteración creativa.
- Efectos visuales en postproducción: las variantes condicionadas permiten imponer trayectorias concretas a objetos sobre un primer fotograma real, facilitando la integración de CGI en metraje.
- Investigación en generación de vídeo físicamente consistente: el repositorio sirve como referencia reproducible para comparar backbones (Wan2.1, Wan2.2, CogVideoX, H3) bajo el mismo esquema de condicionamiento.
- Evaluación comparativa de modelos de vídeo: los adaptadores permiten medir ganancias en métricas como Physics-IQ frente a modelos base como H3 Turbo en condiciones controladas.
- Aumento de datos sintéticos para entrenamiento de modelos de percepción física: el profesor puede generar clips etiquetados con partículas y profundidad para entrenar otros sistemas.

## Benchmarks y rendimiento

La model card incluye comparativas cualitativas y mejoras de Physics-IQ del estudiante frente a H3 Turbo, ambos con cuatro pasos y el mismo primer fotograma y prompt:

| Escena | ParForce Student | H3 Turbo | Ganancia |
|---|---|---|---|
| Roll into box | 88,51 | 26,52 | +61,99 |
| Paper smoke | 96,38 | 52,83 | +43,55 |
| Ball and block fall | 48,60 | 6,45 | +42,15 |

No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni métricas estándar de generación de vídeo como FVD o VBench.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio ocupa 20,2 GB en total, pero cada variante se carga junto con su backbone (1.3B, 5B o 14B parámetros), por lo que los requisitos reales dependen del backbone elegido.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño de los backbones, las variantes Wan2.1-Fun-1.3B y CogVideoX-Fun-5B son las más ligeras; Wan2.2-Fun-A14B y H3 requieren GPUs de mayor memoria.
- Compatibilidad con GPU de consumo: no disponible; probablemente viable con las variantes de 1.3B en GPUs de gama alta, pero no se confirma en la información.
- Opciones de despliegue: el repositorio usa la librería `diffusion-single-file` con ficheros safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a modelos de difusión de vídeo).
- Latencia y throughput: no disponibles; el estudiante está diseñado para cuatro llamadas al denoiser, lo que reduce el coste frente a muestreos más largos.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / pasos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ParForce (adaptadores) | Adaptadores de control físico sobre backbones de vídeo | Depende del backbone (1.3B–14B) | 4 pasos en estudiante | No disponible | Hugging Face (BRADY99/ParForce) |
| Wan2.1-Fun-V1.1-1.3B-Control | Backbone image-to-video con ControlNet | 1,3B | No disponible | No disponible en esta ficha | Usado como base por ParForce |
| CogVideoX-Fun-V1.1-5B-Control | Backbone image-to-video con ControlNet | 5B | No disponible | No disponible en esta ficha | Usado como base por ParForce |
| H3 Turbo | Modelo de vídeo de referencia en la comparativa | No disponible | 4 pasos | No disponible | Referencia citada en la model card |

No se dispone de datos suficientes para comparar licencias, contexto o rendimiento con alternativas externas al proyecto.

## Limitaciones y advertencias

- La licencia no está especificada en la información disponible; debe verificarse antes de cualquier uso comercial.
- Los idiomas soportados no están documentados; el condicionamiento por prompt de texto podría tener sesgos hacia el inglés.
- El modelo es de generación de vídeo, no de lenguaje; no debe evaluarse con benchmarks de texto ni usarse para tareas de razonamiento o código.
- El estudiante destilado genera sin condiciones físicas explícitas, por lo que la coherencia física puede degradarse en escenas fuera de la distribución de entrenamiento.
- Los adaptadores dependen de backbones externos cuyas licencias y requisitos de hardware no se detallan en esta ficha.
- Riesgo de artefactos y alucinaciones visuales en oclusiones complejas, fluidos y contactos físicos prolongados.
- No se documentan sesgos demográficos ni de representación en los datasets de entrenamiento.
- El repositorio tiene un número bajo de descargas (497) y likes (5), lo que sugiere una validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/BRADY99/ParForce
- Página del proyecto: https://brady-png.github.io/parforce-project/
- Paper en arXiv: https://arxiv.org/abs/2611.37479v2
- Repositorio GitHub: https://github.com/Brady-png/ParForce
- Pesos H3 condicionado: https://huggingface.co/BRADY99/ParForce/resolve/main/conditioned_models/parforce_h3_conditioned.safetensors
- Pesos Wan2.1-Fun-1.3B condicionado: https://huggingface.co/BRADY99/ParForce/resolve/main/conditioned_models/parforce_wan21_fun_1p3b_conditioned.safetensors
- Pesos Wan2.2-Fun-14B condicionado (high): https://huggingface.co/BRADY99/ParForce/resolve/main/conditioned_models/parforce_wan22_fun_14b_conditioned_high.safetensors
- Pesos Wan2.2-Fun-14B condicionado (low): https://huggingface.co/BRADY99/ParForce/resolve/main/conditioned_models/parforce_wan22_fun_14b_conditioned_low.safetensors
- Pesos CogVideoX-Fun-5B condicionado: https://huggingface.co/BRADY99/ParForce/resolve/main/conditioned_models/parforce_cogvideox_fun_5b_conditioned.safetensors
