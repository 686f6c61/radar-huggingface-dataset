# iamaakar/qwen3-4b-asl-lingo-grpo-v2

## Resumen

`iamaakar/qwen3-4b-asl-lingo-grpo-v2` es un ajuste fino del modelo `Qwen/Qwen3-4B-Instruct-2507` de Alibaba Qwen, especializado en la traducción de frases y conceptos en inglés a programas lingüísticos de Lengua de Signos Americana (ASL). Lo desarrolla el usuario iamaakar dentro de la competición de post-entrenamiento White Circle Halo (pista `ft-hf`) y se distribuye con licencia Apache 2.0.

El modelo no genera vídeo ni movimiento directamente: su función es producir una representación intermedia estructurada compuesta por glosas ASL (etiquetas `gloss`) y marcadores no manuales (etiquetas `nmm`), que un segundo modelo congelado, `ASLFlowPoseGenerator v2`, convierte en animación de un avatar de 123 puntos a 60 FPS. Es, por tanto, la primera mitad de una arquitectura de dos etapas tipo "puppet" neuronal para ASL.

Con 4.022 millones de parámetros y un repositorio de 8,1 GB en safetensors, es un modelo compacto pensado para inferencia eficiente. Se entrenó mediante GRPO offline sobre el dataset `iamaakar/asl-lingo-grpo-qwen3-4b-v1`, en una única GPU H200 durante aproximadamente 1.056 segundos. Su relevancia es acotada: es un artefacto de competición y de nicho (ASL), no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo solo con safetensors) |
| Idiomas soportados | no disponible (entrada en inglés orientada a salida ASL) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-4B-Instruct-2507`, un transformer decoder-only denso de 4.022 millones de parámetros. El ajuste fino se realizó con GRPO offline (Group Relative Policy Optimization) usando la herramienta White Circle Halo 1.3.0 (`halo launch grpo/offline`) sobre Hugging Face Jobs, con una GPU H200 y un tiempo de entrenamiento de 1.056,8 segundos. El dataset de entrenamiento es `iamaakar/asl-lingo-grpo-qwen3-4b-v1`.

La innovación principal no está en la arquitectura del modelo lingüístico, sino en su rol dentro de un pipeline de dos etapas: este checkpoint produce una secuencia estructurada con etiquetas `gloss` (glosas léxicas ASL) y etiquetas `nmm` (marcadores no manuales, como expresiones faciales o movimientos de cabeza), que el renderizador congelado `ASLFlowPoseGenerator v2` (DiT-1D con Rectified Flow de 57M parámetros y decoder WholeBody `fsq_v9_clean`) transforma en movimiento articulado a 60 FPS en aproximadamente 16 ms por clip. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas adicionales de RLHF o DPO más allá del GRPO indicado.

## Capacidades

- Traducción de frases y conceptos en inglés a programas lingüísticos ASL estructurados con etiquetas `gloss` y etiquetas `nmm`.
- Generación de glosas ASL concisas y ordenadas según la gramática de la lengua de signos.
- Producción de marcadores no manuales (expresiones faciales, movimientos de cabeza y cejas) codificados en texto estructurado.
- Salida en formato parseable que alimenta directamente un renderizador de movimiento (segunda etapa del pipeline).
- Razonamiento lingüístico heredado del modelo base Qwen3-4B-Instruct-2507.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el caso de uso documentado es inglés a ASL.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Generación de animación ASL para accesibilidad web: el modelo convierte texto en inglés en glosas y marcadores no manuales que, junto con el renderizador, producen un avatar signante para subtitular o acompañar contenido en línea.
- Investigación en lingüística computacional de lenguas de signos: permite estudiar la correspondencia entre estructuras del inglés y la gramática ASL mediante las glosas generadas.
- Prototipado de asistentes de comunicación para personas sordas: el pipeline de dos etapas puede integrarse en aplicaciones que traduzcan mensajes escritos a animación signada en tiempo casi real (unos 16 ms por clip en la etapa de renderizado).
- Generación de material educativo de ASL: el modelo puede producir glosas de referencia para lecciones o ejercicios de práctica de vocabulario y estructura gramatical.
- Evaluación de pipelines de post-entrenamiento: sirve como caso de estudio de GRPO offline aplicado a una tarea de traducción estructurada de nicho.
- Integración en sistemas de avatares virtuales: la salida estructurada (glosas más marcadores no manuales) es un formato intermedio adecuado para motores de animación esquelética de 123 puntos.
- Benchmarking de modelos pequeños especializados: con 4.022 millones de parámetros, es útil para comparar la eficacia de ajustes finos ligeros frente a modelos mayores en tareas de traducción simbólica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 8 GB solo para pesos, más overhead de activaciones y caché KV (estimación orientativa, no confirmada por el autor).
- VRAM estimada en cuantización de 8 bits: en torno a 4-5 GB; en 4 bits, en torno a 2,5-3 GB (estimaciones orientativas; el repo no publica cuantizaciones).
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA H200. Para inferencia, una A100, H100 o L40S son holgadas; una RTX 4090 (24 GB) es suficiente en FP16.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3090, RTX 4090 y GPUs con 8 GB o más en cuantización de 8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama requerirían conversión a los formatos correspondientes, ya que el repo solo incluye safetensors; transformers es la vía directa.
- Latencia y throughput: no disponibles para el modelo lingüístico; el renderizador de la segunda etapa reporta unos 16 ms por clip.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| iamaakar/qwen3-4b-asl-lingo-grpo-v2 | 4.022 M | no disponible | Inglés a ASL (glosas y NMM) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4.022 M | no disponible | Propósito general, instrucciones | Apache 2.0 | Hugging Face |
| Alternativas específicas de ASL | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen en la información proporcionada otros modelos comparables especializados en traducción a ASL con salida estructurada de glosas y marcadores no manuales.

## Limitaciones y advertencias

- Modelo de nicho: solo se documenta la tarea inglés a ASL; no hay evidencia de capacidades generales más allá de las heredadas del modelo base.
- Dependencia de un segundo modelo: la salida no es utilizable por sí sola; requiere el renderizador `ASLFlowPoseGenerator v2` para producir movimiento.
- Riesgo de alucinación en glosas: al ser un ajuste fino con GRPO sobre un dataset específico, puede generar glosas o marcadores no manuales incorrectos o inventados en frases fuera de distribución.
- Sesgos: no se documentan evaluaciones de sesgo; el modelo base Qwen3 puede arrastrar sesgos de sus datos de preentrenamiento.
- Idiomas: no se declaran idiomas soportados; el uso documentado es en inglés.
- Contexto: la longitud de contexto no está especificada en la información disponible.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni documentación de calidad en producción.
- Artefacto de competición: con 0 descargas y 0 likes, no hay evidencia de validación por parte de la comunidad; el entrenamiento fue muy corto (1.056,8 s) y sobre un único dataset.
- Fecha de creación futura (2026-12-10) en los metadatos: conviene verificar la integridad y procedencia del repositorio antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamaakar/qwen3-4b-asl-lingo-grpo-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/iamaakar/asl-lingo-grpo-qwen3-4b-v1
- White Circle Halo (herramienta de post-entrenamiento): no disponible
- Paper o blog del modelo: no disponible
- Repositorio de código: no disponible
- Demo: no disponible
