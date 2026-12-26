# MidhatN/Harmony-v4

## Resumen

Harmony v4.0.0 es un paquete modular de modelos multimodales para inferencia en dispositivo (on-device) publicado por MidhatN en Hugging Face. No es un modelo único entrenado desde cero, sino un hub de artefactos cuantizados en formatos propietarios (`.q4rm`, `.q4aud`, `.q4img`, etc.) que empaqueta varios modelos base de terceros para ejecutarse en el motor bare-metal Hexagon DSP + ARM64 `harmony-hexagon-v81` (Snapdragon SM8850) y el cliente Android `harmony-android`.

El núcleo (`core/`) integra un trunk Qwen4-35B-A3B (MoE) en formato FITQ2 de 2 MiB por clúster, un drafter bilingüe DFlash2 W4Q8 para decodificación especulativa, una permutación de vocabulario FR-Spec de 64K, permisos de expertos, Engram Q4E2, una torre de visión de 27 capas, el OCR árabe Nuqta-0.8B en variante Uthmani y un verificador canónico del Corán (HQUR v1, Hafs). Los packs `voice/` y `image/` añaden ASR (Cohere Transcribe 2.0), TTS (Supertonic-3 a 44,1 kHz), detección de fin de turno (Smart Turn v3.2) y generación de imagen (FLUX.2-klein-4B con encoder Qwen3-4B y VAE BF16).

Su relevancia radica en el objetivo declarado de ejecución totalmente offline y bilingüe (inglés/árabe) sobre hardware móvil de gama alta, con verificación de integridad SHA-256 por artefacto y licencias mixtas. El repositorio ocupa 32,4 GB y se creó el 25 de diciembre de 2026, sin descargas ni likes registrados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Trunk Qwen4-35B-A3B (MoE) cuantizado en formato FITQ2 `.q4rm`; drafter DFlash2 W4Q8 `.q4d`; torre de visión de 27 capas `.q4v`; componente Engram `.q4e2`; packs auxiliares Q4AU (audio), Q4ST (turn detection), Q4IM (imagen) |
| Parametros totales | 35B en el trunk Qwen4-35B-A3B; el resto de componentes varían (2B ASR, 4B DiT, 4B encoder de texto, 0,8B OCR, Supertonic-3, Smart Turn v3.2) |
| Parametros activos | A3B (3B activos en el trunk MoE) |
| Longitud de contexto | No disponible (se referencia un vocabulario FR-Spec de 65.536 tokens, no la ventana de contexto) |
| Tipos de cuantizacion | FITQ2 (2 MiB-clustered Q4RM), W4Q8, FR-Spec Q4VP, Q4E2, Q4VO v1, Q4V1, Q4DF v1, Q4AU v1, Q4ST v1, Q4IM v1, Int8 (Smart Turn), Q8/W4+SVD-r32 (DiT), BF16 (VAE) |
| Idiomas soportados | Inglés (en), árabe (ar), multilingüe; OCR en árabe Uthmani y verificador del Corán en Hafs |
| Licencia | Apache-2.0 con licencias de componente (BIGSCIENCE_OPEN_RAIL-M, BSD-2-Clause, CC BY 3.0) |
| Formato de pesos | Contenedores Q4 propietarios (`.q4rm`, `.q4d`, `.q4v`, `.q4vp`, `.q4ep`, `.q4e2`, `.q4aud`, `.q4st`, `.q4img`, `.q4qr`) con manifiestos JSON y SHA-256; no se distribuyen pesos en safetensors ni GGUF |

## Arquitectura y entrenamiento

Harmony v4 no documenta entrenamiento propio: los pesos derivan de modelos base declarados (`Qwen/Qwen4-35B-A3B`, `black-forest-labs/FLUX.2-klein-4B`, `Qwen/Qwen3-4B`, `CohereLabs/cohere-transcribe-2.0`, `Supertone/supertonic-3`, `pipecat-ai/smart-turn-v3`, `SalahALHaismawi/Nuqta-Arabic-OCR-0.8B`) con relación `quantized`. La innovación está en el proceso de cuantización y empaquetado para el motor Hexagon DSP. El trunk usa FITQ2 con clústeres de 2 MiB (12,03 GB), acompañado de un drafter especulativo DFlash2 bilingüe (W4Q8, 275,7 MB), una permutación de vocabulario FR-Spec de 65.536 entradas y una permutación de expertos para optimizar el enrutamiento MoE en el DSP.

El pack `core/` incluye además una torre de visión de 27 capas (480 MB), Engram Q4E2 (10,57 GB), el OCR Nuqta-0.8B Uthmani V6c en Q8 (952,8 MB) y el verificador canónico HQUR v1 (CC BY 3.0), construido a partir del XML Uthmani y los metadatos de Tanzil con verificación fail-closed de las 114 suras, 6.236 aleyas (77.433 palabras árabes), 604 páginas madaníes, 15 sajdas y 68 marcas Waqf La `U+06D9`, sin prefijos Basmalah en la aleya 1. No se documentan fases de RLHF/DPO, número de tokens de entrenamiento ni composición del dataset original, por lo que esos datos no están disponibles en la información proporcionada.

Los packs `voice/` e `image/` completan el sistema: Cohere Transcribe 2.0 en Q4AU (1,28 GB) para ASR bilingüe, Supertonic-3 a 44,1 kHz para TTS, Smart Turn v3.2 en Int8 (8,29 MB) para detección de fin de turno y FLUX.2-klein-4B compuesto por un DiT Q8/W4+SVD-r32 (2,89 GB), un encoder de texto Qwen3-4B de 27 capas en W8 y un VAE BF16.

## Capacidades

- Generación de texto multimodal (pipeline `image-text-to-text`) con visión de 27 capas en el trunk Qwen4-35B-A3B.
- Razonamiento y decodificación especulativa mediante el drafter DFlash2 bilingüe W4Q8.
- OCR de árabe coránico en grafía Uthmani (Nuqta-0.8B) con verificación canónica Hafs (HQUR v1).
- Reconocimiento automático del habla bilingüe (inglés/árabe) con Cohere Transcribe 2.0 2B en Q4AU.
- Síntesis de voz a 44,1 kHz mediante Supertonic-3 en Q8.
- Detección de fin de turno y dialogado full-duplex con Smart Turn v3.2.
- Generación de imágenes con FLUX.2-klein-4B (DiT Q8/W4+SVD-r32, encoder Qwen3-4B, VAE BF16).
- Ejecución offline en Android y en Hexagon DSP v81 / Snapdragon SM8850 sin dependencia de red.
- No se documentan en la información disponible capacidades de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Asistente móvil offline bilingüe (inglés/árabe): el pack `core/` y `voice/` permiten conversación con ASR, TTS y turn detection en el propio Snapdragon SM8850, reduciendo dependencia de servicios en la nube.
- Aplicaciones de lectura y estudio del Corán: HQUR v1 verifica textualmente las aleyas frente al corpus Tanzil, y Nuqta-0.8B realiza OCR sobre texto Uthmani en imágenes de páginas.
- Transcripción de audio en campo sin conectividad: Cohere Transcribe 2.0 cuantizado en Q4AU (1,28 GB) permite ASR de voz bilingüe en dispositivos con NPU/Hexagon.
- Interfaz de voz full-duplex en apps Android: Smart Turn v3.2 identifica el fin de turno con un modelo de 8,29 MB en Int8, habilitando respuestas interrumpibles sin latencia de red.
- Generación de imágenes en dispositivo: FLUX.2-klein-4B comprimido a 2,89 GB en el DiT permite creación de ilustraciones locales con el encoder Qwen3-4B y VAE BF16.
- Automatización de accesibilidad para usuarios árabes: OCR de grafía coránica y TTS de alta frecuencia de muestreo (44,1 kHz) para lectura asistida de documentos.
- Evaluación comparativa de técnicas de cuantización extremas (FITQ2 2 MiB, FR-Spec 64K, Q4EP): el repositorio publica `eval_results/` y gráficas de tres vías (BF16 vs V6-B vs V7 FITQ 2.0) para validar calidad frente al modelo en punto flotante.

## Benchmarks y rendimiento

El repositorio incluye `assets/charts/` y `eval_results/` con las gráficas oficiales del benchmark "Stage 4" de tres vías comparando BF16, V6-B y V7 FITQ 2.0, así como un JSON resumen verificado. Sin embargo, los valores numéricos concretos no aparecen en la información proporcionada.

No se han publicado resultados de benchmarks detallados en la información disponible (no se reportan cifras de MMLU, HumanEval, GSM8K u otros). Las únicas evaluaciones que el autor declara son las comparativas internas BF16 vs V6-B vs V7 FITQ 2.0 mencionadas, cuyos números no se transcriben en la información disponible.

## Requisitos de hardware

- VRAM estimada: el trunk FITQ2 ocupa 12,03 GB, Engram Q4E2 10,57 GB, OCR Nuqta 952,8 MB, torre de visión 480,4 MB, drafter DFlash2 275,7 MB, tokenizer 6,1 MB, vocabulario FR-Spec 1,99 MB, permisos de expertos 82 KB, warmseed 907 KB y HQUR 322 KB. El pack `voice/` añade ~1,38 GB (ASR 1,28 GB + TTS 107,6 MB + Smart Turn 8,3 MB) y el pack `image/` unos 2,89 GB para el DiT, más encoder Qwen3-4B y VAE BF16.
- GPU recomendadas: no se especifican GPU de escritorio. El objetivo declarado es Hexagon DSP v81 con Snapdragon SM8850 (Android) en modo bare-metal; las GPU A100, H100 y RTX 4090 no se mencionan como destinos oficiales.
- Cabida en GPU de consumo: no se indica compatibilidad con GPU de consumo. El repositorio está orientado a NPU/Hexagon en móviles, no a tarjetas gráficas.
- Opciones de despliegue: motor propietario `midhatn/harmony-hexagon-v81` (Hexagon DSP + ARM64, bare-metal) y cliente Android `midhatn/harmony-android`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / licencia | Disponibilidad |
|---|---|---|---|---|
| Harmony v4.0.0 (MidhatN) | Trunk 35B-A3B + componentes auxiliares (0,8B–4B) | No disponible | Q4 propietarios; Apache-2.0 + componentes | En HF (32,4 GB, sin descargas aún) |
| Qwen4-35B-A3B (Qwen) | 35B totales, 3B activos (MoE) | No disponible | Safetensors; licencia Qwen (según modelo base) | En HF |
| Qwen3-4B (Qwen) | 4B | No disponible | Safetensors; Apache-2.0 (según modelo base) | En HF |
| FLUX.2-klein-4B (Black Forest Labs) | 4B | No disponible | Safetensors; según licencia del modelo base | En HF |

La comparativa directa con Harmony v4 es parcialmente limitada porque este repositorio no es un modelo entrenado sino un paquete cuantizado de otros modelos base más un verificador y manifiestos propios. Frente a Qwen4-35B-A3B, Harmony aplica cuantización FITQ2 con clústeres de 2 MiB, drafter DFlash2 y permutación FR-Spec para ejecución en DSP, pero no aporta ganancias documentadas en benchmarks en la información disponible. Frente a Qwen3-4B y FLUX.2-klein-4B, los packs `image/` y auxiliares actúan como contenedores optimizados para el motor Harmony, no como modelos distintos arquitectónicamente.

## Limitaciones y advertencias

- Alucinación: el trunk hereda el riesgo de alucinación de Qwen4-35B-A3B; no se documentan calibraciones de confianza ni evaluaciones de veracidad.
- Sesgos y cobertura lingüística: el soporte declarado principal es inglés y árabe, con "multilingual" como etiqueta genérica; no se detallan métricas de calidad por idioma.
- Licencias mixtas: aunque la licencia raíz es Apache-2.0, algunos componentes están bajo BigScience Open RAIL-M (Supertonic-3), BSD-2-Clause (Smart Turn v3.2) y CC BY 3.0 (HQUR v1), lo que impone obligaciones de atribución y distribución diferenciadas.
- Formatos propietarios: los pesos no son safetensors, GGUF ni binarios estándar; requieren el motor `harmony-hexagon-v81`, lo que limita su portabilidad a otros entornos de inferencia.
- Dependencia de hardware específico: el motor está orientado a Hexagon DSP v81 y Snapdragon SM8850; no se garantiza ejecución sobre hardware alternativo.
- Tamaño total elevado: 32,4 GB en el repositorio, con el trunk y Engram sumando más de 22 GB, lo que puede exceder el espacio disponible en muchos dispositivos móviles.
- Uso coránico: aunque HQUR v1 verifica texto Hafs con fail-closed sobre Tanzil, no sustituye validación editorial ni certificación rabínica/islámica; el uso religioso debe remitir a fuentes autorizadas.
- Estado del repositorio: creado el 25 de diciembre de 2026 con 0 descargas y 0 likes en la información disponible, sin que existan todavía métricas independientes de uso en producción.
- No se documentan evaluaciones de seguridad (red teaming, jailbreaks) ni resultados de benchmarks estándar, lo que impide comparar con alternativas en condiciones equivalentes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MidhatN/Harmony-v4
- Motor Hexagon DSP + ARM64 (bare-metal): https://github.com/midhatn/harmony-hexagon-v81
- Cliente Android: https://github.com/midhatn/harmony-android
- Repositorio legacy v3.0.x: https://huggingface.co/MidhatN/Qwen4-35B-A3B-HexagonV81
- Aviso de licencias (NOTICE): https://huggingface.co/MidhatN/Harmony-v4/blob/main/NOTICE
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base FLUX.2-klein-4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Modelo base Cohere Transcribe 2.0: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Modelo base Supertonic-3: https://huggingface.co/Supertone/supertonic-3
- Modelo base Smart Turn v3: https://huggingface.co/pipecat-ai/smart-turn-v3
- Modelo base Nuqta Arabic OCR 0.8B: https://huggingface.co/SalahALHaismawi/Nuqta-Arabic-OCR-0.8B
- Corpus Tanzil (origen de HQUR v1): https://tanzil.net
