# mynkz3/marvin-1

## Resumen

MARVIN-1 es un ajuste fino mediante LoRA del modelo Qwen3.5-2B de Unsloth (a su vez derivado de Qwen3.5-2B de Qwen), publicado por el autor mynkz3 bajo la marca MyRune como asistente compacto para ejecución en dispositivo. Se distribuye en formato GGUF cuantizado Q4_K_M (1,32 GB) junto con un proyector de visión opcional en BF16 (671 MB), lo que permite inferencia local en telefonos Android sin conexión de red.

El modelo esta orientado a conversaciones cotidianas, redaccion, explicaciones, planificacion y herramientas offline en movil. Su relevancia radica en que empaqueta un modelo multimodal (texto e imagen) de 2 mil millones de parametros en un formato listo para Android 10 o superior, con techo de contexto de 32.768 tokens en la aplicacion MyRune. La arquitectura heredada de Qwen3.5 combina capas de atención hibrida y capas recurrentes, lo que reduce el coste de memoria frente a un transformer denso equivalente.

El conjunto de datos de ajuste fino es privado y el autor no ha publicado evaluaciones comparativas, por lo que la ficha se apoya en las especificaciones declaradas y en las características conocidas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 con atención hibrida y capas recurrentes |
| Parametros totales | 2B (heredados del modelo base Qwen3.5-2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (techo de la app MyRune; sujeto a memoria del dispositivo) |
| Tipos de cuantizacion | Q4_K_M (lenguaje) y BF16 (proyector de visión) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (lenguaje y proyector separados) |

## Arquitectura y entrenamiento

MARVIN-1 se construye sobre Qwen3.5-2B, un transformer con atención hibrida y capas recurrentes. El ajuste se realizo con LoRA sobre el checkpoint de Unsloth y posteriormente se convirtio a GGUF y se cuantizo a Q4_K_M para inferencia local. El proyector de visión, necesario para tareas de imagen-texto, se distribuye aparte en BF16 sin cuantizar.

El dataset de ajuste fino es privado y el autor no especifica el numero de tokens, la composicion del corpus ni si se aplicaron técnicas de alineacion como RLHF o DPO. No se documentan innovaciones tecnicas adicionales mas alla de las heredadas del modelo base (atención hibrida, capas recurrentes) y del propio proceso de cuantizacion para despliegue en movil.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles (idiomas no declarados).
- Redaccion, explicaciones y planificacion segun la model card.
- Preguntas sobre imagenes mediante el proyector de visión opcional (pipeline image-text-to-text).
- Uso de herramientas offline soportadas en la aplicacion MyRune.
- Inferencia completamente local sin conexion de red tras importar los pesos.
- No se declara soporte explicito de tool calling generico, function calling, modo thinking ni capacidades de audio.
- No se documenta soporte multilingue ni agentes multi-paso.

## Casos de uso

- Asistente personal en Android: el modelo se importa en la app MyRune (APK ARM64, Android 10 o superior) y responde conversaciones cotidianas sin red, aprovechando el techo de 32.768 tokens para mantener contexto de sesion.
- Redaccion de textos breves en movil: correos, notas y resumenes generados offline, adecuado por el tamano de 2B y la cuantizacion Q4_K_M que cabe en RAM de telefono.
- Explicaciones y tutoria: respuestas a preguntas tecnicas o educativas con el modelo de lenguaje, sin necesidad de servidor.
- Planificacion de tareas: descomposicion de objetivos y listas de pasos en conversaciones de varias vueltas.
- Preguntas sobre fotos: con el proyector mmproj en BF16, el modelo describe o interpreta imagenes capturadas en el dispositivo, util para accesibilidad o lectura de carteles.
- Herramientas offline integradas: la app MyRune expone herramientas locales que el modelo puede invocar en tareas cotidianas, sin salida a internet.
- Prototipado de asistentes multimodales en dispositivo: util para desarrolladores que quieran evaluar un pipeline GGUF + proyector de visión en Android antes de pasar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el rendimiento, los idiomas soportados y la calidad de seguimiento de instrucciones no se han evaluado de forma exhaustiva para esta version.

## Requisitos de hardware

- VRAM/RAM para inferencia: aproximadamente 1,32 GB para el modelo de lenguaje en Q4_K_M; 671 MB adicionales si se carga el proyector de visión en BF16. El techo de contexto de 32.768 tokens y la memoria disponible del dispositivo condicionan el rendimiento real.
- GPU recomendadas: no se especifican; el caso de uso declarado es Android ARM64 (telefono), donde la inferencia se ejecuta en CPU/GPU integrada.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM (por ejemplo RTX 3050, RTX 4060) usando llama.cpp u Ollama con el GGUF Q4_K_M.
- Opciones de despliegue: aplicacion MyRune en Android (importacion de GGUF desde el dispositivo); en escritorio, llama.cpp u Ollama son compatibles con el formato GGUF, aunque el autor no los menciona.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MARVIN-1 | 2B | 32.768 (techo app) | Apache 2.0 | GGUF Q4_K_M + proyector BF16 | Ajuste LoRA de Qwen3.5-2B, orientado a Android |
| Qwen3.5-2B (base) | 2B | no disponible en esta ficha | Apache 2.0 | safetensors / GGUF | Modelo base sin ajuste; referencia upstream |
| Unsloth Qwen3.5-2B | 2B | no disponible en esta ficha | Apache 2.0 | safetensors | Checkpoint base usado para el LoRA |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo pequeno (2B): puede generar informacion incorrecta y calculos inexactos sin herramientas.
- Puede malinterpretar detalles de una imagen al usar el proyector de visión.
- Idiomas soportados no declarados; no se garantiza un buen rendimiento fuera del ingles.
- No se han publicado benchmarks ni evaluaciones de seguimiento de instrucciones.
- El dataset de ajuste fino es privado, lo que impide auditar sesgos o composicion.
- El rendimiento depende de la RAM disponible, la longitud de contexto y el hardware del dispositivo.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre calidad en produccion.
- La aplicacion MyRune y su codigo se distribuyen por separado del modelo; su licencia no se especifica en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/mynkz3/marvin-1
- Modelo base Unsloth: https://huggingface.co/unsloth/Qwen3.5-2B
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-2B
- Web de MyRune: https://myrune.pages.dev/
- Descargas de la app Android: https://github.com/mynkz3/myrune/releases
- Pesos del modelo de lenguaje: https://huggingface.co/mynkz3/marvin-1/resolve/main/MARVIN-1-Q4_K_M.gguf?download=true
- Proyector de visión: https://huggingface.co/mynkz3/marvin-1/resolve/main/mmproj-MARVIN-1-Q4_K_M.gguf?download=true
