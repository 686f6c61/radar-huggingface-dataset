# divagr1925/Qwen3-4B-Layer20

## Resumen

Layer 20 es un adaptador ligero sobre Qwen3-4B que convierte el modelo base en un sistema híbrido de decisión y generación. Desarrollado por Divyansh Agrawal (usuario divagr1925), añade una cabeza de salida temprana en la capa 20 del transformer y un adaptador LoRA conmutable que se activa únicamente cuando la decisión requiere razonamiento adicional. El resultado es un único artefacto de 85 MB adicionales sobre un modelo de 8 GB que puede elegir entre opciones sin generar texto, razonar brevemente antes de elegir, o comportarse como el Qwen3-4B original sin modificar sus pesos.

La propuesta resuelve un problema práctico en agentes y sistemas de enrutamiento: cuando el software debe seleccionar una opción entre varias, un LLM convencional gasta tokens generando texto innecesario. Layer 20 permite salidas tempranas en la capa 20 (de las 36 totales del modelo base), evitando ejecutar las 16 capas restantes en decisiones claras. Es relevante porque demuestra una técnica de early-exit aplicada a un modelo de 4B parámetros con licencia Apache-2.0, desplegable en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B) con cabeza de salida temprana en capa 20 y adaptador LoRA conmutable |
| Parametros totales | 4B (modelo base congelado) + 85 MB de adaptador y modulo de salida |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen3-4B; no especificada en la informacion proporcionada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (pesos del modelo); MIT (codigo) |
| Formato de pesos | Safetensors (libreria transformers; repo de 0.2 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer decoder-only de 36 capas y 4.000 millones de parametros. Sobre ese modelo congelado se añaden dos componentes: una cabeza de decisión en la capa 20 que lee el estado oculto en ese punto y produce una eleccion entre las opciones proporcionadas, y un adaptador LoRA conmutable situado por encima que se activa cuando la decision es ajustada y requiere un breve razonamiento antes de elegir. Si la peticion no incluye opciones, el adaptador se desactiva y el modelo responde como el Qwen3-4B original con los pesos intactos.

El entrenamiento se realizo sobre DecisionBench v4, un conjunto de 1.071 casos que, segun el autor, no se utilizo durante el entrenamiento. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica principal es el mecanismo de salida temprana en capa 20: en decisiones claras, las 16 capas restantes nunca se ejecutan, reduciendo el coste computacional.

## Capacidades

- Generacion de texto conversacional como Qwen3-4B cuando no se proporcionan opciones.
- Seleccion de una opcion entre una lista mediante salida temprana en la capa 20, sin generar tokens de texto.
- Modo "think" con razonamiento breve antes de elegir cuando la decision es ajustada, activando el adaptador LoRA.
- Conmutacion automatica entre los tres modos (snap, think, talk) segun la peticion.
- Compatibilidad con endpoints de transformers (tag endpoints_compatible).
- Capacidades heredadas de Qwen3-4B: generacion de texto, razonamiento, codigo y matematicas (no detalladas especificamente en la informacion proporcionada).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket y una lista de categorias o acciones posibles, y elige una en la capa 20 sin generar texto, reduciendo latencia y coste en comparacion con un LLM que debe escribir la respuesta completa.
- Agentes que seleccionan su siguiente paso: en un bucle de agente, Layer 20 puede elegir entre acciones disponibles (consultar herramienta, responder, escalar) de forma rapida, reservando el modo "think" para decisiones ambiguas.
- Clasificacion de intenciones en asistentes conversacionales: dado un mensaje del usuario y un conjunto de intenciones predefinidas, el modelo selecciona la correcta con salida temprana, y si no hay opciones claras, responde conversacionalmente como Qwen3-4B.
- Sistemas de triaje en atencion al cliente: el modelo decide entre "reembolsar", "escalar" o "cerrar" sin generar texto, con la opcion de activar razonamiento breve cuando el caso es dudoso.
- Evaluacion comparativa de opciones: cuando se pide al modelo que compare alternativas sin elegir, el modo conversacional se activa y responde como Qwen3-4B (aunque el autor advierte que puede confundir una peticion de comparacion con una de eleccion).
- Despliegue en GPU de consumo para decisiones de bajo coste: con aproximadamente 12 GB de VRAM, el modelo puede ejecutarse en una RTX 4090 o similar, sirviendo tanto decisiones rapidas como conversacion general en un unico artefacto.
- Prototipado de sistemas híbridos de decision y generacion: util para investigadores que quieran evaluar tecnicas de early-exit sin entrenar un modelo desde cero, ya que los pesos base permanecen congelados.

## Benchmarks y rendimiento

Medidos en una NVIDIA L40S con DecisionBench v4 (1.071 casos, 268 usados para medir velocidad en PyTorch plano, una peticion a la vez):

| Modelo / modo | Precision | Decisiones por segundo | Tokens escritos |
|---|---|---|---|
| Layer 20, snap | 74,9% | 27,2 | 0 |
| Qwen3-4B, sin thinking | 75,4% | 16,8 | 1 |
| Layer 20, think | 81,6% | No disponible | 84 |
| Qwen3-4B, full thinking | 84,7% | No disponible | 565 |

El autor indica que Layer 20 es una forma mas rapida de usar Qwen, no un Qwen mas inteligente: cuando la precision es critica, el modo full thinking del modelo base sigue disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 12 GB para el despliegue completo (modelo base de 8 GB mas adaptador de 85 MB y overhead de inferencia).
- GPU recomendadas: NVIDIA L40S (usada para los benchmarks), RTX 4090 u otras GPU con 12 GB o mas de VRAM.
- Cabe en GPU de consumo: si, en RTX 4090 y modelos con al menos 12 GB de VRAM.
- Opciones de despliegue: transformers (libreria principal), con scripts de demo en el repositorio GitHub (scripts/demo.py con --cuda-graphs). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 27,2 decisiones por segundo en modo snap y 16,8 en Qwen3-4B sin thinking, medidos en L40S con PyTorch plano y una peticion a la vez.

## Comparativa con modelos similares

| Modelo | Parametros | Modo de decision | Precision (DecisionBench v4) | Licencia |
|---|---|---|---|---|
| Layer 20 (snap) | 4B + 85 MB | Salida temprana en capa 20, 0 tokens | 74,9% | Apache-2.0 |
| Layer 20 (think) | 4B + 85 MB | Adaptador LoRA, 84 tokens | 81,6% | Apache-2.0 |
| Qwen3-4B sin thinking | 4B | Generacion completa, 1 token | 75,4% | Apache-2.0 |
| Qwen3-4B full thinking | 4B | Generacion completa, 565 tokens | 84,7% | Apache-2.0 |

No se dispone de datos de comparacion con otros modelos de early-exit o de decision en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte que el modelo puede confundir una peticion corta de comparacion ("no elijas, solo compara") con una eleccion; recomienda omitir las opciones cuando se quiera conversar.
- Layer 20 no es mas preciso que Qwen3-4B en modo full thinking (81,6% frente a 84,7%); es una optimizacion de velocidad, no de calidad.
- Los benchmarks se midieron en 268 de los 1.071 casos de DecisionBench v4, con una peticion a la vez en PyTorch plano; el rendimiento en produccion con batching puede diferir.
- No se especifican sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma en la informacion proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un proyecto reciente (creado en diciembre de 2026) sin validacion comunitaria extensa.
- La licencia Apache-2.0 permite uso comercial de los pesos, y el codigo es MIT; el modelo base Qwen3-4B mantiene su propia licencia Apache-2.0.
- El despliegue requiere aproximadamente 12 GB de VRAM, lo que excluye GPU de consumo con menos memoria.

## Enlaces

- Hugging Face: https://huggingface.co/divagr1925/Qwen3-4B-Layer20
- ModelScope: https://www.modelscope.ai/models/Spartan1925/Qwen3-4B-Layer20
- GitHub (Qwenputer): https://github.com/divagr18/qwenputer
- GitHub (Layer 20): https://github.com/divagr18/layer-20
- DecisionBench: https://github.com/atlanai/decision-bench
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- ORCID del autor: https://orcid.org/0009-0003-0739-2473
