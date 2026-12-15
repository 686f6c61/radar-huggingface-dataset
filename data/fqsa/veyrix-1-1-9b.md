# FQsa/Veyrix-1.1-9B

## Resumen

Veyrix 1.1 (9B) es un modelo de decisión calibrado de tipo "System One" desarrollado por el usuario FQsa sobre la base de Qwen/Qwen3.5-9B-Base. Se distribuye con una arquitectura personalizada, `VeyrixForCausalLM`, que requiere `trust_remote_code=True` y que amplía el transformer híbrido original (3:1 Gated DeltaNet + Full Attention, en BF16) con un cabezal interno llamado `InternalGovernorHead` de 7,1 millones de parámetros (aproximadamente el 0,079 % del total de 8.960.901.643 parámetros). Este cabezal lee los estados ocultos de las capas 15, 23 y 31 dentro del mismo forward pass y emite una de cuatro acciones —`ABSTAIN`, `HALT_ANSWER`, `CONTINUE` o `BACKTRACK`— con un coste declarado de 1,288 ms y sin necesidad de una segunda pasada de codificación.

El modelo está orientado a la toma de decisiones estructuradas y calibradas con cero tokens de salida en modo decisión: en lugar de generar texto libre, devuelve una distribución de probabilidades sobre opciones (`choice` / `noul` / `score`), lo que según el autor elimina el riesgo de alucinación textual y de rotura de JSON en ese modo. Está especializado en árabe (incluido dialecto saudí) e inglés, con soporte declarado de tool calling y decisiones estructuradas, y se presenta como un modelo "árabe-global" para tareas de clasificación, selección de herramientas y evaluación de confianza.

Su relevancia actual radica en la combinación de dos ideas poco habituales en modelos de 9B: la calibración de probabilidades con error de calibración esperado (ECE) declarado muy bajo (0,0078 en el subconjunto noul de Jev-v3 y 0,0133 en el test completo) y un mecanismo de rollback "quirúrgico" O(1) sobre las cachés KV y los estados recurrentes de Gated DeltaNet, lo que permitiría corregir pasos erróneos sin re-codificar el contexto. El modelo tiene 169 descargas y 1 like en el momento de la consulta, y su licencia no está especificada en la información disponible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido 3:1 Gated DeltaNet + Full Attention, con arquitectura personalizada `VeyrixForCausalLM` y cabezal interno `InternalGovernorHead` |
| Parametros totales | 8.960.901.643 (aproximadamente 9B); el cabezal interno aporta 7,1M (0,079 %) |
| Parametros activos | No disponible (no se declara que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se publican en BF16 completo; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Árabe (incluido dialecto saudí) e inglés (`ar`, `en`) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (BF16), con archivo adicional `model-governor.safetensors` para el cabezal interno; requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen/Qwen3.5-9B-Base, un transformer híbrido que combina capas de Gated DeltaNet con capas de atención completa en una proporción 3:1. Sobre esa base, el autor introduce `VeyrixForCausalLM` (definido en `configuration_veyrix.py` y `modeling_veyrix.py`) y un cabezal `InternalGovernorHead` de 7,1M de parámetros (13,54 MB) que se conecta a los estados ocultos de las capas 15, 23 y 31 (descritas también como capas 16, 24 y 32 en la model card) y emite una de cuatro acciones: `ABSTAIN`, `HALT_ANSWER`, `CONTINUE` o `BACKTRACK`. Según la model card, el cabezal se ejecuta dentro del mismo forward pass con un tiempo de 1,288 ms y permite un rollback O(1) tanto sobre las cachés KV de atención completa como sobre los estados recurrentes de Gated DeltaNet, sin re-codificar el texto.

El modelo se presenta como "lossless BF16" y como modelo de decisión "System One" con calibración de probabilidades. La model card declara precisiones de validación del gobernador interno: 100,0 % para `ABSTAIN`, 94,55 % para `HALT_ANSWER`, 69,57 % para `CONTINUE` y 61,29 % para `BACKTRACK`, con una precisión global del 79,01 % y Brier de 0,314. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon RLHF, DPO u otras técnicas de alineación. El entrenamiento y las pruebas se realizaron, según el autor, sobre NVIDIA A100.

## Capacidades

- Toma de decisiones calibradas con cero tokens de salida en modo decisión: un único forward pass devuelve una distribución de probabilidades sobre opciones (`choice` / `noul` / `score`), sin generación de texto libre.
- Gobernador interno (`InternalGovernorHead`) con cuatro acciones: abstención (`ABSTAIN`), parada temprana (`HALT_ANSWER`), continuación (`CONTINUE`) y retroceso (`BACKTRACK`).
- Rollback O(1) sobre cachés KV y estados recurrentes de Gated DeltaNet sin re-codificación del contexto.
- Soporte de tool calling / function calling, con especial énfasis en árabe (etiquetas declaradas: `tool-calling`, `arabic-function-calling`).
- Decisiones estructuradas y evaluaciones de confianza en formato JSON, con calibración de probabilidades (ECE bajo declarado).
- Capacidades multilingües limitadas a árabe (incluido dialecto saudí) e inglés.
- Generación de texto conversacional (`pipeline_tag: text-generation`, etiqueta `conversational`).
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Enrutamiento de herramientas en asistentes árabes: el modelo puede elegir entre un conjunto de funciones disponibles y devolver la opción con probabilidad calibrada, lo que resulta adecuado para flujos de function calling en árabe estándar y dialecto saudí (93,81 % de precisión declarada en Najd arabic-function-calling).
- Clasificación de intenciones en atención al cliente: con el modo de decisión sin tokens de salida, se puede clasificar cada turno en una categoría predefinida con una probabilidad asociada, útil para derivar a un agente humano cuando la confianza es baja mediante la acción `ABSTAIN`.
- Filtrado y moderación de contenido: el modo de decisión calibrada permite asignar una puntuación de riesgo a un texto y abstenerse cuando la confianza no es suficiente, reduciendo falsos positivos en producción.
- Validación de llamadas a herramientas en pipelines de agentes: el gobernador interno puede emitir `BACKTRACK` cuando detecta una decisión intermedia errónea y revertir el estado de la caché KV y de Gated DeltaNet en O(1), lo que evita re-codificar el contexto en cadenas multi-paso.
- Evaluación de confianza en sistemas de banca y servicios públicos: los benchmarks Najd arbanking77 y Najd absher-diagnostic sugieren su uso en clasificación de consultas bancarias y de servicios administrativos saudíes, con la probabilidad calibrada como señal para escalado humano.
- Decisión de cuándo invocar una herramienta externa: el benchmark nvidia/When2Call (64,50 % de precisión declarada) indica que el modelo puede usarse para determinar si una consulta requiere llamada a herramienta o respuesta directa, con la ventaja de no generar texto intermedio.
- Diagnóstico de calidad de decisiones: el modo `score` permite puntuar opciones candidatas en tareas de ranking o selección, aprovechando el ECE declarado de 0,0078 en el subconjunto noul de Jev-v3.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (100 % del conjunto, 50.299 decisiones en total):

| Benchmark | Decisiones (n) | Accuracy | Brier | ECE | Decision Score v2.1 |
|---|---:|---:|---:|---:|---:|
| Najd controlled-reserved_evaluation | 1.200 | 100,00 % | 0,0015 | 0,0151 | 99,93 |
| Najd arabic-function-calling | 113 | 93,81 % | 0,0979 | 0,0579 | 92,01 |
| Jev-v3 test (noul: 94,33 %, ECE: 0,0078) | 10.918 | 87,12 % | 0,1787 | 0,0133 | 84,63 |
| Jev-v3 ood (out-of-distribution) | 12.986 | 85,82 % | 0,2163 | 0,0237 | 82,10 |
| Najd paired-tool-use | 150 | 85,33 % | 0,2754 | 0,0827 | 78,90 |
| Najd aratrust-diagnostic | 150 | 78,00 % | 0,2937 | 0,0587 | 74,31 |
| Arabic Decision Benchmark (noul: 73,12 %) | 5.635 | 67,40 % | 0,4358 | 0,0791 | 61,91 |
| Tasksource Jev Test | 12.837 | 67,38 % | 0,4450 | 0,0893 | 61,44 |
| Najd massive | 576 | 65,80 % | 0,4730 | 0,0778 | 59,25 |
| nvidia/When2Call (Full Combined, simetría: 82,01 %) | 3.952 | 64,50 % | 0,4824 | 0,0706 | 58,13 |
| Najd arbanking77 | 930 | 62,04 % | 0,5084 | 0,0761 | 55,60 |
| Najd absher-diagnostic (saudí) | 380 | 55,53 % | 0,5666 | 0,1078 | 49,43 |

Precisión declarada del gobernador interno por acción: `ABSTAIN` 100,0 %, `HALT_ANSWER` 94,55 %, `CONTINUE` 69,57 %, `BACKTRACK` 61,29 %; precisión global 79,01 % y Brier 0,314, con un tiempo de ejecución de 1,288 ms.

No se han publicado en la información disponible resultados de benchmarks estándar de generación de texto (MMLU, HumanEval, GSM8K ni similares), ni comparativas numéricas con modelos de la misma categoría.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, los 17,9 GB de tamaño de repositorio sugieren un requisito de aproximadamente 18-20 GB de VRAM para pesos más estados de activación y caché; no se proporciona una cifra oficial en la información disponible.
- GPU recomendadas: NVIDIA A100, según la model card, que indica que el desarrollo y las pruebas se realizaron sobre A100 y que el despliegue está soportado en A100 y vLLM.
- GPU de consumo: no se confirma compatibilidad con GPUs de consumo (RTX 4090, 3090, etc.) en la información disponible; el tamaño en BF16 excede los 16 GB de una RTX 4090, por lo que requeriría cuantización, no documentada.
- Opciones de despliegue: vLLM (mencionado explícitamente), transformers con `trust_remote_code=True` (obligatorio por la arquitectura personalizada). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: el gobernador interno declara 1,288 ms por forward pass; no se proporcionan cifras de throughput en tokens por segundo ni de latencia extremo a extremo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Veyrix 1.1-9B | ~9B (8.960.901.643) | No disponible | Decisión calibrada System One + gobernador interno | No disponible | Hugging Face (FQsa/Veyrix-1.1-9B) |
| Qwen/Qwen3.5-9B-Base | ~9B | No disponible en la información proporcionada | Modelo base de generación de texto | No disponible en la información proporcionada | Hugging Face |
| Alternativas de decisión calibrada de ~9B en árabe | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos comparativos de rendimiento frente a modelos de la misma categoría. El único punto de comparación directo es el modelo base Qwen/Qwen3.5-9B-Base, del que Veyrix hereda la arquitectura híbrida 3:1 Gated DeltaNet + Full Attention y sobre el que añade el cabezal de gobernador interno y el modo de decisión sin tokens de salida.

## Limitaciones y advertencias

- Licencia no especificada: no se indica la licencia del modelo en la información disponible, lo que impide confirmar si el uso comercial está permitido; debe verificarse antes de cualquier despliegue en producción.
- Requiere `trust_remote_code=True`: la arquitectura personalizada (`configuration_veyrix.py`, `modeling_veyrix.py`) implica ejecutar código del autor, con el riesgo de seguridad asociado.
- Idiomas limitados: solo árabe (incluido dialecto saudí) e inglés; no se declara soporte para castellano ni otros idiomas.
- Sesgos: no se documentan sesgos conocidos en la información disponible; el entrenamiento y los benchmarks están fuertemente orientados a datos árabes y saudíes (Najd, Absher, ArBanking77), lo que puede introducir sesgo regional.
- Riesgo de alucinación: el autor afirma que el modo de decisión con cero tokens de salida elimina la alucinación textual, pero el modo de generación de texto conversacional no tiene garantías declaradas al respecto.
- Calibración variable: los valores de ECE declarados oscilan entre 0,0078 y 0,1078 según el benchmark; en Najd absher-diagnostic la precisión es del 55,53 %, cercana al azar en tareas de más de dos opciones, por lo que no debe asumirse un rendimiento uniforme.
- Precisión del gobernador interno: las acciones `CONTINUE` (69,57 %) y `BACKTRACK` (61,29 %) tienen precisión de validación moderada, lo que limita la fiabilidad del rollback automático en producción.
- Ausencia de benchmarks estándar: no hay resultados publicados de MMLU, HumanEval, GSM8K ni de generación de código o matemáticas, por lo que no se recomienda su uso en tareas de razonamiento general sin evaluación propia.
- Longitud de contexto no documentada: no se especifica la ventana de contexto, lo que dificulta planificar despliegues con conversaciones largas.
- Adopción muy baja: 169 descargas y 1 like en el momento de la consulta; no hay evidencia comunitaria de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FQsa/Veyrix-1.1-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios o demos.
