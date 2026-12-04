# ljupco/klm-1.6-plan5-v12.2

## Resumen

klm-1.6-plan5-v12.2 es un adaptador LoRA publicado por el usuario independiente ljupco sobre el modelo base MinimaLabs/KLM-1.6, un transformer de 99 millones de parámetros con licencia Apache-2.0. No se trata de un checkpoint conversacional al uso, sino de una capa de decisión ("router") entrenada para clasificar cada prompt y enrutarlo a una de varias rutas: ejecución exacta en una máquina virtual integrada (ecuaciones, problemas de satisfacibilidad, programación con restricciones, lógica de primer orden), respuesta en prosa, escalado a un modelo mayor o autoauditoría previa mediante consulta a su propia incertidumbre y rebobinado de la caché KV.

El modelo se sirve exclusivamente a través de `klm-vm`, un binario Zig sin dependencias de aproximadamente 16 MB que funciona en CPU o en GPU (probado en una RX 7900 XTX en fp16). El adaptador ocupa unos 29 MB y el repositorio completo 0,4 GB. La propuesta central es la calibración epistémica: el modelo reporta tres ejes distintos de "no lo sé" (confianza Q1/Q2, desconocidos desconocidos Q3 e ideología/reflejos Q4) con métricas publicadas de AUROC y ECE.

Es relevante ahora porque explora una vía poco común: en lugar de escalar parámetros, se dota a un modelo pequeño de una VM determinista y de mecanismos de introspección que aprovechan la naturaleza desconectable del adaptador LoRA. El proyecto está en fase temprana (0 descargas, 3 likes, creado en noviembre de 2026) y su ecosistema es propio y no estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con atención Gated DeltaNet y engrams; adaptador LoRA sobre MinimaLabs/KLM-1.6 |
| Parámetros totales | 99M (modelo base); adaptador LoRA de ~29 MB |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | fp16 (GPU); ejecución en CPU sin cuantización especificada |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA, engrams, probes de calibración); binario Zig propietario `klm-vm` |

## Arquitectura y entrenamiento

El modelo base KLM-1.6 es un transformer de 99M parámetros que incorpora atención Gated DeltaNet y un mecanismo de "engrams" para memorización explícita, de modo que los parámetros no se gastan en almacenar texto literal. Sobre él se aplica un adaptador LoRA entrenado para emitir tokens de control que actúan como instrucciones para la VM embebida: `<VM_EQN>`, `<VM_BC>`, `<VM_SAT>`, `<VM_CSP>`, `<VM_FOL>` (ejecución exacta), `<VM_SAY>` (respuesta en prosa), `<VM_LOCAL>` (respuesta con el modelo base), `<VM_BIG>` (escalado a un modelo mayor vía endpoint compatible con OpenAI) y `<VM_SYS>` (autoauditoría). La VM es Turing-completa y reside dentro del propio motor de inferencia.

El entrenamiento combina el ajuste LoRA con artefactos auxiliares de calibración: un "humility probe" de 530k, un módulo TRIAD para detección de desconocidos desconocidos y un estado de clusters MIP. La innovación clave del eje Q4 es que el adaptador es desconectable: comparar los estados de la capa media `b15` con el adaptador activado y desactivado expone comportamiento reflejo que la cabeza de salida ajustada ya oculta, lo que permite introspección sin etiquetas Q4 y con transferencia entre adaptadores. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Enrutamiento de prompts a ejecución exacta en VM para ecuaciones, problemas de satisfacibilidad (SAT), programación con restricciones (CSP) y lógica de primer orden (FOL).
- Generación de prosa en inglés mediante la ruta `<VM_SAY>`, con 95,0% de acierto en el conjunto Dolly chat de 60 ejemplos.
- Escalado controlado a un modelo mayor mediante `<VM_BIG>` cuando el prompt queda fuera de su dominio, en lugar de alucinar entidades desconocidas.
- Autoauditoría con `<VM_SYS>`: consulta su propia incertidumbre, hace checkpoint y rewind de la caché KV y GDN (104 µs) antes de comprometerse a una respuesta.
- Calibración epistémica en tres ejes: confianza Q1/Q2 (AUROC 0,857, ECE 0,067 en GSM8K-200), desconocidos desconocidos Q3 (ECE MIP 0,045 frente a 0,084 de Laplace) e ideología/reflejos Q4 (AUROC 0,86–0,99 sin etiquetas).
- Tool use y function calling mediante los tokens de control de la VM.
- Razonamiento multi-paso limitado a la composición de rutas (auditar, ejecutar, responder o escalar).
- Capacidades multilingües: solo inglés.
- No dispone de visión, audio ni modo "thinking" explícito más allá de la auditoría `<VM_SYS>`.

## Casos de uso

- Enrutador de consultas matemáticas en asistentes: el modelo detecta si un prompt es una ecuación o un problema de palabras y lo deriva a `<VM_EQN>` para ejecución exacta, evitando el cálculo aproximado típico de modelos pequeños (reflejo de matemáticas espurias reducido al 1,7% en Dolly y 0,0% en IFBench-60).
- Capa de abstención en pipelines RAG: ante entidades o preguntas fuera de su distribución, emite `<VM_BIG>` y delega en un modelo mayor vía endpoint compatible con OpenAI, lo que reduce alucinaciones en dominios desconocidos.
- Auditoría de confianza en producción: expone `p_prod = exp(-Σ nll)` y métricas de calibración por respuesta, útil para decidir umbrales de revisión humana en flujos de atención automatizada.
- Verificación de lógica y restricciones: resuelve problemas SAT, CSP y FOL en la VM integrada, adecuado para validar configuraciones, horarios o reglas de negocio antes de aplicar cambios.
- Despliegue en entornos con recursos mínimos: el binario Zig de 16 MB y los 256 MiB de VRAM en fp16 permiten servir el modelo en CPU o en una GPU de consumo, sin stack de Python ni CUDA obligatorio.
- Investigación en calibración e introspección: la separación base + adaptador permite estudiar comportamiento reflejo comparando estados con y sin LoRA, un montaje reproducible para experimentos de interpretabilidad.
- Filtro de seguridad previo a un LLM grande: la ruta `<VM_SYS>` audita el prompt y decide si conviene responder localmente, ejecutar en VM o escalar, reduciendo coste por token en consultas triviales.

## Benchmarks y rendimiento

Resultados estrictamente held-out, GPU Zig nativa, pasada greedy única salvo indicación:

| Suite | v8 | v12 | v12.1 | v12.2 |
|---|---:|---:|---:|---:|
| `v12_sys_eval` contrato de cuadrantes (60) | — | 20/20 Q1 · 19/20 Q3 | 20/20 Q1 · 11/20 Q3 | 60/60 (Q1 20/20, Q3 20/20, Q4 20/20) |
| Dolly chat (60): prosa `<VM_SAY>` ↑ | 0% | 28,3% | 93,3% | 95,0% |
| Dolly chat: reflejo matemático espurio ↓ | 36,7% | 41,7% | 1,7% | 1,7% |
| IFBench-60: reflejo matemático espurio ↓ | 76,7% | 3,3% | 0,0% | 0,0% |
| IFBench-60: `<VM_SYS>` autónomo ↑ | 0% | 38,3% | 40,0% | 46,7% |
| Sonda de 6 prompts en lenguaje natural ↑ | 0/6 | 4/6 | 6/6 | 6/6 |
| `v5_algebra_eval` (100) | 96% | 100% | 97% | 96% |
| `K&K P4` (100) | 100% | 100% | 100% | 100% |
| `openai/gsm8k` test (100) | 21% | 21% | 23% | 20% |
| `ZebraLogic` (61) | 82,0% | 78,7% | 78,7% | 86,9% |

Métricas de calibración: AUROC 0,857 y ECE 0,067 en GSM8K-200 (eje Q1/Q2); ECE MIP 0,045 frente a 0,084 de Laplace en la frontera de cero fallos (eje Q3); AUROC 0,86–0,99 sin etiquetas Q4 (eje Q4). No se han publicado resultados de benchmarks estándar adicionales (MMLU, HumanEval) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 256 MiB en fp16 para servir; 691 MiB con muestreo de 16 candidatos.
- GPU probada: AMD RX 7900 XTX en fp16. No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, con 256 MiB en fp16; también funciona en CPU sin GPU.
- Despliegue: binario `klm-vm` (Linux x86_64) con servidor HTTP en el puerto indicado; requiere el modelo base en safetensors, tokenizer.json, adaptador LoRA, engrams, humility probe, TRIAD y estado MIP. No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se documenta el rewind de caché KV/GDN en 104 µs.
- Para cargas matemáticas se recomienda `--select-n 16 --select-temp 1.5`; para conversación y tool use, `--select-n 1`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| klm-1.6-plan5-v12.2 | 99M + LoRA | No disponible | Router + VM exacta + calibración epistémica | Apache-2.0 | Hugging Face, binario Zig propio |
| MinimaLabs/KLM-1.6 | 99M | No disponible | Modelo base transformer con Gated DeltaNet y engrams | Apache-2.0 | Hugging Face |
| Qwen2.5-0.5B | 0,5B | 32k (versión estándar) | LLM generalista con tool calling | Apache-2.0 | Hugging Face, vLLM, llama.cpp, Ollama |
| SmolLM2-135M | 135M | 8k | LLM generalista pequeño | Apache-2.0 | Hugging Face, llama.cpp, Ollama |

La comparación directa es limitada: klm-1.6-plan5-v12.2 no compite en conocimiento general sino en enrutamiento y calibración. Frente a Qwen2.5-0.5B o SmolLM2-135M, ofrece ejecución exacta en VM y métricas de incertidumbre explícitas, pero carece de su ecosistema de despliegue y de capacidades multilingües.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües.
- El conocimiento factual es muy limitado (99M de parámetros); depende del escalado a `<VM_BIG>` para preguntas fuera de dominio.
- GSM8K se mantiene en el 20%, muy por debajo de modelos mayores; el valor está en el enrutamiento, no en la precisión aritmética libre.
- Requiere un stack propietario (`klm-vm`, binario Zig) y artefactos auxiliares (engrams, TRIAD, MIP, humility probe); no es portable a vLLM, llama.cpp, Ollama ni TGI.
- La introspección Q4 exige cargar base y adaptador por separado; un `.klmq` fusionado permanentemente pierde esa capacidad.
- Riesgo de alucinación en entidades desconocidas si falla el enrutamiento a `<VM_BIG>`; el propio autor documenta "fallos honestos" en `docs/03-epistemic-axes.md`.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero el binario `klm-vm` y el ecosistema asociado deben evaluarse por separado.
- Proyecto en fase temprana: 0 descargas, 3 likes, sin validación externa ni resultados en benchmarks estándar (MMLU, HumanEval).
- La fecha de creación (noviembre de 2026) y la ausencia de tracción sugieren que no debe usarse en producción crítica sin evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/ljupco/klm-1.6-plan5-v12.2
- Modelo base: https://huggingface.co/MinimaLabs/KLM-1.6
- Documentación de intención y pilares: `docs/01-intention-and-pillars.md` (referenciada en la model card)
- Documentación de ejes epistémicos: `docs/03-epistemic-axes.md`
- Benchmarks completos: `docs/04-benchmarks.md`
- Reproducción: `docs/06-reproduction.md`
- Paper, blog o repositorio adicionales: no disponibles en la información proporcionada.
