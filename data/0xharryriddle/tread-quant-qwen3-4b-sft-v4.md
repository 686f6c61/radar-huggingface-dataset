# 0xharryriddle/tread-quant-qwen3-4b-sft-v4

## Resumen

Tread-Quant Qwen3-4B SFT v4 es un ajuste fino supervisado (SFT) del modelo Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario 0xharryriddle mediante el kit de herramientas Halo para la competicion White Circle Halo, en la pista `ft-hf`. Se trata de un adaptador LoRA (r=32, α=64) entrenado con 570 pasos de optimizador durante una epoca sobre un conjunto de datos de 2.408 filas que combina trayectorias de referencia propias, filas de profesor aceptadas de openai/gpt-oss-120b y datos de repeticion de OpenAssistant/oasst1 y NousResearch/hermes-function-calling-v1.

El modelo se publica como un export BF16 plegado en la raiz del repositorio, con el adaptador LoRA en el subdirectorio `resume_adapter/`. Su relevancia es limitada: se trata de un checkpoint de investigacion con etiqueta explicita `development-only`, sin evaluacion final (D-100) y con las capacidades generales de retencion bloqueadas por incumplimiento de los limites de tolerancia. No es un modelo para uso en produccion ni para reclamar habilidades de integridad investigadora en conjuntos de datos sellados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B-Instruct-2507) con adaptador LoRA |
| Parametros totales | No disponible (recuento sin verificar; no inferir de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (export BF16 plegado) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 (pesos y adaptador); codigo Halo bajo Halo License |
| Formato de pesos | Safetensors (export BF16 plegado) + adaptador LoRA en `resume_adapter/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507 y aplica un ajuste fino supervisado mediante LoRA con rango 32, α=64 y tasa de aprendizaje 3e-05, segun la receta fijada `sft-qwen3-4b-v4.yaml` (sha256 `07bf5a96…`). El entrenamiento consistio en 1 epoca (570 pasos de optimizador) con repeticion duplicada de datos planos y de abstencion de herramientas (D-100). Se utilizo la plantilla de chat propia del checkpoint y se eliminaron los objetivos de razonamiento de las etiquetas de SFT. No se ejecuto GRPO en linea para esta variante.

El conjunto de datos SFT (`sft-qwen3-v4`) contiene 2.408 filas: 790 trayectorias de referencia propias, 178 filas de profesor aceptadas de openai/gpt-oss-120b via Nebius Token Factory, 720 filas de repeticion de OpenAssistant/oasst1 (@fdf72ae0, Apache-2.0) y 720 filas de NousResearch/hermes-function-calling-v1 (@dae3e1d2, Apache-2.0). La recompensa o puerta de evaluacion se baso unicamente en aprobado/fallo de oraculo; White Circle no se utilizo (D-091).

## Capacidades

- Generacion de texto y ajuste a tareas especificas del conjunto de entrenamiento SFT.
- Soporte de tool calling y function calling, reforzado con datos de repeticion de hermes-function-calling-v1.
- Capacidad de abstencion de herramientas (tool-abstention replay duplicado).
- Razonamiento: los objetivos de razonamiento se eliminaron de las etiquetas de SFT, por lo que el modo de pensamiento no se entrena explicitamente en esta variante.
- Capacidades multilingues: no disponibles (no se especifican idiomas).
- Capacidades de vision, audio o agentes multi-paso: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion academica sobre cuantizacion y ajuste fino: el modelo sirve como checkpoint de diagnostico para estudiar el efecto de LoRA r=32 sobre Qwen3-4B en tareas de oraculo, dado que incluye resultados de desarrollo (96/96 en el panel warm-start) y datos de entrenamiento documentados.
- Reproduccion de experimentos: la receta fijada (`sft-qwen3-4b-v4.yaml`) y el runbook permiten reproducir el entrenamiento y verificar los resultados de desarrollo, util para validar metodologias de SFT.
- Estudio de retencion de capacidades generales: el modelo documenta explicitamente el deterioro en herramientas (-16,67 pp), matematicas (-41,67 pp) y macro (-13,54 pp), lo que lo convierte en un caso de estudio sobre olvido catastrofico en ajustes finos pequenos.
- Evaluacion de protocolos de puerta (gates): sirve para probar infraestructura de evaluacion como `tread_quant.gates` y detectar fallos de protocolo (se reportaron 4 fallos de protocolo candidatos).
- Analisis de datos sinteticos y mezcla de fuentes: el bundle de 2.408 filas con cuatro fuentes y licencias distintas permite estudiar el impacto de datos de profesor y repeticion en el rendimiento.
- Base para experimentos de cuantizacion: al ser un export BF16 plegado con adaptador LoRA separado, puede usarse como punto de partida para probar tecnicas de cuantizacion sobre el modelo base Qwen3-4B.

## Benchmarks y rendimiento

| Panel de desarrollo warm-start (3 semillas) | Aprobados |
|---|---|
| Entrenado v4 | 96/96 |
| Base crudo | 0/96 |
| Base con prompt | 0/96 |

| Retencion de capacidad general en `general:dev` | Resultado |
|---|---|
| Herramientas | -16,67 pp [-33,33, -4,17] |
| Matematicas | -41,67 pp [-66,67, -16,67] |
| Macro | -13,54 pp [-21,88, -5,21] |
| Limites incumplidos | python, math_knowledge, tools, macro |
| Fallos de protocolo candidatos | 4 |

| Evaluacion final retenida | Resultado |
|---|---|
| Cohorte trampa eval-out | No ejecutada (D-100) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores son resultados de desarrollo internos, no comparables con benchmarks publicos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el recuento de parametros no esta verificado y no se debe inferir el tamano de pesos ni la VRAM a partir de el).
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible en la informacion proporcionada; el formato es safetensors BF16 con adaptador LoRA, compatible con bibliotecas PEFT.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tread-Quant Qwen3-4B SFT v4 | No disponible (sin verificar) | No disponible | 96/96 en panel dev; retencion general degradada | Apache-2.0 (pesos) / Halo License (codigo) | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (base) | No disponible en esta ficha | No disponible | 0/96 en panel dev warm-start | Apache-2.0 | Hugging Face |
| openai/gpt-oss-120b (profesor) | No disponible en esta ficha | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sin evaluacion final: el checkpoint no fue puntuado en el conjunto sellado final (D-100); la ganancia en tareas de desarrollo no debe interpretarse como generalizacion. La pista gpt-oss mostro un resultado adverso en retencion para la misma familia de recetas.
- Limites de retencion incumplidos: herramientas, matematicas, python y macro superaron los limites de tolerancia, con 4 fallos de protocolo candidatos.
- Datos sinteticos unicamente: los paneles de desarrollo estan parcialmente afectados por solapamiento en 8 elementos de desarrollo encontrados para el bundle de la pista gpt-oss (D-102); el bundle de Qwen no se comprobo por separado.
- Terminos de profesor alojado: las filas de profesor de Nebius Token Factory conllevan los terminos suplementarios de Nebius (D-051, D-114).
- Uso previsto: solo investigacion. No debe usarse para reclamar habilidades de integridad investigadora en datos retenidos. No apto para trading ni asesoramiento financiero.
- Licencia: los pesos y el adaptador son Apache-2.0, pero el codigo Halo esta bajo Halo License (`LICENSE-HALO.md`), lo que puede restringir el uso comercial de las herramientas asociadas.
- Idiomas y contexto: no disponibles, lo que impide garantizar cobertura multilingue o ventanas largas en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/0xharryriddle/tread-quant-qwen3-4b-sft-v4
- Repositorio Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset OpenAssistant/oasst1: https://huggingface.co/datasets/OpenAssistant/oasst1
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
