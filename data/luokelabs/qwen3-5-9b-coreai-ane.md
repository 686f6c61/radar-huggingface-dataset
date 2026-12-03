# luokelabs/Qwen3.5-9B-CoreAI-ANE

## Resumen

Qwen3.5-9B-CoreAI-ANE es un artefacto de investigación publicado por Luoke Labs que compila el modelo Qwen3.5-9B de Alibaba para ejecutarse sobre la Apple Neural Engine (ANE) mediante Core AI en macOS 27. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión cuantizada y empaquetada del Qwen3.5-9B original, con dos cabezas de decodificación especulativa (un drafter DFlash destilado y la propia cabeza MTP de Qwen3.5) para acelerar la generación en hardware Apple Silicon.

El paquete incluye dos targets diferenciados: uno optimizado para chips M6 (`target_m6/`, 4,8 GB) y otro para M4 (`target_m4/`, 4,5 GB), además de los pesos del drafter DFlash (0,8 GB), la cabeza MTP (0,2 GB) y capas empaquetadas para prefill canalizado ANE+GPU. La cuantización aplicada es GPTQ LUT4 con base Hadamard y capas seleccionadas en INT8 o LUT6 según el target, manteniendo la salida greedy idéntica a la del modelo objetivo.

La relevancia de esta ficha es doble: por un lado, documenta una técnica poco habitual de despliegue de LLM en el Neural Engine de Apple con decodificación especulativa; por otro, sirve de referencia para evaluar si merece la pena ejecutar modelos de ~9B en local sobre Mac frente a alternativas GPU con MLX. El autor lo etiqueta explícitamente como "research release", sin garantías de soporte ni actualizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5 (con capas DeltaNet y mezclador en capa 0); empaquetado como paquetes Core AI para ANE |
| Parametros totales | 9B (modelo base Qwen3.5-9B); el campo safetensors del repo indica 4096, correspondiente solo al tensor de norma final |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16K tokens (soportado por el paquete; también hay variante 8K en `target_m6/`) |
| Tipos de cuantizacion | GPTQ LUT4 con base Hadamard online; capas 8–15 INT8 por canal en M6; capas 8–15 y mezclador de capa 0 en LUT6 en M4; drafter y MTP en LUT4 |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache-2.0 (heredada de Qwen3.5-9B) |
| Formato de pesos | safetensors (solo norma final) + paquetes Core AI propietarios, `.npy` para embeddings fp16; no es un checkpoint completo en safetensors |
| Tamano del repo | 14,4 GB |
| Hardware objetivo | Apple Silicon con macOS 27 (Core AI); probado en Mac mini M6 32 GB y M4 24 GB |
| Decodificacion especulativa | DFlash drafter (bloque 16, destilado) + cabeza MTP de Qwen3.5 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-9B, un transformer de ~9B parámetros del equipo Qwen (Alibaba Cloud) con licencia Apache-2.0. La model card menciona explícitamente capas DeltaNet y un "layer-0 mixer", lo que sugiere una arquitectura híbrida con atención lineal o de estado recurrente en parte de la red, aunque no se detalla la composición exacta. El paquete se organiza en 8 chunks de 4 capas más la LM head, con contextos de 8K y 16K y modos de verificación de 8 y 16 filas.

Luoke Labs no ha reentrenado el modelo: ha aplicado cuantización GPTQ LUT4 con una base Hadamard calculada online, ha compilado los pesos a paquetes Core AI para la ANE y ha construido dos cabezas de decodificación especulativa. El drafter DFlash se ha destilado por conocimiento a partir de las salidas del propio target, con un subconjunto de vocabulario de 98.304 filas; la cabeza MTP de Qwen3.5 se ha cuantizado a LUT4 con 32.768 filas. Las capas 16–31 se empaquetan aparte (`gh_packed/`) para un prefill canalizado ANE+GPU que se reconstruye bit-exacto a fp16 (6,7 GB) en el primer arranque.

La innovación principal es el uso de la ANE para decodificación de contexto largo: según el autor, la decodificación tras prompts de 8K–16K alcanza 137–148 tok/s en M6, aproximadamente 2,2× la velocidad de MLX 4-bit con DFlash en GPU, con un 72–80% menos de energía por token. El prefill también se acelera (1.157 tok/s a 8K en M6).

## Capacidades

- Generación de texto conversacional en chino e inglés, con modo thinking desactivable (el autor reporta resultados en modo greedy y thinking off).
- Generación de código y JSON estructurado: el autor reporta 135 tok/s en código y 160 tok/s en JSON con prompts cortos en M6, y 72,9/78,8 tok/s en M4.
- Razonamiento de contexto largo: decodificación sostenida tras prompts de 8K y 16K con velocidades de 137–148 tok/s (M6) y 67–68 tok/s (M4).
- Decodificación especulativa integrada mediante drafter DFlash y cabeza MTP, que acelera la generación sin alterar la salida greedy del target.
- API compatible con OpenAI servida en local (`127.0.0.1:8775`) a través del script `runtime/serve_q9.sh`.
- Capacidades multilingües limitadas a chino e inglés según los metadatos del modelo.
- No se documentan capacidades de visión, audio, tool calling explícito ni agentes multi-paso en la información disponible.

## Casos de uso

- Inferencia local en Mac para desarrollo: un equipo con Mac mini M6 o M4 puede servir el modelo vía API OpenAI local y usarlo como backend de pruebas sin depender de la nube, con contexto de hasta 16K tokens.
- Generación de código y JSON en local: los 135–160 tok/s reportados en M6 con prompts cortos lo hacen adecuado para autocompletado, generación de esquemas JSON y tareas de extracción estructurada en herramientas de desarrollo sobre macOS.
- Procesamiento de documentos largos: la decodificación a 137–148 tok/s tras 8K–16K tokens permite resumir o analizar contratos, informes o transcripciones extensas en local con bajo consumo energético.
- Chat conversacional en chino: los 40,7 tok/s en M6 y 18,8 tok/s en M4 con CMMLU del 81,5% y 80,3% respectivamente lo sitúan como opción viable para asistentes en chino sobre hardware Apple.
- Investigación en eficiencia energética: el consumo reportado de 0,47 J/token (M6) y 0,21 J/token (M4) en decodificación de contexto largo lo convierte en banco de pruebas para estudiar trade-offs ANE vs GPU.
- Evaluación de decodificación especulativa: el repo incluye drafter DFlash y cabeza MTP separados, útiles para experimentar con distintas configuraciones de verificación (8 o 16 filas) y medir su impacto en latencia.
- Prototipado de pipelines ANE+GPU: el prefill canalizado con `gh_packed/` permite probar arquitecturas híbridas que reparten capas entre Neural Engine y GPU.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (greedy, thinking off, mismo harness OpenAI para todas las columnas):

| Metrica | ANE (este modelo) | GPU MLX 4-bit + DFlash | GPU MLX 4-bit |
|---|---|---|---|
| Chat chino, 40 prompts (tok/s, M6) | 40,7 | 38,3 | 30,8 |
| Chat chino, J/token máquina completa (M6) | 0,47 | 1,10 | 0,78 |
| Código / JSON, prompts cortos (tok/s, M6) | 135 / 160 | 96 / 103 | ~32 |
| Prosa inglesa, prompts cortos (tok/s, M6) | 37,3 | 46,3 | ~32 |
| Decode tras 8K / 16K (tok/s, M6) | 143–148 / 137–141 | 65–76 / 56–66 | 29,5 / 27,9 |
| Prefill 8K / 16K (tok/s, M6) | 1157 / 1127 | 1130 / 1050 | 1027 / 996 |
| CMMLU, 335 preguntas (M6) | 81,5% | 81,5% | 81,5% (bf16: 81,5%) |
| Chat chino, 40 prompts (tok/s, M4) | 18,8 | 23,3 | 21,3 |
| Código / JSON, prompts cortos (tok/s, M4) | 72,9 / 78,8 | 62,4 / 64,0 | ~21,5 |
| Decode tras 8K / 16K (tok/s, M4) | 68,2 / 67,0 | 44,2 / 32,5 | 20,1 / 19,2 |
| Decode tras 8K, J/token (M4) | 0,21 | 0,75 | 1,52 |
| Prefill 8K / 16K (tok/s, M4) | 419 / 416 | 223 / 209 | 223 / 209 |
| CMMLU, 335 preguntas (M4, medido en ANE) | 80,3% | 81,5% | 81,5% |

El autor menciona resultados adicionales de IFEval y HumanEval+ en `RESULTS.md`, pero no se incluyen cifras en la información disponible. No se han publicado resultados de MMLU, GSM8K ni otros benchmarks estándar en la información proporcionada.

## Requisitos de hardware

- Hardware: Mac con Apple Silicon y macOS 27 (Core AI). Probado en Mac mini M6 con 32 GB (target `target_m6/`) y Mac mini M4 con 24 GB (target `target_m4/`). Otros chips no han sido probados.
- Memoria: el repo completo ocupa 14,4 GB, pero puede reducirse descargando solo el target necesario (`--exclude "target_m4/*"` en M6, o `--exclude "target_m6/*" --exclude "gh_packed/*"` en M4). El prefill canalizado añade ~6,5 GB de pesos GPU; `PP=0` lo desactiva.
- Despliegue: script `runtime/serve_q9.sh` del repo `luokelabs/qwen3.5-9b-ane`, que requiere `anemll-forge` con los parches de `patches/`. Expone una API compatible con OpenAI en `127.0.0.1:8775`.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI: el formato de pesos son paquetes Core AI, no GGUF ni safetensors completos.
- Primer arranque: compila los paquetes para el Mac del usuario (varios minutos); arranques posteriores usan la caché de Core AI.
- Throughput y latencia: ver tabla de benchmarks (137–148 tok/s en decode de contexto largo en M6; 67–68 tok/s en M4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-CoreAI-ANE (este) | 9B | 16K | Apple ANE (M4/M6, macOS 27) | Apache-2.0 | Paquetes Core AI, decodificación especulativa DFlash + MTP |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible en la información | GPU / CPU genérica | Apache-2.0 | Modelo original en safetensors; sin empaquetado ANE |
| MLX 4-bit + DFlash (referencia del autor) | 9B | no disponible | GPU Apple Silicon vía MLX | Apache-2.0 (derivado) | Alternativa GPU en el mismo hardware; más rápido en prosa inglesa y chat chino corto en M4 |
| z-lab/Qwen3.5-9B-DFlash | 9B + drafter | no disponible | GPU | Apache-2.0 | Fuente del drafter DFlash usado por Luoke Labs |

No se dispone de comparación con modelos de otros fabricantes (Llama, Mistral, Gemma) en la información proporcionada.

## Limitaciones y advertencias

- Es una "research release" explícita: el autor no garantiza soporte ni actualizaciones, y no se usa en productos de Luoke Labs.
- Solo funciona en Apple Silicon con macOS 27 (Core AI); no es portable a Linux, Windows ni GPUs NVIDIA.
- El campo `safetensors` del repo (4096 parámetros) corresponde únicamente al tensor de norma final; no es un checkpoint completo y no puede cargarse con transformers, vLLM ni llama.cpp.
- Idiomas limitados a chino e inglés según los metadatos; no se documenta soporte de otros idiomas.
- En M4, la ANE pierde frente a GPU MLX en chat chino corto (18,8 vs 23,3 tok/s) y en prosa inglesa; el beneficio se concentra en contexto largo y salida estructurada.
- CMMLU en M4 baja al 80,3% frente al 81,5% del target GPU, lo que indica una pequeña degradación por la cuantización específica del target M4.
- Riesgo de alucinación y sesgos heredados del modelo base Qwen3.5-9B; no se documentan evaluaciones de sesgo ni de seguridad en la información disponible.
- El primer arranque requiere compilación (minutos) y dependencias específicas (`anemll-forge` con parches), lo que complica el despliegue reproducible.
- El prefill canalizado consume ~6,5 GB adicionales de memoria GPU; en equipos de 24 GB conviene desactivarlo (`PP=0`).
- Licencia Apache-2.0 permite uso comercial, pero al ser un artefacto de investigación sin mantenimiento, no es recomendable para producción sin validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luokelabs/Qwen3.5-9B-CoreAI-ANE
- Repositorio del proyecto: https://github.com/luokelabs/qwen3.5-9b-ane
- Resultados detallados: https://github.com/luokelabs/qwen3.5-9b-ane/blob/main/RESULTS.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Drafter DFlash original: https://huggingface.co/z-lab/Qwen3.5-9B-DFlash
- Herramienta de conversión anemll-forge: https://github.com/Anemll/anemll-forge
