# akazidane/DeepSeek-R1-Distill-Qwen-1.5B-Math-Prover

## Resumen
DeepSeek-R1-Distill-Qwen-1.5B-Math-Prover es un ajuste fino especializado en razonamiento matemático y generación de demostraciones, desarrollado por el usuario akazidane a partir del modelo base `unsloth/DeepSeek-R1-Distill-Qwen-1.5B`. Resuelve el problema de obtener capacidades de razonamiento matemático tipo DeepSeek-R1 en un modelo de 1,78 mil millones de parámetros, lo que permite ejecutarlo localmente en GPUs de consumo, portátiles e incluso en CPU. El autor lo distribuye ya exportado a 14 cuantizaciones GGUF mediante Unsloth, listas para su uso con `llama.cpp`, Ollama y LM Studio.

La relevancia actual radica en que demuestra una mejora medible sobre el modelo base: en GSM8K (5-shot, `limit=100`) alcanza un 77,0 % de *exact match* con la cuantización `Q4_K_M`, frente al 69,9 % del baseline `DeepSeek-R1-Distill-Qwen-1.5B` y al 61,79 % de `DeepSeek-R1-Distill-Llama-8B`. Todo el pipeline de evaluación, la metodología y los resultados están publicados en la propia model card, con verificación en hardware real (NVIDIA RTX 5080 con CUDA 13).

Al estar basado en la arquitectura Qwen2, hereda una longitud de contexto teórica de 32 768 tokens, aunque la model card recomienda trabajar con `-c 8192` para dejar espacio suficiente a las cadenas de razonamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2 (base: DeepSeek-R1-Distill-Qwen-1.5B) |
| Parámetros totales | 1.777.088.000 (~1,78 B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 32 768 tokens (máximo técnico Qwen2; 8192 recomendado en la model card) |
| Tipos de cuantización | GGUF en 14 niveles: BF16, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_1, Q4_0, IQ4_XS y variantes 2-bit/3-bit (p. ej. IQ2_XXS) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (los pesos originales del base son safetensors) |

## Arquitectura y entrenamiento
El modelo es un transformer decoder-only denso con la arquitectura Qwen2, heredada del checkpoint `unsloth/DeepSeek-R1-Distill-Qwen-1.5B`, que a su vez proviene del destilado de DeepSeek-R1 sobre Qwen2.5-1.5B. No se trata de un modelo MoE ni híbrido. La innovación clave del modelo original es la destilación del comportamiento de razonamiento de DeepSeek-R1 en un modelo pequeño, produciendo cadenas de pensamiento largas antes de la respuesta final.

El ajuste fino de akazidane se realizó con Unsloth y se orientó a razonamiento matemático y generación de demostraciones. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. Sí indica que la exportación a GGUF cubre 14 cuantizaciones, desde 2-bit hasta BF16/F16, implementadas con la herramienta de Unsloth para formatos llama.cpp. El modelo conserva las **etiquetas think** de la familia R1 para encapsular el razonamiento interno.

## Capacidades
- Razonamiento matemático y generación de demostraciones, con cadenas de pensamiento extensas.
- Resolución de problemas aritméticos de primaria y应用题 de estilo GSM8K.
- Generación de texto general y razonamiento de estilo DeepSeek-R1.
- Modo conversacional (tag `conversational` en el Hub; plantilla chat con `--jinja`).
- Compatible con endpoints OpenAI mediante `llama-server`.
- Soporte de *tool calling* y function calling: no documentado explícitamente, pero la plantilla chat Qwen2 vía `--jinja` suele habilitarlo; consultar el runtime.
- Capacidades de agentes y razonamiento multi-paso: parcialmente, gracias a las cadenas de pensamiento; no hay benchmarks de agentes publicados.
- Capacidades multilingües: no documentadas; se recomienda asumir predominio del inglés.
- Capacidad especial: razonamiento paso a paso mediante etiquetas think.
- Visión y audio: no soportados.

## Casos de uso
- Tutor de matemáticas en local: el modelo puede resolver y explicar paso a paso problemas de nivel escolar y preuniversitario, mostrando el razonamiento entre etiquetas think y ejecutándose en un portátil con GPU integrada o en CPU con `Q4_0`.
- Verificación de soluciones de problemas de ingeniería: integrado en un *script* Python con `llama-cpp-python` para comprobar resultados numéricos y generar la justificación intermedia.
- Generación de demostraciones simbólicas preliminares: útil como asistente de *sketching* de pruebas en entornos de investigación, siempre con validación humana o de un prover formal (Lean, Coq).
- Educación asistida por IA: despliegue en un aula o plataforma educativa on-premise con `llama-server` exponiendo una API compatible con OpenAI, sin enviar datos a terceros.
- Evaluación rápida de modelos de razonamiento: el modelo sirve como referencia de un 1.5B para comparar con otros modelos pequeños en benchmarks matemáticos internos.
- Prototipado de agentes de cálculo: con la plantilla chat Qwen2 y `--jinja`, se puede usar como núcleo de un agente que use *code interpreter* para aritmética exacta, delegando al modelo la descomposición del problema.
- Inferencia en entornos aislados o air-gapped: al ser GGUF y ejecutable con `llama-cli`, es adecuado para dispositivos sin acceso a internet ni API cloud.

## Benchmarks y rendimiento

| Modelo | Parámetros | GSM8K | Formato de evaluación |
|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-7B (base) | 7 B | 78,85 % | 5-shot |
| Llama-3.2-3B-Instruct | 3,2 B | 78,0 % | 8-shot |
| Math-Prover (`Q4_K_M`) | 1,5 B | 77,0 % | 5-shot (limit=100) |
| DeepSeek-R1-ReDistill-Qwen-1.5B-v1.1 | 1,5 B | 74,3 % | 5-shot |
| Qwen2.5-1.5B-Instruct | 1,5 B | 73,2 % | 4-shot (publicado) |
| Math-Prover (`BF16` / `IQ4_XS`) | 1,5 B | 73,0 % | 5-shot (limit=100) |
| Math-Prover (`Q8_0`) | 1,5 B | 70,0 % | 5-shot (limit=100) |
| DeepSeek-R1-Distill-Qwen-1.5B (base) | 1,5 B | 69,9 % | 5-shot |
| Qwen2.5-Coder-1.5B-Instruct | 1,5 B | 65,8 % | Benchmark publicado |
| DeepSeek-R1-Distill-Llama-8B (base) | 8 B | 61,79 % | 5-shot |

Resultados de cuantización del modelo (GSM8K, 5-shot, `limit=100`, greedy):

| Cuantización | Flexible exact match | Strict match | Stderr (flex) | Tiempo total (s) |
|---|---|---|---|---|
| Q4_K_M | 77,0 % | 77,0 % | ±4,23 % | 42,27 |
| BF16 | 73,0 % | 73,0 % | ±4,46 % | 45,03 |
| IQ4_XS | 73,0 % | 72,0 % | ±4,46 % | 40,50 |
| Q8_0 | 70,0 % | 70,0 % | ±4,61 % | 39,97 |

Metodología: `lm-evaluation-harness` sobre `llama-server` (build con CUDA 13) en NVIDIA RTX 5080, decodificación greedy (`temperature=0.0`), `max_gen_toks=2048`, `max_length=4096`, `num_concurrent=4`. El propio autor advierte que el error estándar es ≈±4,2–4,6 % y que una Goldman-3–4 puntos de diferencia entre cuantizaciones cae dentro de la varianza muestral. La evaluación completa sobre las 1319 preguntas de GSM8K está pendiente.

## Requisitos de hardware
- **VRAM estimada por cuantización:** BF16/F16 ≈ 3,5–4 GB; Q8_0 ≈ 1,8–2 GB; Q4_K_M ≈ 1,2–1,5 GB; IQ4_XS ≈ 1,0–1,3 GB; cuantizaciones 2-bit ≈ 0,6–0,8 GB (sin contar KV cache).
- **GPU recomendadas:** cualquier GPU con ≥4 GB de VRAM funciona sin problemas; el autor validó en una NVIDIA RTX 5080, pero también cabe en RTX 3060 6 GB, RTX 4060 8 GB, GPUs integradas con ≥4 GB y Apple Silicon.
- **Cabe en GPU de consumo:** sí, holgadamente. En RTX 4090 o RTX 5090 sobra capacidad; en RTX 3050 4 GB ya entra en cuantización Q4.
- **CPU y portátiles:** ejecutable en CPU-only con `Q4_0` o `IQ4_XS`; la model card lo menciona explícitamente.
- **Despliegue:** `llama.cpp` (`llama-cli` y `llama-server`), Ollama, LM Studio y cualquier runtime compatible con GGUF. vLLM y TGI no aceptan GGUF de forma nativa; habría que partir del base en safetensors y adaptarlo.
- **Ajustes recomendados:** `-c 8192 -ngl 99 --jinja`; para razonamiento determinista `temperature=0.0–0.2`; para razonamiento general estilo R1 `temperature=0.6, top_p=0.95`; reservar `max_tokens ≥ 2048`.
- **Latencia/throughput:** la única cifra publicada es el tiempo total de evaluación de 100 problemas con `num_concurrent=4` (39,97–45,03 s según cuantización) en una RTX 5080, lo que supone aproximadamente 2,2–2,5 problemas por segundo por lote en ese entorno.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Math-Prover (Q4_K_M) | 1,5 B | 32 768 (Qwen2) | 77,0 % (5-shot, limit=100) | No disponible | GGUF en HF |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5 B | 32 768 | 69,9 % | MIT (según el original de DeepSeek) | HF safetensors + GGUF |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32 768 | 73,2 % (4-shot) | Apache 2.0 | HF safetensors + GGUF |
| Qwen2.5-Coder-1.5B-Instruct | 1,5 B | 32 768 | 65,8 % | Apache 2.0 | HF safetensors + GGUF |
| DeepSeek-R1-Distill-Llama-8B | 8 B | 131 072 | 61,79 % (5-shot) | MIT (según el original) | HF safetensors + GGUF |

La principal ventaja de Math-Prover es que consigue puntuaciones de un 7B en el cuerpo de un 1,5B y con la mitad del coste de inferencia de un 8B. En contra, la licencia de este ajuste no está declarada, por lo que no se puede asumir automáticamente la licencia del modelo base para uso comercial.

## Limitaciones y advertencias
- **Licencia no declarada:** conviene consultar al autor antes de cualquier uso comercial o redistribución. La licencia del modelo base (DeepSeek-R1-Distill-Qwen-1.5B) es orientativa, pero el ajuste puede tener condiciones adicionales.
- **Varianza estadística alta:** los resultados de GSM8K se obtuvieron con `limit=100`, con un error estándar de ≈±4,2–4,6 %. No tomar como definitiva ninguna diferencia de 3–4 puntos entre cuantizaciones.
- **Riesgo de alucinación en demostraciones:** el modelo no está validado formalmente; las pruebas generadas deben comprobarse con un prover o un humano antes de usarse.
- **Contexto efectivo menor:** aunque el máximo de Qwen2 es 32 768, la model card recomienda 8192 tokens; las cadenas de razonamiento largas pueden consumir el presupuesto y truncar la respuesta final.
- **Idiomas no documentados:** no hay evidencia de buen rendimiento en castellano; el entrenamiento parece sesgado al inglés.
- **Sesgos:** no hay análisis publicado de sesgos ni de sesgo de género, étnico o cultural.
- **Tamaño reducido:** con 1,78 B de parámetros, el rendimiento en matemáticas de nivel avanzado o en problemas olímpicos puede degradarse; no compite con modelos de 7 B o más en tareas abiertas.
- **Tag `endpoints_compatible`:** incluido en el Hub, pero el autor no confirma explícitamente la compatibilidad con la Inference API de Hugging Face; conviene probar antes de depender de ella.
- **Runtimes no GGUF:** vLLM y TGI no soportan GGUF de forma nativa, así que no son opciones directas sin reconvertir pesos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/akazidane/DeepSeek-R1-Distill-Qwen-1.5B-Math-Prover
- Modelo base: https://huggingface.co/unsloth/DeepSeek-R1-Distill-Qwen-1.5B
- Unsloth (framework de ajuste fino): https://github.com/unslothai/unsloth
- `llama.cpp` (runtime GGUF): https://github.com/ggerganov/llama.cpp
- Paper de DeepSeek-R1: https://arxiv.org/abs/2501.12948
