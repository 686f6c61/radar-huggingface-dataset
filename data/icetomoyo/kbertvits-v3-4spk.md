# icetomoyo/kbertvits-v3-4spk

## Resumen

KBertViTs v3 (identificador `icetomoyo/kbertvits-v3-4spk`) es un modelo de síntesis de voz (text-to-speech) no autorregresivo, bilingüe mandarín-inglés con soporte de code-switching, desarrollado por el usuario icetomoyo. Empaquetado en ONNX con cuantización híbrida int8 en un único bundle de 133,81 MiB, está diseñado para ejecutarse sin Python ni PyTorch, directamente embebido en procesos Node.js y Electron.

El modelo combina un encoder de texto basado en ModernBERT-CJE-tiny con un generador de flujo continuo OT-CFM (flow matching) de 10 pasos y un vocoder HiFTNet derivado de Fun-CosyVoice3. Con 109,9 millones de parámetros, genera audio a 24 kHz y ofrece cuatro voces integradas con licencia comercial limpia (`kbot_lin`, `kbot_mio`, `kbot_chen`, `kbot_su`).

Su relevancia radica en el rendimiento en tiempo real sobre hardware modesto: 2,1×–2,8× en CPU pura, 4,0× en iGPU Intel y hasta 35× en GPU con DirectML, con una latencia estable de unos 170 ms por cláusula en RTX 5080. Está orientado a aplicaciones de escritorio offline donde no se quiere arrastrar una cadena de dependencias Python/FFmpeg.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No autorregresiva: ModernBERT-CJE-tiny (encoder de texto) + OT-CFM de 10 pasos (flow matching) + HiFTNet (vocoder, de Fun-CosyVoice3) |
| Parametros totales | 109,9 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS por cláusula, no de contexto textual) |
| Tipos de cuantizacion | ONNX int8 híbrido (bundle de 133,81 MiB) |
| Idiomas soportados | Chino mandarín (zh), inglés (en), code-switching zh-en |
| Licencia | MPL-2.0 |
| Formato de pesos | ONNX (runtime Node.js / Electron, sin Python) |

## Arquitectura y entrenamiento

La arquitectura es una cadena TTS no autorregresiva en tres etapas: un encoder de texto ModernBERT-CJE-tiny que procesa la entrada bilingüe, un generador acústico OT-CFM (Optimal Transport Conditional Flow Matching) de 10 pasos que produce las características acústicas, y un vocoder HiFTNet (procedente de Fun-CosyVoice3, con licencia Apache-2.0) que convierte las características en audio a 24 kHz. No hay decodificación autoregresiva ni caché KV, lo que elimina la latencia acumulada típica de los TTS AR y permite un procesamiento por lotes de cláusulas.

El modelo viene con cuatro voces preentrenadas comercialmente limpias: `kbot_lin` (femenina, natural, zh/en/zh-en), `kbot_mio` (femenina conversacional, zh/zh-en), `kbot_chen` (masculina de locución, zh/en) y `kbot_su` (femenina expresiva, zh/zh-en). El repositorio incluye una CLI de ajuste fino de voces descrita como "AI-native" y un Skill en el proyecto GitHub asociado. No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO.

## Capacidades

- Síntesis de voz bilingüe chino mandarín e inglés con soporte de code-switching (frases mixtas zh-en).
- Generación de audio a 24 kHz en tiempo real sobre CPU pura, iGPU y GPU.
- Cuatro voces integradas con perfiles distintos (femenino natural, femenino conversacional, masculino de locución, femenino expresivo).
- Ejecución sin Python, PyTorch ni FFmpeg: embebido directo en Node.js y Electron.
- Inferencia en procesos Node ESM con RSS de 757–760 MiB en CPU 6T/4T.
- Ajuste fino de voces mediante CLI incluida en el repositorio GitHub del proyecto.
- No dispone de tool calling, capacidades de agente, visión, audio de entrada ni modo de razonamiento: es exclusivamente un modelo TTS.

## Casos de uso

- Asistente de voz local en aplicaciones Electron: el modelo se embebe en el proceso principal de Node sin dependencias externas, permitiendo respuestas habladas offline en escritorio con latencia de ~170 ms por cláusula en GPU DirectML.
- Lectura de notificaciones y alertas en sistemas de escritorio: con 2,1×–2,8× de tiempo real en CPU pura, puede sintetizar mensajes cortos en segundo plano sin bloquear la interfaz ni requerir GPU.
- Atención al cliente en kiosco o terminal: las cuatro voces comercialmente limpias permiten ofrecer varios perfiles de locutor (femenino natural, masculino de locución) en un mismo producto sin licencias adicionales.
- Narración de contenido técnico mixto zh-en: el soporte de code-switching permite leer documentación o tutoriales que mezclan términos ingleses (API, PR review, versiones) en frases en chino sin cambiar de modelo.
- Accesibilidad y lectura de pantalla en aplicaciones de escritorio: el bundle de 133,81 MiB y la ausencia de Python facilitan distribuir un lector de voz integrado en instaladores ligeros.
- Generación de audio para prototipos y demos en Node.js: la CLI `runtime/cli.mjs` permite sintetizar WAV directamente desde línea de comandos sin postprocesado, útil para pruebas A/B y validación de voces.
- Integración en pipelines de CI para pruebas de regresión de audio: la naturaleza no autorregresiva y determinista por lotes de cláusulas facilita comparar salidas entre versiones del modelo.

## Benchmarks y rendimiento

Rendimiento medido por el autor en síntesis continua de 5 frases (1,50 s – 6,14 s), con `provider: "auto"` y `warmup()`:

| Plataforma y hardware | Carga | Warmup | Latencia estable por frase | Mejor RTF (6,14 s) |
|---|---:|---:|---|---|
| Windows · NVIDIA RTX 5080 (DirectML dev 0) | 1,81 s | 1,42 s | 169–176 ms (bucket 320f, 0 jitter) | 0,029 (35× RT) |
| Windows · Intel iGPU (DirectML dev 1) | 2,50 s | 7,60 s | 1.477–1.535 ms (bucket 320f, 0 jitter) | 0,250 (4,0× RT) |
| Linux aarch64 (Colima Docker 6 vCPU, CPU 6T) | 721 ms | ~110 ms | 2.227 ms (cláusula de 6,14 s) | 0,363 (2,8× RT) |
| macOS · Apple M2 Max (CPU 6T) | 662 ms | 114 ms | 636–2.431 ms (1,50–6,14 s) | 0,386 (2,6× RT) |
| Windows · Core Ultra 7 270K (CPU 6T) | 1,38 s | 109 ms | 2.881 ms (cláusula de 6,14 s) | 0,469 (2,1× RT) |

Comparativa A/B en la misma máquina y proceso Node (CPU 4T) frente a MOSS-TTS-Nano-INT8:

| Caso | KBertViTs v3 (133,81 MiB, no AR) | MOSS-TTS-Nano-INT8 (375,93 MiB, AR) |
|---|---|---|
| Caso 1 · Asistente ZH | 3,27 s CPU 4T / 204 ms RTX 5080 DML · 5,74 s de audio | 5,59 s CPU 4T · 9,04 s de audio (+57 % de arrastre) |
| Caso 2 · Mezcla técnica ZH-EN | 4,35 s CPU 4T / 759 ms RTX 5080 DML (512f) · 7,26 s de audio | 5,82 s CPU 4T · 8,96 s de audio |

No se han publicado resultados de benchmarks estandarizados (MOS, WER, MMLU u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el bundle ONNX ocupa 133,81 MiB en disco y el proceso Node ronda 757–760 MiB de RSS en CPU.
- GPU recomendadas: NVIDIA RTX 5080 con DirectML (hasta 35× tiempo real), iGPU Intel con DirectML (4,0×). Compatible con cualquier GPU que soporte DirectML u otro backend ONNX Runtime.
- Cabe en GPU de consumo: sí, el modelo es de 109,9 M de parámetros y el bundle es de 133,81 MiB; funciona en iGPU Intel y en GPUs de consumo con DirectML.
- CPU: funciona en CPU pura con 2,1×–2,8× tiempo real en Core Ultra 7 270K, Apple M2 Max y Linux aarch64 de 6 vCPU.
- Opciones de despliegue: ONNX Runtime embebido en Node.js ESM (sin Python), CLI `runtime/cli.mjs`, integración en Electron. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS ONNX).
- Latencia y throughput: ~170 ms por cláusula en RTX 5080 DirectML; RTF 0,029 en el mejor caso; 2,1×–2,8× en CPU pura.

## Comparativa con modelos similares

| Modelo | Parámetros | Huella offline | Latencia / RTF | Stack de ejecución |
|---|---:|---:|---|---|
| KBertViTs v3 — DirectML GPU | 109,9 M | 133,81 MiB (1×) | RTX 5080 ~170 ms (hasta 35×) · iGPU Intel ~1,5 s (4,0×) | Sin Python (Node ESM en proceso) |
| KBertViTs v3 — CPU pura 6T/4T | 109,9 M | 133,81 MiB (1×) | Win 2,1× · M2 Max 2,6× · Linux 2,8× / 3,49 s 4T de media (1,55× vs MOSS) | Sin Python (757–760 MiB RSS) |
| MOSS-TTS-Nano-INT8 — CPU 4T (AR) | ~100 M+ | 375,93 MiB (2,8×) | 5,42 s de media en 4 casos (0,624 RTF, +45 % de arrastre AR) | Node ONNX (CPU-only, caché KV AR) |
| Qwen3-TTS-0.6B-CustomVoice (Q8_0) | ~0,9 B | 1,59 GiB + 56 MiB (12,6×) | GPU Vulkan / CPU multinúcleo pesada | Sidecar C++ HTTP externo `audio.cpp` |
| Fun-CosyVoice3-0.5B-2512 | ~1,0 B+ | ~3,4+ GB (~26×) | Servidor / escritorio | No disponible |

Frente a MOSS-TTS-Nano-INT8, KBertViTs v3 es aproximadamente 2,8× más compacto y evita el arrastre de la decodificación autorregresiva (+45–57 % de latencia). Frente a Qwen3-TTS-0.6B y Fun-CosyVoice3-0.5B, reduce la huella en un orden de magnitud y elimina la necesidad de un sidecar Python o C++.

## Limitaciones y advertencias

- Modelo exclusivamente TTS: no realiza generación de texto, razonamiento, código ni tool calling.
- Idiomas limitados a chino mandarín e inglés; no hay soporte declarado para castellano ni otras lenguas.
- No se han publicado métricas de calidad subjetiva (MOS) ni de inteligibilidad (WER/CER) en la información disponible, por lo que la calidad percibida no está cuantificada.
- El rendimiento en DirectML depende de un bucket fijo de 320 frames para cláusulas ≤ 6,40 s; fuera de ese rango el RTF escala de forma distinta (~8,9× a 1,5 s hasta 35× a 6,14 s en RTX 5080).
- La licencia MPL-2.0 es copyleft débil por archivo: las modificaciones a los archivos cubiertos deben publicarse bajo la misma licencia, lo que conviene revisar antes de integrarlo en productos propietarios.
- El vocoder HiFTNet procede de Fun-CosyVoice3 (Apache-2.0); conviene verificar la compatibilidad de licencias en despliegues comerciales.
- El modelo tiene 33 descargas y 0 likes en el momento de la ficha: es un proyecto reciente y de baja adopción, con riesgo de mantenimiento limitado.
- No se detallan sesgos de género, acento o prosodia en las voces integradas; las cuatro voces son perfiles preentrenados sin evaluación publicada de sesgo.
- Riesgo de alucinación acústica o artefactos en entradas fuera de dominio (textos muy largos, caracteres no soportados, números o símbolos especiales) no cuantificado en la documentación.

## Enlaces

- Hugging Face: https://huggingface.co/icetomoyo/kbertvits-v3-4spk
- GitHub: https://github.com/icetomoyo/KBertViTs
- ModelScope (espejo): https://modelscope.cn/models/icetomoyo/kbertvits-v3-4spk
