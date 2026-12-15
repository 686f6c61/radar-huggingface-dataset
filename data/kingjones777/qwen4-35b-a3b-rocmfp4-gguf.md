# kingjones777/Qwen4-35B-A3B-ROCmFP4-GGUF

## Resumen

Qwen4-35B-A3B-ROCmFP4-GGUF es una cuantización en formato GGUF de 4 bits del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario kingjones777. El modelo base es un MoE de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, con capacidades de visión, tool calling y un mecanismo de decodificación especulativa MTP (multi-token prediction). Esta build está optimizada específicamente para hardware AMD "Strix Halo", en concreto el Ryzen AI Max+ 395 con GPU integrada gfx1151 y memoria unificada de 128 GiB.

La particularidad de esta cuantización es que emplea tipos de tensor ROCmFP4 (tipos GGUF 100 y superiores) y una matriz de importancia (imatrix), lo que la hace incompatible con llama.cpp estándar. Requiere el motor Super ROC (release 0.22.7 o posterior), un servidor HTTP compatible con la API de OpenAI desarrollado por el mismo autor. El interés actual de esta ficha radica en que demuestra la viabilidad de ejecutar un MoE de 35B en un chip integrado AMD con velocidades de generación cercanas a 100 tok/s, un caso de uso emergente para inferencia local en equipos compactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer con MTP y visión; arquitectura GGUF `qwen4exp` |
| Parametros totales | 35B (según el nombre del modelo base; recuento sin verificar) |
| Parametros activos | aproximadamente 3B |
| Longitud de contexto | no disponible (se han medido prompts de hasta 36.061 tokens, pero no se declara la ventana máxima) |
| Tipos de cuantizacion | ROCmFP4 (tipos GGUF 100+), 4 bits, con imatrix |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer de tipo mixture of experts con 35B parámetros totales y aproximadamente 3B activos por token. Incorpora un cabezal de predicción multi-token (MTP) que actúa como drafter para decodificación especulativa con verificación exacta, y soporta entrada de imágenes (visión) además de tool calling. La arquitectura declarada en el GGUF es `qwen4exp`.

Esta build concreta no reentrena el modelo: parte del GGUF en BF16 y de la matriz de importancia publicados en el repositorio oficial ggml-org/Qwen4-35B-A3B-GGUF, y aplica una cuantización ROCmFP4 con imatrix orientada a gfx1151. El autor reporta que la perplejidad resultante es un 1,0 % superior a la del Q4_K_M oficial en un texto técnico largo y un 0,7 % inferior en WikiText-2; con el overlay opcional, 0,6 % superior y 0,5 % inferior respectivamente. No se dispone de datos sobre el dataset de entrenamiento del modelo base (número de tokens, composición, RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento en un MoE de 35B con 3B activos.
- Soporte de visión (entrada de imágenes), según los tags y la model card.
- Tool calling / function calling, expuesto por el servidor Super ROC.
- Decodificación especulativa mediante MTP con verificación exacta.
- Modo thinking (las mediciones se realizan con thinking desactivado; la model card menciona etiquetas think).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Servidor HTTP compatible con la API de OpenAI, con caché de prompt.

## Casos de uso

- Inferencia local en Ryzen AI Max+ 395: el modelo está calibrado para gfx1151 con 128 GiB de memoria unificada, donde alcanza 2.917 tok/s de prompt processing y 95,5 tok/s de generación con prompts de 942 tokens. Es adecuado para desarrolladores que quieran un MoE de 35B en un equipo compacto sin GPU dedicada.
- Asistente de código en estación de trabajo AMD: con tool calling y contexto medido de hasta 36.061 tokens, puede integrarse en un servidor local compatible con OpenAI para autocompletado y refactorización en editores.
- Procesamiento de documentos largos: el rendimiento se mantiene estable (3.059 tok/s de prompt y 100,4 tok/s de generación a 36.061 tokens), lo que permite resumir o consultar textos técnicos extensos en local.
- Análisis de imágenes con texto: el soporte de visión permite describir capturas, diagramas o documentos escaneados dentro del mismo pipeline de generación.
- Agentes multi-paso con herramientas: el tool calling y el MTP con verificación exacta facilitan bucles de agente con llamadas a funciones y respuestas reproducibles.
- Evaluación de cuantizaciones: útil para investigadores que comparen ROCmFP4 frente a Q4_K_M en perplejidad y velocidad sobre el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo reporta métricas de velocidad y perplejidad:

| Metrica | ROCmFP4 + overlay | Q4_K_M oficial |
|---|---|---|
| Prompt 942 tok (prompt / gen) | 2.917,6 / 95,5 tok/s | 2.545,5 / 98,3 tok/s |
| Prompt 2.112 tok | 3.255,3 / 93,8 tok/s | 2.797,6 / 88,5 tok/s |
| Prompt 9.141 tok | 3.081,6 / 93,7 tok/s | 2.699,0 / 100,9 tok/s |
| Prompt 36.061 tok | 3.059,3 / 100,4 tok/s | 2.664,1 / 92,2 tok/s |
| Perplejidad long6k (prompt / token a token) | 5,1271 / 5,1191 | 5,0726 / 5,0927 |

Mediciones en Ryzen AI Max+ 395, Super ROC 0.22.8, ROCm 7.2.4, 128 GiB, thinking off, 256 tokens generados, media de 2 ejecuciones.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 35,6 GB; el archivo principal es una cuantización de 4 bits de un modelo de 35B, por lo que se necesita memoria unificada o VRAM del orden de 36 GB o más, aunque el dato exacto de VRAM no está declarado.
- GPU recomendadas: AMD Ryzen AI Max+ 395 con GPU integrada gfx1151 (Strix Halo); es el único hardware medido en la model card.
- Cabe en GPU consumer: no consta en GPU NVIDIA o AMD dedicadas; el diseño está orientado a memoria unificada de 128 GiB.
- Opciones de despliegue: Super ROC 0.22.7 o posterior (obligatorio, por los tipos GGUF 100+); llama.cpp estándar no reconoce estos tipos de tensor.
- Latencia y throughput: 2.917,6 tok/s de prompt y 95,5 tok/s de generación a 942 tokens; 3.059,3 / 100,4 tok/s a 36.061 tokens. Frente a llama.cpp Vulkan (801 / 66,5 tok/s) y ROCm (1.004 / 60,2 tok/s) en el Q4_K_M oficial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B ROCmFP4 (esta ficha) | 35B / 3B activos | no disponible | 2.917,6 / 95,5 tok/s (942 tok) | apache-2.0 | GGUF, requiere Super ROC |
| Qwen4-35B-A3B Q4_K_M oficial (ggml-org) | 35B / 3B activos | no disponible | 2.545,5 / 98,3 tok/s (942 tok) | apache-2.0 | GGUF, llama.cpp y Super ROC |
| Qwen4-35B-A3B Q4_K_M en llama.cpp ROCm | 35B / 3B activos | no disponible | 1.004 / 60,2 tok/s (3.231 tok) | apache-2.0 | GGUF, llama.cpp |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Incompatibilidad con llama.cpp estándar: los tipos de tensor ROCmFP4 (GGUF 100+) solo los sirve Super ROC 0.22.7 o posterior; releases anteriores a 0.22.6 podían calcular mal parte de un prompt si otro programa usaba la GPU.
- Dependencia de un motor poco extendido (Super ROC) y de un hardware concreto (gfx1151); el rendimiento fuera de Ryzen AI Max+ 395 no está medido.
- Perplejidad ligeramente superior al Q4_K_M oficial (1,0 % en texto técnico largo), con la contrapartida de menor perplejidad en WikiText-2.
- El recuento de parámetros del modelo base no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Riesgo de alucinación y sesgos: no hay datos publicados en la información disponible.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los pesos derivados deben cumplir las condiciones del repositorio original.
- La model card advierte de que las mediciones se hicieron con thinking desactivado; el comportamiento con thinking activado no está caracterizado.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Qwen4-35B-A3B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF oficial: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Motor Super ROC: https://github.com/kingjones30/superroc
