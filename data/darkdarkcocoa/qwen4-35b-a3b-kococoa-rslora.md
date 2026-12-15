# darkdarkcocoa/Qwen4-35B-A3B-KoCocoa-rsLoRA

## Resumen

Qwen4-35B-A3B-KoCocoa-rsLoRA es un adaptador rsLoRA de bajo rango publicado por el usuario darkdarkcocoa sobre el modelo base Qwen/Qwen4-35B-A3B, un modelo MoE híbrido de 35B parámetros totales y 3B activos. El adaptador está especializado en coreano e inglés (KO + EN) y su objetivo principal es eliminar la fuga de scripts no coreanos (hanzi chino, kana japonés, cirílico, etc.) durante la generación en coreano, un problema que afecta al modelo base en el 48,8 % de los prompts de KoMT-Bench.

El adaptador se distribuye como fichero rsLoRA de 33,05 MB en formato GGUF F16 y en formato PEFT de PyTorch, y se puede aplicar sobre cualquier cuantización del modelo base (Q4_K_M, Q6_K, Q8_0, IQ3_XXS, etc.) sin necesidad de descargar de nuevo el modelo completo ni de apilar LoRAs adicionales. La especialización se aplica enmascarando la penalización de pureza únicamente en posiciones objetivo en hangul, de modo que las tareas en inglés, código, JSON y tool calling no sufren degradación.

El modelo es relevante para desarrolladores que despliegan Qwen4-35B-A3B en entornos coreano-inglés y necesitan generación limpia en coreano sin sacrificar capacidades de razonamiento, código o agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador rsLoRA (PEFT) sobre modelo base MoE híbrido Qwen4-35B-A3B |
| Parametros totales | No disponible para el adaptador; el modelo base declara 35B (A3B = 3B activos) |
| Parametros activos | No disponible para el adaptador; 3B activos en el modelo base |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF F16 (adaptador de 33,05 MB); compatible con cuantizaciones del base Q4_K_M, Q6_K, Q8_0, IQ3_XXS |
| Idiomas soportados | Coreano (ko) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT safetensors y GGUF F16 (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador utiliza rsLoRA (rank-stabilized LoRA) aplicado sobre el modelo base Qwen/Qwen4-35B-A3B, que es un transformer MoE híbrido con 35B parámetros totales y 3B activos. El adaptador pesa 33,05 MB en GGUF F16 y se distribuye también en formato PEFT para transformers y vLLM.

El entrenamiento se centra en la pureza lingüística en coreano: se suprime la probabilidad de 92.984 tokens foráneos no KO/EN (hanzi chino, kana japonés, cirílico, árabe, tailandés, devanagari, etc.) estrictamente en posiciones objetivo en hangul, lo que reduce un 92,4 % la masa de probabilidad foránea en validación coreana retenida. La penalización se enmascara solo en objetivos hangul, de modo que las tareas en inglés, código, JSON y tool calling reciben distorsión cero (gradiente de pureza 0,00000 en EN/Code). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Generación de texto en coreano e inglés con pureza de script: tasa de coreano limpio del 98,8 % en KoMT-Bench (1,2 % de fuga, 0,70/10k) y 0 empalmes rotos.
- Comprensión lectora en coreano: 92,0 % de accuracy en Belebele coreano (OOD, n=300).
- QA extractiva en coreano: 84,0 % Exact Match y 93,7 Char F1 en KorQuAD 1.0 dev (n=300, eval_overlap=0).
- Razonamiento en múltiples niveles (low/high/xhigh) sin degradación por la penalización de pureza.
- Generación de código Python con ejecución en vivo, sin degradación.
- Soporte de tool calling nativo con sintaxis `<tool_call>` y llamadas paralelas, sin degradación.
- Traducción EN→KO sin degradación.
- Salida en JSON y esquemas estructurados sin degradación.
- Compatible con modo refusal-neutral y uncensored-compatible según los tags del autor.
- Capacidades multilingües limitadas a KO + EN; el adaptador suprime scripts no KO/EN en posiciones hangul.

## Casos de uso

- Atención al cliente en coreano: el adaptador elimina la fuga de hanzi y kana en respuestas coreanas, lo que mejora la percepción de calidad en conversaciones multi-turno con usuarios coreanos; se aplica sobre cualquier cuantización del base sin reentrenar.
- Generación de código en producción: al no degradar código, JSON ni tool calling (gradiente de pureza 0,00000 en EN/Code), el adaptador se puede integrar en pipelines de CI/CD que ya usen Qwen4-35B-A3B sin cambios en las herramientas.
- Agentes multi-paso con tool calling: el soporte de llamadas paralelas `<tool_call>` y razonamiento en niveles low/high/xhigh se mantiene intacto, lo que permite desplegar agentes que operen en coreano e inglés con la misma fiabilidad que el base.
- Sistemas de QA extractiva en coreano: con 84,0 % EM y 93,7 Char F1 en KorQuAD 1.0, es adecuado para motores de búsqueda de respuestas sobre documentación coreana.
- Evaluación de comprensión lectora en coreano: el 92,0 % en Belebele (OOD) lo hace útil como componente de sistemas de evaluación o tutoría en coreano.
- Traducción EN→KO: al mantener el rendimiento de traducción sin degradación, se puede usar en pipelines de localización de contenido técnico del inglés al coreano.
- Despliegue en local con llama.cpp, LM Studio o KoboldCpp: el adaptador GGUF F16 de 33,05 MB se aplica con `--lora` sobre cuantizaciones Q4_K_M, Q6_K o Q8_0 sin descargar de nuevo el modelo completo.
- Despliegue en servidor con vLLM o transformers: la versión PEFT permite cargar el adaptador sobre el base en entornos de inferencia de alto rendimiento.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Comprensión lectora coreana y pureza | Belebele (kor_Hang, Pure OOD, n=300, test) | Accuracy (OOD) | 92,0 |
| QA extractiva coreana | KorQuAD 1.0 dev (n=300, eval_overlap=0, validation) | Exact Match | 84,0 |
| QA extractiva coreana | KorQuAD 1.0 dev (n=300, eval_overlap=0, validation) | Char F1 | 93,7 |
| Pureza de generación en coreano | KoMT-Bench completo (n=80, kr_pure=off) | Clean Korean Rate | 98,8 (1,2 % fuga, 0,70/10k) |

El autor declara además una reducción del 92,4 % de masa de probabilidad foránea en validación coreana retenida, y compara el resultado de pureza (1,2 %) con el apilado de dos LoRAs (LPFchan + LangLock-KO) que obtiene 3,8 % / 2,06/10k. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar.

## Requisitos de hardware

- El adaptador en sí ocupa 33,05 MB en GGUF F16, por lo que su huella de VRAM adicional es despreciable.
- La VRAM necesaria la determina el modelo base Qwen4-35B-A3B según la cuantización elegida; el autor menciona IQ3_XXS con aproximadamente 14 GB de VRAM.
- GPU recomendadas: no disponibles de forma explícita; para el base de 35B en cuantizaciones altas se requiere hardware de gama alta (A100, H100, RTX 4090 con cuantización agresiva).
- Cabe en GPU de consumo solo con cuantizaciones bajas como IQ3_XXS (~14 GB), según el dato del autor.
- Opciones de despliegue: llama.cpp, LM Studio, KoboldCpp (formato GGUF con `--lora`), transformers y vLLM (formato PEFT).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento coreano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-KoCocoa-rsLoRA | Adaptador sobre 35B-A3B | No disponible | Belebele 92,0 %; KoMT 98,8 % limpio | Apache 2.0 | Hugging Face, GGUF y PEFT |
| Qwen4-35B-A3B (base) | 35B-A3B | No disponible | Belebele 81,0 %; 48,8 % de prompts con fuga en KoMT-Bench | Apache 2.0 | Hugging Face |
| LPFchan + LangLock-KO (apilado) | Adaptadores sobre base | No disponible | KoMT 3,8 % fuga / 2,06/10k | No disponible | No disponible |

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no están verificados (`verified: false` en el model-index).
- El adaptador está especializado en coreano e inglés; suprime scripts no KO/EN en posiciones hangul, lo que puede afectar a casos que requieran mezclar coreano con otros scripts de forma deliberada.
- No se dispone de datos sobre sesgos conocidos, riesgo de alucinación ni límites de contexto del modelo base en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base Qwen/Qwen4-35B-A3B deben verificarse por separado.
- El recuento de parámetros del adaptador no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El adaptador se distribuye como LoRA; requiere cargar el modelo base por separado, lo que implica los requisitos de hardware del base.
- La compatibilidad con cuantizaciones concretas del base (Q4_K_M, Q6_K, Q8_0, IQ3_XXS) se declara en la model card, pero no se aportan métricas de degradación por cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/darkdarkcocoa/Qwen4-35B-A3B-KoCocoa-rsLoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GitHub (código y conversor GGUF): https://github.com/darkdarkcocoa/Qwen4-35B-A3B-KoCocoa-rsLoRA
- Licencia: https://huggingface.co/darkdarkcocoa/Qwen4-35B-A3B-KoCocoa-rsLoRA/blob/main/LICENSE
- GGUF GSQ-RCO del base mencionado en la model card: ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF (referencia citada por el autor, sin URL directa en la información disponible)
