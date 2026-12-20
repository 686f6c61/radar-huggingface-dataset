# divinetribe/AesCode-32B-MLX-bf16

## Resumen

AesCode-32B-MLX-bf16 es una conversion a formato MLX, en precision completa bfloat16, del modelo microsoft/AesCode-32B, un finetune de Qwen/Qwen3-VL-32B-Instruct orientado a la generacion de artefactos visuales ricos en informacion (diapositivas, posters, dashboards, paginas de producto) en HTML y CSS a partir de un prompt y una imagen de referencia. La conversion la publica el usuario divinetribe y mantiene intacta la torre de vision (los 351 tensores `vision_tower.*`), de modo que el modelo ve una captura de pantalla y escribe el codigo correspondiente.

El modelo tiene 33.357.390.064 parametros (33,4B) en bfloat16, con arquitectura Qwen3VLForConditionalGeneration (multimodal image-text-to-text), y se ejecuta de forma nativa en Apple Silicon mediante mlx-vlm, sin PyTorch ni inferencia en la nube. Su relevancia actual radica en que permite ejecutar localmente y de forma privada un modelo de generacion de codigo estetico con vision, en la linea de calidad de modelos frontera cerrados segun la evaluacion de los autores.

La ficha describe esta build MLX concreta; las capacidades del modelo base (microsoft/AesCode-32B) se heredan de la conversion, que no modifica el comportamiento del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (transformer multimodal vision-lenguaje) |
| Parametros totales | 33.357.390.064 (33,4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 sin cuantizar en esta build; existen variantes MLX 8-bit y 4-bit en la misma familia |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base es un finetune de Qwen/Qwen3-VL-32B-Instruct, por lo que hereda la arquitectura multimodal Qwen3-VL, con torre de vision y modelo de lenguaje acoplados para tareas image-text-to-text. Esta build MLX conserva todos los tensores de la torre de vision (351 tensores `vision_tower.*`) junto con `vision_config` y los ficheros de configuracion del procesador, y reempaqueta los pesos bfloat16 en formato MLX para su carga nativa en Mac con chip de la serie M.

Segun la model card, el entrenamiento del modelo base se describe en el paper "AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards" (arXiv:2610.18860), que propone recompensas multimodales desacopladas para generar codigo con calidad estetica. No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO. La conversion MLX no altera el comportamiento del modelo: son los mismos pesos bfloat16 de 33,4B reempaquetados.

## Capacidades

- Generacion de codigo HTML y CSS a partir de una imagen de referencia: recrea capturas de pantalla como ficheros HTML con CSS en linea.
- Generacion de artefactos visuales ricos en informacion: diapositivas, posters, dashboards y paginas de producto.
- Vision multimodal: lectura de capturas de pantalla y analisis de paginas web reales (SEO, marketing, accesibilidad, textos alternativos de imagenes).
- Razonamiento multimodal image-text-to-text con salida conversacional.
- Capacidad de auditoria visual: la model card documenta una prueba real sobre una pagina de producto en la que el modelo identifico producto, migas de pan, valoracion, rango de precios y boton de compra, y propuso texto alternativo para cada imagen.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos (language: en).
- Modo de pensamiento (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Recreacion de interfaces a partir de capturas: el modelo recibe una captura de pantalla y devuelve un unico fichero HTML con CSS en linea, util para prototipado rapido de front-end y para convertir disenos existentes en codigo funcional.
- Generacion de paginas de producto y dashboards: a partir de una imagen de referencia y un prompt, produce artefactos HTML/CSS con estructura, jerarquia visual y contenido, adecuado para equipos de marketing y diseno que necesitan maquetas rapidas.
- Auditoria de accesibilidad y SEO sobre imagenes de paginas web: el modelo lee una captura de una pagina real y propone mejoras de titulo, meta descripcion, marcado estructurado y textos alternativos, como se documenta en la prueba de la model card.
- Desarrollo local y privado en macOS: al ejecutarse con mlx-vlm en Apple Silicon sin nube, API keys ni telemetria, encaja en flujos de trabajo con requisitos de confidencialidad, como prototipado interno o tratamiento de capturas de productos no publicos.
- Integracion en flujos tipo Claude Code Local: la model card indica que puede ejecutarse dentro de Claude Code en un Mac propio mediante la herramienta Claude Code Local, lo que permite asistencia de codigo offline en estaciones de trabajo Apple.
- Generacion de material visual para documentacion tecnica: convertir diagramas o capturas de herramientas en HTML embebible en documentacion, con la ventaja de que la torre de vision se conserva y el modelo interpreta la imagen de entrada.
- Evaluacion comparativa de modelos de codigo estetico: el modelo sirve como referencia local para reproducir la evaluacion del paper (300 muestras de estilo infografia) sin depender de servicios en la nube.

## Benchmarks y rendimiento

Los datos proceden del paper de los autores (arXiv:2610.18860) y de la model card de microsoft/AesCode-32B, sobre un benchmark de 300 muestras de estilo infografia puntuadas en correccion de seguimiento de reglas y calidad visual. No hay leaderboard publico independiente que liste AesCode.

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85.89 | 77.44 |
| Claude Opus 4.8 (sin referencia) | 76.78 | no disponible |
| GPT-5.5 (sin referencia) | 76.31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61.10 | no disponible |

Segun la model card, AesCode-32B mejora en 22,4 puntos la calidad visual respecto al baseline Qwen3-VL del mismo tamano. Para evaluaciones generales de vision del backbone, deben consultarse las evaluaciones oficiales de Qwen3-VL-32B-Instruct, que corresponden al modelo base y no a AesCode.

## Requisitos de hardware

- VRAM/unified memory estimada: la build bf16 ocupa aproximadamente 62 GB en disco y el repositorio 66,7 GB; en inferencia requiere memoria unificada del orden de decenas de GB, por lo que solo es viable en Mac con 64 GB o mas de memoria unificada.
- GPU recomendadas: Apple Silicon de la serie M con memoria unificada amplia (M-series Mac). No se proporcionan requisitos para GPU NVIDIA en esta build.
- Cabe en GPU consumer: no en GPUs consumer con menos de 64 GB de memoria; para maquinas mas pequenas la familia ofrece variantes MLX 8-bit (aproximadamente la mitad de tamano) y 4-bit (un cuarto).
- Opciones de despliegue: mlx-vlm en Apple Silicon (comando `python -m mlx_vlm.generate`), sin PyTorch ni inferencia en la nube. No se documentan opciones vLLM, llama.cpp, Ollama ni TGI para esta build MLX.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (benchmark AesCode, Overall) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-32B-MLX-bf16 (esta build) | 33,4B | no disponible | 85.89 (modelo base) | apache-2.0 | Hugging Face, formato MLX para Apple Silicon |
| microsoft/AesCode-32B | 32B (según nombre) | no disponible | 85.89 | apache-2.0 | Hugging Face (formato original) |
| Qwen/Qwen3-VL-32B-Instruct | 32B | no disponible | 61.10 (con referencia) | no disponible | Hugging Face |
| Claude Opus 4.8 | no disponible | no disponible | 76.78 (sin referencia) | propietaria | API cerrada |
| GPT-5.5 | no disponible | no disponible | 76.31 (sin referencia) | propietaria | API cerrada |

La comparativa refleja los datos de la model card: AesCode-32B supera al backbone Qwen3-VL-32B en el benchmark de generacion de codigo estetico y se situa en el rango de modelos frontera cerrados, con la ventaja de ser abierto y ejecutable en local.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; como modelo generativo de codigo y texto, puede producir contenido plausible pero incorrecto en detalles de la imagen de entrada.
- Limitaciones de idioma: los metadatos indican soporte unicamente en ingles (language: en), lo que limita su uso en castellano u otros idiomas.
- Limitaciones de contexto: la longitud de contexto no esta disponible en la informacion proporcionada.
- Restricciones de licencia: apache-2.0, permisiva para uso comercial con atribucion y avisos correspondientes; deben respetarse las condiciones de la licencia del modelo base y de Qwen3-VL.
- Caveat de produccion: esta build esta pensada para Apple Silicon con mlx-vlm; no es portable directamente a entornos CUDA ni a servidores con GPU NVIDIA sin reconvertir los pesos.
- Requisito de memoria: la build bf16 necesita aproximadamente 62 GB en disco y memoria unificada elevada; en maquinas con menos memoria deben usarse las variantes 8-bit o 4-bit, con posible perdida de calidad.
- La evaluacion de calidad visual procede de los autores del modelo base y de un benchmark propio de 300 muestras; no existe leaderboard independiente que valide estos resultados.
- La model card menciona variantes "abliterated" (sin censura) de la misma familia; no forman parte de esta build y deben evaluarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-MLX-bf16
- Modelo base: https://huggingface.co/microsoft/AesCode-32B
- Backbone: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Paper: https://arxiv.org/abs/2610.18860
- Variante 8-bit: https://huggingface.co/divinetribe/AesCode-32B-MLX-8bit
- Variante 4-bit: https://huggingface.co/divinetribe/AesCode-32B-MLX-4bit
- Linea abliterated: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-bf16
- Perfil del autor: https://huggingface.co/divinetribe
- GitHub del autor: https://github.com/nicedreamzapp
- Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
