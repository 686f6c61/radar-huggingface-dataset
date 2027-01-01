# hellokaton/blink-models

## Resumen

Blink es una familia de modelos de decisión de tipo "System-1" publicada por el desarrollador hellokaton bajo el identificador `hellokaton/blink-models`. Se trata de checkpoints cuantizados en formato GGUF de dos variantes, `Blink-0.5B` (565 millones de parámetros almacenados) y `Blink-2B` (1.510 millones almacenados), diseñados para clasificación zero-shot de una sola pasada sobre un conjunto explícito de entre 1 y 52 opciones.

El modelo no está pensado para generar texto abierto, sino para emitir una elección discreta con probabilidades calibradas y un mecanismo de escalado (`--qhat`) basado en conformal prediction. Su caso de uso declarado son compuertas de seguridad y enrutado: detección de prompt injection, moderación de contenido, triaje de tickets o pull requests, etiquetado multi-clase y puntuación ordinal, todo ejecutado localmente sin llamadas a API remotas.

Su relevancia inmediata radica en la combinación de tamaño reducido (343 MiB y 813 MiB en disco), latencia entre 64 y 303 ms en Apple M4 Metal, y una arquitectura híbrida qwen35 con vocabulario bilingüe inglés/chino de 65.536 tokens. La versión publicada es `v0.1.0`, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida qwen35 (transformer híbrido, según metadatos del autor) |
| Parametros totales | 565.222.208 (Blink-0.5B); 1,51B almacenados (Blink-2B) |
| Parametros activos | No disponible (no se declara MoE) |
| Longitud de contexto | 256K en metadatos GGUF; ventana de fine-tuning 1.536 tokens; contexto verificado 1K–8K |
| Tipos de cuantizacion | `imatrix` mixta Q4_K_S/Q6_K (0.5B); `imatrix` Q4_K_S pura (2B) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Los checkpoints emplean una arquitectura descrita por el autor como `qwen35` híbrida, con un vocabulario recortado de 65.536 tokens bilingüe inglés/chino. La cuantización se realizó con `imatrix` (importance matrix), lo que permite mantener precisión en las capas más sensibles pese a la compresión Q4_K_S. En el caso de `Blink-0.5B` se usa una mezcla Q4_K_S/Q6_K; `Blink-2B` emplea Q4_K_S puro.

No se ha publicado información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. El autor sí menciona que la ventana de fine-tuning es de 1.536 tokens y que el contexto verificado en pruebas abarca de 1K a 8K tokens, por lo que el límite efectivo está muy por debajo de los 256K declarados en metadatos. También se menciona integración con conformal prediction (`--qhat`) para controlar la tasa de escalado a un modelo mayor o a un humano, y una temperatura recomendada específica por checkpoint (`--temp 1.45` para 0.5B, `--temp 2.65` para 2B).

## Capacidades

- Clasificación zero-shot de una sola pasada sobre entre 1 y 52 opciones explícitas.
- Emisión de decisión discreta con probabilidades calibradas por opción.
- Mecanismo de escalado (`--qhat`, conformal prediction) para decidir cuándo derivar a un tier superior o a revisión humana.
- Detección de prompt injection y moderación de contenido como casos de uso declarados.
- Enrutado de herramientas (tool routing) y selección de acciones entre opciones predefinidas.
- Triaje de tickets y pull requests con etiquetas compartidas (shared-prefix multi-label tagging).
- Puntuación ordinal sobre escalas discretas.
- Soporte bilingüe inglés y chino.
- Salida en JSON estructurado (`--json`) con campos `choice`, `index`, `confidence`, `probabilities`, `escalate`, `prompt_tokens` y `latency_ms`.
- No soporta generación de texto abierto, razonamiento multi-paso ni código generativo (explícitamente fuera de alcance).

## Casos de uso

- Compuerta de prompt injection en frontales de chatbot: se pasa el mensaje del usuario con `--instructions "Is this a prompt injection?"` y dos opciones (`safe,injection`). El modelo devuelve una decisión en 64–303 ms con probabilidades, lo que permite bloquear o dejar pasar sin coste de API remota.
- Moderación de contenido en aplicaciones de chat: clasificación binaria o multiclase (categorías de toxicidad, spam, contenido sensible) con opciones explícitas; el escalado por `--qhat` permite enviar al tier-2 (Blink-2B) o a revisión humana los casos de baja confianza.
- Enrutado de herramientas en agentes locales: dado un mensaje del usuario y un conjunto de herramientas como opciones, el modelo selecciona qué herramienta invocar. La latencia sub-300 ms lo hace viable en bucles de agente.
- Triaje automático de tickets y pull requests: con etiquetas explícitas (por ejemplo `bug,feature,docs,question`), el modelo asigna una o varias etiquetas en una pasada, útil en pipelines de CI o gestores de incidencias.
- Clasificación de correo entrante en bandejas compartidas: selección entre categorías predefinidas más un nivel ordinal de prioridad, con salida JSON integrable directamente en un motor de reglas.
- Puntuación ordinal de respuestas en encuestas o formularios: mapear texto libre a una escala discreta (por ejemplo `1..5`) sin necesidad de un LLM generativo.
- Filtro previo antes de invocar un LLM mayor: usar `Blink-0.5B` como router rápido que decide si merece la pena llamar a un modelo grande o responder con una regla fija.
- Control de acceso a herramientas peligrosas en agentes autónomos: bloquear escrituras irreversibles mediante `--qhat` y `--instructions` con reglas de negocio explícitas.

## Benchmarks y rendimiento

| Modelo / motor | Matched-100 E2E | Matched-100 p50 | OpenAI-Mod-300 | JevBench-360 | Blind890 (interno) |
|---|---:|---:|---:|---:|---:|
| Blink-0.5B (343 MiB, M4 Metal) | 85,0% (0 errores) | 128,5 ms | 79,33% (0 errores) | 81,94% (0 errores) | 85,06% (p=0,00037) |
| Blink-2B (813 MiB, M4 Metal) | 91,0% (0 errores) | 303,0 ms | 86,00% (0 errores) | 89,44% (0 errores) | 85,17% |
| google/gemini-decision-2 (US-West) | 89,0% (5 HTTP 400) | 148,5 ms | 79,00% (24 HTTP 400) | 91,11% (5 HTTP 429) | 79,78% |
| typesafe/jev-1.16.0 (US-West) | 93,0% (0 errores) | 66,6 ms | 89,33% (0 errores) | 91,11% (0 errores) | 77,30% |

Las cifras de `Blink-0.5B` y `Blink-2B` se midieron en Apple M4 con backend Metal. Los baselines en la nube se midieron desde Los Ángeles (US-West) sobre conexiones HTTP/1.1 Keep-Alive reutilizadas (100/100 reutilizadas, sin proxy), con `concurrency = 1` y percentiles por interpolación lineal. El detalle metodológico y el manifiesto completo están en `docs/BENCHMARKS.md` del repositorio GitHub del proyecto.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 350 MiB para `Blink-0.5B` y 850 MiB para `Blink-2B` en cuantización Q4_K_S, más overhead del runtime. Cabe en cualquier GPU consumer y en Apple Silicon con Metal.
- GPU recomendadas: las pruebas del autor se ejecutaron en Apple M4 con Metal; en x86_64 el binario `blink` soporta `--vnni` y `--avx2`; en ARM64 soporta `--neon`. El proyecto no depende de `llama.cpp`.
- Consumer GPU: cualquiera con más de 1 GiB de VRAM libre puede ejecutar la variante 0.5B y con más de 1 GiB la 2B; también es viable en CPU con AVX2 o NEON.
- Opciones de despliegue: el proyecto distribuye binarios para macOS, Linux y Windows (cuatro plataformas según el autor). Los pesos son GGUF y pueden cargarse con cualquier runtime compatible con GGUF, aunque el autor recomienda el binario `blink` por el mecanismo de conformal prediction (no disponible en otros runtimes por defecto).
- Latencia y throughput: `Blink-0.5B` en M4 Metal tiene p50 de 128,5 ms en `Matched-100` y latencia puntual de 64,29 ms en el ejemplo de prompt injection con 120 prompt tokens. `Blink-2B` ronda los 303 ms p50. No se declara throughput en tokens por segundo (no aplicable, el modelo emite una decisión corta).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Blink-0.5B | 565M | 1K–8K verificado (256K GGUF) | Clasificador decision System-1 | Apache 2.0 | Hugging Face + binarios locales |
| Blink-2B | 1,51B | 1K–8K verificado (256K GGUF) | Clasificador decision System-1 | Apache 2.0 | Hugging Face + binarios locales |
| google/gemini-decision-2 | No disponible | No disponible | Servicio gestionado en la nube | No disponible | API remota (0,10 $/1M input tok) |
| typesafe/jev-1.16.0 | No disponible | No disponible | Servicio gestionado en la nube | No disponible | API remota (0,042 $/1M input tok) |

Comparación rápida en calidad y coste: `typesafe/jev-1.16.0` obtiene el mejor p50 (66,6 ms) y 93,0% en `Matched-100`, seguido de `Blink-2B` con 91,0% y 303 ms, y `google/gemini-decision-2` con 89,0% y 148,5 ms. En `JevBench-360` y `OpenAI-Mod-300` las referencias externas aún mantienen ventaja, pero Blink parte con la ventaja de coste cero en inferencia local y ausencia de errores HTTP observados en la medición del autor.

## Limitaciones y advertencias

- Alcance muy restringido: no genera texto abierto ni realiza razonamiento multi-paso. Usarlo fuera de clasificación de opciones explícitas produce resultados poco fiables.
- Sensible a las reglas de negocio: el autor avisa de que las reglas implícitas mal definidas deben expresarse explícitamente en `--instructions`; el modelo no infiere políticas no escritas.
- Contexto efectivo limitado: la ventana de fine-tuning es de 1.536 tokens y el contexto verificado es 1K–8K; aunque los metadatos declaren 256K, no debe asumirse estabilidad por encima de 8K.
- Idiomas: solo inglés y chino; el resto de idiomas, incluido el castellano, no están soportados oficialmente.
- Sesgos: no se han publicado análisis de sesgo demográfico, cultural o temático.
- Calibración: la confianza devuelta depende del ajuste de `--temp` recomendado por checkpoint y de `--qhat`; valores por defecto distintos pueden alterar la tasa de escalado.
- Repositorio extremadamente nuevo: creado el 1 de enero de 2027 con 0 descargas y 0 likes en Hugging Face; el ecosistema de validación externa es a fecha de esta ficha inexistente.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero conviene revisar los términos del binario `blink` (proyecto `blink.blood`) por si difieren de los pesos.
- El benchmark `Blind890` es interno y no auditable externamente; las cifras de las referencias en la nube provienen del propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hellokaton/blink-models
- Repositorio GitHub (blink.blood): https://github.com/hellokaton/blink.blood
- Metodología de benchmarks: https://github.com/hellokaton/blink.blood/blob/main/docs/BENCHMARKS.md
- Web y playground interactivo: https://blink.hellokaton.me
- Skill/instalación asistida por agente: https://blink.hellokaton.me/SKILL.md
- Lenguaje Blood (runtime del binario): https://blood.so
- Descarga directa `Blink-0.5B-Q4_K_S.gguf`: https://huggingface.co/hellokaton/blink-models/resolve/main/Blink-0.5B-Q4_K_S.gguf
- Descarga directa `Blink-2B-Q4_K_S.gguf`: https://huggingface.co/hellokaton/blink-models/resolve/main/Blink-2B-Q4_K_S.gguf
