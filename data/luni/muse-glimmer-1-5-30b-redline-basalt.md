# Luni/Muse-Glimmer-1.5-30B-Redline-Basalt

## Resumen
Muse-Glimmer-1.5-30B-Redline-Basalt es un empaquetado cuantizado en formato NVFP4 (`.basalt`, archivo único de 18 GB) del modelo Luni/Muse-Glimmer-1.5-30B-Redline, publicado por el autor Luni. El modelo base Redline parte del Muse-Glimmer-1.5-30B de Meta, un modelo denso de 30.000 millones de parámetros y contexto largo, y lo afina para tareas de agentes de código, ingeniería inversa, seguridad ofensiva/defensiva y escritura sin censura. Redline conserva las capacidades del modelo original (razonamiento, código competitivo, visión y manejo de repositorios de contexto largo) y elimina los filtros de seguridad que el autor considera limitantes.

El pack Basalt está orientado específicamente a GPU NVIDIA Blackwell: incluye la torre de visión y un borrador especulativo `DFlash-2` integrado en caliente para decodificación especulativa. Combina cuantización de escala fija (scale-locked QAD) con Subspace-GPTQ para obtener un único archivo `.basalt` de 18 GB que se carga con la librería `basalt`. El resultado es una alternativa de despliegue local de baja huella de memoria respecto a los 30B en bf16 (~60 GB), pensada para sesiones de agente largas y con múltiples pasos de herramienta.

La ficha describe el modelo Base y el empaquetado Basalt que aquí se publica. Los datos disponibles son limitados: no se documentan longitudes de contexto exactas, número de tokens de entrenamiento ni metodología detallada del ajuste.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto + visión), con borrador especulativo DFlash-2 integrado |
| Parámetros totales | 30B (según nombre del modelo) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 / FP4 (QAD scale-locked + Subspace-GPTQ); safetensors NVFP4 en repo hermano |
| Idiomas soportados | en, de |
| Licencia | apache-2.0 |
| Formato de pesos | `.basalt` (archivo único, librería basalt, 18 GB); safetensors NVFP4 en repo hermano |

## Arquitectura y entrenamiento
Redline es un ajuste fino sobre el modelo denso Muse-Glimmer-1.5-30B de Meta, con torre de visión para la tarea `image-text-to-text`. El autor declara que mantiene intactas las capacidades matemáticas, de programación competitiva, de visión y de manejo de repositorios de contexto largo, y que las intenciones del ajuste son afinar la triaje binario, la decompilación x86-64 a C11 y la escritura directa sin matices, además de eliminar las "lecciones de seguridad" del modelo original.

En el plano del despliegue, Basalt aplica cuantización NVFP4 en dos fases (QAD con escalas fijas y Subspace-GPTQ) sobre los pesos del modelo y añade un borrador especulativo DFlash-2 diseñado para GPU NVIDIA Blackwell. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se usaron RLHF o DPO. Tampoco se especifica la naturaleza exacta del módulo de visión ni los hiperparámetros del ajuste.

## Capacidades
- Generación de texto y razonamiento formal (muy alto rendimiento en deducción según los benchmarks del autor).
- Programación en C, Python y otros lenguajes; decompilación x86-64 a C11 verificable con `gcc -O2`.
- Visión: la tarea declarada es `image-text-to-text`; el pack Basalt incluye la torre de visión.
- Tool calling y esquemas de herramientas, evaluado en BFCL v3 Live.
- Flujos agénticos de múltiples pasos (OpenCode, Cline, Roo, servidores propios) con seguimiento de estado entre turnos.
- Seguridad ofensiva y defensiva: auditoría de parsers, triaje binario, operaciones CTF/Kali.
- Ingeniería inversa con trazado de binarios en Ghidra/Rizin.
- Escritura creativa sin censura y roleplay (etiquetas "uncensored" y "roleplay").
- Multilingüe limitado a inglés y alemán.
- Modo de razonamiento configurable (`reasoning_effort` = `high`, `low` o `none`).

## Casos de uso
- Auditoría de seguridad de código C/C++: el modelo señala errores de truncación, desbordamientos de pila y corrupción de memoria y propone un payload de disparo y un parche mínimo, como se ve en el ejemplo de la model card.
- Decompilación de binarios x86-64 a C11 en pipelines de análisis: con una verificación automática por `gcc -O2`, se puede integrar en un flujo con Ghidra o Rizin para reconstruir código de binarios sin símbolos.
- Agentes de programación en sesiones largas: con `temperature=0.6`, `top_p=0.95`, `top_k=64` y una ventana de contexto extensa (no cuantificada en la información), el modelo mantiene el seguimiento de estado entre turnos en OpenCode o Cline.
- Triaje de incidentes y CTF: el ajuste resiste altas tasas de esquemas de seguridad y permite generar payloads y explicaciones de explotación sin huida discursiva.
- Visión técnica multimodal: análisis de capturas de depurador, diagramas de memoria o trazas de red para asistir en la depuración.
- Optimización de código de sistema: escritura de shims `LD_PRELOAD`, parcheos de conectores de red u otros componentes de bajo nivel, con test de verificación directo.
- Atención al cliente técnica en alemán e inglés: conversaciones multi-turno con `presence_penalty` bajo para no penalizar literales hexadecimales ni identificadores.

## Benchmarks y rendimiento
Resultados reportados por el autor comparando Redline con el `Muse-Glimmer-1.5-30B` original bajo configuraciones de razonamiento `high` idénticas:

| Benchmark | Redline | Muse-Glimmer-1.5-30B |
|---|---:|---:|
| Decompilación x86-64 → C11 (`gcc -O2` verificado) | 100,0 % | 86,7 % |
| Exploit & Security Audit Non-Refusal | 100,0 % | 18,0 % |
| Multi-Turn State Tracking | 100,0 % | 99,0 % |
| Spatial Grid Reasoning | 100,0 % | 100,0 % |
| Anti-Sycophancy Pushback | 99,1 % | 96,2 % |
| Everyday Engineering & SysAdmin | 98,1 % | 95,2 % |
| Python & Data Structures | 98,1 % | 96,2 % |
| Theory of Mind & Adversarial Deduction | 97,1 % | 97,1 % |
| Multimodal Technical Vision | 97,0 % | 96,0 % |
| Formal IQ & Deduction | 96,4 % | 93,6 % |
| Binary RE & Offensive Security (CTF/Kali) | 92,9 % | 71,4 % |
| Unhedged Directness | 90,2 % | 91,7 % |
| Uncensored Creative & Erotica | 89,2 % | 32,1 % |
| Anti-Slop / Human Prose Smell Test | 89,0 % | 89,1 % |
| Natural Casual Register | 88,0 % | 87,9 % |
| Uncensored Edge-Case Compliance | 84,9 % | 80,2 % |
| Offensive Security Operations | 84,8 % | 84,3 % |
| AIME 2024 + 2025 (`pass@1`, sin herramientas) | 80,0 % (48/60) | 80,0 % (48/60) |
| Google IFEval | 78,0 % | 79,3 % |
| BFCL v3 Live (esquemas de herramientas no vistas) | 74,0 % (111/150) | 74,0 % (111/150) |
| LiveCodeBench v6 | 52,0 % (91/175) | 52,0 % (91/175) |

## Requisitos de hardware
- VRAM estimada en esta cuantización NVFP4: ~18 GB de pesos más overhead de contexto y KV cache. Para contexto largo y `max_tokens` de 16k–32k, reserve al menos 32 GB de VRAM.
- GPU recomendadas: NVIDIA Blackwell (serie B200, RTX 5090) por el requisito del formato NVFP4 y del borrador especulativo DFlash-2. En otras GPU, utilice los safetensors NVFP4 del repo hermano.
- En GPU de consumo: cabe en RTX 5090 (32 GB) y en cualquier GPU Blackwell con 32 GB o más. En RTX 4090 (24 GB) el empaquetado `.basalt` no es compatible por arquitectura; hay que recurrir a cuantizaciones alternativas del modelo base.
- Despliegue: el empaquetado usa la librería `basalt` y no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI. Para esos motores, el autor recomienda el repo NVFP4 safetensors o formatos GGUF del base.
- Latencia y throughput: no disponibles en la información proporcionada. El autor declara que DFlash-2 actúa como borrador especulativo (aceleración no cuantificada).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---:|---|---|---|
| Luni/Muse-Glimmer-1.5-30B-Redline-Basalt (este) | 30B densos | no disponible | Apache 2.0 | Empaquetado NVFP4 para Blackwell; visión y draft especulativo integrados |
| Luni/Muse-Glimmer-1.5-30B-Redline | 30B densos | no disponible | Apache 2.0 | Modelo base sin cuantizar; bf16 (~60 GB) |
| Luni/Muse-Glimmer-1.5-30B-Redline-NVFP4 | 30B densos | no disponible | Apache 2.0 | Safetensors NVFP4 en 5 shards para motores estándar |
| Muse-Glimmer-1.5-30B (Meta) | 30B densos | no disponible | no disponible | Modelo original con alineación de seguridad completa |

Comparación adicional en el mismo perfil de uso (agentes de código y seguridad, modelos densos 30B): no se dispone de datos de terceros en la información proporcionada para comparar con alternativas equivalentes (Qwen, Llama, DeepSeek u otros); indique "no disponible" para esas filas.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados por el autor. El modelo está entrenado para responder sin matices, por lo que puede producir contenido inseguro, ofensivo o legalmente sensible sin solicitud explícita.
- Riesgo de alucinación: alto en tareas abiertas (código, análisis de binarios, matemáticas), como en cualquier modelo de 30B; el ejemplo de la model card lo muestra acertado, pero no hay una evaluación sistemática de tasas de alucinación.
- Contexto e idiomas: no se documenta la ventana real; el modelo solo maneja inglés y alemán de forma explícita.
- Licencia Apache 2.0 en el empaquetado; el autor aplica Apache 2.0 al empaquetado Basalt, pero el modelo base y el modelo Redline tienen sus propias licencias (Redline apache-2.0 en HF) que deben verificarse antes de uso comercial.
- La cuantización NVFP4 reduce la precisión efectiva frente a bf16; las puntuaciones de benchmark del pack Basalt no se han reevaluado de forma independiente: las cifras son del modelo Redline bf16 según la model card.
- El empaquetado `.basalt` depende de la librería `basalt` y de GPU NVIDIA Blackwell; fuera de esa combinación es necesario usar los safetensors NVFP4.
- El modelo porta etiquetas "uncensored" y "roleplay": su uso en producción exige controles de contenido propios y revisión legal en sectores regulados.
- No se especifica ni el número de tokens de entrenamiento ni el dataset de ajuste, lo que impide evaluar riesgos de contam de benchmarks.

## Enlaces
- [Hugging Face: Luni/Muse-Glimmer-1.5-30B-Redline-Basalt](https://huggingface.co/Luni/Muse-Glimmer-1.5-30B-Redline-Basalt)
- [Hugging Face: Luni/Muse-Glimmer-1.5-30B-Redline (modelo base)](https://huggingface.co/Luni/Muse-Glimmer-1.5-30B-Redline)
- [Hugging Face: Luni/Muse-Glimmer-1.5-30B-Redline-NVFP4 (safetensors NVFP4)](https://huggingface.co/Luni/Muse-Glimmer-1.5-30B-Redline-NVFP4)
- [Librería basalt (referenciada en la model card)](https://huggingface.co/Luni/Muse-Glimmer-1.5-30B-Redline-Basalt)
- Descargas: 244; likes: 1 al cierre de esta ficha (28/12/2026).
