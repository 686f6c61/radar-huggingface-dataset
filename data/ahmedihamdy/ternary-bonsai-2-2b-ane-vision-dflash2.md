# ahmedihamdy/Ternary-Bonsai-2-2B-ANE-vision-DFLASH2

## Resumen
Ternary-Bonsai-2-2B-ANE-vision-DFLASH2 es una compilación a Core ML, orientada exclusivamente al Apple Neural Engine (ANE), del modelo ternario Ternary-Bonsai-2-2B (derivado a su vez de Qwen/Qwen3.5-2B). Lo publica el usuario de Hugging Face `ahmedihamdy` y su propósito es ejecutar con 0,00 GB de memoria GPU un modelo multimodal de 2.000 millones de parámetros con contexto nativo de 128K (131.072 tokens), torre de visión de 24 bloques y decodificación especulativa DFlash2 de 8 tokens.

La relevancia técnica reside en que todas las capas decodificadoras en los cinco niveles de contexto (8K, 16K, 32K, 64K y 128K), la cabeza de vocabulario multifunción de 248.320 tokens y el drafter especulativo de 4 capas están compilados como ML Programs multifunción de Core ML con estado persistente (`MLState`), encadenamiento `IOSurface` sin copia y verificación mediante `MLComputePlan` de 0 operaciones fuera del ANE en 48 funciones compiladas. Según la model card, se miden 43–48 tok/s en chat y código cotidianos y 1.731 tok/s de prefill de 5K sobre un Apple M5 Pro de 48 GB con temperatura 0,7.

El repositorio ocupa 5,2 GB, está bajo licencia Apache 2.0 y se distribuye como artefacto Core ML (`mlprogram`) para macOS y Apple Silicon, con 229 descargas registradas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 de 2B con cuantizacion ternaria (LUT), con torre Vision Transformer de 24 bloques, drafter especulativo DFlash2 y capas DeltaNet segun las etiquetas del repo |
| Parametros totales | 2.000 millones (modelo base Qwen/Qwen3.5-2B); la cabeza de vocabulario multifuncion declara 248.320 tokens |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (niveles 8K, 16K, 32K, 64K y 128K) |
| Tipos de cuantizacion | Ternaria (2-bit LUT) heredada de prism-ml/Ternary-Bonsai-2-2B-mlx-2bit; el compilador de Core ML expande los pesos a bancos densos FP16 en el ANE |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML ML Program (`mlprogram`, `modelc`) con `MLState` persistente; repo de 5,2 GB, bundle residente de 2,96 GB en disco |

## Arquitectura y entrenamiento
El modelo parte de `prism-ml/Ternary-Bonsai-2-2B-mlx-2bit`, cuantizacion ternaria de 2 bits del Qwen3.5-2B, y se recompila íntegramente para el Apple Neural Engine. Cada capa decodificadora en los cinco niveles de contexto, la cabeza de vocabulario con funciones `main`, `verify_8` y `draft_7`, la torre de visión de 24 bloques y el drafter DFlash2 de 4 capas (`drafter.mlmodelc` con `draft_round_8` e `ingest_context_64`) son funciones independientes dentro de un mismo ML Program, en total 48 funciones compiladas con APIs públicas de Apple Core ML. El estado de caché KV se gestiona con `MLState` y el paso de tensores entre funciones usa cadenas `IOSurface` sin copia.

La decodificación especulativa DFlash2 funciona con bloques de 8 tokens (`block_size = 8`): el drafter genera 8 candidatos y la función `verify_8` los verifica en paralelo, de modo que los pesos FP16 expandidos se leen una sola vez para el bloque completo. El modelo declara además etiquetas think para el modo de razonamiento y soporte de rewind exacto de prefijo en conversaciones multiturno (0 despachos extra). No se han detallado en la información disponible los datos de entrenamiento, el número de tokens vistos ni si hubo RLHF, DPO o etapas de destilación.

## Capacidades
- Generación de texto y razonamiento en modo etiquetas think, con un modo sin razonamiento (`/no_think`) para ráfagas de código estructurado.
- Generación de código: la model card reporta 44,9–48,1 tok/s en código y razonamiento Python cotidiano sobre M5 Pro a T = 0,7.
- Multimodalidad imagen-texto: pipeline `image-text-to-text` con torre de visión de 24 bloques integrada en el mismo paquete Core ML.
- Contexto largo nativo de 128K tokens con escalado progresivo 8K → 128K y warmup en segundo plano del siguiente nivel.
- Decodificación especulativa DFlash2 con bloques de 8 tokens y drafter de 4 capas.
- Gestión de conversación multiturno con rewind exacto de prefijo y caché opcional de prompts en SSD (`astro_ssd_prompt_cache`).
- Ejecución 100 % en el Apple Neural Engine con 0,00 GB de memoria GPU/MLX y 0 operaciones fuera del ANE en las 48 funciones.
- Recuerda "aguja" (needle recall) al 100 % en el banco 0 según la model card, en el rango 8K–128K.

## Casos de uso
- Chat local y privado en macOS: el modelo corre íntegramente en el ANE con 0,00 GB de GPU, por lo que puede mantener conversaciones multiturno con 128K de contexto sin saturar la GPU del Mac ni enviar datos a la nube. El rewind exacto de prefijo evita recomputar turnos previos.
- Asistente de código en el editor: con 44–48 tok/s en código Python y 61,2 tok/s en ráfagas sin modo think, sirve para autocompletado y refactorización asistida con latencia compatible con edición interactiva.
- Análisis de documentos largos (hasta 131K tokens): los cinco niveles de contexto y el prefill de 1.731 tok/s a 5K permiten cargar informes, actas o repositorios completos y consultarlos con needle recall del 100 % en la prueba del autor.
- Aplicaciones con visión en local: el pipeline `image-text-to-text` permite describir capturas, extraer texto de documentos escaneados o responder preguntas sobre imágenes dentro de la misma app, sin invocar servicios externos.
- Co-residencia con cargas GPU: al no consumir memoria GPU, un flujo de trabajo puede reservar el 100 % de la GPU para renderizado, entrenamiento ligero o inferencia MLX mientras el chat y la visión los atiende el ANE.
- Asistente sin conexión en portátiles Apple Silicon: el paquete residente de 2,96 GB y la recarga en caliente de 3,36 s desde `coreml_model_cache` encajan en Macs con 16–48 GB de memoria unificada para uso totalmente offline.
- Prototipado de agentes con decodificación especulativa: DFlash2 multiplica el rendimiento cuando los borradores se aceptan, útil en bucles de varias llamadas donde el modelo encadena generaciones cortas sobre un contexto persistente.

## Benchmarks y rendimiento
La model card publica mediciones de rendimiento (no de calidad) end-to-end en Astronomical sobre Apple M5 Pro con 48 GB de memoria unificada, T = 0,7, top_p = 0,95, top_k = 20:

| Carga de trabajo | Caché SSD de prompt | ANE simple (`reply_1`) | Con DFlash2 (bloque 8) |
|---|---|---|---|
| Código y razonamiento Python (think activado) | Desactivada | 44,9 tok/s | 45,2–48,1 tok/s |
| Chat multiturno y relato creativo (think activado) | Desactivada | 44,5–47,8 tok/s | 43,2–46,4 tok/s |
| Seguimiento de código multiturno con 4K (think activado) | Activada | 40,9 tok/s | 40,0–42,4 tok/s |
| Ráfagas de código sin modo think | Desactivada | 44,9 tok/s | hasta 61,2 tok/s |
| Prefill de prompt de 5K (nivel 8K, `prompt_128`) | Desactivada | 1.731 tok/s | 1.731 tok/s |
| Recarga en caliente desde `coreml_model_cache` | — | 3,36 s | 3,36 s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card advierte de que la expansión a FP16 en el ANE implica flujos de unos 205 GB/s desde memoria unificada y que, en consecuencia, el rendimiento en tok/s difiere del de la cuantización 2-bit en GPU con MLX.

## Requisitos de hardware
- Plataforma obligatoria: Apple Silicon (macOS) con Apple Neural Engine; el modelo no es portable a CUDA ni a CPU genéricas en su formato actual de Core ML ML Program.
- GPU: 0,00 GB de uso de GPU; todo el cómputo reside en el ANE según `MLComputePlan` (0 operaciones fuera del ANE en las 48 funciones).
- Memoria unificada recomendada: el bundle residente ocupa 2,96 GB en disco y el repositorio 5,2 GB; la model card lo ha validado en un Apple M5 Pro con 48 GB de memoria unificada, pero no detalla mínimos por debajo de esa configuración.
- Otras GPUs (A100, H100, RTX 4090): no disponibles, al emitir artefactos para el ANE.
- Despliegue: runtime Astronomical (macOS), con `coreml_model_cache` del sistema operativo; no se mencionan vLLM, llama.cpp, Ollama ni TGI como rutas soportadas para este repositorio.
- Rendimiento medido: 43–48 tok/s en chat y código cotidianos, hasta 61,2 tok/s en ráfagas sin think, 1.731 tok/s de prefill a 5K y recarga en caliente de 3,36 s. Las cifras de la familia (2B: 43–48 tok/s; 4B: 34–41 tok/s; 9B: 17–29 tok/s) aparecen en la model card como referencia comparativa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Plataforma | Rendimiento declarado |
|---|---|---|---|---|---|---|
| Ternary-Bonsai-2-2B-ANE-vision-DFLASH2 | 2B (ternario) | 131.072 tokens | Imagen-texto | Apache 2.0 | ANE / macOS | 43–48 tok/s; 1.731 tok/s prefill 5K |
| Ternary-Bonsai-2-2B-mlx-2bit (prism-ml) | 2B (ternario) | no disponible en la información | Texto | no disponible en la información | MLX / GPU | Referencia base de la cuantización; sin cifras en la información |
| Bonsai 2 ANE 4B (misma colección) | 4B (ternario) | no especificado | Multimodal (ANE) | no disponible en la información | ANE / macOS | 34–41 tok/s según la model card |
| Bonsai 2 ANE 9B (misma colección) | 9B (ternario) | no especificado | Multimodal (ANE) | no disponible en la información | ANE / macOS | 17–29 tok/s según la model card |
| Qwen/Qwen3.5-2B (base original) | 2B | no disponible en la información | Texto | no disponible en la información | GPUs genéricas | no disponible en la información |

## Limitaciones y advertencias
- Dependencia total del ecosistema Apple: solo ejecuta como Core ML en el Apple Neural Engine; no hay ruta CUDA, ROCm ni CPU documentada en el repositorio.
- Rendimiento condicionado por la expansión FP16 del ANE: la model card reconoce que el compilador de Core ML expande los pesos ternarios a bancos FP16, con unos 205 GB/s de ancho de banda, por lo que el tok/s puede quedar por debajo del de la variante MLX 2-bit en GPU.
- El beneficio de DFlash2 depende de la tasa de aceptación de borradores: las mediciones de la model card muestran además una pequeña caída de rendimiento en chat multiturno con especulación (43,2–46,4 frente a 44,5–47,8 tok/s).
- Riesgo de alucinación no cuantificado: no hay benchmarks de calidad publicados en la información disponible, por lo que no puede acotarse numéricamente el error del modo think ni del modo sin razonamiento.
- Idiomas soportados no declarados: la ficha de Hugging Face indica "no disponibles", por lo que el comportamiento multilingüe es incierto.
- El repo no expone datos sobre sesgos conocidos ni sobre composición del dataset de entrenamiento; tampoco consta si la cuantización ternaria degrada tareas de precisión (matemáticas, recuperación de hechos).
- Licencia Apache 2.0: permite uso comercial y modificaciones, pero deben conservarse las atribuciones y avisos; los términos de los modelos bases (prism-ml y Qwen3.5-2B) no se detallan en la información disponible y conviene verificarlos antes de un despliegue comercial.
- Cifras de rendimiento condicionadas a hardware concreto: las mediciones proceden de un M5 Pro con 48 GB de memoria unificada y parámetros de muestreo fijos (T = 0,7, top_p = 0,95, top_k = 20); los Macs con menos memoria unificada o generaciones anteriores del ANE necesitan una evaluación propia.
- El proyecto depende de Astronomical y de sus APIs locales; los cambios en Core ML o en `aned` de futuras versiones de macOS podrían afectar a la compilación o a la caché.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ahmedihamdy/Ternary-Bonsai-2-2B-ANE-vision-DFLASH2
- Modelo base ternario: https://huggingface.co/prism-ml/Ternary-Bonsai-2-2B-mlx-2bit
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-2B
- Colección Apple Neural Engine (2B / 4B / 9B): https://huggingface.co/collections/ahmedihamdy/ternary-bonsai-2-apple-neural-engine-vision-dflash2-6b2e9afc6769c17fe3c54969
- Sitio del autor del runtime: https://getastronomical.com/
- Repositorio GitHub: https://github.com/aosama/astronomical
- Última release para macOS: https://github.com/aosama/astronomical/releases/latest
- Documentación de la API local: https://getastronomical.com/local-api.html
- Discord del proyecto: https://discord.gg/E8a5qmhRhr
