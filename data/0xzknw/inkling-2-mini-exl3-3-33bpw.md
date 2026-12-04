# 0xzknw/Inkling-2-Mini-EXL3-3.33bpw

## Resumen

Inkling-2-Mini-EXL3-3.33bpw es una cuantizacion EXL3 del modelo multimodal thinkingmachines/Inkling-2-Mini, empaquetada especificamente para MLXL3, una aplicacion de inferencia en Rust, MLX y Metal para Apple Silicon. La desarrolla el usuario 0xzknw y no es un checkpoint ExLlamaV3 estandar: la cabeza de salida y el drafter usan el layout affine de MLX. Su objetivo es hacer viable la inferencia local de un modelo MoE con vision en equipos Mac con memoria unificada, reduciendo el peso del modelo de lenguaje a 13,10 GB.

El modelo base es un MoE con 6.389 millones de parametros totales segun los safetensors del repo, e incorpora un encoder visual (422 tensores BF16 en `model-vision.safetensors`) y un drafter DSpark/MTP para decodificacion especulativa. La cuantizacion aplica codigos trellis MCG de EXL3 a los expertos enrutados: 3 bits para las proyecciones gate y up y 4 bits para la down, con una media de 3,33 bits por peso sobre las proyecciones de expertos, no sobre el checkpoint completo.

Es relevante para desarrolladores que quieran ejecutar un modelo conversacional con entrada de imagen en un Mac sin depender de la nube. La licencia Apache 2.0 permite uso comercial, y el empaquetado delgado (slim) reduce el espacio en disco a 13,10 GB para el modelo de lenguaje mas 0,64 GB del encoder visual y 0,49 GB del drafter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (texto e imagen), con drafter DSpark/MTP |
| Parametros totales | 6.389 millones (6.388.972.752) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 MCG trellis: 3 bits (gate, up) y 4 bits (down) en expertos; media 3,33 bpw; embeddings y cabeza en MLX affine 8 bits (grupo 64); drafter en affine 8 bits |
| Idiomas soportados | no disponible (la model card referencia evaluaciones en ingles, frances y codigo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout MLX affine para cabeza, embeddings y drafter; no compatible con ExLlamaV3 estandar) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con capacidad de procesamiento de imagen y texto, orientado a conversacion y uso agentico. La cuantizacion EXL3 actua sobre los expertos enrutados de las 24 capas: 3 bits para las proyecciones gate y up y 4 bits para la down, lo que da una media de 3,33 bits por peso sobre las proyecciones de expertos. El resto de componentes (atencion, proyecciones densas, routers y normas) conserva los mismos bytes que el modelo original.

El empaquetado incluye tres artefactos: el modelo de lenguaje (12.608.348.568 bytes), el encoder visual (636.563.512 bytes, 422 tensores BF16) y el drafter DSpark/MTP (493.122.668 bytes), que habilita decodificacion especulativa. La cabeza de salida, la tabla de embeddings y las proyecciones del drafter se almacenan en MLX affine 8 bits; la tabla de embeddings es el unico paso con perdida del empaquetado, y su impacto se midio con divergencia KL frente a una referencia exacta, sin diferencias significativas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Entrada de imagen (image-text-to-text) a partir del motor MLXL3 2.0.29 o superior.
- Razonamiento y generacion de codigo, con evaluaciones de referencia en prosa, codigo y transcripciones agenticas.
- Soporte multilingue parcial: la model card reporta evaluaciones en ingles y frances.
- Decodificacion especulativa mediante el drafter DSpark/MTP incluido.
- Uso como servidor compatible con la API de OpenAI a traves de MLXL3.
- Capacidades agenticas: la model card menciona un agente integrado en la aplicacion y transcripciones de chat agentico entre los conjuntos de evaluacion.
- No se documenta soporte explicito de tool calling ni de modo thinking en la informacion disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo gestiona dialogos multi-turno y se ejecuta integramente en Apple Silicon mediante MLXL3, sin enviar datos a servicios externos.
- Analisis de imagenes en escritorio: con el encoder visual restaurado, permite describir, resumir o extraer informacion de capturas y fotografias desde la aplicacion de chat.
- Servidor local compatible con OpenAI: MLXL3 expone una API compatible que permite conectar herramientas existentes (clientes, scripts, frameworks de agentes) sin cambiar el codigo de integracion.
- Desarrollo asistido en local: la evaluacion incluye generacion de codigo, por lo que es adecuado para autocompletado y explicacion de fragmentos en entornos con requisitos de privacidad.
- Prototipado de agentes: el drafter MTP acelera la generacion en flujos de multiples pasos, util para pruebas de pipelines agenticos antes de desplegar en infraestructura mayor.
- Investigacion sobre cuantizacion: el repo documenta mediciones de divergencia KL y acuerdos top-1 frente a una referencia exacta, lo que lo convierte en un caso de estudio reproducible para evaluar el impacto de la cuantizacion en un MoE multimodal.
- Uso educativo y demos offline: al ocupar 13,10 GB el modelo de lenguaje, cabe en Macs con memoria unificada amplia y permite demostraciones sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye unicamente mediciones de fidelidad de la cuantizacion frente a una referencia exacta:

| Conjunto | Posiciones | KL con embeddings BF16 | KL con embeddings 8 bits | Diferencia [IC 95 %] |
|---|---:|---:|---:|---|
| Prosa (ingles, frances, codigo) | 4.608 | 0,01374 | 0,01393 | +0,00019 [-0,00023, +0,00063] |
| Ingles | 1.536 | 0,01029 | 0,01017 | -0,00012 [-0,00050, +0,00020] |
| Frances | 1.536 | 0,01945 | 0,01994 | +0,00049 [-0,00023, +0,00126] |
| Codigo | 1.536 | 0,01147 | 0,01166 | +0,00019 [-0,00077, +0,00114] |
| Transcripcion de chat agentico | 1.536 | 0,0996 | 0,1014 | +0,0018 [-0,01535, +0,01866] |
| Total | 6.144 | 0,0352 | 0,0358 | +0,0006 [-0,00381, +0,00500] |

La coincidencia top-1 fue del 94,68 % y 94,76 % en el total, y del 95,07 % y 95,31 % en prosa. Ninguna diferencia resulto significativa y se cumplio el criterio de aceptacion fijado antes de la medicion (diferencia en prosa de como maximo +0,0007 nats y cota superior de como maximo +0,0014).

## Requisitos de hardware

- VRAM o memoria unificada estimada: unos 13,74 GB para el modelo de lenguaje y el encoder visual, mas 0,49 GB del drafter; en la practica se recomienda al menos 16 GB de memoria unificada.
- Plataforma objetivo: Apple Silicon con Metal; la model card cita mediciones en un Apple M5.
- No esta pensado para GPU NVIDIA: no es un checkpoint ExLlamaV3 estandar y no se documenta soporte en CUDA.
- Opciones de despliegue: MLXL3 (motor 2.0.23 o superior; 2.0.29 o superior para entrada de imagen), con aplicacion de escritorio y servidor compatible con OpenAI.
- Descarga: `hf download 0xzknw/Inkling-2-Mini-EXL3-3.33bpw --local-dir ./Inkling-2-Mini-EXL3-3.33bpw`; el tamano total del repo es de 36,0 GB, aunque el empaquetado slim ocupa menos.
- Latencia y throughput: no disponibles; la decodificacion especulativa con el drafter DSpark/MTP deberia reducir la latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Plataforma | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-EXL3-3.33bpw | 6.389 M (MoE) | no disponible | Apache 2.0 | Apple Silicon (MLXL3) | Cuantizacion 3,33 bpw con vision y drafter MTP |
| thinkingmachines/Inkling-2-Mini | 6.389 M (MoE) | no disponible | Apache 2.0 | Generica (BF16) | Modelo base sin cuantizar |
| Revision R3 con embeddings BF16 (a5763a01...) | 6.389 M (MoE) | no disponible | Apache 2.0 | Apple Silicon (MLXL3) | Mismo empaquetado, salidas identicas a R3 |
| Revision sin encoder visual (dde31cd0...) | 6.389 M (MoE) | no disponible | Apache 2.0 | Apple Silicon (MLXL3) | Solo texto, sin vision |

No se dispone de datos de rendimiento comparativo con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3,33 bpw y los embeddings en 8 bits introducen una perdida pequena pero medible; la model card la cuantifica como no significativa, aunque la evaluacion se limita a 6.144 posiciones.
- La tabla de embeddings en 8 bits es el unico paso con perdida del empaquetado; en transcripciones de chat agentico la divergencia KL es mayor (0,0996 frente a 0,0352 global), lo que sugiere mayor sensibilidad en ese dominio.
- Requiere MLXL3 2.0.23 o superior, y 2.0.29 o superior para entrada de imagen; motores anteriores fallan al cargar.
- No es compatible con ExLlamaV3 estandar por el layout affine de MLX en cabeza, embeddings y drafter.
- Solo esta empaquetado para Apple Silicon; no hay soporte documentado para CUDA, ROCm ni CPU.
- No se documentan sesgos conocidos, tasas de alucinacion ni limitaciones de contexto o idioma del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el modelo base ni sobre la fidelidad de la cuantizacion en dominios no evaluados.
- El repo ocupa 36,0 GB, aunque la descarga efectiva del empaquetado slim es menor; conviene verificar el espacio en disco antes de descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xzknw/Inkling-2-Mini-EXL3-3.33bpw
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio MLXL3: https://github.com/0xZKnw/mlxl3
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Revision con embeddings BF16: https://huggingface.co/0xzknw/Inkling-2-Mini-EXL3-3.33bpw/tree/a5763a01f6e34c84bdf1a5812c890ff3978d5d75
- Revision R3 con encoder visual: https://huggingface.co/0xzknw/Inkling-2-Mini-EXL3-3.33bpw/tree/0a4558409fc77d6491979505c0668e7469f7b3f7
- Revision sin encoder visual: https://huggingface.co/0xzknw/Inkling-2-Mini-EXL3-3.33bpw/tree/dde31cd0aea4ca0f61eaa5649559ef01e5baf25a
