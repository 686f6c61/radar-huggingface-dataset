# McSlyver/gemma-4-26B-A4B-it-FuxMul

## Resumen

FuxSmall-Gemma-4-26B-A4B-IT (7.53 GiB) es una cuantización agresiva del modelo MoE `google/gemma-4-26B-A4B-it`, publicada por el usuario McSlyver bajo el formato propietario FuxMul. El objetivo es claro: comprimir un modelo de 26.000 millones de parámetros totales (con 4.000 millones activos por token) hasta un paquete de 7,53 GiB, lo que supone una reducción de aproximadamente 6,25 veces frente a los pesos originales en BF16. Esto permite ejecutar el modelo de forma totalmente offline en hardware de consumo, incluyendo Mac con Apple Silicon, PC con Windows y dispositivos Android.

La cuantización emplea un esquema de 2,5 bits por peso con representación en planos de bits (bitplane) y tablas LUT4, junto con un motor propio que no depende de PyTorch ni de llama.cpp. El paquete incluye decodificación especulativa acelerada por GPU (150,5 MiB), una ventana de contexto de 128K tokens con una caché KV de solo 1,47 GiB, y aplicaciones de chat tanto de escritorio (Web UI) como para Android (APK de 253 KiB).

Es relevante porque demuestra que un MoE de 26B puede desplegarse en un teléfono o en un portátil de 16 GB de RAM manteniendo un rendimiento razonable en tareas de razonamiento matemático, código y comprensión lectora. Los benchmarks declarados por el autor (GSM8K 91,51%, HumanEval 83,54%, ARC-Challenge 92,24%) son notablemente altos para una cuantización de 2,5 bits, aunque no han sido verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, derivada de google/gemma-4-26B-A4B-it |
| Parametros totales | 26B (modelo base) |
| Parametros activos | 4B (modelo base, MoE) |
| Longitud de contexto | 128K tokens (caché KV de 1,47 GiB) |
| Tipos de cuantizacion | 2,5 bits por peso, planos de bits (bitplane) + LUT4; paquete de 7,53 GiB (6,25x vs BF16) |
| Idiomas soportados | Inglés (declarado en la model card) |
| Licencia | Pesos Apache 2.0; motor AGPL 3.0 (licencia compuesta "apache-2.0-weights-agpl-3.0-engine") |
| Formato de pesos | `.astca` (formato propietario FuxMul) |
| Tamano del repositorio | 16,8 GB |
| Motor de inferencia | FuxMul (propio, sin PyTorch ni llama.cpp) |
| Plataformas | macOS (Apple Silicon/Metal), Windows (AMD, AVX-512, AVX2), Android (Adreno, Mali, OpenCL) |
| Decodificacion especulativa | Sí, MTP (multi-token prediction), 150,5 MiB en GPU |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) desarrollado por Google, con 26.000 millones de parámetros totales de los que aproximadamente 4.000 millones se activan por token. La cuantización FuxMul no modifica la arquitectura ni los pesos de forma sustancial: recompila los pesos BF16 oficiales de Google en un formato de 2,5 bits basado en planos de bits y tablas de búsqueda LUT4, diseñado para maximizar el ancho de banda de memoria en hardware de consumo.

No se dispone de información sobre el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) en la información proporcionada. La innovación técnica destacable de esta ficha es el propio esquema de cuantización FuxMul: un motor independiente que soporta decodificación especulativa con MTP, contexto largo de 128K con caché KV comprimida, y ejecución nativa en Metal, OpenCL y CPUs x86 con extensiones AVX-512/AVX2. El paquete es compatible a nivel de pesos con versiones anteriores del motor (actualizaciones de "bandwidth engine" sin re-descargar los pesos).

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento matemático de varios pasos (GSM8K 91,51% en modo no-think).
- Generación de código (HumanEval pass@1 83,54%).
- Comprensión lectora y respuesta a preguntas de opción múltiple (ARC-Challenge 92,24%, MMLU 73,51%).
- Razonamiento de sentido común (HellaSwag 80,0%).
- Soporte de contexto largo de hasta 128K tokens.
- Modo "no-think" explícito en los benchmarks (el modelo base Gemma 4 dispone de capacidades de razonamiento extendido, aunque esta ficha no detalla su comportamiento).
- Ejecución 100% offline en Mac, Windows y Android.
- Decodificación especulativa acelerada por GPU (MTP).
- Interfaz de chat de escritorio (Web UI) y aplicación Android incluida.
- No se documenta soporte de tool calling, function calling, visión, audio ni agentes multi-paso en la información disponible.

## Casos de uso

- Asistente de chat offline en el móvil: la APK de 253 KiB y el paquete de 7,53 GiB permiten ejecutar un modelo de 26B en Android con 20,5-23,3 tok/s, útil para asistentes personales sin conexión ni servicios en la nube.
- Razonamiento matemático en dispositivos sin GPU dedicada: con GSM8K por encima del 91% en modo no-think, el modelo puede resolver problemas aritméticos y de varios pasos en un Mac M1 Pro o un portátil Windows con gráficos integrados.
- Generación y revisión de código en local: HumanEval pass@1 de 83,54% permite usar el modelo como asistente de programación en entornos sin acceso a internet o con requisitos de privacidad estrictos.
- Análisis de documentos largos: la ventana de 128K tokens con caché KV de 1,47 GiB permite resumir o consultar contratos, informes o bases de código extensas en un solo paso.
- Prototipado rápido en investigación: investigadores que necesitan evaluar el comportamiento de Gemma 4 MoE en hardware modesto pueden desplegarlo sin infraestructura de servidores.
- Educación y demos interactivas: la Web UI de escritorio y la app Android facilitan demostraciones en aulas o talleres sin depender de conectividad.
- Evaluación de técnicas de cuantización extrema: el paquete sirve como referencia para estudiar el impacto de 2,5 bits en tareas de razonamiento y código frente a los pesos BF16 originales.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Benchmark | Metrica | Resultado | Configuracion |
|---|---|---|---|
| GSM8K (main, test) | Exact Match (%) | 91,51 | 0-shot, greedy, no-think (Mac M1 Pro Metal, 1207/1319) |
| ARC-Challenge (test) | Accuracy (%) | 92,24 | 0-shot, greedy, no-think (Mac M1 Pro Metal, 1081/1172) |
| HumanEval (test) | pass@1 (%) | 83,54 | 0-shot, greedy, no-think, max_tokens=512 (Mac M1 Pro Metal, 137/164) |
| MMLU (57 asignaturas, 20/asignatura) | Accuracy (%) | 73,51 | 5-shot, greedy, no-think (Radeon 890M OpenCL, 838/1140) |
| HellaSwag (primeros 1.000 de validacion) | Accuracy (%) | 80,0 | 0-shot, greedy, no-think (Radeon 890M OpenCL, 800/1000) |

Rendimiento de inferencia declarado:

| Plataforma | Throughput pico |
|---|---|
| Mac M1 Pro (Metal) | 129,3 tok/s |
| Windows Radeon 890M (OpenCL) | 85,6 tok/s |
| Android v5.1 | 20,5-23,3 tok/s |

## Requisitos de hardware

- VRAM/RAM estimada: el paquete de pesos ocupa 7,53 GiB; la caché KV para 128K tokens requiere 1,47 GiB adicionales. En la práctica se recomienda un mínimo de 10-12 GB de memoria unificada o RAM del sistema.
- GPU recomendadas: Apple Silicon (M1 Pro o superior con Metal), GPUs integradas AMD Radeon 890M y similares con OpenCL, GPUs Android con Adreno o Mali.
- Cabe en GPU de consumo: sí, en Mac de 16 GB, portátiles Windows con gráficos integrados y teléfonos Android de gama alta. No requiere GPU dedicada de datacenter.
- Opciones de despliegue: motor propio FuxMul (obligatorio), con Web UI de escritorio y APK de Android incluidas. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que usa formato `.astca` propietario.
- Latencia y throughput: 129,3 tok/s en M1 Pro, 85,6 tok/s en Radeon 890M, 20,5-23,3 tok/s en Android. La decodificación especulativa con MTP (150,5 MiB) contribuye a estas cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| FuxSmall-Gemma-4-26B-A4B-IT (esta ficha) | 26B totales / 4B activos | 128K | 2,5 bits (7,53 GiB) | Apache 2.0 pesos / AGPL 3.0 motor | FuxMul (macOS, Windows, Android) |
| google/gemma-4-26B-A4B-it (BF16) | 26B totales / 4B activos | 128K | BF16 (~47 GiB) | Gemma (terminos de Google) | PyTorch, vLLM, TGI |
| Cuantizaciones GGUF de Gemma 4 26B-A4B (Q4_K_M) | 26B totales / 4B activos | 128K | 4 bits (~15-16 GiB) | Gemma (terminos de Google) | llama.cpp, Ollama |
| Modelos densos de ~7-8B cuantizados a 4 bits | 7-8B | 8K-128K segun modelo | 4 bits (~4-5 GiB) | Variada | llama.cpp, Ollama, vLLM |

La ventaja principal de esta ficha frente a las alternativas es el tamano (7,53 GiB frente a ~15-16 GiB de un GGUF Q4_K_M) y la portabilidad a Android, a costa de un formato propietario y de la ausencia de verificación independiente de los benchmarks. No se dispone de datos de rendimiento comparables del modelo base BF16 en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente; la propia fuente se denomina "Trust Me Bro", lo que invita a tratarlos con cautela.
- El modelo solo declara soporte de inglés; no se documenta comportamiento multilingüe.
- El formato `.astca` y el motor FuxMul son propietarios: no hay interoperabilidad con el ecosistema estándar (llama.cpp, vLLM, TGI, Ollama), lo que dificulta la integración en producción.
- La licencia es compuesta: pesos Apache 2.0 pero motor AGPL 3.0, lo que puede imponer obligaciones de copyleft al distribuir software que incorpore el motor.
- No se documentan capacidades de tool calling, function calling, visión, audio ni agentes multi-paso; no debe asumirse su disponibilidad.
- Una cuantización de 2,5 bits implica pérdida de precisión frente a BF16; los resultados en tareas fuera de los benchmarks declarados pueden degradarse de forma no caracterizada.
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado en la información disponible.
- El modelo base Gemma 4 está sujeto a los términos de licencia de Google; el uso comercial debe verificarse contra dichos términos además de la licencia declarada en esta ficha.
- No hay información sobre sesgos conocidos ni sobre evaluación de seguridad del modelo cuantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/McSlyver/gemma-4-26B-A4B-it-FuxMul
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Version 6.40 GiB (A-v4.1): https://huggingface.co/McSlyver/FuxSmall-gemma-4-26B-A4B-it-6.40GiB
- Informe GSM8K: https://huggingface.co/McSlyver/FuxSmall-gemma-4-26B-A4B-it-7.53GiB/blob/main/benchmarks/public_gsm8k_a_v3_report.json
- Informe ARC-Challenge: https://huggingface.co/McSlyver/FuxSmall-gemma-4-26B-A4B-it-7.53GiB/blob/main/benchmarks/public_arc_challenge_1172_a_v3_report.json
- Informe HumanEval: https://huggingface.co/McSlyver/FuxSmall-gemma-4-26B-A4B-it-7.53GiB/blob/main/benchmarks/public_humaneval_164_a_v3_report.json
- Informe MMLU y HellaSwag: https://huggingface.co/McSlyver/FuxSmall-gemma-4-26B-A4B-it-7.53GiB/blob/main/benchmarks/gemma4_26b_astca_mmlu_hellaswag_report.json
- Licencia compuesta: https://huggingface.co/McSlyver/FuxSmall-gemma-4-26B-A4B-it-7.53GiB/blob/main/LICENSING.md
- APK Android: https://huggingface.co/McSlyver/FuxSmall-gemma-4-26B-A4B-it-7.53GiB/resolve/main/engine/android_app/FuxMulChat.apk
