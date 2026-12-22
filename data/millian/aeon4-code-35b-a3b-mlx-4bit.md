# Millian/AEON4-Code-35B-A3B-MLX-4bit

## Resumen

AEON4-Code-35B-A3B-MLX-4bit es una requantización en formato MLX de un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, orientado a flujos de trabajo de programación en local sobre Apple Silicon. Lo publica el usuario Millian como derivado cuantizado del checkpoint `Shiftedx/AEON4-35B-A3B-LIBERATED-MLX-4bit`, que a su vez procede de los pesos AEON4 LIBERATED de AEON-7 sobre la arquitectura Qwen4 del equipo Qwen.

El modelo no es un fine-tune de código, sino una pasada de cuantización calibrada con estadísticas de activación extraídas de código fuente Python. Reescribe 105 proyecciones adicionales a 4 bits afines con tamaño de grupo 64, manteniendo los ocho expertos enrutados por token y el resto de capas en su precisión previa. Su relevancia radica en que permite ejecutar un MoE de 35B en Macs con memoria unificada de 48 GB, con soporte de contexto largo de hasta 262.144 tokens mediante decodificación especulativa con un borrador DFlash2.

La ficha se basa únicamente en la información disponible en Hugging Face y en la model card; no se han publicado resultados de benchmarks de calidad, listado de idiomas ni detalles de entrenamiento del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), etiqueta `qwen4_moe`; atención lineal combinada con atención completa |
| Parametros totales | 35B (según nomenclatura del modelo; recuento sin verificar) |
| Parametros activos | 3B (A3B, según nomenclatura) |
| Longitud de contexto | Hasta 262.144 tokens en la configuración de servidor documentada (`--max-context 262144`) |
| Tipos de cuantizacion | 4 bits afín (affine 4-bit), tamaño de grupo 64; KV cache en INT8; activaciones en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (34 shards, 34.048.308.216 bytes de tensores) |

Datos adicionales: tamaño del repositorio 34,6 GB; biblioteca `mlx`; pipeline `text-generation`; modelo base `Shiftedx/AEON4-35B-A3B-LIBERATED-MLX-4bit` con relación `quantized`; etiquetas `apple-silicon`, `splash`, `dflash2`, `code`.

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen4 en configuración MoE: 35B parámetros totales con 3B activos por token y ocho expertos enrutados por token. El modelo combina capas de atención lineal con capas de atención completa; la pasada de cuantización de este checkpoint actúa específicamente sobre las proyecciones QKV, Z y de salida de la atención lineal a partir de la tercera capa, sobre las proyecciones Q y de salida de la atención completa y sobre la cabeza del modelo de lenguaje.

No se dispone de información sobre el dataset de entrenamiento original, el número de tokens, la composición de los datos ni si hubo fases de RLHF o DPO. La model card indica que este repositorio es una requantización y no un fine-tune de código: parte de los pesos AEON4 LIBERATED en BF16 (AEON-7), pasa por la cuantización MLX original de Shiftedx y aplica una segunda pasada calibrada con estadísticas de activación de código Python en oMLX, con un peso de correlación de 0,55. Se conserva la edición de rechazos del modelo upstream. Existe una cabeza MTP opcional separada, que no es el borrador DFlash2.

## Capacidades

- Generación de texto orientada a programación, con un perfil de razonamiento configurable (`--reasoning-effort none` en el ejemplo de servidor).
- Contexto largo de hasta 262.144 tokens, con caché de KV en INT8, pensado para repositorios completos y prompts de 200.000 tokens.
- Decodificación especulativa mediante un modelo borrador DFlash2 separado (`incoai/Qwen4-35B-A3B-DFlash2`), que acelera la generación.
- Servidor compatible con la API de OpenAI mediante Splash 1.9.0 o posterior, con autenticación opcional vía `SPLASH_API_KEY`.
- Integración con clientes de programación locales: `opencode`, `omp` y `dsh` a través del script `./aeon4`.
- Compatibilidad con oMLX 0.8.7 para servir el modelo sin levantar un segundo servidor.
- Soporte de tool calling y agentes: no confirmado explícitamente en la información disponible, aunque la model card menciona revisar las llamadas a herramientas antes de ejecutarlas, lo que sugiere uso agéntico.
- Capacidades multilingües: no disponible.
- Visión y audio: no disponibles.

## Casos de uso

- Asistente de programación local en Mac: el modelo se ejecuta con el script `./aeon4` o con Splash sobre un endpoint compatible con OpenAI, de modo que un desarrollador puede usar clientes como opencode u omp sin enviar código a la nube. Es adecuado porque el checkpoint está cuantizado específicamente para Apple Silicon y calibrado con código Python.
- Revisión de repositorios completos: con 262.144 tokens de contexto y caché INT8, se pueden introducir repositorios enteros o grandes conjuntos de archivos en una sola petición, algo útil para auditorías de código y búsqueda de referencias cruzadas.
- Generación de código en pipelines de CI/CD: el servidor Splash expone `http://127.0.0.1:8914/v1` con el nombre `AEON4-Code:fast`, lo que permite integrar el modelo en scripts de integración continua para generar parches, documentación o tests en un entorno local controlado.
- Autocompletado y edición asistida en el editor: con 150 tokens/s medidos en decodificación sobre M4 Pro y prompts de 200.000 tokens, el modelo puede alimentar complementos de edición que necesitan baja latencia percibida en contextos grandes.
- Análisis de código con recuperación de información: la prueba de contexto largo del autor evaluó la recuperación de tres valores dentro de un prompt de 200.000 tokens, un escenario representativo de búsqueda de definiciones o configuraciones en bases de código extensas.
- Prototipado de agentes de programación en local: el script incluye comandos para probar clientes de programación sobre un proyecto temporal (`./aeon4 test`), lo que facilita validar flujos agénticos antes de llevarlos a producción.
- Despliegue en estaciones de trabajo con memoria unificada: la máquina de referencia tiene 48 GB de memoria unificada, por lo que el modelo encaja en equipos Mac de gama alta sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor solo reporta mediciones de velocidad de decodificación:

| Metrica | Valor | Configuracion |
|---|---|---|
| Velocidad media de decodificacion | 150,05 tokens/s | M4 Pro, 20 nucleos GPU, 48 GB, oMLX 0.8.7, Splash 1.9.0, KV INT8, activaciones BF16, perfil fast, seis prompts de 200.000 tokens, 199.968 en cache y 768 generados por peticion |
| Velocidad media de decodificacion | 135,72 tokens/s | Misma configuracion, ejecucion separada de 384 tokens |
| Tiempo hasta el primer token | 237,6 s | Prompt en frio de 200.000 tokens |

El autor advierte de que estas cifras son tokens generados totales divididos por tiempo total de decodificación, no throughput de extremo a extremo, y que dependen del hardware, la potencia, el estado de la caché, la longitud de la petición y la tasa de aceptación del borrador. No cubren los perfiles de razonamiento. La comprobación de contexto largo evaluó la recuperación de tres valores, no la corrección del código generado.

## Requisitos de hardware

- Memoria unificada: la máquina de referencia del autor es un Mac con 48 GB de memoria unificada; el repositorio ocupa 34,6 GB y la primera ejecución descarga unos 35,4 GB incluyendo el borrador DFlash2.
- GPU recomendadas: Apple Silicon M3 o posterior con macOS 26.4 o posterior; las mediciones se hicieron en un M4 Pro con 20 núcleos GPU.
- GPU de consumo: no hay datos para GPUs NVIDIA o AMD; el checkpoint está en formato MLX, específico de Apple Silicon.
- Opciones de despliegue: Splash 1.9.0 o posterior (`splash serve`), oMLX 0.8.7 y el script `./aeon4` del repositorio `millianlmx/aeon4-code`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 150,05 tokens/s de decodificación en el perfil fast con prompts de 200.000 tokens; 237,6 s hasta el primer token en un prompt en frío de 200.000 tokens.
- Requisitos de software: Homebrew, Git y Python 3.9 o posterior; espacio adicional en disco para cachés.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. La única referencia directa es el checkpoint del que deriva:

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Millian/AEON4-Code-35B-A3B-MLX-4bit | 35B totales, 3B activos | Hasta 262.144 tokens | 4 bits afín, grupo 64; 105 proyecciones adicionales | Apache 2.0 | Requantización calibrada con código Python |
| Shiftedx/AEON4-35B-A3B-LIBERATED-MLX-4bit | 35B totales, 3B activos | No disponible | 4 bits en expertos enrutados | Apache 2.0 (según modelo base) | Modelo base del que deriva este checkpoint |
| AEON-7/AEON4-35B-A3B-LIBERATED-BF16 | 35B totales, 3B activos | No disponible | BF16 | No disponible | Pesos originales en BF16 |
| incoai/Qwen4-35B-A3B-DFlash2 | No disponible | No disponible | No disponible | No disponible | Modelo borrador para decodificación especulativa |

No hay información suficiente para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- El modelo conserva la edición de rechazos del upstream; el autor advierte explícitamente de que no se deben usar los rechazos como mecanismo de seguridad.
- Riesgo de alucinación en código y llamadas a herramientas: la model card recomienda revisar el código y las llamadas a herramientas antes de ejecutarlas, especialmente con repositorios no confiables.
- Solo se evaluaron flujos de trabajo de código en texto; no hay validación de otras tareas.
- La comprobación de contexto largo solo verificó la recuperación de tres valores, no la corrección del código generado.
- Los datos de velocidad provienen de una única configuración de hardware (M4 Pro, 48 GB) y no cubren los perfiles de razonamiento.
- El servidor Splash no tiene autenticación por defecto salvo que se configure `SPLASH_API_KEY`; el autor recomienda mantenerlo en local.
- El checkpoint está en formato MLX y depende de Apple Silicon con macOS 26.4 o posterior; no es portable a otros ecosistemas sin conversión.
- Idiomas soportados no disponibles; no se puede confirmar el comportamiento multilingüe.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- El repositorio tiene solo 26 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria significativa.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los pesos originales tienen su propia procedencia (Qwen, AEON-7, Shiftedx) que conviene revisar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Millian/AEON4-Code-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/Shiftedx/AEON4-35B-A3B-LIBERATED-MLX-4bit/tree/b25a0bfaec480381660989621ac693e97f0c0383
- Pesos AEON4 LIBERATED BF16: https://huggingface.co/AEON-7/AEON4-35B-A3B-LIBERATED-BF16
- Borrador DFlash2: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Repositorio con receta, perfiles, configuración de oMLX y benchmarks: https://github.com/millianlmx/aeon4-code
- Archivos del repositorio citados en la model card: `quantization.json`, `NOTICE`, `SHA256SUMS`, `LICENSE`
