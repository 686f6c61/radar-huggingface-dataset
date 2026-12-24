# FlagRelease/GLM-5.4-INT8-kunlunxin-FlagOS

## Resumen

FlagRelease/GLM-5.4-INT8-kunlunxin-FlagOS es un paquete de pesos cuantizados en INT8 (esquema W8A8) del modelo Zhipu GLM-5.4, publicado por la comunidad FlagOS (Zhongzhi) para su ejecución sobre aceleradores Kunlunxin P800 mediante la pila de software FlagOS. GLM-5.4 es el modelo insignia de Zhipu y el primero en utilizar la arquitectura recurrente Loop Transformer, en la que las 28 capas centrales de la red ejecutan dos rondas de cálculo recurrente para aumentar la profundidad computacional efectiva sin incrementar el número de parámetros.

Según la documentación de Zhipu recogida en la model card, GLM-5.4 alcanza la capacidad de un modelo de escala 2–3T con un tamaño de 750B de parámetros, y combina generación de código con comprensión visual para ampliar el alcance del «coding generalizado»: escritura de código y llamada a herramientas profesionales para tareas como creación de vídeo, desarrollo de juegos, modelado 3D y diseño mecánico. En el benchmark propio de Zhipu de 200 casos de programación en escenarios reales, obtiene resultados destacados en programación visual, recreación visual y tareas de horizonte largo.

La relevancia de esta ficha concreta es de despliegue: se trata de una adaptación «Day 0» a nueve plataformas de chip, con imagen de contenedor FlagOS-Kunlunxin e instrucciones de arranque para servir el modelo con SGLang sobre nodos Kunlunxin P800, lo que permite validar y desplegar el modelo en infraestructura de cómputo nacional sin depender de GPUs NVIDIA. La ventana de contexto configurada en los scripts de ejemplo es de 65 536 tokens, con un límite de 32 768 tokens nuevos por generación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop Transformer recurrente (28 capas centrales con dos rondas de cálculo recurrente) |
| Parametros totales | 750B (según documentación de Zhipu citada en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 65 536 tokens (según `GLM_CONTEXT_LENGTH` en los scripts de ejemplo; límite de 32 768 tokens nuevos) |
| Tipos de cuantizacion | INT8 W8A8 (los pesos publicados son la variante INT8) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible en la model card; descarga vía ModelScope (`FlagRelease/GLM-5.4-INT8-kunlunxin-FlagOS`) |

## Arquitectura y entrenamiento

GLM-5.4 emplea una arquitectura Loop Transformer: sobre una red de tipo transformer, las 28 capas intermedias aplican dos rondas de computación recurrente, de modo que la profundidad efectiva de cálculo crece sin añadir parámetros. La model card no detalla el número de capas totales, la dimensión del modelo ni la configuración de atención; todos esos datos figuran como no disponibles. Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación destacada por Zhipu es la sinergia entre generación de código y comprensión visual, orientada a «coding generalizado»: el modelo escribe código y llama a herramientas especializadas para producir vídeo, juegos, modelos 3D o piezas de diseño mecánico. La model card menciona además un benchmark propio de 200 casos de programación en escenarios reales, con buen rendimiento en programación visual, recreación visual y tareas de horizonte largo, aunque no publica las cifras. En el plano de despliegue, la integración FlagOS incluye un plugin específico de bucle (`glm_loop_plugin`), decodificación especulativa con draft en BF16 (`GLM_DRAFT_BF16`, `GLM_TAIL_SECOND_DRAFT`), prefill nativo y estrategias de prefill dual y triple (`GLM_NATIVE_PREFILL`, `GLM_PREFILL_THREE_WAY`) implementadas en SGLang sobre Kunlunxin.

## Capacidades

- Generación de texto y razonamiento en chino e inglés.
- Generación de código y programación visual (visual programming y visual recreation según la model card).
- Comprensión visual: el modelo combina capacidades de visión con generación de código.
- Llamada a herramientas profesionales (tool use) para tareas complejas.
- Ejecución de tareas de horizonte largo (long-horizon tasks), según el benchmark propio de Zhipu.
- Aplicaciones declaradas: creación de vídeo, desarrollo de juegos, modelado 3D y diseño mecánico.
- Despliegue mediante decodificación especulativa y prefill optimizado en la pila FlagOS/SGLang.
- No se documenta en la información disponible soporte explícito de modo de razonamiento extendido (thinking mode), audio ni agentes multi-paso más allá de la llamada a herramientas.

## Casos de uso

- Desarrollo de juegos asistido por IA: el modelo puede generar código de juego y activar herramientas de creación de activos, lo que encaja con el caso de «desarrollo de juegos» citado por Zhipu y con su rendimiento en tareas de horizonte largo.
- Modelado 3D y diseño mecánico automatizado: a partir de especificaciones textuales, el modelo escribe scripts y llama a herramientas de CAD; la combinación de código y visión permite validar el resultado visualmente.
- Creación de vídeo por código: el modelo genera pipelines de renderizado y compone escenas mediante herramientas, aprovechando la sinergia código-visión descrita en la model card.
- Programación visual y recreación de interfaces: dado un diseño o captura, el modelo produce el código correspondiente; es el escenario donde Zhipu reporta resultados destacados en su benchmark de 200 casos.
- Servicio de inferencia en infraestructura de cómputo nacional: la imagen FlagOS-Kunlunxin permite desplegar el modelo en nodos Kunlunxin P800 con SGLang y contexto de 65 536 tokens, útil para empresas que requieren despliegue privado sin GPUs NVIDIA.
- Validación de consistencia entre pilas de software: la model card indica que el rendimiento de FlagOS se compara con pilas nativas en benchmarks públicos, por lo que el paquete sirve para reproducir esas evaluaciones en hardware Kunlunxin.
- Atención al cliente o asistentes multilingües zh/en: con 65 536 tokens de contexto, el modelo sostiene conversaciones multi-turno largas en los dos idiomas soportados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente menciona la existencia de un benchmark propio de Zhipu con 200 casos de programación en escenarios reales y de pruebas de consistencia entre FlagOS y pilas nativas, sin cifras concretas.

## Requisitos de hardware

- Hardware de referencia en la model card: Kunlunxin P800 x16 (16 aceleradores) para servir la variante INT8 W8A8; el script de ejemplo distribuye el modelo en dos nodos con 8 dispositivos visibles cada uno (`XPU_VISIBLE_DEVICES=0..7`, `GLM_RANK0_IP` y `GLM_RANK1_IP`).
- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 750B parámetros en INT8, el peso bruto de los pesos ronda los 750 GB, lo que exige agregación de memoria entre múltiples aceleradores; no se detalla el reparto exacto.
- GPU recomendadas: Kunlunxin P800 (plataforma soportada oficialmente por este paquete). No se documenta compatibilidad con A100, H100 ni RTX 4090 en esta ficha.
- Cabe en GPU de consumo: no disponible; por tamaño y formato, no es esperable en GPUs de consumo, pero no hay confirmación en la información proporcionada.
- Opciones de despliegue: contenedor Docker FlagOS-Kunlunxin con SGLang 0.5.18 y el plugin `glm_loop_plugin`; descarga de pesos vía ModelScope; también se mencionan ediciones Token Factory para Hygon, Moore Threads y Huawei Ascend (910C) y adaptaciones a nueve plataformas de chip, sin instrucciones detalladas para ellas.
- Requisitos de host documentados: Docker 24.0.7, Ubuntu 22.04.4 LTS, driver 5.19.0.0, SDK 5.19.0.0.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4 (INT8, FlagOS-Kunlunxin) | 750B | 65 536 tokens (según scripts) | Sin cifras publicadas en la model card | Apache-2.0 | Pesos en Hugging Face/ModelScope; imagen Kunlunxin |
| GLM-5.4 (versión original de Zhipu) | 750B | no disponible | Capacidad declarada equivalente a modelos de 2–3T | no disponible en la información | Repositorio de Zhipu (no enlazado en la model card) |
| Ediciones Token Factory (Hygon, Moore Threads, Ascend 910C) | 750B | no disponible | Adaptadas sobre FlagOS | no disponible | Mencionadas en la model card |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, datos de entrenamiento ni evaluaciones de seguridad; cualquier uso en producción debería acompañarse de evaluación propia.
- Riesgo de alucinación: no se aportan métricas de fiabilidad ni de tasas de alucinación; el modelo genera código y llama a herramientas, por lo que los errores pueden propagarse a pipelines automatizados.
- Idiomas: solo se declaran chino e inglés; el comportamiento en castellano u otros idiomas no está documentado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia de la versión original de GLM-5.4 de Zhipu, que no se detalla en la model card.
- El paquete está orientado a una plataforma específica (Kunlunxin P800) con versiones fijadas de Docker (24.0.7), Ubuntu (22.04.4), driver y SDK (5.19.0.0); las instrucciones de despliegue no son portables sin adaptación.
- La configuración de ejemplo fija un contexto de 65 536 tokens y un límite de 32 768 tokens nuevos; solicitudes más largas quedan fuera de la configuración documentada.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado, lo que indica una publicación muy reciente y poco validada por la comunidad.
- La model card es parcialmente trunca en la documentación disponible y no muestra el final del script de servidor, por lo que el despliegue completo deberá contrastarse con la versión íntegra en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/GLM-5.4-INT8-kunlunxin-FlagOS
- Descarga de pesos vía ModelScope: `modelscope download --model FlagRelease/GLM-5.4-INT8-kunlunxin-FlagOS`
- Imagen Docker: `harbor.baai.ac.cn/flagrelease-public/glm-5.4-kunlunxin001-gems0.0.0-tree0.7.1-cx0.0.0-pluginnone-vllmnone-sglang0.5.18-sglangfl0.1.0-cp310-pt29-xrt102-x64-515.58:202612240518`
