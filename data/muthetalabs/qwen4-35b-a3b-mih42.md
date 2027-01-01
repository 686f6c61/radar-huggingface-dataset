# MuThetaLabs/Qwen4-35B-A3B-Mih42

## Resumen

Qwen4-35B-A3B-Mih42 es un paquete de cuantización desarrollado por MuThetaLabs sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones activos. Su propósito es hacer viable la ejecución del modelo en GPUs de consumo de entre 8 y 24 GB y en Macs con Apple Silicon de 16 GB, manteniendo la torre de visión nativa sin cuantizar y la capa de atención en precisión completa.

La propuesta diferencial es el códec propietario Mih1, integrado en el motor de inferencia Haro Engine (Apache-2.0), que combina paginación de KV con memoria constante y decodificación especulativa DFlash2. Según el autor, esto permite escalar el contexto hasta 4 millones de tokens sin degradar latencia ni consumo de VRAM, y sostener 175 tokens por segundo en un contexto de 4M sobre una RTX 3090 de 250 W.

Con licencia Apache-2.0 y publicaciones recientes (diciembre de 2026), el modelo resulta relevante para desarrolladores que necesitan inferencia multimodal de contexto largo en hardware modesto, aunque su ecosistema de ejecución depende exclusivamente de herramientas del mismo autor.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con torre de visión nativa |
| Parametros totales | 35.000 millones |
| Parametros activos | 3.000 millones |
| Longitud de contexto | Hasta 4M tokens (3,2M verificados en RTX 3090); `--max-context` configurable en Haro Engine; `max-tokens` de 131.072 en el ejemplo de arranque |
| Tipos de cuantizacion | Formato propietario `.mih` (codec Mih1) en cuatro niveles: Ultra-24GB (15,5 GB), Pro-24GB (11,7 GB), Balanced-16GB (9,8 GB), Lite-8GB (8,0 GB). Embeddings, capas de atención/recurrentes y visión nativa se mantienen en precisión completa |
| Idiomas soportados | No disponible (la model card no enumera idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.mih` (overlay cuantizado) sobre GGUF base (`qwen4_T1_all_q8_0.gguf`) y proyector de visión GGUF BF16 (`mmproj-BF16.gguf`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos: 35.000 millones de parámetros totales con 3.000 millones activos por token, lo que reduce drásticamente el coste computacional por inferencia frente a un modelo denso del mismo tamaño. La model card menciona explícitamente "attention/recurrent layers", lo que sugiere componentes recurrentes o de atención lineal en el bloque base, aunque no se detalla la proporción ni la configuración de expertos.

Esta publicación no ha entrenado el modelo desde cero: es un proceso de cuantización post-entrenamiento sobre Qwen4-35B-A3B. El autor indica que adapta las matemáticas de Fisher y LDLQ de FITQ 2.0 (Apache-2.0) para construir los cuatro packs. No se han publicado datos sobre el corpus de entrenamiento del modelo base, procesos de RLHF o DPO, ni el número de tokens. Las innovaciones técnicas propias son el codec Mih1, la paginación KV de memoria constante del Haro Engine y el borrador de decodificación especulativa DFlash2, todos ejecutados en tiempo de inferencia y no en tiempo de entrenamiento.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) cuya longitud varía según el nivel de cuantización: los packs de mayor precisión generan aproximadamente la mitad de tokens de razonamiento en preguntas difíciles.
- Comprensión de imágenes mediante torre de visión nativa intacta en los cuatro packs.
- Contexto largo: lectura estable de 64K a 4M tokens con recuperación exacta de información (needle recall) verificada hasta 3,2M tokens en una RTX 3090.
- Cuantización con nombre y nivel propios, independiente del hardware: un mismo overlay se usa en GPU y Mac.
- Compatibilidad con decodificación especulativa DFlash2 para acelerar la generación.
- No se documenta soporte explícito de tool calling o function calling en la model card.
- No se documenta el conjunto de idiomas soportados.

## Casos de uso

- Análisis de repositorios completos: con hasta 4M tokens de contexto, se puede cargar un monorepo grande o una colección de documentos técnicos y hacer preguntas cruzadas sin fragmentación ni recuperación previa, aprovechando el needle recall verificado por el autor.
- Asistencia en dispositivos con GPU de consumo: los packs Balanced-16GB y Lite-8GB permiten ejecutar el modelo en portátiles con RTX 4060/4070 o Macs de 16 GB, útil para prototipado local y entornos sin acceso a la nube.
- Revisión de imágenes con contexto largo: la torre de visión nativa permite analizar diagramas técnicos, capturas de pantalla o documentos escaneados junto a una base documental extensa en la misma ventana.
- Generación asistida de código: los 35B totales y el modo de pensamiento hacen al modelo adecuado para refactorización y depuración de código en pipelines locales, aunque requiere implementar el bucle de herramientas en el cliente al no documentarse tool calling.
- Procesamiento de contratos o expedientes legales: contexto de millones de tokens con recuperación exacta de cláusulas concretas en un equipo de escritorio.
- Investigación con decodificación especulativa: el borrador DFlash2 y el motor Haro sirven como banco de pruebas para estudiar el trade-off entre cuantización y calidad en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a `METRICS.md` y al dataset `MuThetaLabs/open-eval-receipts` para tablas detalladas, pero los resultados numéricos no se incluyen en el material proporcionado. Los únicos datos cuantitativos disponibles son operativos: 175 tok/s a 4M de contexto en una RTX 3090 de 250 W y 3,2M tokens de contexto cargados y recuperados en esa misma GPU.

## Requisitos de hardware

- VRAM estimada para inferencia: 8 GB (Lite), 9,8 GB (Balanced), 11,7 GB (Pro) y 15,5 GB (Ultra), según el tamaño de los packs `.mih`, más el overhead de KV paging del motor Haro.
- GPU recomendadas: RTX 3090 (validada por el autor a 3,2M de contexto), GPUs de 24 GB como RTX 4090 para el pack Ultra; GPUs de 16 GB para Balanced; GPUs de 8-12 GB para Lite.
- Cabe en GPU de consumo: sí, en toda la gama RTX 30/40 desde 8 GB, y en Macs con Apple Silicon de 16 GB.
- Opciones de despliegue: Haro Engine (`haro-server`) con soporte de overlays `.mih`, GGUF base y proyector de visión `mmproj-BF16.gguf`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 175 tok/s a 4M de contexto en una RTX 3090; el autor afirma velocidad interactiva en portátiles de 80 W y Mac Mini de 16 GB, sin cifras concretas.
- Calculadora de memoria: `MuThetaLabs/haro-capacity-calculator` en Hugging Face Spaces.

## Comparativa con modelos similares

No se han publicado comparativas directas con modelos equivalentes en la información disponible. El autor menciona FITQ 2.0 como línea base de referencia metodológica, pero no ofrece cifras de rendimiento frente a ella. Al no disponer de resultados de benchmarks comparables ni de especificaciones de alternativas del mismo tamaño y tipo (MoE multimodal de ~35B), no es posible construir una tabla comparativa fiable.

## Limitaciones y advertencias

- Dependencia total del ecosistema Haro Engine y del codec Mih1: los packs `.mih` no son estándar y no se documenta su carga en motores convencionales como llama.cpp, vLLM u Ollama.
- Riesgo de alucinación inherente al modelo base; no se aportan datos de evaluación de fidelidad en la información proporcionada.
- Idiomas soportados no documentados, por lo que el rendimiento multilingüe queda sin verificar.
- La decodificación especulativa requiere los pesos borrador DFlash2 (`qwen4_dflash2_5l.vxdf`) y el GGUF base (`qwen4_T1_all_q8_0.gguf`), artefactos externos a este repositorio de 71,5 GB.
- Los cuatro packs mantienen visión y atención en precisión completa, de modo que el ahorro proviene del resto de capas; el impacto exacto en calidad de cada tier debe verificarse en `METRICS.md`.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen4-35B-A3B en caso de que existan restricciones adicionales.
- Con solo 54 descargas y 12 likes en el repositorio, la validación comunitaria es escasa: el uso en producción exige pruebas propias de la GPU y del contexto objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MuThetaLabs/Qwen4-35B-A3B-Mih42
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Haro Engine: https://github.com/MuThetaLabs/haro
- Códec Mih: https://github.com/MuThetaLabs/mih
- Calculadora de capacidad: https://huggingface.co/spaces/MuThetaLabs/haro-capacity-calculator
- Dataset de receipts de evaluación: https://huggingface.co/datasets/MuThetaLabs/open-eval-receipts
- Metodología y benchmarks (referenciado en la model card): `./METRICS.md` dentro del repositorio del modelo
