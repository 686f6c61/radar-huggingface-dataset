# allenai/RobotDLSS

## Resumen

RobotDLSS es un renderizador de difusion de un solo paso desarrollado por Ai2 (Allen Institute for AI) junto con investigaciones de la Universidad de Tecnologia de Nuremberg, Stanford, NUS y otros centros, disenado para convertir video de simulacion robotica en imagenes fotorrealistas alineadas pixel a pixel con la simulacion. El modelo resuelve el problema del gap sim-to-real: los politicas entrenadas con datos simulados suelen fallar en robots reales porque las imagenes sinteticas no se parecen al mundo fisico. RobotDLSS toma unos pocos fotogramas RGB simulados (y opcionalmente profundidad, ids de instancia y poses de camara) junto con unas pocas fotos de referencia de la escena, el robot y los objetos reales, y devuelve fotogramas con la apariencia de las referencias pero la geometria exacta de la simulacion.

Tecnicamente, es un modelo de imagen a imagen con dos componentes: un backbone transformer de unos 1.0B de parametros (encoder DINOv3 ViT-L/16 mas 18 bloques de atencion) que permite que cada parche del fotograma simulado lea su apariencia de las imagenes de referencia, y una cabeza de renderizado basada en FLUX.2 [klein] 4B congelado con adaptadores LoRA que genera el fotograma en un unico paso de difusion. El checkpoint publicado contiene 1.213.187.162 parametros entrenados, mientras que el transformer FLUX.2 y su VAE se descargan por separado. Es relevante ahora porque ofrece renderizado fotorrealista en un solo paso (frente a decenas de pasos de difusion estandar), con variantes destiladas que alcanzan entre 44 y 131 fotogramas por segundo a 512x512 en una GPU NVIDIA L40S.

El modelo no procesa ni genera lenguaje natural: el prompt de texto de la cabeza FLUX.2 no se utiliza. Esta orientado exclusivamente a investigacion y educacion bajo la licencia DINOv3, y su publicacion incluye tambien el dataset RobotDLSS-MolmoSpaces y el codigo de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone transformer (DINOv3 ViT-L/16 + 18 bloques de atencion, ~1.0B) mas cabeza de renderizado de difusion de un paso basada en FLUX.2 [klein] 4B (congelada, con LoRA) |
| Parametros totales | 1.213.187.162 parametros entrenados en el checkpoint (FLUX.2 [klein] 4B congelado y VAE se descargan aparte) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de imagen a imagen, sin contexto textual; resuelve 512x512 en las variantes destiladas) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ninguno: el modelo no procesa ni genera lenguaje natural |
| Licencia | DINOv3 License (uso de investigacion y educativo segun las Responsible Use Guidelines de Ai2) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

RobotDLSS es un modelo de aprendizaje supervisado de imagen a imagen sobre pares de renderizados. Consta de dos partes. La primera es un backbone transformer compuesto por un encoder de parches DINOv3 ViT-L/16 (preentrenado en LVD-1689M y ajustado junto con el resto del modelo) y 18 bloques de atencion entrenados desde cero, que suman aproximadamente 1.0B de parametros. Su funcion es que cada parche del fotograma simulado lea su apariencia directamente de las imagenes de referencia, imponiendo la condicion de alineacion con la geometria de entrada.

La segunda parte es una cabeza de renderizado construida sobre FLUX.2 [klein] 4B. El transformer y el VAE de FLUX.2 permanecen congelados y se adaptan mediante adaptadores LoRA y pequenos modulos anadidos, de modo que las caracteristicas del backbone se convierten en el fotograma de salida en un unico paso de difusion. El modelo tambien dispone de variantes destiladas mas pequenas en tres tamanos (carpetas `distilled-l/`, `distilled-m/` y `distilled-s/`), con menor calidad de imagen pero mayor velocidad.

No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni sobre el uso de RLHF o DPO.

## Capacidades

- Renderizado de imagen a imagen (pipeline `image-to-image`) con alineacion pixel a pixel respecto al fotograma simulado de entrada.
- Generacion de video fotorrealista a partir de secuencias de simulacion robotica.
- Condicionamiento por imagenes de referencia de la escena, el robot y los objetos, sin necesidad de texto.
- Entradas opcionales de profundidad, ids de instancia y poses de camara para mejorar la fidelidad geometrica.
- Salida RGB compatible con la camara o camaras de la simulacion.
- Difusion de un solo paso, lo que habilita renderizado de alta tasa de fotogramas.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision generica ni audio.

## Casos de uso

- Entrenamiento de politicas sim-to-real: se renderizan demostraciones simuladas en imagenes fotorrealistas para entrenar politicas que luego se despliegan en robots reales, reduciendo el gap de dominio.
- Evaluacion de politicas reales en simulacion: se sustituyen las imagenes del simulador por fotogramas realistas generados por el modelo, de modo que una politica entrenada en el robot real se evalua con apariencia realista pero geometria simulada reproducible.
- Generacion de datos sinteticos fotorrealistas para percepcion robotica: se procesan grandes volumenes de trayectorias simuladas para producir datasets mas realistas sin coste de captura fisica.
- Aumento de datos con multiples camaras: el modelo acepta varias camaras simultaneas y mantiene la alineacion por camara, lo que permite entrenar politicas multi-vista con apariencia coherente.
- Prototipado rapido de escenas: con unas pocas fotos de referencia del robot y los objetos se pueden visualizar escenas simuladas con apariencia realista para validar disenos antes de construirlos.
- Renderizado en tiempo casi real para bucles de investigacion: las variantes destiladas alcanzan 44, 69 y 131 fps a 512x512 en una L40S, adecuadas para iteracion interactiva o generacion masiva de datasets por lotes.
- Validacion de fidelidad geometrica: gracias a la alineacion pixel a pixel con la simulacion, se pueden comparar predicciones de modelos de vision directamente contra la geometria simulada sin artefactos de desplazamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta el rendimiento de las variantes destiladas en una NVIDIA L40S para una camara a 512x512: 44 fps (`distilled-l`), 69 fps (`distilled-m`) y 131 fps (`distilled-s`), con "calidad de imagen ligeramente inferior".

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la informacion proporcionada. El repo ocupa 15.4 GB e incluye los 1.19B parametros entrenados, pero el modelo requiere descargar ademas FLUX.2 [klein] 4B y su VAE, de modo que el consumo real dependera del backbone y de la cabeza.
- GPU de referencia reportada por los autores: NVIDIA L40S, usada para las mediciones de las variantes destiladas a 512x512.
- GPU recomendadas especificas (A100, H100, RTX 4090, etc.): no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo usa la libreria `robotdlss` (`from robotdlss import RobotDLSS, View`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 44, 69 y 131 fotogramas por segundo para `distilled-l`, `distilled-m` y `distilled-s` respectivamente, una camara a 512x512 en L40S. Para el modelo completo no se proporcionan cifras.

## Comparativa con modelos similares

No se han identificado en la informacion disponible modelos comparables de la misma categoria (renderizado neural sim-to-real). La model card cita como modelos base a FLUX.2 [klein] 4B (Black Forest Labs) y DINOv3 ViT-L/16 (Meta), pero ambos cumplen funciones distintas y no se ofrecen comparativas de rendimiento frente a ellos.

## Limitaciones y advertencias

- Sesgos: no se han documentado sesgos especificos, pero al depender de imagenes de referencia, la apariencia generada hereda los sesgos visuales presentes en esas referencias.
- Riesgo de alucinacion visual: la difusion puede introducir detalles no presentes en la simulacion o en las referencias; la alineacion geometrica declarada reduce, pero no garantiza la ausencia de artefactos.
- El modelo no procesa ni genera lenguaje: no acepta prompts de texto (el prompt de FLUX.2 no se usa) y no debe emplearse en tareas de lenguaje.
- Licencia: DINOv3 License, orientada a investigacion y uso educativo segun las Responsible Use Guidelines de Ai2; debe verificarse antes de cualquier uso comercial.
- Dependencias: requiere descargar por separado FLUX.2 [klein] 4B y su VAE ademas del checkpoint, lo que amplia el repositorio y el consumo de recursos.
- Las variantes destiladas sacrifican calidad de imagen a cambio de velocidad.
- No se especifican tamanos de entrada o resolucion maxima mas alla del 512x512 usado en las mediciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/allenai/RobotDLSS
- Paper: https://arxiv.org/abs/2612.14021
- Website: https://allenai.github.io/RobotDLSS
- Codigo: https://github.com/allenai/RobotDLSS
- Dataset: https://huggingface.co/datasets/allenai/RobotDLSS-MolmoSpaces
- Modelo base FLUX.2 [klein] 4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- DINOv3 ViT-L/16: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Licencia DINOv3: https://github.com/facebookresearch/dinov3?tab=License-1-ov-file
- Responsible Use Guidelines de Ai2: https://allenai.org/responsible-use
