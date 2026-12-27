# kingjones777/Qwen3.8-27B-ROCmFPX-Q8_0-AGENT-GGUF

## Resumen

Qwen3.8-27B-ROCmFPX-Q8_0-AGENT-GGUF es una cuantización en 8 bits del modelo Qwen/Qwen3.8-27B publicada por el usuario kingjones777, específicamente re-empaquetada para GPUs AMD gfx1151 (Ryzen AI Max+ 395 / Strix Halo) mediante el formato propietario ROCmFPX. El archivo principal pesa 26,28 GiB con 8,39 bits por peso de media, y está construido a partir del GGUF BF16 original de 51,3 GiB. Su rasgo diferencial es el enrutamiento "AGENT": conserva 13 de las 17 proyecciones de salida de atención en Q8_0 nativo en lugar de ROCmFPX de 8 bits, lo que mejora la aceptación del cabezal de decodificación especulativa MTP (0,953 frente a 0,911) y el rendimiento en llamadas a herramientas.

Es relevante porque demuestra que la precisión selectiva por tipo de tensor puede traducirse en velocidad real de decodificación en hardware integrado AMD, no solo en métricas de tamaño. El modelo incluye además artefactos auxiliares: un proyector multimodal BF16 (0,93 GB) que habilita visión y dos cabezales MTP cuantizados (Q4_0 de 1,67 GB y Q8_0 de 3,15 GB).

La licencia Apache 2.0 permite uso comercial sin restricciones de atribución más allá de las habituales. La ficha describe únicamente lo documentado en la model card: no se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y capas recurrentes (híbrida, según la model card) |
| Parámetros totales | 26.895.998.464 (26,9 mil millones, según metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | 131.072 tokens (contexto cargado en la medición) |
| Tipos de cuantización | Q8_0 (8,5 bpw) para feed-forward, atención, cabezal de salida e embedding; ROCmFPX 8 bits (8,25 bpw, tipo TYPE_103) para capas feed-forward, atención y recurrentes; FP32 para capas recurrentes, normas y escalas |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ftype Q8_0_ROCMFPX_AGENT, 115); artefactos auxiliares mmproj BF16 y MTP Q4_0 / Q8_0 |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.8-27B es una arquitectura transformer de mezcla de expertos con capas recurrentes intercaladas, según se deduce de la model card, que distingue explícitamente "feed-forward layers, attention, recurrent layers". El enrutamiento de cuantización de esta variante concreta distribuye la precisión de forma heterogénea: 15,61 GB en Q8_0 estándar, 12,58 GB en ROCmFPX de 8 bits y 11 MB en FP32 (normas y escalas). El grupo `*output.weight` de 17 tensores concentra el cambio: la variante AGENT mantiene 13 tensores en Q8_0 y 4 en ROCmFPX, frente a 1 y 16 en la variante plana, lo que añade 0,35 GiB al archivo.

No se documenta en la información disponible el corpus de entrenamiento, el número de tokens, ni si se aplicaron etapas de RLHF o DPO. El modelo soporta modo de pensamiento opcional mediante variables de chat template (`enable_thinking`), y el autor lo describe como coherente para agentes y llamadas a herramientas tanto con pensamiento activado como desactivado.

## Capacidades

- Generación de texto conversacional multilingüe limitada al inglés según los metadatos.
- Razonamiento y modo de pensamiento activable por petición.
- Llamadas a herramientas (tool calling) verificadas: 7/8 en modo "required" y 7/8 en modo "auto", idénticas en cuanto a dificultad de argumentos múltiples, objetos anidados y enumeraciones.
- Modo agente y razonamiento multi-paso, con enrutamiento de cuantización optimizado para preservar coherencia en estas tareas.
- Visión: la model card reporta "Vision: pass" con el proyector mmproj BF16.
- Generación de código: 7,8 tok/s medidos en dos prompts de código.
- Soporte de decodificación especulativa MTP con cabezal de borrador Q4_0 o Q8_0.
- Compatibilidad con endpoints conversacionales (tag `endpoints_compatible`).

## Casos de uso

- Inferencia local en Ryzen AI Max+ 395 (Strix Halo): el tamaño de 26,28 GiB cabe en los 128 GB de memoria unificada del chip, y con Super Roc se obtienen 496,9 tok/s de procesamiento de prompt y 7,77 tok/s de generación con un contexto de 131.072 tokens, lo que lo hace viable como asistente local de uso continuado.
- Agentes de código en entornos sin GPU NVIDIA: el soporte verificado de tool calling (7/8 en modos required y auto) y el modo de pensamiento opcional permiten integrarlo en ciclos de edición-ejecución-verificación sobre repositorios locales sin salida a la nube.
- Atención con contexto largo: la ventana de 131.072 tokens soporta conversaciones multi-turno extensas o análisis de documentos largos; el cache de prompt de la segunda vuelta reutilizó 6.962 de 6.986 tokens en la medición del autor.
- Asistente multimodal: con el proyector mmproj BF16 (0,93 GB) el modelo procesa imágenes además de texto, útil para tareas de extracción de información a partir de capturas o diagramas.
- Escenarios con presupuesto de memoria ajustado: la variante 4-bit de la misma familia (Q4_0_ROCMFP4_STRIX, 14 GiB) alcanza 38,32 tok/s con aceptación MTP de 1,000, adecuada cuando la latencia prioriza sobre la precisión.
- Servido mediante Lemonade: integración documentada (`lemonade pull`, `lemonade chat`) para uso en estaciones de trabajo AMD con Super Roc como backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí documenta mediciones de rendimiento de inferencia en Ryzen AI Max+ 395 (gfx1151, 128 GB, Super Roc 0.20.2, una petición a la vez, 24-11-2026):

| Métrica | Valor |
|---|---|
| Tiempo de carga | 13 s |
| Prompt tok/s (p1k) | 496,9 |
| Prompt tok/s (p8k) | 508,2 |
| Generación tok/s (p1k) | 7,77 |
| Generación tok/s (p8k) | 7,57 |
| Generación de código tok/s | 7,8 |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Cache de prompt vuelta 2 | 6.962 / 6.986 tokens |
| Contexto cargado | 131.072 tokens |
| Visión | pass |

Comparativa MTP (mediana de 3 ejecuciones, `--spec-type draft-mtp`, cabezal Q4_0, `--spec-draft-n-max 4`):

| Build | Tamaño | Decodificación con MTP | Aceptación draft |
|---|---|---|---|
| Q8_0_ROCMFPX plano | 25,92 GiB | 25,07 tok/s | 0,911 |
| **Q8_0_ROCMFPX_AGENT (este)** | 26,28 GiB | **26,62 tok/s** | **0,953** |
| Q4_0_ROCMFP4_STRIX | 14 GiB | 38,32 tok/s | 1,000 |

Sin MTP, la variante AGENT rinde 7,82 tok/s frente a 7,92 tok/s de la plana; la diferencia es despreciable.

## Requisitos de hardware

- VRAM/memoria unificada: 26,28 GiB para el GGUF principal, más 0,93 GB de mmproj BF16 si se usa visión, y 1,67-3,15 GB adicionales para el cabezal MTP.
- GPU objetivo: AMD Ryzen AI Max+ 395 (gfx1151, Strix Halo) con 128 GB de memoria; el autor publica una compilación de vista previa para RDNA 3 (gfx1100-1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) sin velocidades publicadas.
- No cabe en GPUs de consumo con menos de 32 GB de VRAM; no se documenta funcionamiento en CUDA.
- Despliegue: Super Roc (engine propietario del autor), Lemonade (frontend) y builds de llama.cpp con parches ROCmFPX; el llama.cpp de stock NO carga este modelo porque el tipo Q8_0_ROCMFPX_AGENT no existe en upstream.
- Latencia y throughput: ver tabla de benchmarks; 7,77 tok/s de generación sin MTP, 26,62 tok/s con MTP en Strix Halo.

## Comparativa con modelos similares

| Modelo/variante | Tamaño | Precisión | Decodificación | Aceptación MTP | Licencia |
|---|---|---|---|---|---|
| Q8_0_ROCMFPX_AGENT (este) | 26,28 GiB | 8,39 bpw | 26,62 tok/s | 0,953 | Apache 2.0 |
| Q8_0_ROCMFPX plano | 25,92 GiB | ~8,2 bpw | 25,07 tok/s | 0,911 | Apache 2.0 |
| Q4_0_ROCMFP4_STRIX | 14 GiB | ~4 bpw | 38,32 tok/s | 1,000 | Apache 2.0 (base) |
| Qwen/Qwen3.8-27B (BF16) | 51,3 GiB | 16 bpw | no disponible | no disponible | Apache 2.0 |

No se documentan comparaciones con modelos de otros proveedores en la información disponible.

## Limitaciones y advertencias

- El llama.cpp estándar no carga este modelo: requiere builds con parches ROCmFPX (Super Roc o toolboxes de terceros), lo que limita la portabilidad.
- Sin decodificación especulativa MTP, el rendimiento es esencialmente idéntico al de la variante plana y marginalmente inferior (7,82 vs 7,92 tok/s).
- Las velocidades publicadas corresponden exclusivamente a gfx1151; el resto de GPUs AMD son "preview" sin rendimiento verificado.
- Idioma: soporte declarado únicamente en inglés, no multilingüe.
- Los benchmarks estándar (MMLU, HumanEval, GSM8K) no están disponibles; no hay evidencia cuantitativa de calidad frente a otras cuantizaciones del mismo modelo.
- Riesgo de alucinación no evaluado en la model card; el modelo puede emitir información incorrecta pese al modo de pensamiento.
- Tool calling con éxito parcial (7/8), no garantiza viabilidad en producción en todos los esquemas de herramientas.
- El repositorio requiere configuración manual (chat_template_kwargs, flags de MTP) documentada solo para Super Roc y Lemonade.
- No se documentan sesgos, aunque el modelo hereda los del base Qwen/Qwen3.8-27B sin evaluación mitigadora adicional.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Qwen3.8-27B-ROCmFPX-Q8_0-AGENT-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Super Roc (motor): https://github.com/kingjones30/superroc
- ROCmFPX (repo de formato): https://github.com/charlie12345/ROCmFPX
- Build AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Documentación Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Issue de reportes de compatibilidad: https://github.com/kingjones30/superroc/issues/4
- Perfil del autor en GitHub: https://github.com/kyuz0
