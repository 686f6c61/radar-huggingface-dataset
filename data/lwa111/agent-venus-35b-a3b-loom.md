# lwa111/Agent-Venus-35B-A3B-loom

## Resumen

Agent-Venus-35B-A3B-loom es un paquete de despliegue del modelo Agent-Venus-35B-A3B, un modelo de lenguaje de tipo Mixture of Experts (MoE) con 35 000 millones de parámetros totales y 3 000 millones activos por token, publicado por el usuario lwa111 en Hugging Face. No contiene pesos: es un port al runtime Loom de Lemonade del checkpoint Q4_K_M cuantizado por bartowski, que Lemonade descarga en tiempo de carga desde el repositorio original.

El modelo emplea la arquitectura qwen4exp, con 40 capas de tronco (30 recurrentes Gated-Delta-Net y 10 de atención) y un bloque MTP (NextN) integrado que se usa como decodificador especulativo. Su ventana de contexto nativa es de 1 048 576 tokens, aunque el paquete sirve un máximo de 262 144 tokens (256k), y expone control de razonamiento mediante un interruptor de thinking y niveles de esfuerzo (low, high, xhigh).

Es relevante ahora porque muestra una vía de empaquetado reproducible (artefactos .loom versionados con checksums del checkpoint upstream) para servir modelos MoE de gran contexto sobre un stack local compatible con OpenAI, con un bloque especulativo MTP ya presente en el GGUF. Aun así, el propio autor documenta que la ganancia medida de la decodificación especulativa es mínima, y el repositorio tiene un alcance muy reducido (0 descargas, 1 like) y sin resultados de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4exp (familia Qwen4-expert), MoE híbrida: 30 capas Gated-Delta-Net recurrentes + 10 de atención |
| Parametros totales | 35B |
| Parametros activos | 3B (MoE, 256 expertos, 8 activos, FFN compartida de 512) |
| Longitud de contexto | 1 048 576 tokens nativa; 262 144 tokens servidos (256k) |
| Tipos de cuantizacion | Q4_K_M (GGUF upstream); cabecera de propuesta MTP en Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q4_K_M) referenciado por origen, no alojado en este repositorio; políticas de pesos .loom (weights.loom, head_weights.loom) |
| Otras especificaciones | Hidden size 2048; atención con 16 cabezas y 2 KV heads (GQA), head_dim 256; vocabulario 248 320; bloque MTP blk.40; draft_depth 2; entrada solo texto (sin visión) |

## Arquitectura y entrenamiento

El tronco del modelo es una MoE de 40 capas que combina 30 capas recurrentes Gated-Delta-Net (un mecanismo de estado lineal que reduce el coste del contexto largo) con 10 capas de atención clásica con GQA (16 cabezas de consulta y 2 de clave-valor, head_dim 256). El ancho oculto es 2048. El enrutamiento MoE selecciona 8 expertos de 256 por token, con una FFN compartida de dimensión 512, lo que da 35B de parámetros totales y unos 3B activos por token. El vocabulario es de 248 320 tokens.

El checkpoint incorpora un bloque NextN/MTP (multi-token prediction) en la capa blk.40 dentro del mismo archivo GGUF; Loom lo habilita como decodificador especulativo con `--draft mtp --draft-depth 2`, generando head_weights.loom (cabeza de propuesta cuantizada en Q4_0). No se aporta información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se usó RLHF o DPO. Sí se documenta el control dinámico de razonamiento en la plantilla de chat: un interruptor de thinking activado por defecto y niveles de esfuerzo low, high y xhigh (por defecto xhigh).

## Capacidades

- Generación de texto en modo conversacional, servido mediante API compatible con OpenAI a través de Lemonade.
- Razonamiento controlable: interruptor de thinking y cuatro niveles de esfuerzo (desactivado, low, high, xhigh) declarados como capacidades en info.json.
- Auto-atenciones de contexto muy largo: hasta 262 144 tokens servidos; verificado un prefill y una generación con un prompt de 150 024 tokens.
- Decodificación especulativa con MTP (draft_depth 2) integrada en el runtime Loom.
- Capacidades de agente declaradas a nivel de metadatos (thinking y reasoning_effort expuestos como features para herramientas MCP y APIs de modelos de Lemonade).
- No incluye visión en esta build; la entrada es solo texto.
- No se documentan capacidades de tool calling, function calling ni de código y matemáticas con datos específicos.

## Casos de uso

- Despliegue local de un MoE grande en cuantización Q4_K_M: el paquete descarga el GGUF upstream en tiempo de carga y lo sirve con Lemonade y Loom, útil para equipos que quieren un endpoint compatible con OpenAI sin gestionar manualmente el checkpoint.
- Procesado de contexto largo sobre documentos extensos: los 262 144 tokens servidos permiten analizar libros completos, expedientes o repositorios en una sola pasada; el autor confirma un prefill correcto con 150 024 tokens.
- Asistentes conversacionales con control de coste: apagar el thinking (enable_thinking: false) en consultas triviales evita tokens de razonamiento innecesarios, y subir reasoning_effort en tareas complejas.
- Agentes y orquestación vía herramientas MCP de Lemonade: las capacidades de thinking y reasoning_effort se anuncian en info.json, permitiendo que un orquestador decida automáticamente el nivel de esfuerzo.
- Investigación sobre decodificación especulativa: el paquete expone MTP con draft_depth 2 y permite comparar experimentos con el drafter apagado (draft_depth 0) sobre el mismo checkpoint.
- Prototipado reproducible: los artefactos .loom con model.json y model.json.lock fijan checksums del upstream, lo que facilita reproducir exactamente el mismo modelo en distintos entornos.
- Integración en pipelines internos con cliente OpenAI: cualquier librería que apunte a http://localhost:13305/v1/chat/completions funciona sin cambios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (ni MMLU, HumanEval ni GSM8K). El único dato medido por el autor es de throughput en generación de 500 tokens en estado estable:

| Modo | Throughput |
|---|---|
| draft_depth: 0 (MTP desactivado) | ~68,4 tok/s |
| draft_depth: 2 (MTP activado) | ~68,6 tok/s |

El autor indica que el drafter carga y ejecuta correctamente, pero la ganancia neta de velocidad es pequeña en este checkpoint.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentación. Como referencia, un MoE de 35B en Q4_K_M suele requerir del orden de 20 GB de pesos, pero esa cifra no está publicada por el autor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no disponible.
- Opciones de despliegue: Lemonade (lemond) como servidor con API compatible con OpenAI en el puerto 13305; runtime Loom 0.3.0 (hrx_loom, wheel de PyPI) y loom-serve v0.3.0 como servidor de inferencia; los artefactos son programas .loom compilados contra el GGUF.
- Latencia y throughput: ~68,4 tok/s con MTP desactivado y ~68,6 tok/s con MTP activado (draft_depth 2), medidos sobre una generación de 500 tokens; la latencia no se reporta.

## Comparativa con modelos similares

No se han proporcionado datos de rendimiento ni de contexto de modelos comparables, por lo que la comparación cuantitativa no está disponible. A nivel descriptivo, este paquete se posiciona frente a dos referencias:

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus-35B-A3B-loom | 35B totales / 3B activos | 262 144 servidos (1 048 576 nativos) | Apache-2.0 | Paquete Loom sin pesos; GGUF Q4_K_M por origen | Publicado (0 descargas) |
| bartowski/Agent-Venus-35BA3B-GGUF | 35B / 3B (misma base) | no disponible | Apache-2.0 | GGUF Q4_K_M | Upstream del paquete |
| Modelos Qwen4-expert de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no aloja los pesos: la carga de Lemonade depende de descargar el GGUF de bartowski en el commit fijado; si el upstream cambia o desaparece, el paquete deja de cargar.
- Sin datos de sesgo ni de evaluación de calidad: no hay benchmarks publicados, por lo que no se puede verificar el rendimiento real frente a modelos de tamaño similar.
- Riesgo de alucinación no cuantificado: al no haber evaluación publicada, no hay tasas de error de referencia.
- Idiomas soportados no disponibles: la model card no enumera lenguas; la evaluación multilingüe queda sin respaldo.
- La decodificación especulativa MTP aporta una ganancia marginal (0,2 tok/s en la medición del autor, del orden del 0,3 %), lo que conviene considerar si el objetivo del despliegue es reducir latencia.
- Contexto servido limitado a 262 144 tokens frente a los 1 048 576 nativos: el techo está fijado en program/prepare.loom y en el tamaño del pool de KV al cargar, de modo que no se puede superar sin modificar el paquete.
- Solo texto: no hay visión en esta build.
- Dependencias de versión concreta: hrx_loom 0.3.0 y loom-serve v0.3.0, lo que introduce riesgo de incompatibilidad con versiones posteriores del runtime.
- Licencia Apache-2.0 en el paquete y en el GGUF upstream: es permisiva para uso comercial, aunque conviene revisar las condiciones del checkpoint base del que procede Agent-Venus.
- Repositorio con 0 descargas y 1 like, creado el 27 de diciembre de 2026: no existe evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/lwa111/Agent-Venus-35B-A3B-loom
- Checkpoint base (GGUF cuantizado): https://huggingface.co/bartowski/Agent-Venus-35BA3B-GGUF
- Lemonade (SDK y servidor): https://github.com/lemonade-sdk/lemonade
- Rev del checkpoint upstream citada en la model card: c851f85043b1b617f42638578c31ad9e7c210896
