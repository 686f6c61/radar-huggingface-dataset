# botnick/Srida-Mini-Qwen4-35B-TH-Uncensored-GGUF

## Resumen

Srida Mini es una adaptación en formato GGUF del modelo Qwen4-35B-A3B orientada a tailandés y a ejecución en equipos con poca memoria (un Mac de 16 GB). Lo publica el usuario botnick dentro del proyecto Srida, cuya web es srida.ai. El modelo parte del archivo IQ3_XXS cuantizado por ISTA-DASLab con el método GSQ-RCO y le sustituye únicamente la cabeza de salida (`output.weight`) por una cabeza tailandesa en Q8_0, dejando intactos los otros 910 tensores del archivo original byte a byte.

Se trata de un modelo de mezcla de expertos (MoE) derivado de Qwen4-35B-A3B, con 35B parámetros totales y unos 3B activos por token. La variante Mini añade además un control vector externo que se aplica en tiempo de ejecución (no modifica los pesos) para reducir las negativas del modelo, y una tabla de n-gramas en un segundo archivo GGUF que llama.cpp carga automáticamente si se coloca junto al modelo principal.

Su relevancia práctica es que demuestra que un MoE de este tamaño puede correr a 24-26 tok/s en un Apple M6 con 16 GB de RAM usando llama.cpp, con un archivo principal de 15,7 GB. La licencia es Apache-2.0 y los idiomas declarados son tailandés e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) derivada de Qwen4-35B-A3B; pesos en GGUF |
| Parametros totales | 35B (dato de la model card); el campo safetensors del repo indica 79.872 (unidad no especificada, probablemente millones, es decir ~79,9B; discrepancia no resuelta) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 8192 tokens en la configuración de ejemplo (`-c 8192`); máximo nativo no disponible |
| Tipos de cuantizacion | IQ3_XXS (cuerpo, generado por ISTA-DASLab con GSQ-RCO); Q8_0 (cabeza `output.weight` tailandesa); IQ4_NL (tabla de n-gramas); control vector en GGUF de 0,3 MB |
| Idiomas soportados | Tailandés (th) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en dos archivos: `Srida-Mini-IQ3_XXS-00001-of-00002.gguf` (15,7 GB) y `Srida-Mini-IQ3_XXS-00002-of-00002.gguf` (11,5 GB) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen4-35B-A3B: un transformer con mezcla de expertos, 35B parámetros totales y aproximadamente 3B activos por token. Srida Mini no reentrena el modelo: parte del archivo IQ3_XXS publicado por ISTA-DASLab, cuantizado con el método GSQ-RCO, y conserva 910 tensores idénticos byte a byte. La única modificación de pesos es la cabeza `output.weight`, reemplazada por una cabeza tailandesa en Q8_0 siguiendo la receta rank-3 de centillex-labs (Qwen4-35B-A3B-TH-GGUF v3.3, generada con la herramienta Wisp).

El componente de "descensura" no está en los pesos: se aplica mediante un control vector (`qwen4-35b-a3b-cvec-nht.gguf`) que llama.cpp inyecta en tiempo de ejecución, con un valor recomendado de −0,1. Este vector y la tabla de n-gramas en IQ4_NL provienen del modelo de alesha-pro y se usan sin modificar. La model card no documenta el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo base Qwen4 y no se detallan aquí.

## Capacidades

- Generación de texto en tailandés e inglés, con una cabeza de salida específicamente adaptada al tailandés.
- Razonamiento y generación de código heredados del modelo base Qwen4-35B-A3B (no verificados de forma independiente en esta variante).
- Modo de pensamiento (thinking) del modelo base, mencionado en la metodología de evaluación (se midió con y sin modo de pensamiento).
- Reducción de negativas mediante control vector externo: la model card reporta 0 negativas en 800 consultas con el valor −0,1.
- Ejecución en CPU/GPU híbrida vía llama.cpp, con soporte de Metal en Apple Silicon.
- Carga automática de la tabla de n-gramas en IQ4_NL si el segundo archivo se coloca junto al principal.
- Soporte de plantilla de chat con `--jinja`.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni multimodalidad; la model card indica que no hay archivo mmproj porque no se ha probado con este conjunto.

## Casos de uso

- Asistentes en tailandés en hardware de consumo: un Mac de 16 GB puede servir un chatbot en tailandés a 24-26 tok/s con contexto de 8k, suficiente para atención al cliente de primer nivel sin infraestructura GPU dedicada.
- Despliegue en portátiles Apple Silicon para desarrollo y pruebas: el modelo cabe en 16 GB de RAM sin swap y permite iterar localmente sobre prompts y flujos antes de escalar a un modelo mayor.
- Investigación sobre control vectors: el repositorio incluye el vector y valores de escala documentados (−0,1 seguro, −0,14 límite, −0,2 degradación, −0,4 rotura), lo que sirve como caso de estudio reproducible de edición de comportamiento en inferencia.
- Generación de contenido en tailandés con baja tasa de negativas: útil en tareas creativas o de redacción donde los rechazos del modelo base resultan un obstáculo, siempre con las salvaguardas externas adecuadas.
- Prototipado de aplicaciones bilingües th/en: la ventana de 8k y el soporte de plantilla Jinja permiten montar servicios con `llama-server` en una sola máquina.
- Evaluación comparativa de cuantizaciones: la model card ofrece una comparación pareada frente a Srida v2 Q8_0 (60 GB) con prueba de McNemar, útil para decidir si una cuantización IQ3_XXS es suficiente para un caso concreto.
- Experimentación con decodificación asistida por n-gramas: el segundo archivo IQ4_NL se lee desde disco fila a fila sin consumir RAM, un patrón interesante para equipos con memoria limitada.

## Benchmarks y rendimiento

La model card no publica puntuaciones de benchmarks estándar (MMLU, HumanEval, GSM8K u otros). Sí incluye una comparación pareada frente a Srida v2 Q8_0 (60 GB), con seed 1, modo de pensamiento desactivado, parámetros de muestreo de la model card y prueba de McNemar bilateral, además de una medición de negativas en 800 consultas (2 rondas, seeds 1-2, con y sin modo de pensamiento). Los resultados concretos de esa comparación no están disponibles en el texto proporcionado.

Datos de rendimiento medidos en un Apple M6 de 16 GB con llama.cpp b13146 (Metal), un usuario, contexto 8k y respuestas de 200 tokens:

| Configuración | Generación (tok/s) | Lectura de prompt (tok/s) | RAM libre mínima |
|---|---:|---:|---:|
| Sin `-ngl` (gestión automática, recomendado) | 24-26 | 18-24 | 11 %, sin swap |
| `-ngl 99 --n-cpu-moe 12` | 22-24 | 14-21 | 12 % |
| `-ngl 99 --n-cpu-moe 20` | 17-22 | 8-30 | 27 % |
| `-ngl 99` (todo en GPU) | No funciona | — | VRAM insuficiente |

## Requisitos de hardware

- Archivo principal de 15,7 GB más tabla de n-gramas de 11,5 GB (esta última se lee desde disco fila a fila y no consume RAM).
- RAM estimada: 16 GB es suficiente en Apple Silicon con la configuración recomendada (sin `-ngl`), con un 11 % de RAM libre mínima y sin swap.
- GPU recomendadas: no hay datos para A100, H100 o RTX 4090 en la información disponible. La única medición publicada es en Apple M6 de 16 GB con Metal.
- En consumer GPU: el modelo no cabe entero en una GPU de 16 GB; la model card confirma que `-ngl 99` falla por VRAM insuficiente. La estrategia viable es descargar expertos a CPU con `--n-cpu-moe`.
- Opciones de despliegue: llama.cpp (versión b13146 o superior; el soporte de control vectors para Qwen4 requiere el commit `db7654f` del 5 de diciembre de 2026) y `llama-server`. No se documentan vLLM, TGI ni Ollama para este formato concreto.
- Latencia y throughput: 24-26 tok/s de generación y 18-24 tok/s de lectura de prompt en el hardware citado, con un solo usuario y contexto de 8k.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Srida Mini (este) | 35B totales, ~3B activos | 8k en la configuración de ejemplo | GGUF IQ3_XXS + Q8_0 | Apache-2.0 | 15,7 GB, corre en 16 GB de RAM |
| Srida v2 | 35B totales, ~3B activos | No disponible | GGUF Q8_0 | Apache-2.0 | 60 GB; referencia de calidad en la comparación pareada |
| Qwen4-35B-A3B (base) | 35B totales, ~3B activos | No disponible | Safetensors y otras | Apache-2.0 | Modelo original de Alibaba Cloud, sin adaptación al tailandés |
| Qwen4-35B-A3B-TH-GGUF v3.3 (centillex) | 35B totales, ~3B activos | No disponible | GGUF | Apache-2.0 | Fuente de la receta de cabeza tailandesa rank-3 |
| Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF (alesha-pro) | 35B totales, ~3B activos | No disponible | GGUF | Apache-2.0 | Fuente del control vector y de la tabla de n-gramas |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El ajuste al tailandés se limita a la cabeza de salida; el resto de pesos es el archivo de ISTA sin cambios, por lo que la calidad en tailandés depende de esa única modificación.
- El control vector tiene un rango estrecho: −0,1 es el valor seguro, no debe superarse −0,14, los valores positivos aumentan las negativas, −0,2 provoca errores de lectura del prompt y −0,4 o ±1 rompen el modelo.
- Riesgo de que llama.cpp ignore el control vector silenciosamente: versiones anteriores al 5 de diciembre de 2026 aceptan la opción pero no la aplican a Qwen4. La model card propone una comprobación con temperatura 0 comparando respuestas con y sin vector.
- El modelo está marcado como "uncensored": reduce las negativas, lo que traslada al integrador la responsabilidad de aplicar filtros y políticas de uso adecuadas.
- Idiomas limitados a tailandés e inglés; el rendimiento en castellano no está documentado.
- No hay archivo mmproj, por lo que no hay soporte de visión en este conjunto.
- La ventana de contexto usada en las pruebas es de 8k; no se documenta el máximo nativo ni el rendimiento más allá de esa longitud.
- Discrepancia de datos: el campo de parámetros del repo (79.872) no coincide con los 35B declarados en la model card; conviene verificar antes de dimensionar infraestructura.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es inexistente.
- La licencia Apache-2.0 permite uso comercial, pero debe conservarse el aviso de licencia y la atribución a los trabajos derivados (Qwen, ISTA-DASLab, alesha-pro, centillex-labs).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/botnick/Srida-Mini-Qwen4-35B-TH-Uncensored-GGUF
- Web del proyecto: https://srida.ai
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Variante uncensored de alesha-pro: https://huggingface.co/alesha-pro/Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF
- Adaptación tailandesa de centillex: https://huggingface.co/centillex/Qwen4-35B-A3B-TH-GGUF
- Herramienta Wisp: https://github.com/centillex-labs/wisp
- Srida v2 GGUF: https://huggingface.co/botnick/Srida-v2-Qwen4-35B-TH-Uncensored-GGUF
- Srida v2 FP8: https://huggingface.co/botnick/Srida-v2-Qwen4-35B-TH-Uncensored-FP8
- Srida v2 NVFP4: https://huggingface.co/botnick/Srida-v2-Qwen4-35B-TH-Uncensored-NVFP4
- Srida v1: https://huggingface.co/botnick/Srida-v1-Qwen4-35B-TH-Uncensored
