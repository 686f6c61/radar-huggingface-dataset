# nanpuhaha/Qwen4-35B-A3B-abliterated-UD-Q4_K_XL-MultilingualFix-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-UD-Q4_K_XL-MultilingualFix-GGUF es una cuantización en formato GGUF (UD-Q4_K_XL, Unsloth Dynamic v3.5) del modelo Qwen4-35B-A3B de Qwen, sobre el que se han aplicado dos modificaciones encadenadas: una variante «abliterated» que reduce los guardarraíles de rechazo y un LoRA de corrección multilingüe (Multilingual-Fix v3.2, rango 37 atenuado a 1.0) fusionado únicamente sobre la capa de salida `output.weight`. El resultado es un build orientado a inferencia local y a servidores compatibles con llama.cpp.

El modelo subyacente emplea una arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones activos, y se distribuye en dos shards GGUF más un proyector multimodal `mmproj-BF16.gguf`, lo que lo habilita para tareas de imagen-texto a texto además de generación de texto puro. El trabajo del autor se centra en eliminar la contaminación de caracteres chinos o vietnamitas en respuestas en coreano, un defecto observado en el derivado abliterated original.

Es relevante ahora porque demuestra un patrón de ingeniería reproducible para auditar derivados cuantizados: el autor documenta un diff tensor a tensor (910 de 911 tensores idénticos byte a byte), hashes SHA-256 verificables y una comparativa empírica de 10 prompts en coreano entre el original y el build corregido, con reproductibilidad completa mediante `SHA256SUMS.txt`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4-35B-A3B), con proyector multimodal mmproj BF16; 41 bloques (blk.0 a blk.40, con MTP) |
| Parametros totales | 56.376.690.560 según metadatos del Hub (denominación comercial 35B-A3B) |
| Parametros activos | 3B (según denominación A3B; dato exacto no disponible) |
| Longitud de contexto | No disponible en la información proporcionada; el autor usa `--max-context 16K` en sus pruebas |
| Tipos de cuantizacion | UD-Q4_K_XL (Unsloth Dynamic v3.5); `output.weight` en Q8_0; mmproj en BF16; kv-format int8 en las pruebas |
| Idiomas soportados | ko, en, zh, ja, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF en 2 shards (`-00001-of-00002.gguf`, `-00002-of-00002.gguf`) + `mmproj-BF16.gguf` |

## Arquitectura y entrenamiento

Arquitectura Mixture-of-Experts del modelo base Qwen/Qwen4-35B-A3B: 41 bloques de transformador con enrutamiento disperso (activación de ~3B de parámetros por token) y una capa denominada PLE en el segundo shard. El repo incluye además un proyector `mmproj-BF16.gguf` para tareas de imagen-texto a texto, según el `pipeline_tag` image-text-to-text. El modelo base es propiedad de Qwen y se publica bajo Apache-2.0.

No se han publicado en la información disponible datos de composición del dataset, número de tokens de entrenamiento, ni detalles de RLHF/DPO. Lo que sí se documenta es el proceso de derivación: se parte de `unsloth/Qwen4-35B-A3B-GGUF` (UD v3.5), se aplica la ablación de guardarraíles de `SC117/Qwen4-35B-A3B-abliterated-UD-GGUF` y, finalmente, se fusiona un único adaptador LoRA (LPFchan Multilingual-Fix v3.2, r=37, alpha=37, scale=1.0) sobre el tensor `output.weight`, manteniéndolo en Q8_0 `[2048, 248320]` para preservar el tamaño del shard. El autor reporta 910 de 911 tensores idénticos byte a byte en el shard 1, con el único cambio en `output.weight` (SHA-256 original `c0bd8d53...` → SHA-256 fusionado `6fc026f3...`).

## Capacidades

- Generación de texto conversacional en coreano, inglés, chino y japonés (según los idiomas declarados).
- Capacidad multimodal de imagen-texto a texto mediante `mmproj-BF16.gguf`.
- Modo de razonamiento explícito (el autor mide «사고(reasoning)» en sus pruebas, es decir, emisión de etiquetas think internas).
- Corrección multilingüe activa: eliminación empírica de caracteres chinos o vietnamitas contaminantes en respuestas en coreano (0/10 respuestas afectadas frente a 2/10 en el original).
- Comportamiento «uncensored» / abliterated: mitiga las negativas de rechazo del modelo original.
- Compatible con endpoints de inferencia (tag `endpoints_compatible`) y con el motor Splash 1.9.3 (fork de llama.cpp con decodificación especulativa DFlash2).
- Soporte de decodificación especulativa opcional con el drafter `incoai/Qwen4-35B-A3B-DFlash2` (draft model local).
- Ejecución en modo solo texto (`--language-only`) o con visión (`--mmproj`).

## Casos de uso

- Atención al cliente en coreano con contexto de 16K: el ajuste multilingüe elimina contaminaciones de hanzi y vietnamita que el derivado original introducía en respuestas en coreano, lo que reduce errores gramaticales visibles en producción.
- Generación de código asistida con decodificación especulativa DFlash2: el splash permite activar el drafter y alcanzar ~99 tok/s en hardware Apple Silicon M5 Pro 64 GB, adecuado para autocompletado interactivo en IDE.
- Análisis multimodal de capturas o documentos: el proyector `mmproj-BF16.gguf` habilita el pipeline image-text-to-text para tareas de descripción, extracción de texto y verificación visual en local.
- Despliegue en portátiles o estaciones de trabajo sin GPU de datacenter: el shard total es ~36,6 GB, ejecutable en Apple Silicon con 64 GB unificada a 16K de contexto y KV en int8.
- Investigación de seguridad y evaluaciones de alineación: el derivado abliterated permite estudiar el impacto de mitigar guardarraíles en modelos MoE de 35B, con la ventaja de que este build documenta exhaustivamente qué tensor cambia respecto al original.
- Traducción y localización de contenidos técnicos: la corrección multilingüe reduce el riesgo de que aparezcan caracteres chinos o vietnamitas intercalados en textos en coreano o japonés.
- Prototipado en pipelines CI/CD con GGUF: el build es verificable con `SHA256SUMS.txt`, lo que permite integrar la descarga y la validación de integridad en un pipeline automatizado antes de servir el modelo.
- Inferencia reproducible en local con llama.cpp o Splash: el autor documenta comandos exactos y una versión recomendada de Splash (1.9.3) para descartar ambigüedades de entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval, GSM8K ni equivalentes). El autor presenta únicamente una comparativa empírica en coreano de 10 prompts con Splash 1.9.3, DFlash2 activado, `--max-context 16K`, `--kv-format int8`, `temperature=0.6`, `top_p=0.95` y `max_tokens=1024`, en un Mac mini M5 Pro de 64 GB:

| Métrica | Original (SC117 UD v3.5) | Este build (MultilingualFix v3.2) |
|---|---|---|
| Respuestas con caracteres chinos (de 10) | 2 / 10 | 0 / 10 |
| Caracteres chinos excluyendo paréntesis | 4 | 0 |
| Otros caracteres extranjeros | 1 (`â` vietnamita) | 0 |
| Caracteres chinos en etiquetas think | 73 (4/10) | 16 (2/10) |
| Tokens totales / tiempo | 8.444 / 85,96 s | 8.358 / 84,23 s |
| Velocidad media ponderada | 98,24 tok/s | 99,23 tok/s |
| Velocidad media por pregunta | 103,88 tok/s | 106,06 tok/s |

Como referencia adicional, el build `KoLangFix c19` del autor logra 0/10 respuestas con caracteres chinos, 0 caracteres extranjeros, 12 caracteres chinos en razonamiento (1/10) y 100,75 tok/s. El tamaño de muestra (10 prompts, ejecución única) limita la generalización de estas cifras, como reconoce el propio autor.

## Requisitos de hardware

- VRAM aproximada para inferencia en UD-Q4_K_XL: ~25,1 GB para el shard 1 + ~11,5 GB para el shard 2 = ~36,6 GB de pesos cargados, más el proyector BF16 (~0,9 GB) si se usa visión y el overhead de contexto KV (el autor usa int8 para reducir tamaño).
- Suficiente en RAM unificada de 64 GB en Apple Silicon (el autor valida en Mac mini M5 Pro de 64 GB con macOS y Splash 1.9.3).
- GPU de datacenter: A100 80 GB, H100 80 GB o H200 con margen cómodo para contexto largo; no se han publicado cifras específicas para estas GPUs en la información disponible.
- GPU de consumo: una RTX 4090 con 24 GB no permite cargar los ~36,6 GB completos en VRAM; con el contexto reducido y descarga a RAM podría ejecutarse, pero no hay datos publicados de rendimiento en este escenario.
- Backends compatibles: llama.cpp (formato GGUF nativo) y Splash 1.9.3 (fork con decodificación especulativa DFlash2); vLLM, TGI y Ollama no están documentados explícitamente en la información proporcionada.
- Latencia y throughput medidos: ~99–106 tok/s en Mac mini M5 Pro 64 GB con DFlash2 y contexto 16K en int8; sin datos publicados para GPU.
- Modo solo texto: `--language-only` permite omitir el proyector multimodal y ahorrar ~0,9 GB de memoria.
- Opción de ahorro de VRAM: el `mmproj` y el shard 2 son opcionales en modo texto, y el contexto puede reducirse por debajo de 16K si es necesario.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas de rendimiento |
|---|---|---|---|---|---|
| Este build (MultilingualFix) | 56,38 B totales / 3 B activos | No disponible; prueba a 16K | Apache-2.0 | GGUF 2 shards + mmproj | 99,23 tok/s y 0/10 contaminaciones en coreano (10 prompts) |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 56,38 B totales / 3 B activos | No disponible | Apache-2.0 | GGUF | 98,24 tok/s y 2/10 respuestas con caracteres chinos (10 prompts) |
| unsloth/Qwen4-35B-A3B-GGUF | 56,38 B totales / 3 B activos | No disponible | Apache-2.0 | GGUF | Sin datos de benchmark en la información disponible |
| Qwen/Qwen4-35B-A3B (base) | 56,38 B totales / 3 B activos | No disponible | Apache-2.0 | safetensors (inferido del repo base) | Sin datos de benchmark en la información disponible |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | LoRA r=37 sobre Qwen4-35B-A3B | No disponible | Apache-2.0 (según upstream) | LoRA | Adaptador, no modelo completo; no disponible como GGUF |

## Limitaciones y advertencias

- Derivado abliterated: los guardarraíles de rechazo se han reducido respecto al Qwen4-35B-A3B original; la validación de seguridad y exactitud del contenido generado recae integramente en el usuario.
- Licencia Apache-2.0: permite uso comercial, pero al tratarse de un derivado de un modelo base con sus propios usos aceptables, conviene revisar la documentación de Qwen antes de desplegarlo comercialmente.
- Alucinación: no se han publicado evaluaciones de factualidad o alucinación para este build; el ajuste LoRA solo actúa sobre la capa de salida, por lo que no corrige sesgos o errores del modelo base en el resto de la red.
- Volumen de evidencia limitado: las mejoras de calidad multilingüe se documentan con 10 prompts en coreano y una única ejecución; no hay datos para chino, japonés, inglés ni para código en carga prolongada o conversaciones largas.
- Contexto máximo no especificado: el autor usa `--max-context 16K` en sus pruebas, pero no se ha publicado el contexto nativo del modelo base en la información proporcionada.
- Caracteres chinos residuales en etiquetas think: el build aún muestra 16 caracteres chinos en 2 de 10 prompts de razonamiento, por debajo del alternativo KoLangFix (12 en 1/10) pero no eliminados del todo.
- Sin soporte declarado para tool calling ni function calling explícito en la model card; los tags no lo indican.
- Depende de un fork específico del ecosistema llama.cpp (Splash 1.9.3) para explotar DFlash2; en backends estándar el rendimiento será menor.
- Repo de escasa tracción en el Hub (0 descargas, 0 likes en el momento de la ficha); se recomienda verificar los hashes al descargar con `SHA256SUMS.txt`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nanpuhaha/Qwen4-35B-A3B-abliterated-UD-Q4_K_XL-MultilingualFix-GGUF
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización base Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Derivado abliterated base: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Patch GGUF de referencia: https://huggingface.co/tooltd/Qwen4-35B-A3B-Multilingual-Fix-LoRA-patch-all-gguf
- Repo de comparativa KoLangFix: https://github.com/jaymunsh/qwen4-35b-a3b-ko-langfix
- Referencia al modelo borrador DFlash2: `incoai/Qwen4-35B-A3B-DFlash2` (citado en la model card, sin URL directa disponible)
