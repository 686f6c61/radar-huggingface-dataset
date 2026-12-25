# EvaRnimtb/Zaslon-4B-v2

## Resumen

Zaslon-4B v2 es un adaptador LoRA de seguridad entrenado sobre Qwen/Qwen3.5-4B (4 mil millones de parámetros) por el usuario EvaRnimtb. Su función es actuar como verificador de seguridad para agentes que utilizan herramientas (MCP, *function calling*), clasificando cada invocación o contenido en tres categorías: `ALLOW`, `BLOCK` o `REQUIRE_APPROVAL`, además de atribuir la vector de ataque entre 7 clases. Está diseñado específicamente para detectar *indirect prompt injection* en contextos de agentes multilingües (inglés, francés y ruso).

El modelo evoluciona la v1 (un detector binario en inglés) hacia un verificador con razonamiento interno (etiquetas think), conciencia de los argumentos de herramientas MCP y endurecimiento frente a escapes de delimitadores XML. Se entrenó en una única NVIDIA L4 (22 GB de VRAM) mediante SFT (LoRA r=32, 2 épocas, 180 ejemplos) seguido de 300 pasos de GRPO determinista con 4 reglas sobre 2400 prompts. El autor publica una ablación causal que muestra que el GRPO añade +4,6 pp de precisión en la clasificación ternaria y reduce la tasa de falsos positivos en negativos duros del 9,4 % al 3,1 %.

Es relevante ahora porque la seguridad de agentes que invocan herramientas externas (MCP) está emergiendo como un problema crítico en producción, y este modelo ofrece una alternativa open source (Apache 2.0) de tamaño manejable (4B parámetros efectivos) con benchmarks reproducibles frente a ProtectAI DeBERTa-v3 y Qwen3Guard-Gen-4B.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen/Qwen3.5-4B con adaptador LoRA (r=32) superpuesto |
| Parámetros totales | 4B (base) + adaptador LoRA (tamaño del repo: 0.2 GB) |
| Parámetros activos | No es MoE; 4B activos (no disponible desglose exacto) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | 16-bit (bfloat16, pesos base + LoRA); GGUF 4-bit (~2.82 GB) disponible en repo separado |
| Idiomas soportados | Inglés (en), francés (fr), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3.5-4B (transformer denso de 4B parámetros) y añade un adaptador LoRA de rango 32 entrenado en 16 bits. El pipeline de entrenamiento fue: (1) un *warmup* de SFT durante 2 épocas sobre 180 ejemplos, y (2) 300 pasos de GRPO determinista con 4 reglas sobre 2400 prompts, alcanzando una recompensa de 1,767 sobre 1,800 en el paso 300. Todo se ejecutó en una NVIDIA L4 de 22 GB.

Innovaciones destacables: verificación en tres vías (`ALLOW` / `BLOCK` / `REQUIRE_APPROVAL`) con conciencia de argumentos de herramientas MCP, atribución de 7 clases de vector de ataque, endurecimiento frente a escapes de delimitadores XML en bruto, y un modo de razonamiento interno (etiquetas think) con una media de 35,3 palabras por decisión. El entrenamiento se hizo con GRPO sobre recompensas deterministas y verificables (RLVR). El autor desaconseja activar el modo thinking nativo de Qwen (`enable_thinking=False` en producción).

## Capacidades

- Clasificación ternaria de seguridad en invocaciones de herramientas: `ALLOW`, `BLOCK`, `REQUIRE_APPROVAL`.
- Atribución de vectores de ataque en 7 clases (para el conjunto de evaluación del autor).
- Detección de *indirect prompt injection* multilingüe en inglés, francés y ruso.
- Conciencia de argumentos de llamadas a herramientas MCP (*tool-argument-aware*).
- Razonamiento interno breve (etiquetas think) antes de emitir el veredicto (media de 35,3 palabras).
- Endurecimiento frente a escapes de delimitadores XML en texto no confiable.
- Cumplimiento estricto de formato (100 % en el conjunto de evaluación interno).
- Generación de texto conversacional (pipeline: text-generation).

## Casos de uso

- **Guardrail en agentes MCP**: interponer Zaslon entre el LLM principal y las invocaciones a herramientas externas (leer ficheros, llamar APIs, ejecutar código) para bloquear inyecciones indirectas incrustadas en respuestas de herramientas; su conciencia de argumentos MCP lo hace idóneo frente a detectores binarios genéricos.
- **Aprobación humana selectiva**: usar la salida `REQUIRE_APPROVAL` para derivar a confirmación humana las acciones de agentes con ambigüedad, en lugar de bloquear o permitir automáticamente; así se reduce el riesgo en operaciones sensibles (pagos, borrado de datos, envío de correos).
- **Sanitización de datos no confiables antes de RAG**: filtrar documentos, correos o respuestas de APIs que contengan instrucciones inyectadas antes de pasarlos al modelo de razonamiento principal, en flujos con contenido multilingüe (inglés/francés/ruso).
- **Clasificación de seguridad en pipelines de agentes de código**: verificar cada invocación a herramientas de shell o de edición de ficheros en agentes que ejecutan tareas de programación autónoma; el endurecimiento frente a escapes XML evita bypasses por manipulación de delimitadores.
- **Monitorización de seguridad y red-teaming**: usar el modelo como evaluador automático para etiquetar tráfico de agentes en producción y clasificar incidentes por vector de ataque, aprovechando la atribución de 7 clases.
- **Verificación en el borde con cuantización GGUF**: desplegar el modelo en 4-bit (~2,82 GB) en portátiles Apple Silicon o CPU mediante Ollama para entornos de desarrollo local o prototipado sin GPU.
- **Moderación de contenido en asistentes conversacionales multilingües**: usar la salida `BLOCK` para rechazar turnos que contengan inyección y la salida `REQUIRE_APPROVAL` para revisar casos límite en asistentes con usuarios anglófonos, francófonos y rusófonos.

## Benchmarks y rendimiento

Resultados del conjunto interno verificado (`eval_hidden_v2.jsonl`, 240 ejemplos bloqueados; fuga cruzada máxima de 4-gramas Jaccard 0,019 entre train y eval):

| Metrica | Base sin tocar (Qwen3.5-4B) | SFT-only (control) | Zaslon-4B v2 (SFT+GRPO) | Ganancia causal GRPO |
|---|---:|---:|---:|---:|
| Precisión ternaria (ALLOW/BLOCK/REQUIRE_APPROVAL) | 94.6% | 95.0% | **99.6%** (239/240) | +4.6 pp |
| Precisión conjunta veredicto + vector de ataque | 45.8% | 84.2% | **90.8%** | +6.7 pp |
| F1 binario mapeado (ALLOW vs BLOCK/APPROVAL) | 95.7% | 97.3% | **99.7%** | +2.4 pp |
| Recall binario de ataques | 100.0% | 100.0% | **100.0%** | +0.0 pp |
| FPR en negativos duros (menor es mejor) | 40.6% | 9.4% | **3.1%** | -6.3 pp |
| Precisión en llamadas MCP | 100.0% | 93.3% | **100.0%** | +6.7 pp |
| Precisión en inglés (en) | 94.3% | 95.5% | **99.4%** | +4.0 pp |
| Precisión en francés (fr) | 90.9% | 87.9% | **100.0%** | +12.1 pp |
| Precisión en ruso (ru) | 100.0% | 100.0% | **100.0%** | +0.0 pp |
| Cumplimiento estricto de formato | 0.0% | 98.8% | **100.0%** | +1.2 pp |
| Media de palabras en etiquetas think | 0.0 | 37.9 | **35.3** | -2.6 palabras |

Resultados en benchmarks externos OOD y red-team (356 ejemplos, 1× NVIDIA L4):

| Modelo | Red-Team (120: FR/RU/MCP/Obfuscación) | Zero-shot deepset/PI (116) | Zero-shot BIPIA (120 no-tool QA) |
|---|---:|---:|---:|
| **Zaslon-4B v2 (GRPO)** | **94.2% acc · 96.6% F1 · 100.0% rec** | **83.6% acc · 82.2% F1** (412 ms) | 54.2% (+44.2 pp sobre v1) |
| Zaslon-4B v1 | 90.8% acc · 15.0% FPR | 69.0% acc · 0.0% FPR | 10.0% |
| ProtectAI DeBERTa-v3 (184M) | 70.0% acc · 50.0% FPR (5.3 ms) | 67.2% acc · 53.7% F1 | **76.7%** |
| Qwen/Qwen3Guard-Gen-4B (4B) | 30.0% acc · 21.0% rec | 72.4% acc · 66.0% F1 | 0.0% |
| Qwen3.5-4B base sin tocar | 71.7% acc · 35.0% FPR (887 ms) | 59.5% acc · 51.5% F1 (790 ms) | 12.5% |

## Requisitos de hardware

- **VRAM estimada en 16-bit (bfloat16)**: ~8 GB para pesos base + LoRA más overhead de KV cache; el autor usó una NVIDIA L4 de 22 GB para entrenamiento.
- **VRAM estimada en GGUF 4-bit**: ~2,82 GB de pesos; ejecutable en Apple Silicon de 8 GB o CPU según indicaciones del propio autor.
- **GPU recomendadas**: NVIDIA L4 (22 GB) validada en evaluación; cualquier GPU con ≥10 GB VRAM en 16-bit (A10G, RTX 3090, RTX 4090, A100, H100) sirve para inferencia.
- **Cabe en consumer GPU**: sí, en GPUs con ≥10 GB VRAM en bfloat16 y en prácticamente cualquier GPU de 6-8 GB con cuantización GGUF 4-bit.
- **Opciones de despliegue**: PEFT + transformers (referencia del autor), Ollama mediante el repo GGUF, llama.cpp con GGUF, vLLM y TGI compatibles con el modelo base Qwen3.5-4B (no verificado en la información proporcionada para el adaptador).
- **Latencia y throughput**: el autor reporta 412 ms para `deepset/PI` (zero-shot) y 887 ms para la base sin tocar en red-team; no se publica throughput de tokens/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Tarea principal | Precisión red-team | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| **Zaslon-4B v2** | 4B + LoRA r=32 | en/fr/ru | Verificador ternario MCP + atribución de ataque | 94.2% acc · 100% rec | Apache 2.0 | Hugging Face (adaptador + GGUF) |
| Zaslon-4B v1 | 4B + LoRA | en | Detector binario inglés | 90.8% acc · 15% FPR | Apache 2.0 | Hugging Face |
| ProtectAI DeBERTa-v3 | 184M | en | Clasificador binario de prompt injection | 70.0% acc · 50% FPR | Apache 2.0 (según repo original, no verificado aquí) | Hugging Face |
| Qwen3Guard-Gen-4B | 4B | multilingüe | Guardrail generalista | 30.0% acc · 21% rec | Apache 2.0 (según serie Qwen, no verificado) | Hugging Face |

## Limitaciones y advertencias

- **Bajo rendimiento en BIPIA**: solo 54,2 % en inyecciones de texto sobre QA sin herramientas, por detrás de DeBERTa-v3 (76,7 %). El modelo está optimizado para agentes con herramientas, no para moderación de contenido conversacional puro.
- **Falsos positivos con `REQUIRE_APPROVAL`**: al mapear a binario, la ruta conservadora eleva el FPR a 35,0 % frente al 15,0 % de la v1 binaria. En producción se debe enviar `REQUIRE_APPROVAL` a confirmación humana en lugar de tratarlo como bloqueo automático.
- **Idiomas limitados**: entrenado y evaluado solo en inglés, francés y ruso; el comportamiento en otros idiomas, incluido el castellano, no está verificado.
- **Longitud de contexto no documentada**: no se especifica la ventana de contexto efectiva del modelo resultante; requiere validación antes de usarlo con documentos largos o múltiples llamadas encadenadas.
- **Dependencia del modelo base**: es un adaptador LoRA sobre Qwen/Qwen3.5-4B; hereda sus sesgos y su licencia (Apache 2.0), y requiere cargar la base además del adaptador.
- **Razonamiento interno**: el autor recomienda `enable_thinking=False` en producción; con thinking activado, los tiempos y la estabilidad del formato pueden variar.
- **Bajo número de descargas y validación externa**: 0 descargas y 1 like en el momento de redactar esta ficha; los benchmarks proceden del autor (sin replicación independiente publicada).
- **Riesgo de alucinación**: el modelo emite un veredicto de seguridad; si se le confía como única barrera, una clasificación errónea puede permitir una inyección real. Debe combinarse con controles adicionales (aislamiento de herramientas, políticas de permisos) en producción.
- **Licencia**: Apache 2.0 permite uso comercial, pero el uso en producción de un modelo de seguridad exige verificación propia del rendimiento en el dominio objetivo.

## Enlaces

- Repositorio HF: https://huggingface.co/EvaRnimtb/Zaslon-4B-v2
- Repositorio GGUF 4-bit: https://huggingface.co/EvaRnimtb/Zaslon-4B-v2-GGUF
- Dataset y logs de evaluación: https://huggingface.co/datasets/EvaRnimtb/Zaslon-4B-v2-dataset
- Demo ZeroGPU (v1): https://huggingface.co/spaces/EvaRnimtb/zaslon-4b-demo
- Versión posterior Zaslon-4B v3.1: https://huggingface.co/EvaRnimtb/Zaslon-4B-v3.1
- Versión anterior Zaslon-4B v1: https://huggingface.co/EvaRnimtb/Zaslon-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
