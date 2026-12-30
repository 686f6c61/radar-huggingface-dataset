# Jakevin/luroufan-tts

## Resumen

`luroufan-tts` es un modelo de síntesis de voz (text-to-speech) en mandarín de Taiwán (zh-TW) desarrollado por Jakevin. Adapta el modelo base `kevinzhow/mili-tts`, una arquitectura de TTS en mandarín de 4,5 millones de parámetros, combinando un frontend en Rust para normalización de texto taiwanés, un ajuste fino con acento de Taiwán y una cuantización personalizada de 2 bits.

El modelo resuelve dos problemas concretos: la fidelidad al mandarín taiwanés (desactivando el erhua, eliminando fugas de tono 5 del mandarín continental y fijando lecturas locales como `和→han4`) y la entrega ligera en navegador, con voces cuantizadas de tan solo 1,63 MiB en formato GGUF. Esta reducción del 66% frente a la cuantización de 8 bits permite ejecutar TTS en un runtime WASM dentro del navegador sin depender de un servidor.

El repositorio incluye dos voces (femenina y masculina), múltiples niveles de cuantización, un modelo neuronal de polifonía y prosodia (`mili-yomi-zh`) y checkpoints de PyTorch, todo bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal basada en `kevinzhow/mili-tts` (arquitectura del runtime `chibi-tts`), con frontend de normalización `zh_frontend` en Rust y modelo auxiliar de polifonía/prosodia `mili-yomi-zh` |
| Parametros totales | 4,5 M (modelo base `mili-tts`); no se detalla el desglose por submódulo |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo TTS); no disponible |
| Tipos de cuantizacion | `Q8_0`, `Q4_1`, `Q2_MIXED` (encoder+prosodia a 2 bits, resto a 4 bits) y `Q2_LM` (Lloyd-Max gaussiano de 2 bits, 2,5 bpw, tipo de tensor personalizado ID 128) |
| Idiomas soportados | Chino mandarín, variante de Taiwán (`zh-TW`) |
| Licencia | Apache-2.0 (datos de ajuste: CC0-1.0) |
| Formato de pesos | GGUF (cuantizaciones), safetensors (checkpoints de PyTorch) |

## Arquitectura y entrenamiento

El modelo parte de `kevinzhow/mili-tts`, un sistema de TTS en mandarín de 4,5 M de parámetros. Sobre esa base, Jakevin aplica tres cambios: un frontend de normalización de texto en Rust específico para Taiwán, un ajuste fino mono-locutor y una cuantización propia.

El frontend `zh_frontend` desactiva el erhua (`ERHUA_LIST = &[]`), neutraliza 1.952 fugas de tono 5 del mandarín continental presentes en los léxicos aguas arriba, añade 37 valores por defecto de caracteres taiwaneses aislados y una batería de reglas para frases, topónimos y alimentos de Taiwán. Además fija lecturas locales y la pronunciación `和→han4` mediante `FixedSpan` (con 27 compuestos de `和` protegidos) para evitar que `mili-yomi-zh` las sobreescriba, e implementa normalización de texto (teléfonos sin `yao1`, `NT$`/`NTD`/`TWD`, unidades métricas, `℃`, y `2點→兩點`).

El ajuste fino se parte de `kevinzhow/mili-tts` `base/last.pt` (paso 60.000, 165 locutores) y se entrena sobre grabaciones mono-locutor limpias del dataset `JacobLinCool/common_voice_25_zh-TW_taiwan_accent`, con un 0% de repetición de datos del norte de China. La cuantización `Q2_LM` es un esquema Lloyd-Max gaussiano de 2 bits a 2,5 bpw que reduce cada voz a 1,63 MiB. Los ficheros `Q2_LM` y `Q2_MIXED` usan un tipo de tensor personalizado que requiere el `chibi-core` incluido en el repositorio; el `chibi-runtime` estándar solo admite `Q8_0` y `Q4_1`.

## Capacidades

- Síntesis de voz (text-to-speech) en mandarín de Taiwán con dos voces: `luroufan_girl` (femenina, veintitantos) y `luroufan` (masculina, treintaitantos).
- Normalización de texto específica de Taiwán (números, moneda `NT$`/`NTD`/`TWD`, unidades métricas, símbolos como `℃`).
- Modelo neuronal de polifonía y prosodia (`mili-yomi-zh`) para resolver caracteres polifónicos y la entonación.
- Ejecución en navegador mediante WASM y CDN, con una llamada de una línea desde JavaScript.
- Ejecución como CLI de Python/Rust (`mili-tts-zh speak`).
- No dispone de capacidades de visión, audio de entrada (ASR) ni generación de texto.

## Casos de uso

- Lectura de contenido web en el navegador: puede integrarse con una etiqueta HTML y un `import()` de CDN para leer páginas o avisos en mandarín taiwanés sin servidor de inferencia, gracias al archivo de 1,63 MiB que se descarga en el cliente.
- Accesibilidad en aplicaciones web: el peso reducido permite dotar de lectura en voz alta a aplicaciones y sistemas de lectura de pantalla en localizaciones de Taiwán sin coste de infraestructura.
- Avisos por voz en dispositivos de borde: el modelo cabe en dispositivos con recursos muy limitados y puede generar anuncios o notificaciones en mandarín taiwanés con la normalización de texto que trata números de teléfono y unidades métricas.
- Prototipado y demos de TTS: el frontend Rust y el modelo público permiten construir prototipos de síntesis en taiwanés sin depender de servicios de pago.
- Investigación sobre adaptación dialectal: la arquitectura documentada (frontend de normalización, dataset de acento, ajuste fino mono-locutor) sirve como referencia reproducible para trasladar un modelo de TTS de mandarín continental a una variante regional.
- Generación de contenido educativo en mandarín taiwanés, como materials de aprendizaje con lectura controlada de topónimos y alimentos locales.
- Integración en sistemas fuera de línea, ya que los GGUF y los checkpoints de PyTorch permiten ejecución local sin conexión.

## Benchmarks y rendimiento

Resultados en 20 frases de mandarín taiwanés no vistas, evaluadas con `JacobLinCool/accent-detective` (`tw_prob`) y conjuntos de prueba de locutores reservados:

| Voz | Género / edad | Locutor origen (`CV25 zh-TW`) | Clips de entrenamiento | `tw_prob` ancla base | `tw_prob` ajustado (`Q8_0` / `with_yomi`) | `pred_mel` reservado |
|---|---|---:|---:|---:|---:|---:|
| `luroufan_girl` | Femenina / vientitantos | `e541d2dbad0a` (43,5 min, F0=249,1 Hz) | 755 | 0,0145 (`SSB0913`) | 0,7551 (`logit +1,421`) | 0,8089 |
| `luroufan` | Masculina / treintitantos | `7f33d4489734` (96,4 min, F0=103,0 Hz) | 1.290 | 0,0179 (`SSB1187`) | 0,9322 (`logit +3,640`) | 0,6847 |

Compromiso de cuantización de `luroufan_girl` en 65 enunciados de Taiwán reservados:

| Variante | Tamano | `pred_mel` ↓ | `pitch_err` (ST) ↓ | `dur_err` ↓ | Nota |
|---|---:|---:|---:|---:|---|
| `Q8_0` | 4,82 MiB | 0,8082 | 1,9738 | 0,1055 | Mejor calidad nativa / escritorio |
| `Q4_1` | 2,96 MiB | 0,8075 | 1,9853 | 0,1049 | 4 bits casi sin pérdida |
| `Q2_MIXED` | 2,26 MiB | 0,8092 | 1,9802 | 0,1024 | `encoder+prosody` a 2 bits, resto a 4 bits |
| `Q2_LM` | 1,63 MiB | 0,8357 | 2,0358 | 0,1069 | 2 bits Lloyd-Max, el más pequeno (usado en la CDN) |

No hay comparativas publicadas frente a otros modelos de TTS en la información disponible.

## Requisitos de hardware

- El tamaño del repositorio es de 0,1 GB. Las cuantizaciones GGUF de voz ocupan entre 1,63 MiB y 4,82 MiB; el modelo de polifonía, entre 1,88 y 2,86 MiB.
- Ejecución en navegador mediante WASM y CDN: el modelo `Q2_LM` de 1,63 MiB se sirve al cliente. No se indica VRAM mínima ni requisitos de GPU, ya que el modelo es lo bastante pequeño para ejecutarse en CPU.
- No se especifican GPU recomendadas; el modelo no es intensivo en cómputo.
- Despliegue: runtime incluido `chibi-core`/`chibi-runtime`, CLI `mili-tts-zh speak` (Rust/Python), y carga de pesos GGUF en el navegador. El runtime estándar de `chibi` solo admite `Q8_0` y `Q4_1`; `Q2_LM` y `Q2_MIXED` requieren el `chibi-core` del repositorio de Jakevin.
- No se publican cifras de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Contexto | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| `luroufan-tts` | 4,5 M (base) | Mandarín de Taiwán (zh-TW) | No aplica (TTS) | Apache-2.0 | Hugging Face, CDN, GitHub |
| `kevinzhow/mili-tts` | 4,5 M | Mandarín (zh) | No aplica (TTS) | Apache-2.0 | Hugging Face (modelo base) |
| `simulacra-inc/chibi-tts` | No disponible | No disponible | No aplica (TTS) | No disponible | GitHub (runtime de referencia) |
| `JacobLinCool/accent-detective` | No disponible | Mandarín de Taiwán | No aplica (clasificador) | No disponible | Hugging Face (modelo de evaluación) |

Nota: `mili-tts` es el modelo base; `chibi-tts`/`chibi-runtime` es el runtime de referencia; `accent-detective` es el modelo utilizado para evaluar el acento, no un modelo TTS equivalente.

## Limitaciones y advertencias

- Solo soporta chino mandarín de Taiwán (`zh`); no hay soporte para otros idiomas ni para variantes continentales.
- La cuantización `Q2_LM` introduce un aumento medible del error perceptual (`pred_mel` 0,8357 frente a 0,8082 en `Q8_0`) y de `pitch_err` (2,0358 frente a 1,9738 ST). Para calidad máxima se recomienda `Q8_0`.
- Los ficheros `Q2_LM` y `Q2_MIXED` usan un tipo de tensor personalizado (ID 128) incompatible con el `chibi-runtime` estándar; requieren el `chibi-core` incluido en el repositorio de Jakevin.
- La model card advierte de las fugas de tono 5 y del erhua procedentes del mandarín continental; el frontend trata de mitigarlas, pero la calidad depende de la corrección del frontend.
- Los datos de ajuste provienen de un único locutor por voz (43,5 min y 96,4 min), por lo que la variedad de voces es limitada.
- El modelo se publicó el 2026-12-30 con 0 descargas y 0 likes; no hay evidencia de adopción ni de validación independiente.
- La model card no detalla sesgos conocidos ni riesgo de alucinación de contenido (en TTS el riesgo se traduce en pronunciaciones incorrectas de caracteres polifónicos).
- Restricciones de licencia: código, modelo base y `mili-yomi-zh` bajo Apache-2.0; datos de ajuste bajo CC0-1.0. No se indican restricciones adicionales para uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jakevin/luroufan-tts
- Demo en navegador (Cloudflare Pages): https://luroufan-tts.jakevin.uk/
- Espejo en GitHub Pages: https://jakevin.github.io/luroufan-tts/
- Repositorio GitHub (código, frontend y WASM): https://github.com/Jakevin/luroufan-tts
- Modelo base: https://huggingface.co/kevinzhow/mili-tts
- Dataset de ajuste: https://huggingface.co/datasets/JacobLinCool/common_voice_25_zh-TW_taiwan_accent
- Modelo de evaluación de acento: https://huggingface.co/JacobLinCool/accent-detective
- Runtime de referencia `chibi-tts`: https://github.com/simulacra-inc/chibi-tts
- Repositorio `mili-tts` upstream: https://github.com/kevinzhow/mili-tts
