# f3g4t0/harmony-frspec-en-ar-it

## Resumen

`f3g4t0/harmony-frspec-en-ar-it` es un sidecar de vocabulario Q4VP de 65.536 entradas publicado por el usuario f3g4t0, derivado del modelo base `MidhatN/Harmony-v4` (concretamente de la ruta de servicio compatible con llama.cpp de Harmony v4.1.0). No es un modelo ni un tokenizador independiente: es un fichero de permutación de vocabulario pensado para el hook de entorno FR-Spec (v4.0+) que amplía la cobertura de italiano sobre la línea base FR-Spec árabe/inglés del proyecto Harmony.

El sidecar fija de forma sin pérdidas los tokens de árabe y bidi del tokenizador upstream y añade selección estratificada de vocabulario a partir de Wikipedia en italiano (`20231101.it`, 1.200 páginas, 3.904.178 tokens) y en inglés (`20231101.en`, 300 páginas, 1.956.408 tokens), más una fase de aumento por unión de prompts (P3). El resultado es una mejora notable de la cobertura estática en italiano (del 73,732 % al 98,331 %) y una reducción de los slots P3 medios por prefill/end en italiano (de 29,08/61,48 a 1,86/4,06).

Es relevante porque el proyecto Harmony v4 emplea un pipeline de especulación FR-Spec con sidecars (V41 trunk, oceanz DFlash2, expert perm/freq, LM-head q4sc) y este fichero permite servir contenido trilingüe EN-AR-IT con menos misses de vocabulario sin tocar el tokenizador base. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: sidecar de permutación de vocabulario Q4VP para FR-Spec (modelo base `MidhatN/Harmony-v4`, etiquetado `qwen4-35b-a3b`) |
| Parametros totales | No disponible (sidecar; el modelo base se etiqueta `qwen4-35b-a3b`) |
| Parametros activos | No disponible (modelo base MoE etiquetado `35b-a3b`; sin detalle verificado en la card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4VP (formato del sidecar); el base se menciona como `Qwen4-35B-A3B-Harmony-V41-2.02bpw-srow180.q4rm` |
| Idiomas soportados | it, ar, en |
| Licencia | `apache-2.0-and-component-licenses` (hereda los términos de `MidhatN/Harmony-v4`, ver `NOTICE`) |
| Formato de pesos | Sidecar `.q4vp` (65.536 entradas, 1.986.624 bytes); tokenizador asociado `tokenizer.q4t`; no es un formato de pesos de modelo |

## Arquitectura y entrenamiento

No aplica entrenamiento de red neuronal: el artefacto es un sidecar de permutación de vocabulario de 65.536 entradas (`.q4vp`) diseñado para el mecanismo FR-Spec (especulación basada en frecuencia de tokens) del entorno Harmony v4.0+/v4.1.0. El sidecar se carga mediante la variable de entorno `HARMONY_FRSPEC_VOCAB` y se usa junto al tokenizador correspondiente (`tokenizer.q4t`, SHA-256 `759339ff…`) y al resto de sidecars del pipeline (V41 trunk, oceanz DFlash2, expert perm/freq, LM-head q4sc).

La construcción del fichero consta de tres fases documentadas: P1 fija sin pérdidas los tokens de árabe y bidi del tokenizador upstream (`arabic_in_static_pct = 100.0`, `arabic_cold_misses = 0`, `bidi_cold_misses = 0`); P2 realiza una selección estratificada de vocabulario sobre corpus de Wikipedia italiana (1.200 páginas, 3.904.178 tokens) e inglesa (300 páginas, 1.956.408 tokens); y P3 aplica un aumento por unión de prompts hasta completar las 65.536 entradas. El payload es idéntico (mismo SHA-256) al usado localmente por Aperture Engines como `frspec_vocab_perm_en_it_65536.q4vp`, y este repositorio lo renombra con la designación correcta EN-AR-IT.

## Capacidades

- Ampliación de cobertura estática de vocabulario en italiano del 73,732 % al 98,331 % sobre páginas mantenidas fuera del corpus de selección (held-out).
- Mejora de cobertura estática en inglés del 94,356 % al 96,952 %.
- Reducción del número medio de slots P3 necesarios en prefill/end: en italiano de 29,08/61,48 a 1,86/4,06; en inglés de 5,73/11,98 a 2,84/6,39.
- Preservación sin pérdidas de tokens árabes y bidi del tokenizador upstream (`arabic_cold_misses = 0`, `bidi_cold_misses = 0`).
- Integración con la ruta de servicio compatible con llama.cpp de Harmony v4.0+/v4.1.0 mediante `HARMONY_FRSPEC_VOCAB`.
- No soporta generación de texto, tool calling, agentes, visión ni otras capacidades de modelo por sí mismo: es un artefacto de vocabulario.

## Casos de uso

- Servicio trilingüe EN-AR-IT con llama.cpp en Harmony v4.1.0: cargar el sidecar mediante `HARMONY_FRSPEC_VOCAB` para reducir misses de vocabulario en italiano sin alterar los tokens árabes/bidi del upstream.
- Despliegue de FR-Spec con cobertura italiana: sustituir el baseline AR/EN por este sidecar cuando el tráfico incluya italiano, manteniendo el fichero AR/EN como fallback si el sidecar falta.
- Reducción de slots de especulación en prefill: escenarios con ventanas de contexto largas en italiano donde el número medio de slots P3 pasa de ~29 a ~1,9 por prefill, lo que reduce coste de especulación.
- Pipelines de evaluación de cobertura de vocabulario: usar `frspec_en_ar_it_report.json` como referencia reproducible para medir cobertura estática y slots P3 en páginas held-out.
- Integración en entornos Android o Hexagon: el sidecar está pensado para el ecosistema Harmony (`harmony-hexagon-v81`, `harmony-android`), por lo que encaja en despliegues edge con esa ruta de servicio.
- Auditoría de licencias de componentes: usar el `NOTICE` del repositorio y el del upstream para revisar las licencias heredadas antes de redistribución o uso comercial.
- Verificación de integridad de artefactos: comprobar los SHA-256 publicados (`6be3d908…` para el `.q4vp` y `2da0fe3d…` para el informe JSON) en pipelines de CI antes de desplegar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card sí publica metricas de cobertura de vocabulario (no de calidad de modelo) sobre páginas held-out:

| Metrica | Baseline AR/EN | EN-AR-IT |
|---|---:|---:|
| Cobertura estática IT | 73,732 % | 98,331 % |
| Cobertura estática EN | 94,356 % | 96,952 % |
| Slots P3 medios IT (prefill / end) | 29,08 / 61,48 | 1,86 / 4,06 |
| Slots P3 medios EN (prefill / end) | 5,73 / 11,98 | 2,84 / 6,39 |
| Misses en frío árabe | no disponible | 0 |
| Misses en frío bidi | no disponible | 0 |

## Requisitos de hardware

- El sidecar ocupa 1.986.624 bytes (~1,9 MB) en disco; su huella en memoria es despreciable frente al modelo base.
- El requisito de VRAM lo determina el modelo base `MidhatN/Harmony-v4` (etiquetado `qwen4-35b-a3b`, cuantización mencionada `2.02bpw-srow180.q4rm`), no el sidecar; no hay datos de VRAM publicados en la información disponible.
- GPU recomendadas: no disponibles en la información proporcionada.
- Encaje en GPU de consumo: no disponible; depende del modelo base y de su cuantización.
- Opciones de despliegue: ruta compatible con llama.cpp de Harmony v4.0+/v4.1.0, cargando el sidecar con `HARMONY_FRSPEC_VOCAB`. No se documentan vLLM, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles; la card solo reporta reducción de slots P3 medios (de 29,08/61,48 a 1,86/4,06 en italiano en prefill/end), que afecta al coste de especulación.

## Comparativa con modelos similares

| Artefacto | Tipo | Entradas de vocabulario | Idiomas | Licencia | Estado |
|---|---|---:|---|---|---|
| `f3g4t0/harmony-frspec-en-ar-it` | Sidecar FR-Spec Q4VP | 65.536 | it, ar, en | apache-2.0-and-component-licenses | Publicado, 0 descargas, 0 likes |
| FR-Spec baseline AR/EN de Harmony | Sidecar FR-Spec Q4VP | no disponible | ar, en | heredada de Harmony-v4 | Referencia upstream citada en la card |
| `MidhatN/Harmony-v4` | Modelo base (`qwen4-35b-a3b`) | no disponible | no disponible | ver `NOTICE` upstream | Upstream de referencia |

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo ni un tokenizador independiente: requiere el modelo base `MidhatN/Harmony-v4`, el tokenizador `tokenizer.q4t` y el resto de sidecars del pipeline V41.
- Derivado no oficial: el repositorio no está afiliado ni respaldado por los mantenedores upstream.
- Licencia compuesta (`apache-2.0-and-component-licenses`): es obligatorio revisar el `NOTICE` del upstream antes de redistribuir o usar comercialmente.
- Dependencia de una variable de entorno concreta (`HARMONY_FRSPEC_VOCAB`) y de la ruta de servicio compatible con llama.cpp de Harmony v4.0+/v4.1.0; fuera de ese entorno el artefacto no es utilizable.
- Se recomienda mantener el fichero FR-Spec EN/AR como fallback cuando el sidecar EN-AR-IT no esté disponible.
- Riesgo de alucinación: no aplica al sidecar (no genera texto); aplica al modelo base que lo consume.
- Sesgos: la selección de vocabulario se basa en Wikipedia italiana e inglesa (1.200 y 300 páginas respectivamente), por lo que la cobertura está sesgada hacia el dominio enciclopédico de esos corpus.
- Cobertura italiana estática del 98,331 %, no del 100 %; el 1,669 % restante queda fuera del vocabulario estático y depende de los slots P3.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni evidencia de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/f3g4t0/harmony-frspec-en-ar-it
- Modelo base: https://huggingface.co/MidhatN/Harmony-v4
- NOTICE del upstream: https://huggingface.co/MidhatN/Harmony-v4/blob/main/NOTICE
- Fichero sidecar: https://huggingface.co/f3g4t0/harmony-frspec-en-ar-it/blob/main/frspec_vocab_perm_en_ar_it_65536.q4vp
- Informe de cobertura: https://huggingface.co/f3g4t0/harmony-frspec-en-ar-it/blob/main/frspec_en_ar_it_report.json
