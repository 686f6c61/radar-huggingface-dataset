# divinetribe/AesCode-32B-MLX-4bit

## Resumen

AesCode-32B-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo microsoft/AesCode-32B, un finetune de Qwen/Qwen3-VL-32B-Instruct orientado a la generacion de codigo HTML y CSS a partir de capturas de pantalla (infografias, diapositivas, posters, dashboards y paginas de producto). El modelo original lo desarrolla el equipo AesCode de Microsoft y la cuantizacion la publica el usuario divinetribe para ejecucion local en Apple Silicon mediante la libreria mlx-vlm.

La particularidad de este build es que solo el language tower se cuantiza a 4 bits, mientras que los 351 tensores `vision_tower.*` se mantienen en bfloat16 junto con los ficheros de configuracion del procesador y de vision, de modo que la ruta de imagen conserva su calidad. El repositorio ocupa 19,6 GB, aproximadamente una cuarta parte del tamano en bf16, lo que permite ejecutar un modelo multimodal de 32B de forma privada y sin conexion en ordenadores Mac con chip de la serie M.

Su relevancia actual reside en que ofrece generacion de codigo guiada por imagen con un rendimiento elevado en el benchmark propio de los autores (85,89 de puntuacion global en 300 muestras de estilo infografia) y con una licencia Apache-2.0 permisiva, todo ello sin depender de APIs en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (transformer multimodal con vision tower) |
| Parametros totales | 32B en el modelo base; recuento exacto del build no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit en el language tower; vision tower en bfloat16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-VL-32B-Instruct, un transformer multimodal con un language tower y un vision tower, y ha sido afinado por Microsoft como microsoft/AesCode-32B para la tarea concreta de recrear interfaces a partir de una imagen de referencia. La cuantizacion MLX de 4 bits afecta unicamente a los pesos del lenguaje; los 351 tensores `vision_tower.*` permanecen en bf16 y se conservan intactos tanto `vision_config` como los ficheros de configuracion del procesador.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si el proceso de ajuste incluyo RLHF o DPO. El nombre del paper de los autores, "AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards", sugiere el uso de recompensas multimodales desacopladas durante el entrenamiento, pero la informacion proporcionada no detalla la metodologia.

## Capacidades

- Generacion de codigo HTML y CSS a partir de capturas de pantalla, con foco en infografias, diapositivas, posters, dashboards y paginas de producto.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con lectura de elementos visibles en una captura real: navegacion, grillas, formularios, botones, insignias y miniaturas.
- Generacion de texto y conversacion multirrondo (tag conversational).
- Auditoria de paginas a partir de una captura: el autor documenta una prueba de auditoria SEO, marketing y accesibilidad, incluida la escritura de texto alternativo para imagenes.
- Generacion de codigo en un unico fichero HTML con CSS en linea, segun el ejemplo de uso de la model card.
- Ejecucion local y privada en Apple Silicon mediante mlx-vlm, sin claves de API ni telemetria.
- No se documenta soporte explicito de tool calling, function calling, modo thinking ni agentes en la informacion disponible.

## Casos de uso

- Recreacion de interfaces a partir de capturas: el modelo recibe una imagen y devuelve un fichero HTML con CSS en linea que replica la composicion, util para prototipado rapido y maquetacion desde referencias visuales.
- Generacion de dashboards y paginas de producto: la lectura de elementos de interfaz y la salida en codigo permiten convertir un mockup en una pagina funcional sin escribir el marcado a mano.
- Auditoria de accesibilidad y SEO sobre capturas: el modelo identifica elementos de la pagina y redacta textos alternativos, apto para revisiones rapidas de sitios existentes.
- Generacion de infografias y posters en HTML: la evaluacion de los autores se centra en 300 muestras de estilo infografia, por lo que el modelo esta entrenado para ese dominio concreto.
- Automatizacion de la maquetacion de diapositivas: a partir de una imagen de slide, se obtiene el codigo HTML/CSS correspondiente para exportar o integrar en un sistema de presentaciones.
- Despliegue local en estaciones de trabajo Mac: con mlx-vlm y aproximadamente 18 GB en disco, el modelo cabe en Macs con Apple Silicon para desarrollo privado sin dependencia de la nube.
- Integracion en editores o asistentes tipo Claude Code Local, segun el autor del build, para ejecucion sin conexion.

## Benchmarks y rendimiento

Los numeros proceden del benchmark propio de los autores de AesCode con 300 muestras de estilo infografia, valoradas en adherencia a reglas y calidad visual, tal como se recogen en la model card del modelo base.

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85,89 | 77,44 |
| Claude Opus 4.8 (sin referencia) | 76,78 | no disponible |
| GPT-5.5 (sin referencia) | 76,31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61,10 | no disponible |

Estos resultados corresponden al modelo original microsoft/AesCode-32B. No se han publicado resultados independientes del build MLX 4-bit; el autor documenta unicamente una prueba cualitativa de vision antes de la subida. Para evaluaciones generales de vision del backbone, la model card remite a los resultados oficiales de Qwen3-VL-32B-Instruct.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio ocupa 19,6 GB y el modelo ronda los 18 GB en disco (cifra indicada por el autor). Para inferencia se requiere memoria unificada por encima de esa cifra, mas margen para la cache y los tensores de vision en bf16; no se da una cifra exacta de consumo durante la ejecucion.
- GPUs recomendadas: no aplica directamente, ya que el formato MLX esta disenado para Apple Silicon. No se indica soporte para A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: pensado para Macs con chip de la serie M; el autor afirma que el 4-bit es aproximadamente "un cuarto de tamano para las maquinas mas pequenas". No se especifica que modelos concretos de Mac lo soportan.
- Opciones de despliegue: mlx-vlm sobre Apple Silicon, con comando `python -m mlx_vlm.generate` y soporte de imagen y prompt. No se mencionan alternativas como vLLM, llama.cpp, Ollama o TGI para este build.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Overall, benchmark AesCode) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-32B-MLX-4bit | 32B (base) | no disponible | 85,89 (heredado de AesCode-32B, no medido en este build) | Apache-2.0 | Hugging Face (mlx, safetensors) |
| microsoft/AesCode-32B | 32B | no disponible | 85,89 | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-VL-32B-Instruct | 32B | no disponible | 61,10 (con imagen de referencia) | no disponible en la informacion | Hugging Face |
| Claude Opus 4.8 | no disponible | no disponible | 76,78 (sin imagen de referencia) | no disponible | API comercial |
| GPT-5.5 | no disponible | no disponible | 76,31 (sin imagen de referencia) | no disponible | API comercial |

Existen otras dos cuantizaciones del mismo modelo publicadas por el mismo autor: AesCode-32B-MLX-bf16 (calidad completa) y AesCode-32B-MLX-8bit (la mitad de tamano).

## Limitaciones y advertencias

- La cuantizacion de 4 bits sacrifica precision: el propio autor advierte de que no aporta conocimiento ni garantiza que la salida sea correcta.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: presente como en cualquier modelo generativo de codigo; no se documenta una evaluacion especifica.
- Idiomas: solo se declara ingles, por lo que no hay soporte garantizado de castellano ni de otros idiomas.
- Restricciones de licencia: Apache-2.0, permisiva tanto para uso comercial como no comercial; no se indican clausulas adicionales.
- Despliegue: el formato MLX esta atado a Apple Silicon y a la libreria mlx-vlm; no es portable a GPUs NVIDIA ni a infraestructura en la nube convencional sin conversion previa.
- Los benchmarks citados corresponden al modelo original de Microsoft y no al build 4-bit, cuyo rendimiento cuantitativo no se ha publicado.
- La validacion de vision del build se reduce a una prueba cualitativa sobre una captura concreta, no a una evaluacion sistematica.
- La tarea esta orientada a un dominio estrecho (maquetacion a partir de imagen); el rendimiento en otras tareas no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/AesCode-32B
- Backbone: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Variante bf16: https://huggingface.co/divinetribe/AesCode-32B-MLX-bf16
- Variante 8-bit: https://huggingface.co/divinetribe/AesCode-32B-MLX-8bit
- Paper: https://arxiv.org/abs/2610.18860
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- GitHub del autor: https://github.com/nicedreamzapp
- Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- GitHub Sponsors del autor: https://github.com/sponsors/nicedreamzapp
- Pagina del autor: https://nicedreamzwholesale.com/software/huggingface/
