# Nanthasit/sakthai-context-0.5b-tools-sft-v10

## Resumen

SakThai Context 0.5B Tools SFT v10 es un adaptador LoRA (PEFT) para Qwen/Qwen2.5-0.5B-Instruct, desarrollado por Nanthasit dentro de la familia de modelos "SakThai Context" (marca "House of Sak"). El modelo se especializa en tool calling (function calling) sobre un modelo base de 0.5B parámetros, e incorpora técnicas de "zero-leak" para evitar filtración de datos entre conjuntos de evaluación y entrenamiento.

Se trata de la décima iteración (v10, versión interna 1.8.0 con "parallel_complete") de una línea de experimentos de ajuste fino supervisado (SFT) mediante LoRA/RSLoRA/QLoRA sobre el modelo base de Qwen. Según la propia model card, esta versión fue **rechazada** en el tamaño 0.5B (marcada como "v10 DONE (rejected at 0.5B)") porque sus métricas quedan por debajo de la v8 y v9 del mismo tamaño, aunque la familia mantiene versiones aceptadas como 0.5b-merged-v8.

El modelo es relevante como referencia técnica de un pipeline de ajuste de bajo coste para tool calling en modelos muy pequeños (0.5B), con benchmarks publicados tanto en el conjunto propio SakThai Bench v2 como en el Berkeley Function Calling Leaderboard (BFCL v3).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), con adaptador LoRA (PEFT) |
| Parámetros totales | Aproximadamente 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct) |
| Parámetros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | El adaptador se entrenó con QLoRA (cuantización del base durante entrenamiento); no se especifican cuantizaciones de inferencia publicadas |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA; librería `peft` de Hugging Face) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (con variantes RSLoRA y uso de QLoRA durante el entrenamiento) sobre Qwen/Qwen2.5-0.5B-Instruct. La arquitectura subyacente es la de Qwen2.5, un transformer decoder-only con atención causal estándar, pero los pesos distribuidos en este repositorio corresponden únicamente a las matrices de baja dimensión del adaptador; para usar el modelo hay que fusionarlo o cargarlo junto al modelo base.

El entrenamiento se realizó mediante supervisión de instrucciones (SFT) con la librería TRL, sobre el dataset Nanthasit/sakthai-cycle-suite-v1. La model card menciona que la versión v10 corresponde a la "v1.8.0 + parallel_complete" e incluye una técnica etiquetada como "zero-leak", orientada a garantizar que los conjuntos de evaluación (en particular herramientas "held-out") no se filtren en el entrenamiento. No se proporciona número exacto de tokens de entrenamiento, composición detallada del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional (tarea `text-generation` en pipeline).
- Tool calling / function calling: selección de herramienta y generación de argumentos en formato estructurado.
- Soporte de evaluación en BFCL v3 (Berkeley Function Calling Leaderboard), en concreto tareas no-live de selección y generación AST.
- Evaluación en conjunto propio con herramientas no vistas ("held-out tools"), con un 73.2% en n=41.
- Capacidad de razonamiento multi-paso acotada por el tamaño de 0.5B; no se declara explícitamente thinking mode ni cadena de razonamiento extendida.
- Idioma: únicamente inglés según la model card.
- No se declaran capacidades de visión, audio ni generación de código específica.

## Casos de uso

- **Asistentes con herramientas en dispositivos edge**: el adaptador se puede fusionar sobre Qwen2.5-0.5B y ejecutarse en CPU o GPU de muy baja VRAM (menos de 1 GB en cuantización FP16), lo que permite integrar tool calling en aplicaciones de escritorio o embebidas.
- **Enrutamiento de llamadas a funciones en agentes ligeros**: con un 77,25% de selección en BFCL v3 no-live, sirve como router que elige qué herramienta invocar antes de delegar en un modelo mayor, reduciendo el coste por llamada.
- **Prototipado de pipelines de agentes**: útil para experimentar con esquemas de tool calling en un modelo pequeño antes de escalar a 1.5B o 3B de la misma familia (donde las métricas AST superan el 65–77%).
- **Evaluación comparativa de técnicas de ajuste fino**: la familia publica versiones v1 a v10 con métricas comparables, lo que convierte a este adaptador en un punto de referencia para estudiar el impacto de LoRA/RSLoRA/QLoRA en modelos de 0.5B.
- **Inferencia en entornos sin GPU**: al cargar sobre Qwen2.5-0.5B-Instruct y cuantizar a 4 bits en GGUF o vLLM, cabe en CPU con latencias de decenas de milisegundos por token en máquinas modernas; adecuado para pruebas y desarrollo local.
- **Generación de argumentos JSON en formularios conversacionales**: extracción de parámetros tipados a partir de diálogo en inglés, con validación posterior en el servidor, gracias a la especialización del adaptador en tool calling.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`):

| Benchmark | Métrica | Valor |
|---|---|---|
| SakThai Bench v2 | Overall Selection | 83,6 |
| SakThai Bench v2 | Overall Strict | 31,0 |
| SakThai Bench v2 | Held-Out Tools (n=41) | 73,2 |
| BFCL v3 (n=1240) | Non-Live Selection | 77,25 |
| BFCL v3 (n=1240) | Non-Live AST | 44,44 |
| BFCL v3 (n=1240) | Overall AST | 50,65 |

En el propio ranking de la familia (model card), esta versión v10 queda por debajo de `0.5b-tools-sft-v8` (AST 47,6 / selección 84,4 / strict 32,0), `0.5b-tools-sft-v5` (AST 46,2 / 86,0 / 35,7) y `0.5b-tools-sft-v9` (AST 44,2 / 83,8 / 30,7), de ahí la etiqueta "rejected at 0.5B".

## Requisitos de hardware

- **VRAM estimada**: al ser un adaptador sobre un modelo de 0,5B, la inferencia completa (base + adaptador fusionado) requiere aproximadamente 1 GB en FP16, 0,5 GB en 8 bits y 0,3–0,4 GB en 4 bits.
- **GPU recomendadas**: cualquier GPU consumer sirve; RTX 3060, RTX 4060, RTX 4090 y GPUs integradas con más de 2 GB de memoria son suficientes sobradamente.
- **Consumer GPU**: sí, cabe en prácticamente cualquier GPU consumer desde 2018, y también en CPU (con llama.cpp o similar, si se fusiona y cuantiza a GGUF).
- **Opciones de despliegue**: vLLM, TGI, llama.cpp (tras fusionar y convertir), Ollama (tras fusión y conversión), así como carga directa con `peft` + `transformers` para prototipado.
- **Latencia y throughput**: no disponibles en la información proporcionada; por el tamaño del modelo, se espera decenas de miles de tokens por segundo en GPU consumer y decenas de tokens por segundo en CPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | BFCL v3 AST | Licencia | Formato |
|---|---|---|---|---|---|
| sakthai-context-0.5b-tools-sft-v10 (este) | 0,5B + LoRA | No disponible | 44,44 (no-live) | Apache 2.0 | PEFT safetensors |
| sakthai-context-0.5b-tools-sft-v9 | 0,5B + LoRA | No disponible | 44,2 (no-live) | Apache 2.0 | PEFT safetensors |
| sakthai-context-0.5b-merged-v8 | 0,5B (fusionado) | No disponible | 47,6 (no-live) | Apache 2.0 | safetensors + GGUF |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B + LoRA | No disponible | 65,6 (no-live) | Apache 2.0 | PEFT safetensors |
| sakthai-context-3b-merged-v6 | 3B (fusionado) | No disponible | 77,3 (no-live) | Apache 2.0 | safetensors + GGUF |

Frente a alternativas de otros autores del mismo tamaño (por ejemplo Qwen2.5-0.5B-Instruct base o adaptadores específicos de tool calling publicados por terceros), no se dispone de comparativas oficiales en la información proporcionada. La comparativa natural dentro del ecosistema es con la propia familia SakThai, donde versiones más recientes (v9) o el modelo fusionado v8 ofrecen mejores números al 0.5B, y donde el escalado a 1.5B o 3B supone mejoras de +20 a +30 puntos en AST BFCL.

## Limitaciones y advertencias

- **Modelo rechazado por el propio autor**: la model card etiqueta esta versión como "v10 DONE (rejected at 0.5B)", por lo que existen alternativas en la misma familia con mejores métricas (v8 y v9 al 0.5B, o 1.5B/3B).
- **Rendimiento limitado en generación AST**: 44,44 en BFCL v3 no-live y 31,0 en strict indican una fiabilidad baja de la salida exacta de argumentos, típica de modelos de 0.5B; requiere validación posterior del esquema.
- **Solo inglés**: el modelo no declara soporte multilingüe; su uso en castellano u otros idiomas puede degradar el rendimiento de tool calling.
- **Riesgo de alucinación**: en modelos de 0.5B se espera una tasa notable de elección errónea de herramienta o generación de argumentos inventados, especialmente con esquemas complejos.
- **Requisito de fusionado**: al ser un adaptador LoRA, requiere cargar el modelo base Qwen2.5-0.5B-Instruct; el uso en herramientas tipo Ollama o llama.cpp exige fusionar el adaptador y convertirlo a GGUF.
- **Licencia**: Apache 2.0 permite uso comercial con atribución; el modelo base Qwen2.5-0.5B-Instruct está bajo su propia licencia Apache 2.0, sin restricciones adicionales conocidas.
- **Benchmarks no verificados**: todas las métricas figuran como `verified: false`; conviene reevaluar en el caso de uso concreto antes de desplegar en producción.
- **Contexto no documentado**: no se especifica la ventana de contexto; si el modelo base Qwen2.5-0.5B-Instruct mantiene sus 32.768 tokens nativos, no hay confirmación de que el adaptador preserve el rendimiento en ventanas largas, por lo que se recomienda validar en longitudes superiores a 4K tokens.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v10
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Bench propio: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Berkeley Function Calling Leaderboard (dataset de evaluación): https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
- Versión anterior recomendada al 0.5B (fusionada): https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Versión aceptada más reciente al 0.5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v9
- Versión insignia al 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v6
