# litert-community/gpt-oss-120b

## Resumen

litert-community/gpt-oss-120b es una conversión del modelo de pesos abiertos gpt-oss-120b de OpenAI (117 000 millones de parámetros, arquitectura MoE) al formato LiteRT-LM de Google, pensada para ejecutarse con aceleración GPU en un Mac con 128 GB de memoria unificada. El objetivo es llevar un modelo de razonamiento de gran tamaño a hardware de consumo Apple sin necesidad de infraestructura de servidor, mediante cuantización mixta a int4 y un runtime específico (LiteRT-LM 0.21.0).

La relevancia de esta ficha radica en que demuestra la viabilidad práctica de ejecutar un MoE de ~117B en un Apple M4 Max a 90,54 tokens/s de generación y 772,1 tokens/s de preprocesado de prompt, con un archivo de pesos de 64,8 GB. Es una alternativa de despliegue local para entornos macOS, aunque con limitaciones importantes: contexto reducido a 4096 tokens frente a los 131 072 del modelo original, soporte exclusivamente textual, idioma declarado únicamente inglés y problemas documentados en copias exactas y en texto en japonés.

La conversión la mantiene la comunidad litert-community (no OpenAI), se distribuye bajo licencia Apache 2.0 heredada del modelo base y se publicó en noviembre de 2026, con una actualización del archivo GPU el 31 de diciembre de 2026.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), según etiquetas del repositorio; detalles de capas y número de expertos: no disponible |
| Parametros totales | 117 000 millones (117B) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens (prompt, razonamiento y respuesta comparten la ventana); el modelo original admite hasta 131 072 |
| Tipos de cuantizacion | Mixta int4 (archivo GPU: `mixed_int4_gpu_composite_v0210_ekv4096.litertlm`); el archivo CPU también es `mixed_int4_ekv4096` |
| Idiomas soportados | Inglés (declarado en la model card y en los tags); el autor documenta pruebas con texto en japonés con errores |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM), dos ficheros: uno para GPU (64,8 GB) y otro para CPU (77,3 GB) |

## Arquitectura y entrenamiento

El modelo base es openai/gpt-oss-120b, un modelo de lenguaje de pesos abiertos con arquitectura de mezcla de expertos (MoE) y 117B de parámetros totales. La ficha no aporta el número de parámetros activos por token, el número de capas ni la composición del dataset de entrenamiento. Tampoco se documenta si hubo RLHF, DPO u otras fases de alineamiento en el modelo original. Lo que sí se indica es que el modelo tiene un modo de razonamiento: imprime su cadena de pensamiento entre las etiquetas `[analysis]` y `[/analysis]` antes de la respuesta final, y admite niveles de esfuerzo de razonamiento (la conversión pide "medium" por defecto; se mencionan pruebas con esfuerzo bajo y alto, aunque el alto no se verificó).

La conversión a LiteRT-LM introduce cambios técnicos relevantes respecto al original. En el archivo para CPU, los expertos se ejecutan sin el límite duro del modelo original (un clamp en 7); en el nuevo archivo GPU se sustituye por límites suaves. La cuantización es mixta int4 y la ventana de contexto se recorta a 4096 tokens (el sufijo `ekv4096` del nombre del fichero hace referencia a esta configuración). El runtime empleado es LiteRT-LM 0.21.0, distribuido vía `uv` o `pip`, con backend GPU (`--backend=gpu`). El autor advierte de un comportamiento del runtime: si se pasa `--temperature`, `--top-p` o `--seed` sin `--top-k`, LiteRT-LM 0.21.0 selecciona siempre el token más probable (leído en el código, no ejecutado); la recomendación es añadir `--top-k 50`.

## Capacidades

- Generación de texto en inglés con modo de razonamiento explícito (etiquetas think representadas en este formato como `[analysis]` y `[/analysis]`).
- Razonamiento aritmético y de sentido común en prompts cortos (el ejemplo de la model card resuelve "17 + 25" con respuesta "42").
- Niveles de esfuerzo de razonamiento configurables (bajo, medio, alto); la conversión solicita medio por defecto.
- Ejecución local en GPU de Apple Silicon mediante LiteRT-LM, sin conexión a red tras la descarga inicial.
- Modo chat interactivo en terminal cuando se omite `--prompt`.
- Soporte de tool calling: no verificado en esta conversión (el autor lo lista explícitamente como "not checked").
- Capacidades de agente y razonamiento multi-paso: no verificadas (el autor indica que un programa de agente no se probó).
- Multilingüismo: limitado; el modelo declara solo inglés y las pruebas en japonés muestran errores de caracteres y palabras (por ejemplo, 凍京 en lugar de 東京).
- Visión y audio: no soportados (el autor indica "takes text only").

## Casos de uso

- Asistente de razonamiento local en Mac de gama alta: un desarrollador con un M4 Max de 128 GB puede ejecutar un MoE de 117B en local para resolver problemas de lógica, matemáticas y análisis de texto sin enviar datos a la nube, con 90,54 tokens/s de generación.
- Prototipado de aplicaciones de chat en terminal: el comando `litert-lm run` sin `--prompt` abre un chat interactivo, útil para evaluar la calidad de respuestas y el modo de razonamiento antes de integrar el modelo en una aplicación mayor.
- Evaluación de viabilidad de despliegue en Apple Silicon: el repositorio sirve como referencia de rendimiento (772,1 tokens/s de prompt, 90,54 tokens/s de generación con contexto de 4096) para decidir si un caso de uso cabe en hardware de consumo frente a servidores con A100/H100.
- Procesamiento de documentos cortos con razonamiento: tareas de clasificación, extracción o resumen de textos de hasta ~3000 tokens (dejando margen para el razonamiento dentro de la ventana de 4096) en entornos aislados sin conexión.
- Generación y revisión de código en fragmentos cortos: el autor documenta que las copias de un fragmento de código fueron exactas en dos ejecuciones, lo que permite usarlo para autocompletado o revisión de funciones pequeñas en local.
- Investigación sobre cuantización mixta int4 en MoE: el repositorio documenta el efecto de la cuantización en copias exactas de números de 48 dígitos (29 de 33 correctos) y en texto multilingüe, lo que lo convierte en material de estudio para quienes investigan pérdidas de precisión en conversiones de modelos grandes.
- Benchmarking de runtimes LiteRT-LM: el autor compara dos archivos (GPU de diciembre frente a GPU de noviembre y CPU) con el mismo prompt, lo que permite reproducir metodologías de evaluación de throughput y calidad en macOS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento son mediciones de velocidad del autor en un Apple M4 Max (40 núcleos GPU, 128 GB, macOS 27.0), con prompt de 1024 tokens, respuesta de 256 tokens y contexto de 4096:

| Archivo | Backend | Tamano | Generacion (tokens/s) | Prompt (tokens/s) | Notas |
|---|---|---:|---:|---:|---|
| `gpt_oss_120b_mixed_int4_gpu_composite_v0210_ekv4096.litertlm` (diciembre 2026) | GPU | 64,8 GB | 90,54 | 772,1 | LiteRT-LM 0.21.0, 2026-12-31, prompt de texto |
| `gpt_oss_120b_mixed_int4_ekv4096.litertlm` (noviembre 2026) | GPU | no indicado | 89,61 | no indicado | Mismo test que el anterior; frente a 56,00 tokens/s de la versión de noviembre |
| `gpt_oss_120b_mixed_int4_ekv4096.litertlm` (noviembre 2026) | CPU | 77,3 GB | 4,82 | 55,00 | LiteRT-LM 0.19.1, una ejecución, prompt autogenerado por el benchmark |

Además, el autor reporta pruebas cualitativas: de 33 números de 48 dígitos, el archivo nuevo reprodujo 29 sin errores; dos prompts largos no produjeron ningún número en 400 tokens; las copias de texto en japonés, prosa inglesa y código fueron exactas en dos ejecuciones cada una.

## Requisitos de hardware

- Memoria: 128 GB de memoria unificada para el archivo GPU (pesos más pico del programa ≈ 69 GB; el autor recomienda cerrar otras aplicaciones grandes, que en sus pruebas ocupaban hasta 49 GB al inicio).
- Disco: 129 GB libres (64,8 GB del fichero más 63,3 GB de caché que se escriben en el primer arranque). La caché se guarda en `~/.litert-lm/cache/huggingface/litert-community/gpt-oss-120b/` y puede redirigirse con `export LITERT_LM_DIR`.
- GPU recomendadas: Apple M4 Max (40 núcleos GPU) con 128 GB es el único hardware verificado por el autor. No se han probado otras GPU (A100, H100, RTX 4090) con este formato `.litertlm`, por lo que no hay datos de compatibilidad con CUDA.
- Cabe en GPU de consumo: sí, pero solo en configuraciones Apple Silicon de 128 GB de memoria unificada. No cabe en RTX 4090 (24 GB) ni en GPUs con menos de ~70 GB de VRAM.
- Opciones de despliegue: LiteRT-LM 0.21.0 (comando `litert-lm run` vía `uvx --from litert-lm==0.21.0` o `pip install litert-lm==0.21.0`), backend GPU o CPU. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 90,54 tokens/s de generación y 772,1 tokens/s de prompt en M4 Max con el archivo GPU; 4,82 tokens/s de generación y 55,00 tokens/s de prompt con el archivo CPU en el mismo equipo.
- Tiempo de arranque: unos 1,5 minutos en la primera ejecución (con el fichero ya en un SSD externo) y unos 6 segundos en las posteriores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento conocido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| litert-community/gpt-oss-120b (esta ficha) | 117B MoE | 4096 tokens | 90,54 tokens/s en M4 Max 128 GB | Apache 2.0 | LiteRT-LM, formato `.litertlm` |
| openai/gpt-oss-120b (modelo base) | 117B MoE | 131 072 tokens | No indicado en la información disponible | Apache 2.0 | Hugging Face; formato y runtimes: no disponible |
| Versión CPU de esta conversión | 117B MoE | 4096 tokens | 4,82 tokens/s en M4 Max | Apache 2.0 | LiteRT-LM, 77,3 GB |

No se dispone de datos de benchmarks ni de comparativas con otros modelos de la misma categoría (por ejemplo, otros MoE de ~100B) en la información proporcionada.

## Limitaciones y advertencias

- Contexto muy recortado: la ventana es de 4096 tokens compartidos entre prompt, razonamiento y respuesta, frente a 131 072 del modelo original. Prompts o razonamientos largos no caben; con un límite de 1800 tokens en las pruebas en japonés, una respuesta quedó vacía y otra se cortó a mitad de frase.
- Pérdida de exactitud en copias: en números de 48 dígitos se perdieron o añadieron cifras en 4 de 33 casos; en listas de nombres, números y habitaciones se perdieron fragmentos (por ejemplo, `, room 873` o las dos últimas letras de un nombre). En una prueba con esfuerzo de razonamiento bajo y sin razonamiento previo, el modelo se detuvo en la línea 39.
- Multilingüismo deficiente: seis de ocho respuestas en japonés contuvieron caracteres o palabras erróneas (por ejemplo, 凍京 por 東京) y una incluyó un `<` suelto en una tabla. El modelo declara solo inglés.
- Riesgo de alucinación: no se han publicado evaluaciones de tasas de alucinación; el modo de razonamiento y la cuantización int4 pueden aumentar el riesgo en tareas factuales.
- Sesgos: no disponible; no se documentan evaluaciones de sesgo en la información proporcionada.
- Funcionalidades no verificadas: tool calling, programas de agente, `litert-lm serve`, esfuerzo de razonamiento alto, `clone()` de conversaciones, uso en otros equipos, otras versiones de LiteRT-LM y macOS, y el fichero GPU ejecutado en CPU. Cualquiera de estas funciones debe considerarse no validada en producción.
- Restricciones de licencia: Apache 2.0, que permite uso comercial con atribución y sin garantías. La licencia está enlazada en el repositorio del modelo base de OpenAI.
- Advertencia del runtime: en LiteRT-LM 0.21.0, usar `--temperature`, `--top-p` o `--seed` sin `--top-k` hace que el runtime elija siempre el token más probable; añadir `--top-k 50`.
- Requisitos de disco y memoria muy altos (129 GB de disco y 128 GB de RAM); la descarga interrumpida se reinicia desde cero y los restos quedan en `~/.litert-lm/downloading/`.
- La conversión la mantiene una comunidad (litert-community), no OpenAI; no hay garantía de soporte ni de actualizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/gpt-oss-120b
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Licencia: https://huggingface.co/openai/gpt-oss-120b/blob/main/LICENSE
- Detalles técnicos de la conversión: https://huggingface.co/litert-community/gpt-oss-120b/blob/main/DETAILS.md
- Archivo GPU: https://huggingface.co/litert-community/gpt-oss-120b/blob/main/gpt_oss_120b_mixed_int4_gpu_composite_v0210_ekv4096.litertlm
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Gestor de paquetes uv: https://github.com/astral-sh/uv
