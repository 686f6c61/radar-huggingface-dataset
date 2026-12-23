# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none

## Resumen

`semsimula-ladder-live-owt-d384-l2-none` es un modelo de lenguaje experimental de tipo *energy-based* y "conservative language model", desarrollado por el usuario dimitarpg13 dentro del programa de investigación SemSimula (generación 3, "live gradients"). No es un transformer: se describe como un Fock-PARFLM sin bloque de atención, con potencial escalar, mecánica lagrangiana, geometría riemanniana (métrica de Jacobi) y dinámica integrada mediante BAOAB y campos de fuerza anisótropos gaussianos.

El modelo corresponde al brazo "no-exchange" de la escalera de ablaciones a profundidad L=2, con presupuesto de tokens emparejado (532,48 millones de tokens de OpenWebText). Su relevancia es metodológica: sirve para medir el efecto de convenciones de gradiente y mecanismos internos (canales de contexto ξ, potencial Vφ, registros virtuales) sobre la perplejidad, con pre-registro de hipótesis y comparaciones controladas frente a GPT-2 emparejado y otros brazos de la misma familia.

Tiene 76,8 millones de parámetros, ventana de bloque de 512 tokens, licencia CC-BY-4.0 y pesos en formato PyTorch. No es un modelo de producción: es un artefacto de investigación reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fock-PARFLM (no transformer, sin bloque de atención), modelo conservativo con potencial escalar, mecánica lagrangiana, métrica de Jacobi y dinámica BAOAB |
| Parametros totales | 76,8 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (tamaño de bloque usado en entrenamiento y evaluación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (librería `pytorch`, tamaño de repo 0,6 GB) |

## Arquitectura y entrenamiento

La arquitectura se aparta deliberadamente del transformer: no hay bloque de atención y el modelo se define como un sistema físico con potencial escalar Vθ(ξ, h) más un término Vφ, donde la fuerza sobre cada token es el gradiente de ese potencial en sus propias coordenadas con el contexto fijo, más la fuerza del canal inverso de registro a token. La dinámica se integra con BAOAB (integrador de dinámica de Langevin) y potencial anisótropo gaussiano, con etiquetas del programa que mencionan espacio de Fock, registros virtuales, geometría riemanniana y métrica de Jacobi.

El entrenamiento usa OpenWebText (`Skylion007/openwebtext`) con un presupuesto exacto de 532.480.000 tokens (32.500 pasos × 32 × 512), idéntico al de todos los brazos Gen 2 y al GPT-2 emparejado, con el mismo corpus, tokenizador y lotes de validación. La innovación de esta generación 3 es que todas las rutas de gradiente aplicables están "vivas": el gradiente de la pérdida llega a tokens anteriores a través de Vφ (como fuentes de pares) y a través de ξ (canales de contexto), mientras que en la generación 2 ambos desconectaban sus fuentes. El recuento de parámetros es idéntico al de su gemelo Gen 2 y se verificó que el pase hacia delante es bit-idéntico (máx. |Δlogit| = 0) antes de entrenar. No se menciona RLHF ni DPO. Se reporta un monitor de fuga de causalidad SCAF limpio en siete auditorías.

## Capacidades

- Generación de texto en inglés con ventana de bloque de 512 tokens.
- Modelado de lenguaje autorregresivo evaluado por perplejidad en validación de OpenWebText.
- Uso como brazo de ablación controlada: permite aislar el efecto de mecanismos (registros virtuales, canal inverso, campo de intercambio, profundidad L) con presupuesto de tokens emparejado.
- Capacidad de razonamiento, código, matemáticas, visión o audio: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés declarado.
- Modo de pensamiento (thinking) o etiquetas think: no disponible.

## Casos de uso

- Investigación en arquitecturas no transformer: el modelo sirve como punto de comparación reproducible frente a GPT-2 emparejado en presupuesto de tokens, para estudiar si los modelos basados en energía y potencial escalar pueden igualar a la atención en modelado de lenguaje.
- Estudios de convenciones de gradiente: al ser idéntico en pase hacia delante a su gemelo Gen 2 pero con gradientes vivos, permite medir de forma aislada el efecto de la ruta de gradiente sobre la perplejidad (20,7 % de mejora reportada).
- Ablaciones de profundidad: junto con el brazo L=4 de la misma familia, permite comparar el efecto de la profundidad a mecanismo y convención emparejados (5,7 % de mejora a 1,9× coste por paso).
- Reproducción de experimentos pre-registrados: el modelo documenta predicciones congeladas antes del entrenamiento (punto 53, banda 50–57), útil para validar metodologías de ciencia reproducible en machine learning.
- Análisis de salud de entrenamiento: los registros de clip-hit (0,2 %), picos (0) y watchdog (0) sirven como referencia para diagnosticar estabilidad en modelos de dinámica física.
- Docencia y divulgación: como ejemplo didáctico de modelos conservativos, integradores BAOAB y métricas riemannianas aplicadas a texto.
- Generación de texto de baja exigencia en inglés: con 76,8 M de parámetros y 512 tokens de contexto, puede usarse en demostraciones locales de generación, aunque su perplejidad (53,12) es superior a la de GPT-2 emparejado.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) en la model card, perplejidad en validación de OpenWebText, bloque 512, "settled" (media de las tres últimas evaluaciones de 500 pasos en el bloque 512):

| Modelo | Perplejidad (settled) | Vs. este modelo | Vs. GPT-2 | Parámetros |
|---|---:|---:|---:|---:|
| Este modelo (L=2, live) | 53,12 | — | 1,066× | 76,8 M |
| no-exchange, live, L=4 (Gen 3) | 50,10 | +6,0 % | 1,006× | 76,8 M |
| attention_potential, todo live (Gen 3, L=2) | 54,21 | −2,0 % | 1,088× | 77,4 M |
| attention_potential con routing reforzado (Gen 3, L=2) | 52,90 | +0,4 % | 1,062× | 77,4 M |
| conservative-only, live (Gen 3, L=2) | 57,76 | −8,0 % | 1,160× | 76,6 M |
| attention_potential, campo de intercambio live (Gen 2, L=2) | 61,11 | −13,1 % | 1,227× | 77,4 M |
| attention (Gen 2, L=2) | 63,51 | −16,4 % | 1,275× | 77,4 M |
| no-exchange con fuentes desconectadas (Gen 2, L=2) | 66,98 | −20,7 % | 1,345× | 76,8 M |
| gpt2-matched (L=8) | 49,81 | +6,6 % | 1,000× | 33,7 M |

Notas del autor: settled = media de 53,01, 53,29 y 53,07; mejor 51,27 en el paso 31.000; final 53,07. En el paso 3.000: 123,59 frente a 140,61 del gemelo Gen 2 (−12,1 %). Pre-registro: punto 53, banda 50–57, resultado 53,12. Vφ inerte (|share| < 0,05): −0,0002. Mediana de ω·dt en [3,3; 4,2]: 3,40. Salud del run: 0 watchdog, 0 picos, 0,2 % clip-hit, 1 sesión de Colab, 1,64 s/paso.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 76,8 M de parámetros y repo de 0,6 GB, la inferencia en precisión nativa cabe holgadamente en GPUs de consumo (estimación orientativa: 1–2 GB en fp32, menos en fp16/bf16).
- GPU recomendadas: no se especifican; el entrenamiento se realizó en una sesión de Colab (1,64 s/paso), lo que sugiere GPU de consumo o de gama media.
- Cabe en GPU de consumo: sí, por tamaño de parámetros; no se detalla cuáles.
- Opciones de despliegue: la model card solo declara `pytorch`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y al no ser un transformer con atención estándar es improbable que funcionen sin adaptación.
- Latencia y throughput: no disponibles; solo se reporta 1,64 s/paso durante entrenamiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad OWT (bloque 512) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Este modelo (Fock-PARFLM L=2, live) | 76,8 M | 512 | 53,12 | CC-BY-4.0 | Hugging Face |
| no-exchange live L=4 (misma familia) | 76,8 M | 512 | 50,10 | CC-BY-4.0 | Hugging Face |
| conservative-only live L=2 (misma familia) | 76,6 M | 512 | 57,76 | CC-BY-4.0 | Hugging Face |
| gpt2-matched (L=8, misma familia) | 33,7 M | 512 | 49,81 | no disponible | Hugging Face |
| GPT-2 estándar (referencia del autor) | no disponible | no disponible | referencia 1,000× | no disponible | no disponible |

La comparativa se limita a los brazos de la propia escalera SemSimula, ya que no se aportan datos de modelos externos ni de arquitecturas no transformer comparables.

## Limitaciones y advertencias

- Modelo de investigación, no de producción: no hay evidencia de robustez, seguridad ni calidad de generación más allá de la perplejidad.
- Solo inglés; no se declara soporte multilingüe.
- Ventana de contexto corta (512 tokens), insuficiente para tareas de contexto largo.
- Perplejidad superior a la del GPT-2 emparejado (1,066×) y al brazo L=4 de su propia familia (53,12 frente a 50,10).
- Los resultados de benchmarks son declarados por el autor y figuran como no verificados (`verified: false`).
- No se documentan sesgos, tasas de alucinación ni evaluaciones cualitativas de generación.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo no incluye garantías ni análisis de riesgos de uso.
- Al no ser un transformer estándar, el ecosistema de despliegue (vLLM, TGI, llama.cpp) no es directamente aplicable; requiere código propio (`model_parf_multixi.py`).
- El entrenamiento se realizó en una única sesión de Colab, lo que limita la reproducibilidad a gran escala.
- No se proporcionan tipos de cuantización ni formatos GGUF, lo que dificulta el despliegue en entornos de bajos recursos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Gemelo Gen 2 (no-exchange): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none
- Colección Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Brazo L=4 live: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l4-none
- Brazo attention_potential live L=2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential
- Brazo attention_potential con routing reforzado: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk
- Brazo conservative-only live: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Brazo attention_potential Gen 2: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential-rglive
- Brazo attention Gen 2: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
