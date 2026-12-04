# FlagRelease/MiniCPM5-15B-A2.5B-BF16-metax-FlagOS

## Resumen

MiniCPM5-15B-A2.5B es un modelo base de tipo agente nativo para dispositivos de borde (smartphones, PC y hardware ARM), desarrollado por ModelBest. Emplea una arquitectura MoE dispersa con 15.002.556.640 parámetros totales y 2,5 mil millones de parámetros activos, lo que permite un equilibrio entre capacidad de razonamiento y coste de inferencia en entornos con recursos limitados.

La versión aquí descrita, `FlagRelease/MiniCPM5-15B-A2.5B-BF16-metax-FlagOS`, es una adaptación "Day 0" realizada por la comunidad Zhongzhi FlagOS sobre su pila de software multi-chip unificada. Esta build concreta está optimizada para MetaX C550 en formato BF16 y se distribuye junto con una imagen de contenedor que integra vLLM 0.32.0 y el plugin FlagOS, de modo que el modelo pueda ejecutarse sobre aceleradores MetaX sin recompilar.

El interés actual reside en su posicionamiento: según los datos publicados por ModelBest, alcanza 11 puntos en el Artificial Analysis Intelligence Index (AA-Index), el primero entre modelos de menos de 20B parámetros, y logra 123 de 126 puntos en la final del CMO 2026 mediante escalado en tiempo de inferencia "generate–verify–refine". La licencia Apache 2.0 y su soporte para marcos de agentes como Codex y Claude Code lo convierten en una opción atractiva para despliegues locales de agentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE dispersa (tag `minicpm5_moe`, requiere `custom_code`) |
| Parámetros totales | 15.002.556.640 |
| Parámetros activos | 2,5B (aproximado, según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (esta build); W4A8 disponible para plataformas CPU Mac M5 y CIX P1 en el ecosistema FlagOS |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (6 shards, repo de 30 GB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) dispersa, identificada en el Hub con el tag `minicpm5_moe` y que requiere `custom_code` para su carga. Con 15B parámetros totales y 2,5B activos, el ratio de activación es de aproximadamente 1:6, lo que reduce el coste computacional por token manteniendo la capacidad representacional de un modelo denso de mayor tamaño. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

La innovación destacable documentada es el enfoque de escalado en tiempo de inferencia "generate–verify–refine", que permite al modelo generar una solución, verificarla y refinarla antes de emitir la respuesta final. Este mecanismo es el que sustenta los resultados reportados en competiciones matemáticas (CMO 2026 e IMO 2026). La build de FlagOS añade una capa de compatibilidad multi-chip: la imagen de contenedor incluye vLLM 0.32.0, el plugin `fl` de FlagOS y la pila MCCL para MetaX, con soporte declarado para diez plataformas (T-Head, NVIDIA, Huawei Ascend, Hygon, Kunlun, Metax, Moore Threads, Iluvatar, Mac M5 y CIX P1).

## Capacidades

- Generación de texto y razonamiento general, con especial énfasis en razonamiento matemático de competición.
- Razonamiento matemático avanzado: 123/126 en la final del CMO 2026 y 32 puntos en auto-evaluación del IMO 2026 (por encima del corte de oro de 29).
- Capacidades de agente: interfaz con marcos como Codex y Claude Code para tareas multi-paso.
- Tool calling / function calling para interacción con herramientas externas.
- Desarrollo de código y análisis de documentos en flujos agénticos.
- Inferencia local en dispositivo (edge) sin dependencia de la nube.
- Soporte multilingüe limitado a chino e inglés.
- Modo de escalado en tiempo de inferencia "generate–verify–refine" para tareas de razonamiento.

## Casos de uso

- Asistente de código en local: el modelo puede integrarse en marcos como Codex o Claude Code para autocompletar, refactorizar y explicar código en el propio portátil del desarrollador, sin enviar el código a servicios externos, gracias a sus 2,5B parámetros activos que reducen el coste por token.
- Agente de análisis de documentos en PC: con tool calling puede encadenar lectura de ficheros, extracción de datos y generación de resúmenes en un flujo multi-paso ejecutado íntegramente en el dispositivo.
- Tutor de matemáticas: el modo "generate–verify–refine" permite resolver problemas de nivel olímpico y verificar la solución antes de mostrarla, adecuado para plataformas educativas que requieren precisión demostrable.
- Automatización de tareas en smartphone: al ser un modelo nativo de borde, puede gestionar conversaciones multi-turno y acciones sobre apps locales con latencia baja y sin conexión.
- Despliegue en infraestructura MetaX: la build FlagOS permite servir el modelo en clústeres con aceleradores MetaX C550 usando vLLM 0.32.0 y el plugin `fl`, útil para organizaciones con hardware no NVIDIA.
- Evaluación y prototipado de agentes: investigadores pueden desplegar la imagen de contenedor con pesos montados en solo lectura y red aislada (`--network none`) para reproducir benchmarks en condiciones controladas.
- Asistente de atención al cliente bilingüe (zh/en): con contexto multi-turno y tool calling para consultar sistemas internos, aunque la ventana de contexto no está documentada y debe validarse antes de producción.

## Benchmarks y rendimiento

| Métrica | MiniCPM5-15B-A2.5B-Nvidia-Origin | MiniCPM5-15B-A2.5B-BF16-metax-FlagOS |
|---|---:|---:|
| Math_500 | 96,40 | 95,80 |
| GPQA_Diamond | 86,9 | 85,35 |

La referencia NVIDIA corresponde a vLLM 0.32.0 nativo sobre H100, según la tabla publicada por el autor. Las pruebas originales se ejecutaron sobre texto chino con `lm_eval-gpqa_diamond_generative_cot` y `lm_eval-math_500`. Además, la model card reporta 11 puntos en el AA-Index (primero entre modelos de menos de 20B) y 123/126 en el CMO 2026, aunque estos últimos no aparecen desglosados por plataforma.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 30 GB solo para pesos, más overhead de KV cache y activaciones; se recomienda al menos 40-48 GB de memoria de acelerador.
- GPU recomendadas: MetaX C550 (plataforma de referencia de esta build), H100 para la referencia NVIDIA, y aceleradores de las diez plataformas soportadas por FlagOS (T-Head, Huawei Ascend, Hygon, Kunlun, Moore Threads, Iluvatar, entre otras).
- En GPU de consumo: no cabe en BF16 en tarjetas de 24 GB; sería necesaria una cuantización W4A8 o inferior, disponible en el ecosistema FlagOS solo para Mac M5 y CIX P1 según la model card.
- Opciones de despliegue: vLLM 0.32.0 con plugin FlagOS (`VLLM_PLUGINS=fl`), mediante la imagen Docker publicada en `harbor.baai.ac.cn/flagrelease-public/`. El tensor parallel size de referencia es 1 y la memoria compartida recomendada es de 32 GiB.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (esta ficha) | 15B | 2,5B | no disponible | Apache 2.0 | Hugging Face, ModelScope, imagen FlagOS |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la información proporcionada; la model card solo referencia la propia variante NVIDIA-Origin del mismo modelo.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse principalmente en chino e inglés, el rendimiento en otros idiomas puede degradarse.
- Riesgo de alucinación: inherente a los modelos generativos; el modo "generate–verify–refine" mitiga pero no elimina errores en razonamiento matemático y factual.
- Limitaciones de idioma: solo se declaran chino e inglés; no hay soporte oficial para castellano.
- Longitud de contexto no documentada: debe validarse empíricamente antes de usarla en producción con conversaciones largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la build incluye código personalizado (`custom_code`) y una imagen de contenedor con componentes de FlagOS cuya licencia específica conviene revisar por separado.
- La build está optimizada para MetaX C550; el rendimiento en otras plataformas puede diferir y requiere las variantes correspondientes del ecosistema FlagOS.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción aún muy limitada y poca validación comunitaria.
- El contenedor de referencia se ejecuta con `--network none` y pesos montados en solo lectura; replicar ese aislamiento es recomendable para entornos sensibles.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/MiniCPM5-15B-A2.5B-BF16-metax-FlagOS
- ModelScope (portal FlagRelease, referenciado en la model card): no disponible como URL directa
- Imagen Docker FlagOS: `harbor.baai.ac.cn/flagrelease-public/minicpm5-15b-a2.5b-metax001-gems0.0-tree0.7.0-cxnone-plugin0.0.0-vllm0.32.0-sglangnone-sglangflnone-cp312-pt210-maca38-x64-3.8.1:202611271711`
- Paper, blog o repositorio adicionales: no disponibles en la información proporcionada
