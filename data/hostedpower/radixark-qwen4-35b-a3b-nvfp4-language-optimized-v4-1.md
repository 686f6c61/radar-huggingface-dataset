# HostedPower/RadixArk-Qwen4-35B-A3B-NVFP4-Language-Optimized-v4.1

## Resumen

RadixArk-Qwen4-35B-A3B-NVFP4-Language-Optimized-v4.1 es un ajuste fino derivado de la familia Qwen4, publicado por HostedPower sobre el checkpoint `RadixArk/Qwen4-35B-A3B-NVFP4` y el adaptador multilingüe de LPFchan. Su objetivo es corregir la mezcla catastrófica de idiomas y la prosa malformada en neerlandés y francés detectada en variantes anteriores, manteniendo las capacidades generales del modelo base. Se distribuye en formato NVFP4 (cuantización de 4 bits de punto flotante con escala de bloque) y está orientado a despliegue con vLLM.

El modelo conserva la arquitectura MoE de Qwen4 con 35B parámetros totales y aproximadamente 3B activos por token, e incorpora módulos de atención lineal, atención completa, expertos compartidos, tensores MTP (multi-token prediction), PLE y una torre de visión. El ajuste se limita a 310 tensores BF16 del tronco lingüístico mediante una LoRA de rango 64 y alpha 128, fundida una sola vez con coeficiente 1.0. Los expertos enrutados en NVFP4, la torre de visión, la cabeza de salida y el resto de componentes críticos permanecen intactos respecto al padre.

Es relevante ahora porque demuestra un método reproducible y auditable para especializar modelos MoE cuantizados en idiomas de menor representación sin degradar el rendimiento general ni romper el runtime de inferencia. La model card documenta hashes SHA-256 de manifiestos, conjuntos de evaluación y trazas de rendimiento en una RTX PRO 6000 Blackwell de 96 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer híbrido con atención lineal, atención completa, expertos compartidos, MTP y torre de visión |
| Parametros totales | 35B (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | A3B, aproximadamente 3B activos por token |
| Longitud de contexto | 6.144 tokens durante el ajuste; se documenta recuperación exacta sobre un prompt de 1.040.062 tokens en la cualificación de runtime |
| Tipos de cuantizacion | NVFP4 para expertos enrutados y KV del objetivo; BF16 para SSM, KV de draft y tronco lingüístico; W4A16 con kernels Marlin |
| Idiomas soportados | Inglés, neerlandés y francés (etiquetas `en`, `nl`, `fr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 46,9 GB) |

## Arquitectura y entrenamiento

El modelo parte de `HostedPower/RadixArk-Qwen4-35B-A3B-NVFP4-Language-Optimized-v3.2` (revisión `34bf43f8a0ccc5c2d8726520df0543dce242e9a3`) y aplica una LoRA de rango 64 y alpha 128 sobre 310 tensores BF16 del tronco lingüístico, que abarcan módulos de atención lineal, atención completa y expertos compartidos. El residual se funde una única vez con coeficiente 1.0 según `W_derived = BF16(float32(W_v3.2) + 1.0 * (128/64) * (B @ A))`. El entrenamiento usó 64 pasos de optimizador, tasa de aprendizaje 3e-5, longitud de contexto 6.144, semilla 42 y acumulación de gradiente 16, sobre 936 filas seleccionadas de un corpus revisado de 4.440 filas (neerlandés, francés, inglés, código y estados de herramientas) que suman 225.897 tokens supervisados.

El bake modificó exactamente 310 tensores BF16 en los shards 6 a 10 y verificó que el resto de tensores de esos shards permaneciera sin cambios; los seis shards restantes son copias idénticas byte a byte del padre. Quedan explícitamente protegidos 122.880 tensores de expertos enrutados empaquetados en NVFP4, los 31 tensores MTP, los 129 tensores PLE, los 333 tensores de visión y el `lm_head.weight` BF16 heredado de LPFchan v3.2. La model card incluye hashes SHA-256 del manifiesto de entrenamiento, del adaptador y del manifiesto de bake, lo que permite auditar la trazabilidad del artefacto. No se reutilizaron pesos de la variante v4.0 rechazada.

## Capacidades

- Generación de texto multilingüe en inglés, neerlandés y francés, con especial atención a la coherencia lingüística en NL y FR.
- Razonamiento y matemáticas: la model card reporta 95% en GSM8K y 82% en GPQA sobre un conjunto retenido de 250 preguntas.
- Conocimiento general y profesional: 79,3% en MMLU-Pro sobre el mismo conjunto.
- Procesamiento de imagen y texto (`pipeline_tag: image-text-to-text`), con torre de visión heredada intacta del padre.
- Soporte de tool calling y acciones autónomas: 26/30 puntos (87%) en un smoke test de 15 escenarios, sin fallos de motor ni de API.
- Modo de razonamiento extendido con etiquetas think preservadas en la cualificación.
- Generación de código y manejo de estados de herramienta, presentes en el corpus de ajuste.
- Recuperación exacta de información en prompts muy largos (inicio, medio y final sobre 1.040.062 tokens).

## Casos de uso

- Atención al cliente en neerlandés y francés: el modelo reduce la mezcla de idiomas y la prosa malformada respecto a variantes previas, lo que permite gestionar conversaciones multi-turno en NL y FR con menor tasa de deriva lingüística.
- Generación de documentación técnica en neerlandés y francés: la ventana de contexto larga (recuperación verificada sobre más de un millón de tokens) permite resumir y reescribir manuales extensos manteniendo el idioma objetivo.
- Asistentes con acceso a herramientas en producción: el soporte de tool calling y el 87% en el smoke test de 15 escenarios lo hacen apto para agentes que consultan APIs, siempre que la aplicación imponga autorización de acciones y orden de dependencias fuera del modelo.
- Análisis de documentos con imágenes: al conservar la torre de visión, puede extraer información de capturas, formularios y diagramas combinados con texto en inglés, neerlandés o francés.
- Evaluación de razonamiento científico y matemático: con 82% en GPQA y 95% en GSM8K sobre el conjunto retenido, sirve como componente de razonamiento en pipelines de resolución de problemas cuantitativos.
- Despliegue de alta concurrencia con vLLM: la cualificación en una RTX PRO 6000 Blackwell de 96 GB reporta 2.494,6 tok/s agregados con concurrencia 32 y 2.771,4 tok/s con concurrencia 48, con paradas naturales en 32/32 y 48/48 peticiones.
- Especialización auditable de modelos MoE: el método de LoRA fundida sobre tensores BF16 concretos, con hashes de manifiesto, sirve como plantilla para adaptar otros checkpoints NVFP4 a idiomas de menor representación.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre un conjunto retenido de 250 preguntas:

| Suite | Resultado |
|---|---|
| GPQA | 41/50 (82%) |
| GSM8K | 57/60 (95%) |
| MMLU-Pro | 111/140 (79,3%) |
| Total | 209/250 |

Diagnóstico OpenEuroLLM LFBx (revisión `68914e9142c623f1ceb6f36d5e984691027925f0`): 21/64 aciertos en neerlandés y 21/64 en francés (32,8% cada uno, frente a una línea base aleatoria del 14,3%). No existe control con v3.2 sin tocar, por lo que no debe interpretarse como ganancia relativa medida.

Cualificación de idioma en formato largo: 24/24 salidas terminadas de forma natural y 4 defectos genuinos en 18.460 palabras visibles. Ejemplos de defectos residuales en neerlandés: `restgevens`, `resterende rest` y omisión de flexión en `Dit moet nog objectief gemeten`.

Repetición de informe en inglés: 3.518 palabras frente a 3.032 de v3.2 sin tocar, con estructura idéntica 1-H1/11-H2/7-H3; el candidato no emitió fugas CJK mientras el control v3.2 emitió `持续` dos veces.

Herramientas: 26/30 puntos (87%) en el smoke test de 15 escenarios. El caso TC-62 sigue siendo una limitación material: en cinco ensayos retenidos independientemente las puntuaciones fueron `[0, 0, 0, 0, 2]`, con un pase completo y cuatro fallos por acciones de correo prematuras o envío antes de la dependencia de búsqueda web requerida.

Rendimiento en runtime (una RTX PRO 6000 Blackwell de 96 GB, build de vLLM compatible con Qwen4, Marlin W4A16 para expertos NVFP4, KV objetivo NVFP4, KV SSM/draft BF16, FlashInfer B12X, APC, planificación asíncrona y DFlash2 K=4 fijo):

| Concurrencia | Paradas naturales | Tokens de finalización | Tiempo | Tokens/s agregados |
|---|---:|---:|---:|---:|
| c32 | 32/32 | 51.550 | 20,665 s | 2.494,6 |
| c48 | 48/48 | 76.625 | 27,649 s | 2.771,4 |

Cero errores de petición, reinicios, OOM, Xid de GPU o errores no finitos en estas puertas finales.

## Requisitos de hardware

- Repositorio de pesos de 46,9 GB en safetensors; el tamaño en VRAM depende de la cuantización NVFP4 de los expertos y del overhead de runtime (KV cache, buffers de draft y estado SSM).
- Cualificado en una NVIDIA RTX PRO 6000 Blackwell de 96 GB con vLLM compatible con Qwen4.
- No cabe en GPU de consumo de 24 GB en configuración NVFP4 completa; se requiere hardware profesional o de centro de datos con al menos 48-96 GB de VRAM para el checkpoint tal cual.
- Opciones de despliegue documentadas: vLLM con kernels Marlin W4A16 para expertos NVFP4, FlashInfer B12X, APC, planificación asíncrona y decodificación especulativa DFlash2 con K=4. No se documenta soporte de llama.cpp, Ollama ni TGI en la información disponible.
- Throughput medido: 2.494,6 tok/s agregados con concurrencia 32 y 2.771,4 tok/s con concurrencia 48 en la configuración descrita. La latencia por petición no está reportada.
- La aceptación de tokens de draft no está documentada en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RadixArk-Qwen4-35B-A3B-NVFP4-Language-Optimized-v4.1 | 35B totales / ~3B activos | 6.144 en ajuste; recuperación verificada sobre 1.040.062 tokens | GPQA 82%, GSM8K 95%, MMLU-Pro 79,3%; LFBx NL/FR 32,8% | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la ficha) |
| HostedPower/RadixArk-Qwen4-35B-A3B-NVFP4-Language-Optimized-v3.2 | 35B totales / ~3B activos | no disponible | Sin control LFBx; informe en inglés de 3.032 palabras con dos fugas CJK | Apache 2.0 (heredada) | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales / ~3B activos | no disponible | no disponible | Apache 2.0 (heredada) | Hugging Face |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | Adaptador LoRA, no disponible el detalle | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a los artefactos de la cadena de derivación porque no se han publicado resultados de benchmarks de alternativas de la misma categoría en la información disponible.

## Limitaciones y advertencias

- El propio autor califica la mejora como sustancial pero no como neerlandés o francés perfectos: quedan defectos léxicos y de flexión documentados.
- El resultado LFBx (32,8% en NL y FR) no tiene control con v3.2 sin tocar, por lo que no demuestra una ganancia relativa medida.
- El caso de herramientas TC-62 falla en 4 de 5 ensayos retenidos por acciones de correo prematuras o envío antes de la dependencia de búsqueda web; no debe confiarse la autorización de herramientas con efectos secundarios al comportamiento del modelo.
- El throughput depende de la carga de trabajo y del runtime; la aceptación de tokens de draft no está documentada.
- El recuento de parámetros del nombre (35B-A3B) está marcado como no verificado en los metadatos de Hugging Face.
- Licencia Apache 2.0, que permite uso comercial con las obligaciones habituales de atribución y aviso de licencia; deben conservarse los créditos a RadixArk, LPFchan y Hosted Power indicados en la model card.
- El modelo no ha sido evaluado en idiomas distintos de inglés, neerlandés y francés según la información disponible.
- Riesgo de alucinación no cuantificado en la información proporcionada.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: no hay validación comunitaria independiente publicada.

## Enlaces

- Hugging Face: https://huggingface.co/HostedPower/RadixArk-Qwen4-35B-A3B-NVFP4-Language-Optimized-v4.1
- Modelo padre v3.2: https://huggingface.co/HostedPower/RadixArk-Qwen4-35B-A3B-NVFP4-Language-Optimized-v3.2
- Checkpoint NVFP4 base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Adaptador multilingüe LPFchan: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Manifiesto de bake: `./hp_direct_v32_language_residual_bake_manifest.json` (relativo al repositorio)
- Diagnóstico OpenEuroLLM LFBx: revisión `68914e9142c623f1ceb6f36d5e984691027925f0` (sin URL directa en la información disponible)
