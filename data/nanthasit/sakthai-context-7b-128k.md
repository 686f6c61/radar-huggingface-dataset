# Nanthasit/sakthai-context-7b-128k

## Resumen

SakThai Context 7B 128K es un ajuste fino (fine-tuning) del modelo Qwen2.5-7B-Instruct orientado a tool calling, function calling y uso como agente conversacional. Lo desarrolla el autor Nanthasit dentro de la familia SakThai (House of Sak), y se distribuye bajo licencia Apache 2.0 en Hugging Face.

El modelo parte de la arquitectura Qwen2 de 7B parametros y se ha entrenado con QLoRA sobre un conjunto de datasets propios (sakthai-combined-v6, v7 y sakthai-irrelevance-supplement), con el objetivo de mejorar la seleccion y ejecucion de herramientas en tareas de agente. La variante 128K anade una receta de extension de contexto mediante YaRN para alcanzar 128.000 tokens, aunque el propio autor advierte que esta receta de contexto largo esta en progreso y que para uso inmediato se recomienda el modelo base ajustado `sakthai-context-7b-merged`.

Es relevante porque combina un backbone ampliamente validado (Qwen2.5-7B) con un ajuste especifico para agentes y tool calling, ejecutable en una unica GPU Tesla T4 (unos 5,6 GB de VRAM en cuantizacion), lo que lo hace accesible para despliegues en hardware modesto. El repositorio concreto `sakthai-context-7b-128k` aloja principalmente la configuracion y los scripts de adaptacion YaRN, no los pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con extension de contexto YaRN |
| Parametros totales | 7B (aproximado; derivado de Qwen2.5-7B-Instruct) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (extension YaRN; el modelo merged de referencia usa 32K) |
| Tipos de cuantizacion | No disponible (el modelo merged de referencia ofrece safetensors y GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repositorio de configuracion y scripts YaRN; los pesos completos estan en `sakthai-context-7b-merged`) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen2.5-7B-Instruct, un transformer decoder-only denso de la familia Qwen2, con atencion de contexto extendido mediante YaRN (Yet another RoPE extensioN) para escalar la ventana hasta 128.000 tokens. El ajuste se realizo mediante QLoRA y posteriormente se fusiono (merged) con el modelo base para producir pesos completos.

El entrenamiento utiliza tres datasets propios del autor: `Nanthasit/sakthai-combined-v6`, `Nanthasit/sakthai-combined-v7` y `Nanthasit/sakthai-irrelevance-supplement`, orientados a tareas de seleccion de herramientas, llamadas a funciones y deteccion de irrelevancia (cuando no debe invocarse ninguna herramienta). No se especifica el numero exacto de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO. El repositorio incluye un script de adaptacion (`yarn-128k-adapt.py`) y configuraciones de tokenizador para la extension de contexto.

## Capacidades

- Generacion de texto conversacional en ingles con formato instruct.
- Tool calling y function calling: el modelo emite llamadas en etiquetas `<function_call>` a partir de firmas declaradas en `<tools>`.
- Uso como agente con razonamiento multi-paso para encadenar llamadas a herramientas.
- Seleccion de herramientas y rechazo de llamadas irrelevantes (entrenado con el dataset de irrelevancia).
- Contexto largo de hasta 128.000 tokens mediante YaRN (receta en progreso).
- Capacidad de ejecutarse en hardware modesto (una Tesla T4) con cuantizacion.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con historial extenso gracias a la ventana de 128K tokens y puede invocar APIs de consulta de pedidos o estado de cuenta mediante tool calling.
- Asistentes de agente en produccion: integrado en pipelines de orquestacion que requieren seleccionar entre multiples funciones disponibles y emitir llamadas estructuradas en `<function_call>`.
- Automatizacion de tareas con APIs externas: el modelo decide que herramienta invocar (clima, calendario, busqueda) segun la peticion del usuario, con deteccion de irrelevancia para evitar llamadas innecesarias.
- Chatbots de soporte tecnico en ingles: el ajuste instruct y la ventana larga permiten mantener contexto de documentacion o tickets extensos sin truncar.
- Prototipado de agentes en hardware de bajo coste: al caber en una T4 (~5,6 GB de VRAM), es adecuado para entornos de desarrollo y pruebas con presupuesto limitado.
- Evaluacion de pipelines de function calling: el modelo sirve como componente de referencia para comparar la precision de seleccion de herramientas frente a otros modelos de la familia SakThai.
- Procesamiento de documentos largos con invocacion de herramientas: analisis de contratos o informes extensos seguido de llamadas a funciones de extraccion o calculo.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados externamente salvo donde se indica):

| Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| Tool Calling | SakThai Bench v2 | Selection Accuracy (internal) | 57,0 | No |
| Functional Workbench | SakThai Context 7B health eval (Tesla T4, 2026-07-07) | Checks passed | 8/8 (8,0) | Si |

El autor publica ademas una tabla comparativa interna de la familia SakThai con puntuaciones BFCL v3 Non-Live AST (1.240 filas, externo):

| Modelo | Tamano | BFCL v3 AST | bench-v2 selection |
|---|---|---|---|
| sakthai-context-3b-merged-v3 | 3B | 74,3% | 88,6% |
| sakthai-context-1.5b-tools-sft-v3 | 1,5B | 61,4% | 90,2% |
| sakthai-context-0.5b-merged-v8 | 0,5B | 47,6% | 84,4% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,6 GB en cuantizacion (dato del autor para el modelo merged de referencia en una Tesla T4).
- GPU recomendadas: Tesla T4 (validada por el autor), y por capacidad, A100, H100, RTX 4090 o RTX 3090 para mayor throughput.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM en cuantizacion (por ejemplo RTX 3060 Ti, RTX 4060 Ti, RTX 4070).
- Opciones de despliegue: transformers (libreria declarada); el modelo merged de referencia ofrece GGUF, compatible con llama.cpp y Ollama. No se confirma soporte de vLLM o TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Context 7B 128K | 7B | 128K (YaRN, en progreso) | Selection Accuracy 57,0 (interno); 8/8 checks funcionales | Apache 2.0 | Hugging Face (config y scripts; pesos en `sakthai-context-7b-merged`) |
| Qwen2.5-7B-Instruct (base) | 7B | 32K nativo | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| SakThai Context 3B Merged v3 | 3B | No disponible | BFCL v3 AST 74,3%; bench-v2 88,6% | Apache 2.0 | Hugging Face |
| SakThai Context 1.5B Tools SFT v3 | 1,5B | No disponible | BFCL v3 AST 61,4%; bench-v2 90,2% | Apache 2.0 | Hugging Face (adaptador LoRA) |

## Limitaciones y advertencias

- El repositorio `sakthai-context-7b-128k` contiene configuracion y scripts de adaptacion YaRN, no los pesos completos; para ejecutar el modelo hay que usar `sakthai-context-7b-merged`.
- La receta de contexto largo de 128K esta marcada como "en progreso" por el autor; el modelo merged de referencia opera con 32K.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Riesgo de alucinacion inherente a modelos de 7B; los benchmarks internos (Selection Accuracy 57,0) no estan verificados externamente.
- El rendimiento en tool calling es inferior al de otros modelos de la misma familia mas pequenos (3B: 74,3% BFCL v3 AST), por lo que conviene validar la eleccion del modelo segun la tarea.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y atribucion.
- No se dispone de datos sobre sesgos, latencia en produccion ni cuantizaciones validadas para esta variante concreta.

## Enlaces

- Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-7b-128k
- Modelo merged de referencia: https://huggingface.co/Nanthasit/sakthai-context-7b-merged
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset combined v6: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v6
- Dataset combined v7: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v7
- Dataset irrelevance supplement: https://huggingface.co/datasets/Nanthasit/sakthai-irrelevance-supplement
- Coleccion SakThai Model Family: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Perfil del autor: https://huggingface.co/Nanthasit
- GitHub del autor: https://github.com/beer-sakthai
