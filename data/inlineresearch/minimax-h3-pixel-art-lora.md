# inlineresearch/minimax-h3-pixel-art-lora

## Resumen

El modelo `inlineresearch/minimax-h3-pixel-art-lora` es un adaptador LoRA de estilo para el generador de vídeo texto-a-vídeo MiniMax H3, desarrollado por el usuario inlineresearch. Su función es desplazar el estilo visual del modelo base hacia una estética de pixel art de videojuego retro: paleta más oscura, sombreado de baja fidelidad y sensación de pantalla de juego. Se entrenó sobre 173 clips cortos de pixel art procedentes de un dataset público de vídeos de pixel art.

El LoRA se distribuye en dos checkpoints (500 y 1.000 pasos) en formato safetensors con pesos en fp32, y se activa prefijando el prompt con la etiqueta de disparo `inline-pixel,` a fuerza 1.0. Se entrenó y probó en OmniChar, y el autor indica compatibilidad con ComfyUI (209 de 209 capas parchean el checkpoint FL2VA), aunque no se ha comparado el render de ComfyUI con el de OmniChar.

Es relevante porque demuestra un flujo de personalización de estilo sobre un modelo de vídeo de última generación con un coste de entrenamiento muy bajo (unos 38 minutos en una NVIDIA L40S, 16,9 GB de VRAM pico), lo que lo hace accesible para ajustes de estilo locales. No obstante, la licencia del modelo base impone restricciones territoriales severas que condicionan su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre MiniMax H3 FL2VA; capas de atención y feed-forward |
| Parametros totales | No disponible (adaptador LoRA; el modelo base MiniMax H3 no se detalla) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base cuantizado a 4-bit (NF4) en carga; pesos del LoRA en fp32 |
| Idiomas soportados | No disponible (el pipeline es texto-a-vídeo; no se declaran idiomas) |
| Licencia | MiniMax H3 Community License Agreement (con restricciones territoriales) |
| Formato de pesos | safetensors (prefijo `diffusion_model.`, fp32) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado a las capas de atención y feed-forward del modelo base MiniMax H3 en su variante FL2VA, cargado en bf16 y cuantizado a 4-bit NF4 durante el entrenamiento. Los ficheros incluyen metadatos en safetensors que registran el modelo base, el rango, los pasos, la resolución y la etiqueta de disparo. El entrenamiento se realizó con OmniChar sobre 173 clips de 1 segundo (algunos por debajo del mínimo de 0,92 s de H3) a resolución 512, con learning rate constante de 1e-4, batch 1, 1.000 pasos y caption dropout de 0,05. Las leyendas provienen del dataset y se prefijaron con `inline-pixel,`. El audio no se entrenó.

El proceso completo llevó unos 38 minutos en una NVIDIA L40S a 2,3 s por paso, con un pico de 16,9 GB de VRAM. El checkpoint de 500 pasos captura el estilo pero se desvía del prompt (el autor cita la pérdida de la nieve en la escena del zorro), mientras que el de 1.000 pasos mantiene el estilo y sigue los tres prompts de referencia. Como innovación destacable, el autor documenta un flujo reproducible de entrenamiento de LoRA de estilo de vídeo en hardware de gama profesional, con workflow paso a paso publicado en omnichar.org.

## Capacidades

- Generación de vídeo texto-a-vídeo con estética pixel art retro (paleta oscura, sombreado lo-fi, aspecto de pantalla de juego).
- Aplicación de estilo mediante etiqueta de disparo `inline-pixel,` a fuerza 1.0.
- Compatibilidad con OmniChar (entorno de entrenamiento y render) mediante nodo Load LoRA sobre el nodo de texto-a-vídeo de MiniMax H3.
- Compatibilidad con ComfyUI: las 209 capas del LoRA parchean el checkpoint FL2VA con el cargador de LoRA nativo (verificado en el commit `4543fb7`).
- Dos checkpoints seleccionables (500 y 1.000 pasos) para equilibrar fidelidad al estilo frente a seguimiento del prompt.
- No entrena audio; las capacidades de audio dependen exclusivamente del modelo base.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo (el pipeline es texto-a-vídeo).

## Casos de uso

- Prototipado de escenas de videojuego retro: generar clips de 5 s a 768x432 con estética pixel art para maquetas de juego o tráilers, usando el checkpoint de 1.000 pasos para mantener el seguimiento del prompt.
- Creación de fondos animados para proyectos indie: prompts como paisajes nocturnos o interiores de cafetería renderizados con el look lo-fi del dataset, útiles como material de ambientación.
- Ajuste de estilo sobre un modelo de vídeo existente: servir como ejemplo reproducible de entrenamiento de LoRA de estilo en una sola GPU L40S en menos de una hora, aplicable a otros estilos con datasets propios.
- Investigación en personalización de modelos de vídeo: comparar checkpoints de 500 y 1.000 pasos para estudiar el compromiso entre fidelidad al estilo y adherencia al prompt.
- Integración en pipelines de ComfyUI: cargar el LoRA con el cargador nativo y encadenarlo a flujos de generación de vídeo existentes basados en MiniMax H3.
- Generación de material de previsualización para animación: clips cortos de 1 a 5 s con estética pixel art para validar composición y paleta antes de producir animación final.
- Docencia y divulgación: demostración práctica de cómo un LoRA de rango 16 modifica el estilo de un modelo de difusión de vídeo con un coste de entrenamiento bajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta comparaciones cualitativas mediante renders de 5 s a 768x432, 30 pasos de muestreo, semilla 42 y fuerza 1.0 sobre tres prompts (`fox`, `cafe`, `ship`), sin métricas cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento consumió 16,9 GB pico en una L40S con el base cuantizado a 4-bit NF4. La inferencia del modelo base H3 completo no se detalla.
- GPU recomendadas: NVIDIA L40S (usada por el autor para entrenar); se espera que el modelo base requiera GPUs de gama profesional o datacenter (A100, H100, L40S) por el tamaño del checkpoint FL2VA.
- Cabe en GPU consumer: no disponible; no se documenta ejecución en RTX 4090 ni similares.
- Opciones de despliegue: OmniChar (entorno de referencia del autor) y ComfyUI (verificado con el commit `4543fb7`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un pipeline de vídeo.
- Latencia y throughput: no disponible para inferencia; en entrenamiento, 2,3 s por paso y unos 38 minutos para 1.000 pasos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| inlineresearch/minimax-h3-pixel-art-lora | LoRA de estilo sobre MiniMax H3 (texto-a-vídeo) | No disponible (rango 16) | No disponible | Sin benchmarks; comparación cualitativa en 3 prompts | MiniMax H3 Community License (con territorios excluidos) | Hugging Face, con acceso restringido (gated) |
| MiniMaxAI/MiniMax-H3 (base) | Modelo de vídeo texto-a-vídeo | No disponible | No disponible | No disponible | MiniMax H3 Community License | Hugging Face |
| Otros LoRA de estilo para vídeo (p. ej. sobre HunyuanVideo) | LoRA de estilo | No disponible | No disponible | No disponible | Variable según base | No disponible en la información proporcionada |

No se dispone de datos cuantitativos para establecer una comparativa de rendimiento con alternativas; la única referencia comparable es el propio modelo base MiniMax H3, del que este LoRA es un derivado.

## Limitaciones y advertencias

- Defecto documentado: ambos checkpoints añaden con frecuencia una barra superior oscura con texto en pantalla ilegible, aprendida de clips de capturas de juegos presentes en el dataset.
- El checkpoint de 500 pasos se desvía del prompt (pérdida de elementos como la nieve en la escena del zorro); el de 1.000 pasos es el recomendado.
- No entrena audio; cualquier capacidad de audio depende del modelo base.
- Licencia restrictiva: la MiniMax H3 Community License Agreement no cubre uso, distribución o exhibición en la Unión Europea, el Reino Unido, la República de Corea ni los Estados Unidos de América, y aplica su Acceptable Use Policy a todo lo generado. Esto invalida su uso comercial en España sin revisión legal previa.
- Acceso restringido (gated): requiere aceptar la licencia y confirmar que el usuario no está en un territorio excluido.
- Riesgo de alucinación y sesgos: no documentados por el autor; al ser un LoRA de estilo sobre un modelo de vídeo, los sesgos del modelo base no se analizan.
- Compatibilidad con ComfyUI verificada a nivel de parcheo de capas, pero el render en ComfyUI no se ha comparado con el de OmniChar.
- Dataset de entrenamiento pequeño (173 clips de 1 s), lo que limita la generalización del estilo a escenas y composiciones no vistas.
- Idiomas soportados no declarados; el comportamiento multilingüe de los prompts no está verificado.

## Enlaces

- Hugging Face del LoRA: https://huggingface.co/inlineresearch/minimax-h3-pixel-art-lora
- Modelo base MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Dataset original (trojblue/test-HunyuanVideo-pixelart-videos, MIT): https://huggingface.co/datasets/trojblue/test-HunyuanVideo-pixelart-videos
- Dataset espejo usado en el entrenamiento: https://huggingface.co/datasets/inlineresearch/HunyuanVideo-pixelart-videos-sample
- Repositorio de OmniChar: https://github.com/omnichar/OmniChar
- Workflow de entrenamiento paso a paso: https://omnichar.org/workflows/minimax-h3-pixel-art-short-video-lora-training-locally
