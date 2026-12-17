# fritskarl/Inkling-2-Mini-Unbound-Fast-AntiOverthink-MLX-4bit

## Resumen

Inkling-2-Mini-Unbound-Fast-AntiOverthink-MLX-4bit es una conversion a MLX en 4 bits del modelo GGUF `thiagovelsa/Inkling-2-Mini-Unbound-Fast-AntiOverthink-GGUF`, realizada por fritskarl para ejecucion en Apple Silicon. El modelo original deriva de `thinkingmachines/Inkling-2-Mini`, una arquitectura MoE (mixture of experts) de la familia Inkling 2, y sobre el se han aplicado tres ajustes acumulativos: los pesos *Fast* de Lucebox (razonamiento mas corto), la fusion *Unbound v2.1* (eliminacion de la mayoria de rechazos) y un pulido *Anti-Overthinking* sobre `output.weight`.

La relevancia de esta ficha es doble. Por un lado, documenta una cuantizacion optimizada para el runtime oMLX/Splash en chips Apple, con mediciones concretas de velocidad (hasta 59,4 tok/s con el drafter DFlash2 en un MacBook Pro M3 Max). Por otro, el propio autor marca el repositorio como **superseded**: en pruebas con un agente de codigo (pi) este build quedo atrapado en un bucle de llamadas a herramientas (286 llamadas identicas consecutivas en una de dos ejecuciones) y se detuvo a mitad de tarea en la otra. El autor recomienda migrar a los builds Unbound v3 + Fast + pi.

El modelo es de tipo texto, sin datos de idiomas declarados, con licencia Apache 2.0 y pensado para despliegue local en macOS con memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), familia Inkling 2 (`inkling2_loop`) |
| Parametros totales | no disponible (el recuento del hub no esta verificado y no debe inferirse) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (ventana maxima recomendada en oMLX) |
| Tipos de cuantizacion | 4-bit MLX (repo etiquetado tambien con 8-bit en los tags del hub); origen GGUF `IQ4_NL` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), derivado de GGUF `IQ4_NL` |
| Libreria / runtime | mlx; compatible con oMLX (>= 0.8.4) y Splash (>= 1.7.3) |
| Tamano del repositorio | 16,9 GB |
| Modelo base | `thiagovelsa/Inkling-2-Mini-Unbound-Fast-AntiOverthink-GGUF`, `thinkingmachines/Inkling-2-Mini` |
| Decodificacion especulativa | DFlash2 (drafter `incoai/Inkling-2-Mini-DFlash2`) y DSpark MTP |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE de la familia Inkling 2 (`inkling2_loop`), segun los tags del repositorio. No se dispone de informacion publicada en la ficha sobre numero de parametros totales, parametros activos por token, numero de expertos, tokens de entrenamiento ni composicion del dataset. Tampoco se documenta si el entrenamiento original incluyo RLHF o DPO.

Lo que si esta documentado es la cadena de ajustes aplicada sobre el modelo base:

- **Lucebox Fast**: pesos afinados para producir razonamiento mas corto (menos tokens de pensamiento por respuesta).
- **Unbound v2.1**: fusion que elimina la mayoria de rechazos del modelo (comportamiento "uncensored").
- **Anti-Overthinking**: pulido especifico sobre la capa `output.weight` para reducir divagacion.

La cuantizacion a 4-bit MLX se realizo a partir del fichero `IQ4_NL` del GGUF de origen, manteniendo el layout de runtime que espera oMLX para Inkling 2. El modelo soporta decodificacion especulativa mediante un drafter DFlash2 externo (`incoai/Inkling-2-Mini-DFlash2`), que en Splash acepta entre 3,4 y 4,8 tokens por ciclo de borrador. Tambien expone un modo MTP (multi-token prediction) propio de oMLX, aunque las mediciones del autor indican que no aporta velocidad en este finetune.

## Capacidades

- Generacion de texto conversacional y de prosa larga (se midio con prompts de ~200 palabras).
- Generacion de codigo, incluida la produccion de funciones Python con pruebas asociadas.
- Razonamiento con modo "thinking" configurable: el autor reporta que `high` (por defecto) es una opcion segura y que `low` tambien funciono. La model card menciona etiquetas think en el formato de salida.
- Soporte de tool calling / function calling, verificado en un bucle agente con el agente de codigo pi (aunque con los problemas de bucle descritos en limitaciones).
- Uso en modo agente multi-paso con reutilizacion de prompt cache (el system prompt de ~9,1K tokens de pi se reutilizo en 9.088/9.100 tokens entre sesiones, con primer token en 0,06 s frente a 14,6 s en frio).
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Vision: no disponible en este build (el autor indica que el reemplazo v3 + Fast + pi si incluye vision).
- Modo "uncensored": la fusion Unbound elimina la mayoria de rechazos.

## Casos de uso

- **Asistencia de codigo local en macOS**: el modelo puede ejecutarse en un MacBook Pro con Apple Silicon mediante oMLX o Splash, generando funciones y pruebas en local sin depender de la nube. Su ventana de 131.072 tokens permite cargar repositorios medianos o ficheros largos en el contexto.
- **Agente de codigo con tool calling**: integrado en un harness tipo pi, el modelo puede invocar herramientas (lectura de ficheros, ejecucion de comandos) en bucles multi-paso. Es adecuado por su soporte de function calling y su cache de prompt persistente, pero debe monitorizarse por el riesgo de bucles repetitivos documentado.
- **Chat conversacional de baja latencia en local**: con el drafter DFlash2 y Splash se alcanzan 59,4 tok/s en un M3 Max, lo que permite conversaciones interactivas fluidas sin salida a red.
- **Generacion de prosa y borradores**: el ajuste Fast reduce los tokens de razonamiento (641 tokens en el set de 12 preguntas frente a 774 con LoopCD), lo que abarata tareas de redaccion donde no se requiere cadena de pensamiento larga.
- **Prototipado de aplicaciones sin filtros de contenido**: al ser un build uncensored, sirve para experimentar con prompts que otros modelos rechazan, siempre que la aplicacion anfitriona implemente su propio filtrado.
- **Evaluacion comparativa de runtimes en Apple Silicon**: el repositorio incluye mediciones reproducibles (oMLX vs Splash, con y sin DFlash2, con y sin MTP), util para decidir configuracion de despliegue en hardware Apple.
- **Procesamiento por lotes con contexto largo**: la ventana de 131.072 tokens y el cache persistente de oMLX permiten reutilizar prefijos largos entre peticiones, reduciendo el coste de re-prefill en cargas con system prompts extensos.

## Benchmarks y rendimiento

El autor publica mediciones de velocidad y de un set de sanity de 12 preguntas en un MacBook Pro M3 Max (GPU de 40 nucleos, 128 GB de memoria unificada, 400 GB/s), con decodificacion greedy (`temperature 0`) y una peticion a la vez. La generacion es la media de 4 ejecuciones (2 prompts, 2 runs cada uno).

| Motor y modelo | Generacion (tok/s) | Set de 12 preguntas | Tokens de razonamiento |
|---|---:|---:|---:|
| oMLX 0.8.4 -> Splash 1.7.3, este MLX 4-bit + DFlash2 | 59,4 | 12/12 | 641 |
| Splash 1.7.3, GGUF `IQ4_NL` de origen + DFlash2 | 50,7 | 12/12 | 642 |
| Splash 1.7.3, `IQ4_NL-16GB` GGUF + DFlash2 | 50,9 | 12/12 | 693 |
| oMLX 0.8.4 motor propio, este modelo, DSpark MTP activado | 38,2 | 12/12 | 568 |
| oMLX 0.8.4 motor propio, este modelo, DSpark MTP desactivado | 38,9 | 12/12 | 568 |
| oMLX 0.8.4 motor propio, este modelo, MTP + LoopCD | 32,5 | 12/12 | 774 |

Conclusiones del autor a partir de estos datos:

- Splash es el motor mas rapido para este modelo; a traves del modo de motor externo de oMLX se combina su velocidad con la gestion, cache y API de oMLX.
- El drafter DSpark no aporta aceleracion en el motor propio de oMLX para este finetune (38,2 frente a 38,9 tok/s).
- En Splash, el drafter DFlash2 acepta aproximadamente 3,4-4,8 tokens por ciclo de borrador.
- LoopCD (oMLX 0.8.4) resulto mas lento y alargo el razonamiento un ~35 %; sus supuestas mejoras de calidad en ARC-Challenge y HumanEval no pueden juzgarse con un set de 12 preguntas.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- **VRAM / memoria unificada**: el autor recomienda un limite de contexto de 131.072 tokens y advierte de que un fallo de cache a 128K implica minutos de re-prefill. El repositorio pesa 16,9 GB, pero el autor no publica una cifra de memoria necesaria; los tags mencionan builds equivalentes para GPU de 16 GB (GGUF `IQ4_NL-16GB`), lo que sugiere que el modelo cuantizado cabe en ~16 GB en ese formato.
- **GPU recomendadas**: Apple Silicon con memoria unificada (medido en MacBook Pro M3 Max, GPU de 40 nucleos, 128 GB, 400 GB/s). No hay datos para NVIDIA.
- **Cabe en consumer GPU**: si, en el ecosistema Apple Silicon; para NVIDIA no hay datos en la informacion disponible.
- **Opciones de despliegue**: oMLX (>= 0.8.4) con Splash (>= 1.7.3) como motor externo; Splash directamente; el motor propio de oMLX. El autor menciona tambien llama.cpp / LM Studio y PolyStrata para los builds GGUF de reemplazo, no para este MLX.
- **Latencia y throughput**: 59,4 tok/s con oMLX -> Splash + DFlash2; 38,2-38,9 tok/s con el motor propio de oMLX. Con cache persistente de pi, el primer token baja de 14,6 s en frio a 0,06 s en caliente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (MLX 4-bit) | no disponible | 131.072 | 59,4 tok/s (oMLX -> Splash + DFlash2) | Apache 2.0 | Hugging Face |
| `IQ4_NL` GGUF de origen | no disponible | no disponible | 50,7 tok/s (Splash + DFlash2) | Apache 2.0 | Hugging Face |
| `IQ4_NL-16GB` GGUF | no disponible | no disponible | 50,9 tok/s (Splash + DFlash2) | Apache 2.0 | Hugging Face |
| Unbound v3 + Fast + pi (reemplazo recomendado) | no disponible | 131.072 (build 16GB-128K) | media de 3,9 min y 38 llamadas a herramientas en 8 ejecuciones, sin bucles | Apache 2.0 | Hugging Face |

No se dispone de comparativas con modelos de otras familias (por ejemplo, Llama, Qwen o Mistral) en la informacion proporcionada.

## Limitaciones y advertencias

- **Repositorio superseded**: el autor recomienda explicitamente no usar este build y migrar a Unbound v3 + Fast + pi. Los ficheros se mantienen solo por reproducibilidad.
- **Bucles de llamadas a herramientas**: en una prueba con el agente pi, el modelo realizo 286 llamadas identicas consecutivas antes de ser detenido; en la otra ejecucion se paro a mitad de tarea. Tambien se reportaron instrucciones tomadas de forma demasiado literal y repeticion de llamadas.
- **Modelo uncensored**: la fusion Unbound elimina la mayoria de rechazos. La responsabilidad de uso y del filtrado recae en la aplicacion anfitriona.
- **Pruebas muy limitadas**: una sola persona, un solo MacBook Pro M3 Max, un set de 12 preguntas y un benchmark corto de velocidad. No hay validacion independiente.
- **Riesgo de alucinacion**: no cuantificado en la informacion disponible; el set de sanity de 12 preguntas no es suficiente para evaluarlo.
- **Idiomas**: no se declaran idiomas soportados, por lo que no hay garantia de calidad multilingue.
- **Contexto**: el autor recomienda fijar `max_context_window` en 131.072 y no subirlo salvo necesidad, porque un fallo de cache a 128K implica minutos de re-prefill.
- **Configuracion de muestreo**: `temperature 0.6`, `top_p 0.95`, `top_k 0`; evitar muestreo DRY.
- **LoopCD y MTP**: el autor recomienda desactivar ambos (`loopcd_enabled: false`, `mtp_enabled: false`) salvo verificacion en la carga de trabajo concreta.
- **Licencia**: Apache 2.0 permite uso comercial, pero el comportamiento uncensored puede entrar en conflicto con politicas de contenido de productos en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-Fast-AntiOverthink-MLX-4bit
- Modelo base GGUF: https://huggingface.co/thiagovelsa/Inkling-2-Mini-Unbound-Fast-AntiOverthink-GGUF
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Build GGUF 16GB: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-Fast-AntiOverthink-IQ4_NL-16GB-GGUF
- Reemplazo recomendado Apple Silicon (oQ4e): https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-oQ4e
- Reemplazo recomendado 16 GB / 128K GGUF: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-16GB-128K-GGUF
- Reemplazo recomendado llama.cpp / LM Studio: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-IQ3_M-GGUF
- oMLX: https://github.com/jundot/omlx
- Splash: https://github.com/incoai/splash
