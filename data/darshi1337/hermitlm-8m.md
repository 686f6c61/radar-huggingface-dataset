# darshi1337/hermitlm-8M

## Resumen

hermitlm-8M es un transformer causal de aproximadamente 8,29 millones de parametros desarrollado por el usuario darshi1337 y publicado en Hugging Face bajo licencia MIT. Se trata de un modelo de juguete (tiny-llm) entrenado especificamente para mantener un personaje concreto: un pequeno cangrejo en un mundo acuatico, con la persona activada mediante el prefijo `[mode crab]`. No aspira a competir en capacidades generales de lenguaje, sino a demostrar un pipeline completo de entrenamiento y despliegue en un modelo minimo.

La arquitectura es un transformer denso de 6 capas con dimension oculta de 320, 8 cabezas de atencion, FFN SwiGLU de 800 unidades, RoPE en lugar de posiciones aprendidas, LayerNorm y cabeza LM con pesos atados. El vocabulario es de 3.766 tokens BPE y la longitud maxima de secuencia es de 512 tokens. El repositorio incluye diez variantes del checkpoint (base con posiciones aprendidas, RoPE, LoRA, QLoRA, PPO, DPO y combinaciones, ademas de un encoder-decoder de 12,29M de parametros), lo que lo convierte en un banco de pruebas didactico de tecnicas de alineamiento a escala diminuta.

Su relevancia actual es acotada pero clara: sirve como referencia reproducible para estudiar SFT, LoRA, QLoRA, PPO y DPO en un modelo que cabe en cualquier hardware, y como ejemplo de exportacion a ONNX y despliegue en navegador. No es un modelo adecuado para tareas de produccion generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso, 6 capas, hidden dim 320, 8 cabezas, SwiGLU FFN 800, RoPE, LayerNorm, LM head con pesos atados |
| Parametros totales | 8.286.726 (variante RoPE); 8.450.566 (variante legacy con posiciones aprendidas); 12.293.768 (variante encoder-decoder) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | uint8 (ONNX cuantizado, ~9,9 MB); NF4-style 4-bit para la base congelada en QLoRA (~7,2 MB) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (checkpoint con `model_state_dict` + config), ONNX (full-precision y uint8 cuantizado), adaptadores LoRA/QLoRA en `.pt`, tokenizer en `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only clasico con atencion multi-cabeza, normalizacion LayerNorm, activacion SwiGLU en la FFN y codificacion posicional rotatoria (RoPE) en las consultas y claves, sin tabla de posiciones aprendida en la variante principal. La cabeza de lenguaje comparte pesos con el embedding de entrada. El tokenizador es un BPE a nivel de byte con 3.766 tokens. El repositorio mantiene ademas una variante `legacy` pre-RoPE con posiciones aprendidas (8.450.566 parametros) y una variante encoder-decoder de 12.293.768 parametros.

El entrenamiento consistio en SFT durante 27.200 pasos de un schedule de 32.000 (detenido al estancarse la evaluacion) sobre 104.200 ejemplos: plantillas balanceadas mas unas 4.200 parafrasis naturales escritas a mano, con variantes prefijadas con `[mode crab]`. El checkpoint publicado es el modelo SFT; PPO y DPO son etapas opcionales incluidas en el repo. Se entrenaron tambien adaptadores LoRA (800 pasos) y QLoRA (400 pasos), cada uno con 253.440 parametros de adaptador (rango 8, alpha 16) sobre la base congelada, en una Intel Arc XPU; la perdida de evaluacion paso de 0,6608 a 0,6594 (LoRA) y de 0,6610 a 0,6599 (QLoRA).

## Capacidades

- Generacion de texto corto en ingles manteniendo una persona concreta (cangrejo acuatico) activada por el prefijo `[mode crab]`.
- Clasificacion de intencion mediante una sonda de 7 vias sobre caracteristicas congeladas.
- Clasificacion de intencion de mayor granularidad mediante una cabeza de 21 vias.
- Enrutamiento de herramientas (tool routing) con una sonda de 4 vias: math, web, faq, chat.
- Razonamiento multi-paso: no disponible.
- Soporte de function calling nativo: no disponible (solo la sonda de enrutamiento).
- Capacidades multilingues: limitadas al ingles.
- Vision, audio o modo thinking: no disponibles.

## Casos de uso

- Estudio didactico de alineamiento: el repositorio permite reproducir paso a paso SFT, LoRA, QLoRA, PPO y DPO sobre un modelo de 8M de parametros, comparando perdidas de evaluacion entre variantes con cifras concretas.
- Despliegue en navegador: la exportacion ONNX uint8 (~9,9 MB) permite ejecutar el modelo en el cliente sin backend, util para demos interactivas de chat con personaje.
- Prototipado de sistemas de enrutamiento: la sonda de 4 vias (math/web/faq/chat) sirve como componente ligero de clasificacion de consultas previo a un LLM mayor.
- Investigacion de generalizacion en modelos diminutos: la brecha documentada entre evaluacion sobre filas generadas (0,9988 en la sonda de 7 vias) y mensajes escritos a mano (0,5303) es un caso de estudio sobre sobreajuste a plantillas.
- Experimentacion con cuantizacion NF4 y adaptadores de bajo rango: el par base congelada + adaptador QLoRA de 253.440 parametros permite medir el coste/beneficio de QLoRA en hardware modesto, incluida una Intel Arc XPU.
- Educacion en arquitecturas transformer: con 6 capas y 320 dimensiones ocultas, el modelo es lo bastante pequeno para inspeccionar pesos, activaciones y sondas sin infraestructura especial.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Perplejidad | 1,931 |
| Persona reward (muestreo variable) | ~0,46 |
| Sonda de 7 vias sobre filas de evaluacion generadas | 0,9988 |
| Cabeza de 21 vias sobre filas de evaluacion generadas | 0,9945 |
| Sonda de 7 vias sobre 126 mensajes held-out escritos a mano | 0,5303 |
| Cabeza de 21 vias sobre 126 mensajes held-out escritos a mano | 0,3939 |
| Sonda de enrutamiento de herramientas (80 consultas) | 0,7500 |
| Perdida de evaluacion, base RoPE | 0,6608 |
| Perdida de evaluacion, LoRA (paso 700) | 0,6594 |
| Perdida de evaluacion, QLoRA (paso 300) | 0,6599 |
| Perdida de evaluacion, legacy | 0,6601 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: inferior a 1 GB en precision completa (8,29M de parametros en fp32 ocupan unos 33 MB); el checkpoint completo del repo ocupa 0,8 GB por incluir todas las variantes.
- GPU recomendadas: cualquier GPU consumer; el entrenamiento de adaptadores se realizo en una Intel Arc XPU. No requiere A100 ni H100.
- Cabe en cualquier GPU consumer, e incluso en CPU.
- Despliegue: PyTorch nativo, ONNX Runtime (variantes full-precision y uint8), navegador via ONNX. No hay integracion documentada con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma explicita; por el tamano del modelo, la inferencia es del orden de milisegundos en CPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| hermitlm-8M | 8,29M | 512 | MIT | Persona de rolplay, banco de pruebas de alineamiento |
| TinyLlama-1.1B | 1.100M | 2.048 | Apache 2.0 | LLM generalista pequeno |
| SmolLM-135M | 135M | 2.048 | Apache 2.0 | LLM generalista diminuto |
| GPT-2 small | 124M | 1.024 | MIT | Referencia historica de generacion |

La comparacion directa no es significativa en capacidad: hermitlm-8M esta dos ordenes de magnitud por debajo en parametros y su proposito es demostrativo, no generalista. No se dispone de benchmarks comunes para establecer una comparativa de rendimiento con estos modelos.

## Limitaciones y advertencias

- Capacidad linguistica muy limitada: 8,29M de parametros y 512 tokens de contexto restringen la generacion a respuestas cortas y predecibles.
- Solo ingles; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Riesgo alto de alucinacion fuera del dominio de su persona y de sus plantillas de entrenamiento.
- La brecha entre evaluacion sintetica (0,99) y mensajes reales escritos a mano (0,53 en la sonda de 7 vias) indica sobreajuste a plantillas; no debe interpretarse como robustez real.
- Sesgos: no documentados por el autor; al entrenarse con plantillas y parafrasis limitadas, puede reproducir sesgos de ese corpus reducido.
- La licencia MIT permite uso comercial, pero el modelo no es apto para produccion general: no hay garantias de calidad, seguridad ni soporte.
- Las sondas (decision probes) son cabezas externas entrenadas sobre caracteristicas congeladas; su rendimiento no se traslada automaticamente a otras distribuciones de entrada.
- No se han publicado resultados en benchmarks estandar, por lo que no es posible comparar su calidad con modelos convencionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/darshi1337/hermitlm-8M
- Repositorio del autor: no disponible
- Paper: no disponible
- Blog o demo: no disponible
- Otros enlaces relevantes: no disponibles en la informacion proporcionada
