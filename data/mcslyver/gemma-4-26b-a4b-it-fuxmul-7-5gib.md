# McSlyver/gemma-4-26B-A4B-it-FuxMul-7.5GiB

## Resumen

FuxSmall-Gemma-4-26B-A4B-IT-7.53GiB es una cuantizacion agresiva a 2.5 bits del modelo MoE Gemma-4-26B-A4B-IT de Google, publicada por el usuario McSlyver bajo el formato propietario FuxMul (`.astca`). El objetivo es permitir la inferencia completamente offline de un modelo de 26B parametros totales en hardware de consumo: Apple Silicon, PCs Windows con GPU integrada (Radeon 890M) y dispositivos Android, sin necesidad de PyTorch ni de `llama.cpp`. El pack ocupa 7.53 GiB, lo que supone una compresion de 6.25x respecto a los pesos BF16 originales.

La relevancia de esta ficha es doble: por un lado documenta un ejercicio de cuantizacion extrema (2.5 bits) sobre una arquitectura MoE moderna; por otro, introduce un motor de inferencia propio (licencia AGPL-3.0) con decodificacion especulativa acelerada por GPU (150.5 MiB), cache KV de 128K contexto en 1.47 GiB y una app Android de 253 KiB. El autor declara velocidades de hasta 129.3 tok/s en Mac M1 Pro, 85.6 tok/s en Radeon 890M y 20.5-23.3 tok/s en Android.

Es importante subrayar que se trata de un artefacto de terceros, no oficial de Google, con licencia mixta (pesos Apache-2.0, motor AGPL-3.0) y cuyos benchmarks han sido autodeclarados por el autor en su informe "Trust Me Bro", sin verificacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base: google/gemma-4-26B-A4B-it) |
| Parametros totales | 26B (heredados del modelo base) |
| Parametros activos | 4B (heredados del modelo base, prefijo A4B) |
| Longitud de contexto | 128K tokens (cache KV declarada de 1.47 GiB) |
| Tipos de cuantizacion | 2.5 bits, formato propietario FuxMul (`.astca`), con variantes A-v3 (7.53 GiB) y A-v4.1 (6.40 GiB) |
| Idiomas soportados | Ingles (declarado; el modelo base Gemma soporta mas, pero la model card solo lista `en`) |
| Licencia | Mixta: pesos Apache-2.0, motor AGPL-3.0 (`apache-2.0-weights-agpl-3.0-engine`) |
| Formato de pesos | `.astca` (FuxMul propietario); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con mezcla de expertos (MoE) de Google, con 26B parametros totales y 4B activos por token. Esta cuantizacion no reentrena ni modifica la arquitectura: compila directamente los pesos BF16 oficiales de Google a un formato propietario de 2.5 bits denominado FuxMul, con esquema de bitplane y tablas LUT4 (etiqueta `lut4` en el repo). El pack final pesa 7.53 GiB, un 16% del tamano BF16.

El motor de inferencia es propio y multiplataforma (macOS/Metal, Windows, AMD, AVX-512, AVX2, Android/Adreno/Mali/OpenCL). Incorpora decodificacion especulativa acelerada por GPU (150.5 MiB de artefacto auxiliar), soporte de MTP (multi-token prediction, etiqueta `mtp`) y un cache KV optimizado para 128K de contexto en 1.47 GiB. No se dispone de informacion sobre el dataset de entrenamiento ni sobre el proceso de RLHF/DPO, ya que corresponde al modelo base de Google y no se detalla en la model card.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`).
- Razonamiento matematico y resolucion de problemas (GSM8K reportado al 91.51%).
- Generacion de codigo (HumanEval pass@1 reportado al 83.54%).
- Razonamiento de sentido comun y conocimiento general (ARC-Challenge 92.24%, MMLU 73.51%, HellaSwag 80.0%).
- Inferencia 100% offline en Mac, Windows y Android.
- Decodificacion especulativa con MTP para acelerar la generacion.
- Ventana de contexto larga de 128K tokens.
- Interfaz de chat de escritorio (Web UI) y app Android (`FuxMulChat.apk`, 253 KiB).
- No se documenta soporte explicito de tool calling, function calling ni de agentes multi-paso en la informacion disponible.
- Capacidades multilingues limitadas segun la model card (solo `en` declarado).

## Casos de uso

- Asistente de chat offline en portatil: ejecutar el modelo en un Mac con 16 GB de RAM usando el motor Metal incluido, sin conexion a internet ni dependencias de PyTorch, para tareas de redaccion y consulta general.
- Inferencia en PC Windows con GPU integrada: aprovechar la variante A-v3 (7.53 GiB) o A-v4.1 (6.40 GiB) en equipos con Radeon 890M u otras iGPU, alcanzando hasta 85.6 tok/s segun el autor, util para demos y prototipos sin GPU dedicada.
- Asistente movil privado: instalar `FuxMulChat.apk` (253 KiB) en un Android de gama alta para tener un LLM de 26B funcionando localmente a 20.5-23.3 tok/s, sin enviar datos a la nube.
- Procesamiento de documentos largos: usar la ventana de 128K tokens con cache KV de 1.47 GiB para resumir o consultar contratos, manuales o articulos extensos en local.
- Educacion y experimentacion: estudiar el impacto de la cuantizacion a 2.5 bits sobre un MoE comparando los resultados declarados (GSM8K, HumanEval, MMLU) frente al modelo BF16 original.
- Desarrollo de herramientas de codigo en local: aprovechar el 83.54% de pass@1 en HumanEval para autocompletado y generacion de funciones en entornos sin acceso a APIs externas.
- Investigacion en tecnicas de compresion: usar el pack como referencia reproducible de cuantizacion extrema con bitplane y LUT4 sobre arquitecturas MoE.

## Benchmarks y rendimiento

Resultados declarados por el autor (informe "FuxMul A-v3 Trust Me Bro Benchmark Report"), sin verificacion independiente:

| Benchmark | Metrica | Resultado | Configuracion | Hardware |
|---|---|---|---|---|
| GSM8K (main, test) | Exact Match (%) | 91.51 | 0-shot, greedy, no-think | Mac M1 Pro Metal (1207/1319) |
| ARC-Challenge (test) | Accuracy (%) | 92.24 | 0-shot, greedy, no-think | Mac M1 Pro Metal (1081/1172) |
| HumanEval (test) | pass@1 (%) | 83.54 | 0-shot, greedy, no-think, max_tokens=512 | Mac M1 Pro Metal (137/164) |
| MMLU (57 asignaturas, 20/asignatura) | Accuracy (%) | 73.51 | 5-shot, greedy, no-think (1140 preguntas) | Radeon 890M OpenCL ABI v3 (838/1140) |
| HellaSwag (primeros 1000 de validacion) | Accuracy (%) | 80.0 | 0-shot, greedy, no-think (1000 preguntas) | Radeon 890M OpenCL ABI v3 (800/1000) |

Rendimiento declarado por plataforma: 129.3 tok/s pico en Mac M1 Pro, 85.6 tok/s pico en Radeon 890M, 20.5-23.3 tok/s en Android v5.1.

## Requisitos de hardware

- VRAM/RAM: el pack ocupa 7.53 GiB (variante A-v3) o 6.40 GiB (variante A-v4.1); anadir ~1.47 GiB de cache KV para contexto completo de 128K y ~150.5 MiB para el artefacto de decodificacion especulativa.
- Mac Apple Silicon: probado en M1 Pro con Metal; requiere al menos 16 GB de RAM unificada segun el autor (recomendado para margen).
- Windows: probado en Radeon 890M (iGPU); tambien soporta AMD, AVX-512 y AVX2 en CPU.
- Android: probado en dispositivos con Adreno o Mali mediante OpenCL; velocidad declarada de 20.5-23.3 tok/s.
- GPU dedicadas (A100, H100, RTX 4090): no se documenta soporte explicito; el motor esta orientado a consumer e iGPU.
- Despliegue: motor FuxMul propio (no vLLM, no llama.cpp, no Ollama, no TGI). Incluye Web UI de escritorio y `FuxMulChat.apk` para Android.
- Throughput declarado: 129.3 tok/s (M1 Pro), 85.6 tok/s (Radeon 890M), 20.5-23.3 tok/s (Android).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FuxSmall-Gemma-4-26B-A4B-IT-7.53GiB (esta ficha) | 26B totales / 4B activos | 128K | 2.5 bits (FuxMul `.astca`) | Pesos Apache-2.0, motor AGPL-3.0 | Hugging Face, motor propio, APK Android |
| google/gemma-4-26B-A4B-it (modelo base) | 26B totales / 4B activos | no disponible en esta ficha | BF16 | Gemma (terminos de Google) | Hugging Face |
| FuxSmall-Gemma-4-26B-A4B-IT-6.40GiB (variante A-v4.1) | 26B totales / 4B activos | 128K | 2.5 bits (FuxMul) | Pesos Apache-2.0, motor AGPL-3.0 | Hugging Face |
| Otras cuantizaciones GGUF del mismo base | no disponible | no disponible | 4-8 bits tipico | segun autor | Hugging Face |

No se dispone de datos de benchmarks del modelo base ni de otras cuantizaciones en la informacion proporcionada, por lo que no es posible una comparacion numerica directa.

## Limitaciones y advertencias

- Los benchmarks son autodeclarados por el autor en un informe llamado "Trust Me Bro", sin verificacion independiente ni reproducibilidad externa documentada.
- La cuantizacion a 2.5 bits puede degradar la calidad respecto al BF16 original en tareas no cubiertas por los benchmarks (razonamiento largo, instrucciones complejas, tool calling).
- Solo se declara soporte de ingles; el comportamiento en castellano no esta garantizado.
- El formato de pesos `.astca` es propietario y no es compatible con safetensors, GGUF, vLLM, llama.cpp, Ollama ni TGI; obliga a usar el motor FuxMul.
- El motor se distribuye bajo AGPL-3.0, lo que impone obligaciones de copyleft si se integra en servicios en red; revisar `LICENSING.md` antes de uso comercial.
- La licencia de los pesos (Apache-2.0) se hereda del modelo base, pero conviene verificar los terminos originales de Gemma-4 de Google.
- Repo de 16.8 GB (incluye multiples variantes y artefactos), lo que puede complicar la descarga selectiva.
- Modelo con 55 descargas y 0 likes en el momento de la ficha: ecosistema muy reducido, poca validacion por la comunidad.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- No se documentan sesgos especificos; deben asumirse los del modelo base Gemma-4.

## Enlaces

- Hugging Face: https://huggingface.co/McSlyver/gemma-4-26B-A4B-it-FuxMul-7.5GiB
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Variante A-v4.1 (6.40 GiB): https://huggingface.co/McSlyver/FuxSmall-gemma-4-26B-A4B-it-6.40GiB
- Licencia: https://huggingface.co/McSlyver/FuxSmall-gemma-4-26B-A4B-it-7.53GiB/blob/main/LICENSING.md
- Informe GSM8K: https://huggingface.co/McSlyver/FuxSmall-gemma-4-26B-A4B-it-7.53GiB/blob/main/benchmarks/public_gsm8k_a_v3_report.json
- Informe ARC-Challenge: https://huggingface.co/McSlyver/FuxSmall-gemma-4-26B-A4B-it-7.53GiB/blob/main/benchmarks/public_arc_challenge_1172_a_v3_report.json
- Informe HumanEval: https://huggingface.co/McSlyver/FuxSmall-gemma-4-26B-A4B-it-7.53GiB/blob/main/benchmarks/public_humaneval_164_a_v3_report.json
- Informe MMLU y HellaSwag: https://huggingface.co/McSlyver/FuxSmall-gemma-4-26B-A4B-it-7.53GiB/blob/main/benchmarks/gemma4_26b_astca_mmlu_hellaswag_report.json
- App Android: https://huggingface.co/McSlyver/FuxSmall-gemma-4-26B-A4B-it-7.53GiB/resolve/main/engine/android_app/FuxMulChat.apk
