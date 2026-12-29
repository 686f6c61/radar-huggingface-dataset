# caentzminger/LFM3-1.7B-hermes-GGUF

## Resumen

LFM3-1.7B-hermes-GGUF es un conjunto de cuantizaciones en formato GGUF de un modelo de 1.728.801.600 parámetros obtenido al fusionar el adaptador LoRA `harness-hub/LFM3-1.7B-hermes` sobre los pesos base de `LiquidAI/LFM3-1.7B`. Lo publica el usuario `caentzminger` en Hugging Face y su propósito es ofrecer versiones listas para `llama.cpp` (y por extensión `llama-server`, Ollama y otros runtimes compatibles con GGUF) de un modelo ajustado para flujos conversacionales y de agentes con trazas de estilo Hermes.

El paquete incluye seis ficheros que cubren desde BF16 (3,47 GB) hasta Q4_0 (1,05 GB), con matrices de importancia calculadas sobre trazas públicas de razonamiento de agentes y WikiText-2 para las variantes K-quant. La recomendación del autor es Q8_0 por defecto para uso con agentes, con un contexto declarado de 32.768 tokens en el ejemplo de servidor.

Es relevante ahora porque permite desplegar en GPU de consumo un modelo de ~1,7B con ventana de 32K y plantilla de chat aplicada vía `--jinja`, sin necesidad de infraestructura de servidor, y porque documenta de forma explícita las métricas de deriva (KL frente a F32) de cada cuantización, algo poco habitual en repositorios GGUF de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM3-1.7B; no se detalla en la información proporcionada) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en el comando de ejemplo del autor; no se especifica el máximo nativo) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (licencia `other` en el Hub, con `license_name: lfm1.0`) |
| Formato de pesos | GGUF (generado con llama.cpp build b13709) |

Tamaños y métricas de los ficheros publicados:

| Fichero | Tamaño | Matriz de importancia | KL medio frente a F32 (menor es mejor) |
|---|---|---|---|
| LFM3-1.7B-hermes-BF16.gguf | 3,47 GB | no | 0,0057 |
| LFM3-1.7B-hermes-Q8_0.gguf | 1,85 GB | no | 0,0484 |
| LFM3-1.7B-hermes-Q6_K.gguf | 1,43 GB | sí | 0,1580 |
| LFM3-1.7B-hermes-Q5_K_M.gguf | 1,26 GB | sí | 0,3081 |
| LFM3-1.7B-hermes-Q4_K_M.gguf | 1,10 GB | sí | 0,6811 |
| LFM3-1.7B-hermes-Q4_0.gguf | 1,05 GB | sí | 0,9696 |

## Arquitectura y entrenamiento

No se realizó entrenamiento, ajuste fino ni entrenamiento con cuantización consciente en este repositorio: se trata de cuantizaciones posteriores al entrenamiento de un modelo ya fusionado. El proceso documentado consta de cuatro pasos: fusión del adaptador LoRA `harness-hub/LFM3-1.7B-hermes` sobre los pesos base con la fórmula `W + (alpha / r) * B @ A`, almacenando el resultado en FP32; conversión a GGUF con `convert_hf_to_gguf.py --outtype f32` de llama.cpp b13709 (requirió renombrar una clave del tokenizer, de `extra_special_tokens` a `additional_special_tokens`, en una copia temporal); cálculo de matriz de importancia con `llama-imatrix -c 2048 -b 2048 --parse-special` sobre 503.690 tokens de trazas públicas de agentes Hermes (`lambda/hermes-agent-reasoning-traces`) más 450.000 caracteres de WikiText-2; y cuantización con `llama-quantize` desde el GGUF F32, aplicando `--imatrix` a Q6_K, Q5_K_M, Q4_K_M y Q4_0, y no a BF16 ni a Q8_0.

Las trazas empleadas para la matriz se mezclaron con semilla fija, se renderizaron con la plantilla de chat del modelo y se recortaron a 6.000 tokens por conversación; solo se usó el primero de los dos ficheros del conjunto de datos. El autor señala que Q4_0 es una cuantización convencional, no la versión con cuantización consciente (QAD) de Liquid. También se probaron variantes no publicadas sobre el modelo pi: Q4_K_M sin matriz de importancia obtuvo 0,118 frente a 0,097 con ella, y mantener los embeddings de tokens a 8 bits apenas cambió el resultado (Q4_K_M 0,096, Q4_0 0,152) a cambio de ficheros un 4-6 % más grandes. La decodificación especulativa con los borradores DSpark y DFlash2 de Liquid se describe como experimental: cargan y se ejecutan, pero en pruebas sobre CUDA alteraron las salidas greedy, incluso lejos de empates, y el mismo comportamiento apareció con el GGUF base de Liquid, por lo que la causa es desconocida.

## Capacidades

- Generación de texto conversacional con plantilla de chat aplicada mediante `--jinja`.
- Ajuste orientado a trazas de razonamiento de agentes (adaptador Hermes fusionado sobre el modelo base).
- Uso previsto con agentes y ejecución multipaso, según la recomendación del autor de emplear Q8_0 como opción por defecto para uso con agentes.
- Ventana de contexto de 32.768 tokens en la configuración de servidor de ejemplo.
- Compatibilidad con endpoints (tag `endpoints_compatible` en el Hub).
- No se documentan capacidades de visión, audio, tool calling explícito ni modos de razonamiento con etiquetas think en la información disponible.

## Casos de uso

- Asistente conversacional local en estación de trabajo: con Q8_0 (1,85 GB) y 32.768 tokens de contexto se puede servir una conversación multi-turno con `llama-server -hf ... --jinja -c 32768`, manteniendo el histórico completo de sesiones largas en memoria de una GPU de consumo.
- Agente de automatización de tareas en local: el adaptador está entrenado sobre trazas de razonamiento de agentes Hermes, y el autor recomienda Q8_0 precisamente para este escenario, por lo que encaja en bucles de decisión y ejecución de pasos encadenados con baja temperatura (`--temp 0.1`, `--top-k 50`, `--repeat-penalty 1.1` como ajustes de referencia).
- Prototipado de pipelines de razonamiento con presupuesto de memoria reducido: Q4_K_M (1,10 GB, KL 0,6811) o Q5_K_M (1,26 GB, KL 0,3081) permiten iterar sobre el comportamiento del modelo en máquinas con 2-4 GB de VRAM o incluso en CPU, a cambio de una deriva medible frente a F32.
- Evaluación comparativa de cuantizaciones: el repositorio publica KL medio frente a F32 para los seis ficheros, lo que permite elegir el compromiso tamaño/fidelidad con un criterio numérico en lugar de por intuición, útil en equipos que calibran despliegues de modelos pequeños.
- Inferencia en el borde o en portátiles sin GPU dedicada: Q4_0 (1,05 GB) y Q4_K_M caben en memoria RAM compartida y se ejecutan con llama.cpp en CPU, adecuados para demos offline y pruebas de integración.
- Integración en herramientas tipo Ollama o scripts de CI que validen respuestas del modelo: el formato GGUF y la plantilla Jinja hacen que el artefacto sea consumible por los runtimes habituales sin conversión adicional.
- Generación de código y texto técnico asistido: la pipeline declarada es `text-generation` y el modelo base es una familia de 1,7B; se puede usar como autocompletado o redacción asistida en local, siempre que se asuma el techo de capacidad de un modelo de ese tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que ninguna cuantización se ha evaluado en tareas y que una prueba piloto de 10 tareas sobre los ficheros Q8_0 solo verificó que el entorno de test funciona, por lo que no se reporta como resultado. Las únicas métricas publicadas son de deriva probabilística (KL medio frente a F32 con `llama-perplexity --kl-divergence`, contexto 2048, sobre 49.627 tokens de trazas Hermes reservadas y no usadas para calibración), recogidas en la tabla de especificaciones. El autor advierte que la KL no es una puntuación de tarea y que solo debe compararse entre cuantizaciones de este mismo modelo.

## Requisitos de hardware

- VRAM mínima estimada para inferencia: unos 3,5 GB para BF16 (3,47 GB de pesos más caché KV y overhead), unos 1,9 GB para Q8_0 (1,85 GB) y en torno a 1,1-1,4 GB para Q4_K_M, Q4_0 y Q5_K_M. Cálculo estimado a partir del tamaño de los ficheros; con contexto de 32.768 tokens la caché KV añade memoria adicional no cuantificada en la información disponible.
- GPU recomendadas: no se especifican en la información proporcionada. El ejemplo de servidor usa `--jinja -c 32768` sin indicar hardware; el autor menciona pruebas en CUDA únicamente en el contexto de decodificación especulativa.
- GPU de consumo: por tamaño de pesos, todas las cuantizaciones caben en tarjetas con 4 GB o más de VRAM (por ejemplo, RTX 3050, RTX 4060, RTX 3060) y también en equipos Apple Silicon con memoria unificada; la cifra exacta a 32K de contexto debe validarse en el hardware concreto.
- Opciones de despliegue: `llama.cpp` (conversión y cuantización realizadas con la build b13709), `llama-server` con `--jinja`, y cualquier runtime compatible con GGUF. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles. El autor advierte que la decodificación especulativa con DSpark y DFlash2 (por ejemplo `--spec-type draft-dflash2 --spec-draft-n-max 7`) es experimental y altera las salidas greedy en CUDA, por lo que debe evitarse si se requiere reproducibilidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| caentzminger/LFM3-1.7B-hermes-GGUF (este) | 1,7288B | 32.768 tokens en config de ejemplo | Sin benchmarks de tarea; KL frente a F32 publicada por cuantización | LFM Open License v1.0 | GGUF en Hugging Face |
| LiquidAI/LFM3-1.7B | 1,7B (familia) | no disponible | no disponible en la información proporcionada | LFM Open License v1.0 (según el repositorio base) | Pesos originales en Hugging Face |
| caentzminger/LFM3-1.7B-hermes | 1,7288B | no disponible | no disponible en la información proporcionada | LFM Open License v1.0 | Pesos fusionados en FP32/safetensors en Hugging Face |
| harness-hub/LFM3-1.7B-hermes | adaptador LoRA sobre LFM3-1.7B | no disponible | Resultados y limitaciones del adaptador en su model card | no disponible | Adaptador LoRA en Hugging Face |

Los modelos comparables más directos son las otras variantes de la misma familia LFM3-1.7B; no se dispone de datos que permitan comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- No hay evaluación en tareas de ninguna cuantización: la única métrica es la divergencia KL frente a F32, que mide deriva de probabilidades y no calidad.
- El autor no comprobó si las trazas públicas usadas para calibrar se solapan con los datos de entrenamiento del adaptador.
- La decodificación especulativa con DSpark y DFlash2 cambia las salidas greedy en CUDA; se recomienda ejecutar sin borrador para obtener comportamiento reproducible.
- Q4_0 es una cuantización estándar, no la variante con cuantización consciente (QAD) de Liquid, por lo que su comportamiento puede diferir del publicado por el fabricante.
- Licencia LFM Open License v1.0: es una licencia `other` que debe revisarse antes de cualquier uso comercial; los ficheros están modificados respecto al modelo base.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; debe asumirse el riesgo habitual de un modelo de 1,7B, especialmente en contextos largos.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingüe más allá del inglés de las trazas de entrenamiento.
- No se documenta soporte de tool calling nativo ni de visión; cualquier uso agéntico debe validarse empíricamente.
- El tamaño del repositorio (10,2 GB) incluye todas las variantes; descargar solo el fichero necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/caentzminger/LFM3-1.7B-hermes-GGUF
- Modelo base fusionado: https://huggingface.co/caentzminger/LFM3-1.7B-hermes
- Modelo base original: https://huggingface.co/LiquidAI/LFM3-1.7B
- Adaptador LoRA: https://huggingface.co/harness-hub/LFM3-1.7B-hermes
- Borrador especulativo DSpark: https://huggingface.co/LiquidAI/LFM3-1.7B-DSpark-GGUF
- Borrador especulativo DFlash2: https://huggingface.co/LiquidAI/LFM3-1.7B-DFlash2-GGUF
- Conjunto de datos de trazas: https://huggingface.co/datasets/lambda/hermes-agent-reasoning-traces
- WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
