# ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF

## Resumen

`ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF` es un repositorio de cuantizaciones GGUF publicadas por el usuario ggufvault a partir del modelo base `xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic`, que a su vez deriva de la linea `Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B`. El modelo tiene 9,41B parametros (pesos completos en el Hub: 9.197.093.888) y declara la arquitectura `Qwen3_5ForConditionalGeneration`, por lo que se trata de un modelo de la familia Qwen 3.5 afinado con datos y tecnicas de destilacion asociadas a DeepSeek. Su proposito es ofrecer una variante orientada a razonamiento y conversacion multilingue, con enfasis en la eliminacion de mecanismos de rechazo ("uncensored"), distribuida con licencia Apache 2.0.

La relevancia de este repo concreto es que permite ejecutar el modelo en local con llama.cpp, Ollama, LM Studio, Jan o Open WebUI, sin GPU de gran formato. La edicion i1-GGUF emplea cuantizacion no lineal con iMatrix y proteccion de tensores de salida/embeddings en Q8_0, calibrada con el corpus `bartowski_v6`. El modelo cubre seis idiomas (ingles, chino, coreano, japones, castellano y ruso) y dispone de plantilla de chat ChatML compatible con etiquetas think y con llamadas a herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (transformer, familia Qwen 3.5) |
| Parametros totales | 9,41B (9.197.093.888 en metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (edicion i1 con iMatrix); Q8_0, Q6_K, Q5_K_M y Q4_K_M disponibles en el repo estandar `-GGUF` del mismo autor |
| Idiomas soportados | ingles (en), chino (zh), coreano (ko), japones (ja), castellano (es), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen 3.5 bajo la clase `Qwen3_5ForConditionalGeneration`, con 9,41B parametros en un unico conjunto denso. Los metadatos y las etiquetas del repo apuntan a una cadena de entrenamiento con destilacion desde DeepSeek, ajuste supervisado (SFT), aprendizaje por refuerzo con GSPO, y rasgos multimodales heredados de Qwen (perdida de prediccion multi-token, vision y video). Sin embargo, la model card de esta edicion no documenta de forma exhaustiva los datos de preentrenamiento: no hay detalle de numero de tokens, composicion del dataset original ni receta de alineacion.

La parte especifica de este repositorio es la cuantizacion. Se emplea un perfil de cuantizacion compacto no lineal `IQ*` con iMatrix construido sobre un corpus de calibracion `bartowski_v6`, que mezcla `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El proceso usó `--chunks 40` y `--chunk 512`, es decir, aproximadamente 20.480 tokens de calibracion. Los tensores de salida y los embeddings quedan protegidos en Q8_0 para mitigar la degradacion en cuantizaciones bajas. La plantilla Jinja2 embebida en el GGUF (8.735 caracteres, lista para `--jinja`) incluye marcadores de vision, lógica de conteo de imagenes y videos.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla ChatML y etiquetas think para razonamiento previo a la respuesta.
- Razonamiento matematico y de cadena de pensamiento, con calibracion especifica sobre GSM8K.
- Generacion de codigo e instrucciones tecnicas, calibratoria sobre `python_code_instructions_18k_alpaca`.
- Soporte de tool calling / function calling mediante el formato `<tool_call>{"name": ..., "arguments": ...}</tool_call>` y un bloque `<tools>` en el prompt de sistema.
- Uso orientado a agentes y razonamiento de varios pasos.
- Capacidades multimodales heredadas de Qwen 3.5 segun la plantilla Jinja (marcadores `<|vision_start|>` y `<|vision_end|>` para imagenes y videos), aunque la edicion GGUF no garantiza que todos los tensores necesarios para vision esten presentes.
- Multilingue en seis idiomas: ingles, chino, coreano, japones, castellano y ruso.
- Variante "uncensored": elimina o reduce los mecanismos de rechazo producidos por alineacion de seguridad.

## Casos de uso

- Asistente local de programacion: con la edicion IQ4_XS o IQ4_NL puede ejecutarse en una GPU de consumo y servir como copiloto de codigo en entornos sin acceso a modelos en la nube, por ejemplo a traves de LM Studio o Open WebUI.
- Atencion al cliente multilingue: la plantilla ChatML permite mantener conversaciones con historial de varios turnos y generar respuestas en seis idiomas, incluido castellano, lo que lo hace viable para soporte en entornos con clientela internacional.
- Automatizacion de flujos con tool calling: el formato `<tool_call>` y el bloque `<tools>` permiten conectar el modelo a APIs externas y a agentes con razonamiento de varios pasos, util en pipelines de automatizacion.
- Generacion de codigo en CI/CD: puede usarse como generador de patches o revisores en pipelines self-hosted, gracias a la calibracion con instrucciones de codigo Python y a la ejecucion local sin dependencia de una API externa.
- Razonamiento matematico asistido: las etiquetas think y la calibracion con GSM8K facilitan usos de resolucion de problemas paso a paso en contextos educativos o de validacion interna.
- Investigacion y auditoria de alineacion: al ser una variante "uncensored" bajo Apache 2.0, resulta util como objeto de estudio en trabajos sobre sesgos, rechazo o filtros de seguridad, aunque debe manejarse con cautela.
- Despliegue en entornos aislados: al estar en GGUF y Apache 2.0, se puede integrar en instalaciones sin conexion a traves de llama.cpp u Ollama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia con IQ4_XS o IQ4_NL: en torno a 5,5-6 GB solo de pesos, mas la cache KV; en practica, alrededor de 7-9 GB para contextos moderados.
- VRAM estimada con cuantizaciones superiores (Q6_K, Q8_0): 8-11 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 para despliegues con mucho paralelismo; esta cuantizacion esta pensada para GPUs de consumo.
- Cabe sin problema en GPU de consumo como RTX 3060 12 GB, RTX 4070 o RTX 4080; con IQ4_XS puede encajar en una RTX 4070 8 GB si se vigila la cache KV.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo es compatible con endpoints y con librerias tipo `transformers` para el modelo base original.
- Latencia y throughput estimados: no disponible (no hay cifras publicadas en la model card).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic i1-GGUF | 9,41B | no disponible | Apache 2.0 | GGUF, llama.cpp, Ollama, LM Studio |
| DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic GGUF (mismo autor, quantizacion estandar) | 9,41B | no disponible | Apache 2.0 | Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic | 9,41B | no disponible | Apache 2.0 | pesos completos, transformers |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B | 9,41B | no disponible | no disponible | pesos completos |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es una variante "uncensored": reduce las protecciones de alineacion y puede generar contenido ofensivo, inseguro o factualmente incorrecto; no debe exponerse a usuarios finales sin una capa de moderacion.
- Riesgo de alucinacion: la model card no documenta evaluaciones de verdad factual ni una tasa de alucinacion.
- La longitud de contexto no esta publicada en la informacion disponible; no se debe asumir un valor concreto sin verificarlo en los archivos GGUF.
- La cuantizacion IQ4 reduce la precision; los benchmarks publicados, si existieran, serian del modelo en BF16 o FP16, no de estos GGUF.
- Aunque la plantilla Jinja incluye marcadores de vision, la edicion GGUF no garantiza que la parte multimodal este soportada en llama.cpp; conviene verificar antes de usarla con imagenes.
- El aviso "heretic" y "UNCENSORED" sugiere un proceso de edicion orientado a eliminar rechazos, lo que puede degradar la calidad en tareas sensibles o de razonamiento etico.
- Licencia Apache 2.0 permite uso comercial, pero la cadena de modelos base (`Jackrong`, `xtools-at`) deberia verificarse por si hubiera terminos adicionales no documentados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF
- Perfil del autor de la cuantizacion: https://huggingface.co/ggufvault
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Linea upstream: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B
- Repo de cuantizaciones estandar: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
