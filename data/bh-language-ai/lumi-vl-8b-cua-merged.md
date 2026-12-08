# BH-Language-AI/lumi-vl-8b-cua-merged

## Resumen

LUMI-VL-8B-CUA es un modelo vision-language especializado en GUI grounding y agentes de uso de ordenador (computer-use agents, CUA). Lo desarrolla BH-Language-AI partiendo de Qwen/Qwen3.5-9B, un transformer multimodal de 9.409.813.744 parametros (9,41 B), 32 capas, dimension oculta 4096 y una ventana de contexto de 262.000 tokens. El modelo recibe una captura de pantalla y una instruccion en lenguaje natural, y devuelve un punto de pulsacion normalizado en formato JSON (`{"tool":"tap","args":{"x":512,"y":733}}`), con coordenadas escaladas a un rango 0-1000.

El problema que resuelve es concreto: convertir instrucciones de alto nivel en acciones de raton sobre interfaces graficas reales, algo critico para automatizacion de escritorio, testing de UI y agentes autonomos. La innovacion practica es el ajuste fino con LoRA sobre el modelo base para producir una salida estructurada y parseable, ademas de la fusion completa del adaptador en los pesos (no requiere PEFT en inferencia).

Es relevante ahora porque el repo incluye mediciones reproducibles y por-item sobre ScreenSpot-Pro (1.581 items), con un resultado de 64,71 % a resolucion nativa y 64,25 % en el subconjunto de 400 items a 4 MP, y porque documenta explicitamente las limitaciones (aplicaciones CAD, resolucion de entrada, tokens de relleno tras la respuesta). La licencia es "other", lo que exige revisar los terminos antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision + texto), base Qwen3.5-9B, 32 capas, hidden 4096 |
| Parametros totales | 9.409.813.744 (9,41 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.000 tokens |
| Tipos de cuantizacion | bf16 (pesos publicados); el entrenamiento uso 4-bit NF4 con doble cuantizacion y computo bf16; el servidor desplegado usa base en 8-bit |
| Idiomas soportados | No disponible (la model card no especifica idiomas; el prompt de sistema de entrenamiento esta en serbocroata) |
| Licencia | other |
| Formato de pesos | safetensors (transformers) |
| Tamano del repo | 18,8 GB |
| Parametros entrenables (LoRA) | 116,4 M (1,22 % del total) |
| Resolucion de entrada recomendada | max_pixels = 2.097.152 (2 MP) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal derivado de Qwen3.5-9B, con 32 capas, dimension oculta 4096 y contexto de 262.000 tokens. Sobre esa base se aplico un ajuste LoRA en dos etapas: Stage-1 con 6.437 pasos a un maximo de 1.048.576 pixeles y Stage-2 con 1.200 pasos a 2.097.152 pixeles. La configuracion LoRA es r=64, alpha=128, dropout=0.05 y 7 modulos de proyeccion. El entrenamiento uso cuantizacion 4-bit NF4 con doble cuantizacion y computo en bf16, optimizador AdamW con schedule coseno (lr 1e-4 -> 1e-5 en Stage-1, lr 5e-5 en Stage-2), batch efectivo de 16 (8 de acumulacion x 2 GPU) y hardware de 2x NVIDIA L40S. La longitud de secuencia se limito a 2048 en Stage-1 y 3400 en Stage-2.

Los datos de entrenamiento son 102.974 muestras de GUI grounding (mezclas Jedi, UI-Vision y GTA1), con el objetivo de respuesta fijado al JSON del punto de pulsacion. El adaptador se fusiono en los pesos en bf16, de modo que el repo contiene un unico modelo de aproximadamente 18 GB sin necesidad de PEFT. La salida esta normalizada a 0-1000 en ambos ejes (x/1000*W, y/1000*H).

## Capacidades

- GUI grounding: dado un screenshot y una instruccion, devuelve un punto de pulsacion en JSON normalizado 0-1000.
- Computer-use agents: disenado para generar acciones de tipo `tap` sobre interfaces de escritorio, navegador y moviles.
- Vision-language: procesa imagenes de alta resolucion (hasta 2 MP recomendados; se evaluo tambien a 4 MP).
- Salida estructurada: produce JSON parseable con el esquema `{"tool":"tap","args":{"x":...,"y":...}}`.
- Tool calling: la salida sigue un esquema de herramienta (`tool` + `args`), integrable en pipelines de agentes.
- Razonamiento multi-paso: la model card describe un bucle verificado (`text -> model -> zoom -> SoM`, 2 intentos con verificacion) que mejora la precision en objetivos textuales.
- Capacidades multilingues: no disponible (no se especifican idiomas soportados).
- Modo thinking: no disponible (no se documenta).

## Casos de uso

- Automatizacion de escritorio: el modelo traduce instrucciones como "pulsa el boton de guardar" en coordenadas de pantalla, permitiendo RPA sobre aplicaciones nativas sin selectores DOM.
- Testing de UI automatizado: en pipelines de CI/CD, el modelo puede localizar elementos en capturas de pantalla para validar que los controles existen y son clicables en cada build.
- Agentes de navegador: con capturas de paginas web, el modelo identifica enlaces, campos y botones para completar flujos de formularios o navegacion multi-paso.
- Atencion al cliente asistida: un agente puede guiar al usuario mostrando donde pulsar, usando el modelo para localizar el elemento en la captura del cliente.
- Accesibilidad: conversion de instrucciones verbales en acciones de raton para usuarios con movilidad reducida, con el bucle de verificacion para reducir errores.
- Automatizacion de aplicaciones ofimaticas: la model card reporta 70 % en Excel y 95 % en eviews, adecuado para tareas repetitivas en hojas de calculo y herramientas de analisis.
- Grounding en moviles y Android: util para testing de apps Android (49 % en android_studio) y automatizacion de flujos en dispositivos.

## Benchmarks y rendimiento

| Benchmark / ajuste | Precision |
|---|---|
| ScreenSpot-Pro, 400 muestras, 4 MP (medicion independiente, 7.12.2026) | 64,25 % (257/400) |
| ScreenSpot-Pro, 400 muestras, 4 MP (card-reported) | 64,5 % (258/400) |
| ScreenSpot-Pro completo, 1.581 items, resolucion nativa (medicion independiente) | 64,71 % (1.023/1.581) |
| ScreenSpot-Pro texto, 1.581 items | 76,05 % (743/977) |
| ScreenSpot-Pro icono, 1.581 items | 46,36 % (280/604) |
| Base Qwen3.5-9B sin adaptador, 1 MP | 2,5 % (mayoria salidas no parseables) |
| Stage-1 adapter, 1 MP | 39,0 % |
| Stage-1 adapter, 2 MP | 45,8 % (n=120) |
| Stage-2 adapter, 1 MP | 40,5 % |
| Stage-2 adapter, 2 MP | 51,25 % |
| Servidor desplegado (base 8-bit + adaptador), 2 MP, 120 muestras | 51,7 % (base 7,5 %, 0 salidas no parseables frente a 87/120) |
| Escritorio real / navegador, objetivos con texto UI corto, 20 muestras | 85-92 % |
| Objetivos textuales con bucle verificado (UIA/OCR + verificacion) | 5/5 al primer intento |

Por aplicacion a 2 MP: eviews 95 %, excel 70 %, android_studio 49 %, blender 47 %, macos_common 46 %, davinci 46 %, windows_common 45 %, linux_common 45 %, autocad 38 %.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 18,8 GB para los pesos, mas memoria para activaciones y procesamiento de imagen a 2 MP; se recomienda 24 GB o mas.
- VRAM en 8-bit: alrededor de 10-11 GB para los pesos, viable en GPU de 16 GB con margen limitado.
- VRAM en 4-bit NF4: alrededor de 6-7 GB para los pesos, viable en GPU consumer de 8-12 GB.
- GPU recomendadas: NVIDIA L40S (usada en entrenamiento), A100, H100 para produccion; RTX 4090 (24 GB) para bf16; RTX 3090/4080 para 8-bit.
- Cabe en GPU consumer: si, en RTX 4090 en bf16 y en GPUs de 8-12 GB con cuantizacion 4-bit.
- Opciones de despliegue: transformers (AutoModelForImageTextToText), vLLM y TGI para servidores con soporte de modelos multimodales; llama.cpp/Ollama solo si existe soporte GGUF para la arquitectura qwen3_5 (no confirmado en la informacion disponible).
- Latencia y throughput: no disponibles.
- Nota de servicio: detener la generacion en `}}` o truncar tras el objeto JSON balanceado, porque el modelo puede emitir tokens de relleno repetidos (decodificados como `!`) tras la respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScreenSpot-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LUMI-VL-8B-CUA | 9,41 B | 262k | 64,71 % (nativo, 1.581 items) | other | Hugging Face |
| GAMA-Cascade (cascada de 3 modelos: 27B + Indeed-UI-32B + KV-Ground-8B) | no disponible | no disponible | 85,71 % (1.355/1.581) | no disponible | Hugging Face (BH-Language-AI/gama-cascade-sspro) |
| Qwen3.5-9B base | 9,41 B | 262k | 2,5 % (1 MP, sin adaptador) | no disponible | Hugging Face (Qwen/Qwen3.5-9B) |

La comparativa con otros modelos de GUI grounding de la misma categoria (por ejemplo, variantes especializadas de 7-9 B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Debil en aplicaciones CAD y especializadas: autocad 38 %, blender 47 %; la model card senala que faltan datos de dominio en alta resolucion.
- La resolucion importa: bajar de 2 MP a 1 MP cuesta aproximadamente 11 puntos de precision en ScreenSpot-Pro.
- Puede emitir tokens de relleno repetidos tras la respuesta JSON; es necesario truncar en `}}`.
- Riesgo de alucinacion de coordenadas en interfaces densas o con iconos sin texto; el rendimiento en iconos (46,36 %) es muy inferior al de texto (76,05 %).
- Licencia "other": revisar los terminos antes de uso comercial; no se especifican restricciones concretas en la informacion disponible.
- Idiomas soportados no documentados; el prompt de sistema de entrenamiento esta en serbocroata y la salida es JSON, pero no se garantiza comportamiento multilingue.
- El modelo es de un solo paso (tap); no se documentan acciones de arrastre, scroll o teclado.
- Los mirrors en GitCode/AtomGit/CSDN no se actualizan; usar unicamente el repo oficial de Hugging Face (correccion de tokenizer del 2026-12-05).
- Las cifras de la model card y las mediciones independientes difieren en 1 item en el subconjunto de 400 muestras; tratar los numeros como card-reported salvo verificacion por-item.

## Enlaces

- Hugging Face: https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua-merged
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Cascada GAMA: https://huggingface.co/BH-Language-AI/gama-cascade-sspro
- Predicciones por-item (nativo 1.581): https://huggingface.co/BH-Language-AI/gama-cascade-sspro/blob/main/predictions/8b_native_1581.clean.jsonl
- Predicciones por-item (4 MP, 400): https://huggingface.co/BH-Language-AI/gama-cascade-sspro/blob/main/predictions/8b_4mp_400.jsonl
- Repositorio del benchmark cua: https://github.com/gamai-io/cua
- DOI benchmark cua: https://doi.org/10.5281/zenodo.24732632
- DOI evidencia de acciones firmadas (gama-mandate): https://doi.org/10.5281/zenodo.24732646
- Dataset ScreenSpot-Pro: https://huggingface.co/datasets/likaixin/ScreenSpot-Pro
