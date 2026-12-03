# godind/xo-tier1-adapter-gguf

## Resumen

`xo-tier1-adapter-gguf` es un adaptador LoRA en formato GGUF desarrollado por el usuario `godind` para el proyecto XO, un sistema orientado a Signal K (el estandar abierto de datos para embarcaciones). El adaptador se monta sobre el modelo base `Qwen/Qwen3.5-4B` y su funcion es hacer que dicho modelo emita el llamado "Tier 1 frame" de XO: una representacion compacta de la orden, pregunta o rechazo que subyace a una frase de un navegante.

Tecnicamente no es un modelo autonomo, sino un delta de bajo rango (rank 8, alpha 32) entrenado con PEFT sobre todas las capas lineales del modelo base y posteriormente convertido a GGUF mediante `convert_lora_to_gguf.py` de llama.cpp (build b12676). El artefacto pesa 64.964.320 bytes y esta pensado para cargarse junto al fichero cuantizado `Qwen3.5-4B-Q4_K_M-MTP.gguf` del mismo autor, aplicado a escala 1 en cada peticion Tier 1.

Su relevancia es acotada pero clara: demuestra un flujo completo de especializacion de un LLM de 4B para una gramatica de dominio muy concreta (instrucciones nauticas) con un coste de almacenamiento minimo y despliegue en llama.cpp. No es un modelo de proposito general y el propio autor lo declara explicitamente como no apto para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer Qwen3.5-4B |
| Parametros totales | 16.232.448 (adaptador); modelo base Qwen3.5-4B no disponible en detalle |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-4B) |
| Tipos de cuantizacion | GGUF; el adaptador se aplica sobre base Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (LoRA); base en GGUF Q4_K_M |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 y alpha 32 aplicado sobre todas las capas lineales de `Qwen/Qwen3.5-4B` (commit `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`). El entrenamiento se realizo con PEFT y la receta esta documentada en el repositorio `godind/xo-lab`, concretamente en `scripts/training/l3e.json` y `scripts/training/qwen-train.json` (commit `486315c876f38f8bd14ca2dc1b0ee557e8475ca1`), con la ejecucion identificada como `l3e-s1-peft-20261128-212025`. La conversion a GGUF se hizo con `convert_lora_to_gguf.py` de llama.cpp build b12676.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El objetivo declarado es que el modelo base produzca el Tier 1 frame de XO bajo su gramatica propia, es decir, una especializacion de formato y semantica de dominio mas que una mejora de capacidades generales. El adaptador se carga con `--lora <file> --lora-init-without-apply` y se activa por peticion con `"lora":[{"id":0,"scale":1}]`.

## Capacidades

- Generacion del Tier 1 frame de XO: orden, pregunta o rechazo asociado a una frase nautica.
- Especializacion de formato bajo la gramatica definida por el proyecto XO.
- Aplicacion selectiva por peticion mediante el mecanismo LoRA de llama.cpp (escala configurable).
- Razonamiento y generacion de texto heredados del modelo base Qwen3.5-4B cuando el adaptador no se activa.
- No se documentan capacidades de tool calling, agentes, vision ni audio especificas del adaptador.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Interpretacion de comandos nauticos: el adaptador traduce una frase de un navegante a la estructura Tier 1 de XO, permitiendo que el sistema de a bordo actue sobre ordenes expresadas en lenguaje natural.
- Deteccion de preguntas frente a ordenes: el frame Tier 1 distingue si la frase del usuario es una instruccion ejecutable o una consulta, lo que facilita el enrutado dentro del sistema XO.
- Gestion de rechazos: cuando la peticion no es accionable o queda fuera de dominio, el adaptador produce el frame de rechazo previsto por la gramatica, evitando respuestas ambiguas.
- Integracion en pipelines Signal K: al ejecutarse sobre llama.cpp con el base Q4_K_M, puede desplegarse en hardware modesto a bordo de una embarcacion y consumir datos del bus Signal K.
- Prototipado de asistentes de navegacion: sirve como referencia para equipos que quieran especializar un LLM de 4B en una gramatica de dominio con un LoRA de menos de 65 MB.
- Experimentacion con LoRA dinamico en llama.cpp: el patron de carga con `--lora-init-without-apply` y activacion por peticion es reutilizable para alternar entre adaptadores en un mismo servidor.
- Evaluacion de recetas PEFT: la receta publicada en `xo-lab` permite reproducir el entrenamiento y adaptarla a otros dominios con estructura de salida fija.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador de forma aislada; depende del modelo base Qwen3.5-4B en Q4_K_M, que por tamano de pesos cabe holgadamente en GPUs de consumo con 8 GB o mas.
- El adaptador anade unos 65 MB al despliegue, por lo que su impacto en memoria es marginal.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano del base, cualquier GPU consumer reciente (RTX 3060 12 GB, RTX 4070, RTX 4090) es suficiente en teoria.
- Despliegue: llama.cpp es el runtime previsto, con carga del base `Qwen3.5-4B-Q4_K_M-MTP.gguf` y del LoRA mediante `--lora`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han encontrado en la informacion proporcionada adaptadores comparables de la misma categoria (LoRA de dominio sobre Qwen3.5-4B para gramaticas cerradas). Como referencia del modelo base:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| xo-tier1-adapter-gguf (adaptador) | 16,2 M (LoRA) | no disponible | Apache 2.0 | GGUF |
| Qwen/Qwen3.5-4B (base) | 4B (aprox.) | no disponible | Apache 2.0 | safetensors |
| godind/xo-qwen3.5-4b-q4_k_m-mtp-gguf | 4B (aprox.) | no disponible | Apache 2.0 | GGUF Q4_K_M |

## Limitaciones y advertencias

- El autor declara explicitamente que el adaptador no es para uso general: solo esta entrenado para el frame Tier 1 de XO.
- Sesgos conocidos: no disponibles; al derivar de Qwen3.5-4B hereda los sesgos del modelo base, no documentados aqui.
- Riesgo de alucinacion: alto fuera de dominio; dentro de la gramatica Tier 1 el riesgo se reduce pero no se cuantifica.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el adaptador solo tiene sentido dentro del ecosistema XO/Signal K.
- Requiere el fichero base exacto `Qwen3.5-4B-Q4_K_M-MTP.gguf` (commit `f10521c2fd1b8c3d189220895bd06660d8d51782`) y una version de llama.cpp compatible con la build b12676 o superior.
- El repo tiene 0 likes y 108 descargas; no hay evidencia de validacion por terceros.
- No se documentan evaluaciones de calidad del frame generado ni tasas de error.

## Enlaces

- Hugging Face: https://huggingface.co/godind/xo-tier1-adapter-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Base cuantizada del autor: https://huggingface.co/godind/xo-qwen3.5-4b-q4_k_m-mtp-gguf
- Repositorio del laboratorio XO: https://huggingface.co/godind/xo-lab
- Documentacion de entrenamiento: `docs/llm/l3e.md` y `docs/llm/training.md` en `godind/xo-lab`
- Recetas: `scripts/training/l3e.json` y `scripts/training/qwen-train.json` en `godind/xo-lab`
- Signal K: https://signalk.org
- llama.cpp: https://github.com/ggml-org/llama.cpp
