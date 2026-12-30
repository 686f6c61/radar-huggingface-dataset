# masterpainter/solstice-62m-pixel-art

## Resumen

Solstice 62M 1.0 (edición de Navidad) es un modelo texto-a-imagen de difusión de flujo rectificado (*rectified flow*) especializado en la generación de sprites de arte pixelado de 32×32 píxeles en RGBA con transparencia binaria limpia. Lo desarrolla masterpainter (los enlaces de la model card apuntan al ecosistema ThalisAI) y está publicado bajo licencia Apache 2.0, con pesos en Safetensors y ONNX, además de scripts de entrenamiento, destilación y exportación.

El interés del modelo reside en su tamaño reducido frente a los generadores de imagen habituales: 61,8 millones de parámetros para las variantes Turbo y Guidance (61,6M en el modelo maestro o *teacher*), frente a los miles de millones de los modelos de difusión generalistas. Con el codificador de texto Solstice Prism 60M ocupa entre 1,0 y 1,4 GB de VRAM, lo que permite ejecutarlo en portátiles, en el navegador mediante WebGPU y en tarjetas de consumo de 4 GB, dibujando un sprite de 32×32 en 0,49 s sobre una GPU con ONNX.

Resuelve un problema concreto de los pipelines de videojuegos y prototipado: obtener sprites a su tamaño real, con transparencia binaria, sin reescalado posterior ni eliminación de fondo. La versión 1.0 mejora formas, sombreado e iluminación respecto a la beta y, según la evaluación del autor con modelos de visión de frontera, preferida en el 58 % de los veredictos no empatados sobre 144 pares de sprites.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de difusión con flujo rectificado (*rectified flow*) |
| Parámetros totales | 61,8M (Turbo y Guidance); 61,6M (teacher) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (distribución en Safetensors y ONNX; FP8 solo mencionado para el codificador de texto T5Gemma) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y ONNX |

## Arquitectura y entrenamiento

Solstice 62M emplea un transformer de difusión con formulación de flujo rectificado, una variante de los modelos de difusión que aprende trayectorias casi lineales entre ruido y datos, lo que reduce el número de pasos de muestreo necesarios. El modelo genera directamente tensores de 32×32 píxeles con canal alfa, de modo que la transparencia forma parte de la salida y no requiere postprocesado. La model card describe además un proceso de destilación por pasos: las variantes Turbo de 20 pasos y 2 pasos se destilan del modelo maestro, y la variante Guidance permite manejar la guía clasificadora sin los costes asociados a la inferencia con doble evaluación.

En cuanto a los datos, no se publica el número de tokens ni la composición del conjunto de entrenamiento en la información disponible. La model card sí indica que el modelo se entrenó con leyendas detalladas y con nombres cortos («a red potion», «corgi»), y que las palabras de vista y orientación (*front view*, *facing the viewer*) controlan la pose del sprite. El codificador de texto de referencia es T5Gemma-2b, con la alternativa reducida Solstice Prism 60M. El autor publica el entrenador, los scripts de destilación y exportación, y menciona tiempos de entrenamiento de LoRA de unos dos minutos con `--compile` en una tarjeta rápida, o sobre una gpu de 4 GB. No se documenta en la información disponible si hubo RLHF o DPO.

## Capacidades

- Generación de texto a imagen especializada en sprites de arte pixelado de 32×32 RGBA con transparencia binaria.
- Control de orientación y vista mediante palabras en el prompt (*front view*, *side view*, *facing the viewer*).
- Aceptación tanto de prompts cortos («a red potion», «corgi») como de leyendas largas y detalladas.
- Inferencia por lotes (`--batch 8`, `--prompts-file` con 32 sprites por pasada) y generación con semilla fija para reproducibilidad.
- Control adicional mediante imagen inicial o boceto (`--init-image`), bloqueo de paleta (`--palette pico8`), LoRAs (`--lora`) y tilesets.
- Redibujado de sprites con el mecanismo Sieve mencionado en la model card.
- Adaptación con LoRAs de estilos, materiales, personajes, temática navideña, herramientas (Doodle, Portrait, Tileset) y deslizadores.
- Ejecución en navegador (WebGPU), en ComfyUI mediante Pixel Art Nodes, desde Python y como ONNX.
- Soporte de *tool calling*, agentes, razonamiento multi-paso, visión o audio: no disponible (no son capacidades de este modelo).

## Casos de uso

- Prototipado rápido de sprites de personajes en videojuegos: el modelo produce un PNG RGBA de 32×32 sin reescalado ni eliminación de fondo, de modo que el sprite puede cargarse directamente en un motor 2D o en un atlas de texturas sin pasar por un pipeline de limpieza.
- Generación masiva de variantes de un mismo objeto con distintas semillas: con `--batch 8` y `--prompts-file` en lotes de 32, un estudio pequeño puede obtener decenas de candidatos por objeto en segundos para seleccionar a mano los mejores.
- Creación de tilesets y entornos pixelados: la model card documenta tilesets propios generados con el modelo, útiles para construir escenarios coherentes en 32×32 sin encargar trabajo de artista.
- Iteración de arte desde bocetos: con `--init-image` el diseñador dibuja una silueta aproximada y el modelo la convierte en un sprite acabado, lo que acelera la variación de poses y orientaciones.
- Búsqueda estilística con LoRAs: entrenando un LoRA en unos dos minutos sobre una tarjeta rápida o en una gpu de 4 GB, un equipo puede fijar el estilo de su juego o una temática concreta (por ejemplo, navideña) y generar sprites coherentes sin reentrenar el modelo base.
- Integración en ComfyUI y en el navegador para previsualización: el Space de WebGPU permite a diseñadores sin entorno local probar prompts y ver resultados sin instalar nada, y Pixel Art Nodes lleva el mismo flujo a un pipeline de ComfyUI con LoRAs y tilesets.
- Generación dentro de un motor o aplicación en cliente: con ONNX y WebGPU los sprites pueden producirse localmente en el navegador, sin depender de una api externa, útil en herramientas de autoría web o juegos con contenido generado en tiempo de carga.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks numéricos de tipo MMLU, HumanEval o GSM8K, que no aplican a un modelo de generación de imagen. Sí incluye una evaluación comparativa frente a la beta del propio modelo.

| Evaluación | Resultado |
|---|---|
| Preferencia ciega frente a la beta (4 modelos de visión de frontera, 144 pares de sprites) | 1.0 preferida en 3 de cada 4 modelos evaluadores; 58 % de los veredictos no empatados |
| Latencia por sprite en ONNX con GPU (Turbo 20 pasos) | 0,49 s |
| Rendimiento en PyTorch con `--cuda-graph`, lotes de 64 (Turbo 20 pasos) | Aproximadamente 49 sprites por segundo |
| Borrador rápido (Turbo 2 pasos) | 0,047 s por sprite |
| Motor Flare sobre tarjeta Blackwell de centro de datos (solo muestreador, medido en la beta de misma arquitectura) | Aproximadamente 4.900 sprites por segundo |

## Requisitos de hardware

- VRAM estimada: entre 1,0 y 1,4 GB de GPU con el codificador de texto Solstice Prism 60M; el codificador T5Gemma-2b de referencia (con acceso restringido) ronda los 6 GB; su copia T5Gemma-2b FP8 sin acceso restringido ocupa unos 2,6 GB.
- Caben en gpu de consumo de 4 GB, según indica el autor para el entrenamiento de LoRAs; la inferencia es viable también en cpu.
- Gpu recomendadas: cualquier gpu con soporte de CUDA para PyTorch u ONNX; en tarjetas de centro de datos Blackwell el motor Flare alcanza el mayor rendimiento documentado. No se citan modelos concretos como RTX 4090, A100 o H100 en la información disponible.
- Opciones de despliegue: Python con `generate.py` (acepta Safetensors y ONNX), ONNX Runtime, Space de WebGPU para navegador, nodos de ComfyUI y el motor Flare para lotes masivos.
- Latencia y rendimiento: 0,49 s por sprite en ONNX sobre una gpu, 0,047 s con el modelo Turbo de 2 pasos, 49 sprites/s en lotes de 64 con PyTorch y `--cuda-graph`, y unas 4.900 imágenes/s con Flare en Blackwell (solo muestreador).

## Comparativa con modelos similares

No se han facilitado datos de modelos comparables en la información disponible. Los modelos de difusión de texto a imagen de uso habitual (Stable Diffusion, SDXL, Flux) manejan decenas o miles de millones de parámetros y no se distribuyen con salida nativa de 32×32 RGBA, por lo que no son comparables en huella de memoria ni en flujo de trabajo. La única comparación publicada es interna: Solstice 62M 1.0 frente a Solstice 62M beta, con ventaja visual y 58 % de preferencias no empatadas, y frente al modelo maestro del propio autor.

## Limitaciones y advertencias

- Dominio muy acotado: el modelo solo está entrenado para sprites pixelados de 32×32; no sirve para imágenes de mayor resolución ni para escenas fotográficas.
- No se publica información sobre sesgos de los datos de entrenamiento ni sobre el idioma de los prompts; la model card no declara idiomas soportados.
- Riesgo de alucinación visual en prompts ambiguos o poco habituales; el autor recomienda usar palabras de vista y orientación para controlar la pose.
- El codificador de referencia T5Gemma-2b es de acceso restringido y ~6 GB; para reducir memoria debe usarse Solstice Prism 60M o la copia FP8 de 2,6 GB, con posibles diferencias de calidad no cuantificadas.
- Las cifras de rendimiento con Flare se midieron en la beta, no en el modelo 1.0, aunque de la misma arquitectura.
- No se detallan restricciones adicionales a la Apache 2.0; el uso comercial está permitido bajo esa licencia siempre que se respeten sus términos (aviso de licencia y de copyright).
- El repositorio pesa 27,4 GB, muy por encima del tamaño de los parámetros del modelo, por lo que la descarga debe filtrarse con `allow_patterns` para no traer artefactos innecesarios.
- Los enlaces de la model card apuntan a organizaciones ThalisAI, mientras que el ID del repositorio y el autor son masterpainter; conviene verificar la trazabilidad de los archivos antes de desplegar en producción.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/masterpainter/solstice-62m-pixel-art
- Repositorio original citado en la model card: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Space WebGPU: https://huggingface.co/spaces/ThalisAI/solstice-62m-webgpu
- ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- Modelos LoRA de Solstice: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Prompt Library: https://thalismind.github.io/solstice-prompt-library/
- Discord de Thalis AI: https://discord.gg/jnnJCNwfhY
- Motor Flare: https://github.com/thalismind/solstice-62m-flare
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
