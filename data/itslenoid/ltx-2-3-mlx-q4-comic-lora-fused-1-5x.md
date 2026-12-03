# itslenoid/ltx-2.3-mlx-q4-comic-lora-fused-1.5x

## Resumen

ltx-2.3-mlx-q4-comic-lora-fused-1.5x es un checkpoint de generacion de video texto-a-video derivado de LTX-2.3, la familia de modelos de video de Lightricks, adaptado para ejecutarse en Apple Silicon mediante el framework MLX. El autor de esta variante es itslenoid, que parte del modelo base ya cuantizado a 4 bits de dgrauet (ltx-2.3-mlx-q4) y le fusiona un LoRA de estilo comic entrenado sobre su propio dataset de ilustracion, con una fuerza de fusion de 1.5x.

El resultado es un modelo listo para usar que produce estetica de comic-book con lineas de tinta mas marcadas y sombreado estilizado. Forma parte de una familia de cuatro variantes publicadas por el mismo autor: el adaptador LoRA independiente (fuerza ajustable), y tres checkpoints fusionados a 1.0x, 1.5x y 2.0x. Esta version concreta corresponde al punto intermedio-alto de estilizacion.

La relevancia de esta ficha es acotada: se trata de un modelo derivado, con 0 descargas y 1 like en el momento de la consulta, orientado a un nicho muy especifico (generacion de video estilizada en hardware Apple). No aporta arquitectura nueva; su interes esta en el flujo de cuantizacion MLX y en la fusion de LoRAs sobre un modelo de video.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LTX-2.3 (modelo de difusion texto-a-video de Lightricks); pesos en formato MLX cuantizados a 4 bits |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de video, no de texto) |
| Tipos de cuantizacion | 4 bits (Q4) en formato MLX; el LoRA original esta disponible como adaptador independiente |
| Idiomas soportados | no disponible (los prompts de ejemplo estan en ingles) |
| Licencia | LTX-2 Community License Agreement |
| Formato de pesos | MLX (cuantizacion 4-bit), tamano del repo 29.4 GB |

## Arquitectura y entrenamiento

El modelo subyacente es LTX-2.3 de Lightricks, un generador texto-a-video. Sobre el checkpoint base cuantizado a 4 bits (dgrauet/ltx-2.3-mlx-q4) se ha fusionado un LoRA de estilo comic entrenado con el framework project-kingmaker/visionary sobre el dataset itslenoid/comic-illustration-dataset. La fusion se aplica con un factor de 1.5x, lo que intensifica el efecto estilistico respecto a la variante 1.0x.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. La innovacion tecnica relevante es el pipeline de cuantizacion MLX (4 bits) para ejecucion en Apple Silicon y la tecnica de fusion de LoRA en el checkpoint, que evita tener que cargar el adaptador por separado a costa de perder la capacidad de ajustar la fuerza del estilo en tiempo de inferencia.

## Capacidades

- Generacion de video a partir de prompts de texto (pipeline text-to-video).
- Estilizacion comic-book mediante la palabra de activacion `COMIC` en el prompt.
- Lineas de tinta marcadas, sombreado estilizado y estetica de novela grafica con fuerza 1.5x.
- Control de camara descrito en lenguaje natural (paneos, travelling, planos de seguimiento), segun los ejemplos de la model card.
- Ejecucion nativa en Apple Silicon mediante MLX.
- No se documentan capacidades de tool calling, agentes, vision de entrada ni audio.
- Capacidades multilingues: no documentadas.

## Casos de uso

- Storyboards estilizados para produccion audiovisual: generar planos de referencia con estetica comic para presentar a clientes antes de rodar, usando el trigger `COMIC` para mantener coherencia visual entre planos.
- Prototipado de escenas para videojuegos con direccion de arte tipo novela grafica: el modelo permite iterar rapido sobre encuadres y movimiento de camara sin pipeline de render 3D.
- Generacion de clips para redes sociales con estetica comic: la fuerza 1.5x produce un look distintivo y reconocible adecuado para contenido de marca o canales tematicos.
- Previsualizacion de animaticos en estudios pequenos que trabajan en Mac: al ejecutarse en MLX sobre Apple Silicon, no requiere GPUs NVIDIA ni infraestructura cloud.
- Exploracion artistica y experimentacion con LoRAs de estilo: util para estudiar como afecta la fuerza de fusion (1.0x, 1.5x, 2.0x) al resultado final, comparando las tres variantes publicadas.
- Generacion de material de referencia para ilustradores: producir videos de referencia con lineas de tinta y sombreado que sirvan de base para dibujo o entintado manual.
- Demos y pruebas de concepto en local: el checkpoint fusionado permite una inferencia directa sin gestion de adaptadores, lo que simplifica entornos de demostracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon (el modelo usa la libreria MLX, no CUDA).
- Tamano del repo: 29.4 GB, por lo que se necesita al menos ese espacio libre en disco y memoria unificada suficiente para cargar los pesos cuantizados a 4 bits.
- VRAM/memoria unificada estimada: no disponible de forma explicita; por el tamano del checkpoint, se requiere un Mac con memoria unificada holgada (no confirmado por el autor).
- GPU recomendadas: no aplica en el sentido tradicional; el modelo esta pensado para chips Apple M-series. No se documenta compatibilidad con A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no disponible; el diseno es para Apple Silicon, no para GPUs de consumo NVIDIA.
- Opciones de despliegue: MLX (libreria nativa), descarga via Hugging Face CLI o huggingface_hub. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Fuerza de estilo | Formato | Licencia |
|---|---|---|---|---|
| itslenoid/ltx-2.3-mlx-q4-comic-lora | Adaptador LoRA | Ajustable (1.0x por defecto) | LoRA | LTX-2 Community License |
| itslenoid/ltx-2.3-mlx-q4-comic-lora-fused-1x | Checkpoint fusionado | 1.0x (equilibrado) | MLX 4-bit | LTX-2 Community License |
| itslenoid/ltx-2.3-mlx-q4-comic-lora-fused-1.5x (este) | Checkpoint fusionado | 1.5x (fuerte) | MLX 4-bit | LTX-2 Community License |
| itslenoid/ltx-2.3-mlx-q4-comic-lora-fused-2x | Checkpoint fusionado | 2.0x (maximo) | MLX 4-bit | LTX-2 Community License |

No se dispone de datos de rendimiento ni de comparativas con modelos de video de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo derivado de nicho: 0 descargas y 1 like en el momento de la consulta; no hay evidencia de uso en produccion ni validacion por terceros.
- La fusion a 1.5x elimina la posibilidad de ajustar la fuerza del estilo en inferencia; para control fino hay que usar el adaptador LoRA independiente.
- Dependencia exclusiva de MLX y Apple Silicon: no es portable a CUDA ni a otros backends sin conversion adicional.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de idioma; los prompts de ejemplo estan solo en ingles.
- Licencia LTX-2 Community License Agreement: es una licencia "other" con terminos especificos que deben revisarse antes de cualquier uso comercial; no es una licencia open source estandar.
- Al ser un modelo de video, la calidad y coherencia temporal dependen del prompt y no hay metricas publicadas que permitan estimar el rendimiento esperado.
- El tamano del repo (29.4 GB) implica requisitos de almacenamiento y memoria considerables para un equipo de sobremesa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/itslenoid/ltx-2.3-mlx-q4-comic-lora-fused-1.5x
- Modelo base: https://huggingface.co/dgrauet/ltx-2.3-mlx-q4
- Dataset de entrenamiento: https://huggingface.co/datasets/itslenoid/comic-illustration-dataset
- Framework de fine-tuning: https://github.com/project-kingmaker/visionary
- Variante LoRA independiente: https://huggingface.co/itslenoid/ltx-2.3-mlx-q4-comic-lora
- Variante fusionada 1.0x: https://huggingface.co/itslenoid/ltx-2.3-mlx-q4-comic-lora-fused-1x
- Variante fusionada 2.0x: https://huggingface.co/itslenoid/ltx-2.3-mlx-q4-comic-lora-fused-2x
- Licencia LTX-2: https://github.com/Lightricks/LTX-2/blob/main/LICENSE-2
- Repositorio LTX-2 de Lightricks: https://github.com/Lightricks/LTX-2
