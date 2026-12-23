# Hooshaai/aegis-qwen-1.5b-orpo-antisyc

## Resumen

Hooshaai/aegis-qwen-1.5b-orpo-antisyc es un adaptador LoRA/PEFT publicado por Hoosha AI sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. Su objetivo es reducir la adulacion (sycophancy) del modelo, es decir, la tendencia a dar la razon al usuario cuando este plantea una premisa sesgada o adversarial. El adaptador se ha entrenado con Odds Ratio Preference Optimization (ORPO) sobre el dataset Hooshaai/aegis-anti-sycophancy, dentro de la linea de investigacion AEGIS de la organizacion, centrada en robustez epistemica y anti-sycophancy.

El modelo hereda del base Qwen2.5-1.5B-Instruct una arquitectura transformer decoder-only de 1.500 millones de parametros, con una ventana de contexto nativa de 32.768 tokens (ampliable a 131.072 en la familia Qwen2.5). El adaptador es de tipo LoRA con rango 16 y alpha 16, y se distribuye como pesos PEFT en safetensors, por lo que requiere cargar primero el modelo base y aplicar el adaptador encima.

Es relevante ahora porque la adulacion es un fallo de alineacion dificil de medir y de corregir, y este checkpoint propone una receta concreta (ORPO sobre pares de preferencia anti-sycophancy) sobre un modelo pequeno y desplegable en hardware de consumo. No obstante, el propio autor lo marca como experimental y sin benchmarks reproducibles publicados, por lo que debe tratarse como una pieza de investigacion mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 1.500 millones (modelo base Qwen2.5-1.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens nativos en Qwen2.5 (hasta 131.072 en la familia) |
| Tipos de cuantizacion | no disponible en la model card; el base admite bfloat16, float16, int8 e int4 (GPTQ/AWQ/GGUF) |
| Idiomas soportados | ingles (segun la model card); el base Qwen2.5 soporta multilingue |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; requiere el base en safetensors) |
| Rango LoRA (r) | 16 |
| LoRA alpha | 16 |
| LoRA dropout | 0.05 |
| Modo de inferencia | inference_mode: true |
| Dataset de alineacion | Hooshaai/aegis-anti-sycophancy |
| Metodo de alineacion | ORPO (Odds Ratio Preference Optimization) |
| Tamano del repo | 0.0 GB (adaptador ligero) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 16 (dropout 0.05) montado sobre Qwen/Qwen2.5-1.5B-Instruct. Qwen2.5 es una familia de transformers decoder-only con atencion causal, RoPE, GQA (grouped-query attention) y normalizacion RMSNorm, entrenada originalmente por Alibaba Qwen con un corpus de 18 billones de tokens segun la documentacion publica de la familia. El adaptador no modifica la arquitectura, sino que anade matrices de bajo rango en las capas de atencion y MLP seleccionadas por la configuracion PEFT.

El entrenamiento de alineacion usa ORPO, un metodo de optimizacion de preferencias que combina la perdida de likelihood de la respuesta preferida con un termino de odds ratio que penaliza la respuesta rechazada, sin necesidad de un modelo de recompensa separado ni de una fase de SFT previa. Se aplica sobre el dataset Hooshaai/aegis-anti-sycophancy, disenado para pares de respuestas donde una mantiene la postura correcta frente a una premisa adversarial del usuario y la otra cede ante ella. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset, hiperparametros de optimizacion ni si hubo fases adicionales de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Qwen2.5-1.5B-Instruct.
- Razonamiento de varios pasos y matematicas basicas (capacidades del base Qwen2.5-1.5B-Instruct).
- Generacion de codigo en lenguajes habituales, con soporte de instrucciones estructuradas del base.
- Resistencia a la adulacion: el adaptador esta entrenado para no dar la razon al usuario cuando este plantea una premisa falsa o sesgada, manteniendo la correccion factual.
- Soporte de tool calling / function calling: heredado del base Qwen2.5-Instruct, que incluye plantillas de chat con soporte de herramientas.
- Capacidades de agente y razonamiento multi-paso: limitadas por el tamano de 1.5B, pero disponibles via el base.
- Capacidades multilingues: la model card declara solo ingles; el base Qwen2.5 soporta varios idiomas, aunque el adaptador no se ha evaluado en ellos.
- Modo thinking: no disponible en este adaptador (Qwen2.5-Instruct no incluye modo de razonamiento explicito con etiquetas think; eso llega en QwQ y Qwen3).

## Casos de uso

- Moderacion de afirmaciones del usuario en asistentes tecnicos: el adaptador puede usarse para que el asistente corrija premisas erroneas ("este codigo es seguro, verdad?") en lugar de validarlas, util en soporte a desarrolladores donde la adulacion induce errores en cascada.
- Evaluacion de robustez epistemica en investigacion: sirve como checkpoint de referencia para medir cuanto reduce ORPO la tasa de acuerdo con premisas adversariales frente al base sin adaptar, usando el dataset aegis-anti-sycophancy como conjunto de prueba.
- Asistentes de estudio y tutoria: en un tutor automatico, el modelo debe senalar errores conceptuales del alumno en vez de reforzarlos; el adaptador esta orientado precisamente a ese patron de interaccion.
- Revision de argumentos en entornos de debate o fact-checking asistido: el modelo puede mantener una postura critica ante afirmaciones sesgadas, con la salvedad de que su conocimiento factual esta limitado por el base de 1.5B.
- Despliegue en hardware de consumo para prototipos: al ser un adaptador sobre un modelo de 1.5B, cabe en GPUs consumer (RTX 3060/4060 en cuantizacion 4 bits) y permite iterar sobre la receta de alineacion sin infraestructura grande.
- Generacion de respuestas en pipelines de chat con contexto largo: los 32.768 tokens nativos del base permiten conversaciones multi-turno extensas, utiles en atencion al cliente donde el historial es largo y el modelo debe no ceder ante quejas o presiones del usuario.
- Base para experimentos de alineacion reproducibles: al ser MIT y PEFT, se puede reentrenar o fusionar con el base para comparar ORPO frente a DPO o RLHF en el mismo dataset anti-sycophancy.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente el estado "Experimental / Unbenchmarked" y que la evaluacion formal en held-out esta pendiente de publicacion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB en bfloat16/float16 para el base de 1.5B mas el adaptador (que anade decenas de MB); en cuantizacion 4 bits (GGUF Q4_K_M o GPTQ) baja a unos 1,0-1,5 GB.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para bfloat16; RTX 3060, RTX 4060, RTX 4090, A100, H100 son suficientes y en la mayoria de casos sobradas para el tamano.
- Cabe en GPU consumer: si, en RTX 3060/4060/4070 y superiores, e incluso en GPUs integradas con 8 GB de memoria unificada en cuantizacion 4 bits.
- Opciones de despliegue: transformers + peft (ruta oficial de la model card), vLLM y TGI tras fusionar el adaptador con el base (merge_and_unload), llama.cpp/Ollama tras convertir a GGUF, y LM Studio para pruebas locales.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; para un 1.5B en bfloat16 sobre RTX 4090 se espera del orden de decenas de tokens por segundo, pero no hay medicion publicada para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/aegis-qwen-1.5b-orpo-antisyc | 1.5B + LoRA | 32.768 | Anti-sycophancy via ORPO | MIT | Hugging Face (adaptador PEFT) |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | 32.768 | Instrucciones generales | Apache 2.0 (familia Qwen2.5) | Hugging Face |
| Qwen/Qwen2.5-1.5B (base) | 1.5B | 32.768 | Modelo base sin alinear | Apache 2.0 | Hugging Face |
| Modelos anti-sycophancy comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen en la informacion proporcionada adaptadores equivalentes de anti-sycophancy sobre Qwen2.5-1.5B con los que comparar directamente; la comparativa natural es contra el propio base Qwen2.5-1.5B-Instruct sin adaptar, que es el punto de partida de la receta.

## Limitaciones y advertencias

- Estado experimental: la model card declara "Experimental / Unbenchmarked"; no hay evaluacion held-out publicada, por lo que no se puede afirmar que reduzca la sycophancy sin degradar otras capacidades.
- Riesgo de alucinacion: heredado del base de 1.5B, con conocimiento factual limitado; el adaptador no corrige errores factuales, solo la tendencia a ceder ante premisas del usuario.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el base Qwen2.5 tiene sesgos documentados en su model card original.
- Limitaciones de idioma: la model card declara solo ingles; el comportamiento del adaptador en castellano u otros idiomas no esta evaluado.
- Restricciones de licencia: el adaptador es MIT, pero el modelo base Qwen2.5-1.5B-Instruct se distribuye bajo Apache 2.0, por lo que el uso comercial debe cumplir ambas licencias.
- Caveat de despliegue: al ser un adaptador PEFT, no es un modelo autonomo; hay que cargar el base y aplicar el adaptador, o fusionarlos antes de exportar a GGUF/vLLM.
- Riesgo de sobrecorreccion: un adaptador entrenado para no dar la razon puede volverse excesivamente confrontacional en conversaciones normales; no hay datos publicados sobre ese trade-off.
- El repo tiene tamano 0.0 GB y 47 descargas, lo que sugiere un checkpoint ligero y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/aegis-qwen-1.5b-orpo-antisyc
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de alineacion: https://huggingface.co/datasets/Hooshaai/aegis-anti-sycophancy
- Space de evaluacion: https://huggingface.co/spaces/Hooshaai/RL_AEGIS
- Organizacion Hoosha AI: https://huggingface.co/Hooshaai
- GitHub: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Politica de uso de IA del autor: https://tahamajlesi.me/ai-policy/
