# MusicForge/MusicBrewer

## Resumen

MusicBrewer es un repositorio espejo publicado por MusicForge que agrupa los ficheros de modelo utilizados por las aplicaciones móviles MusicBrewer para Android e iOS. No se trata de un modelo único entrenado por MusicForge, sino de un paquete de artefactos de terceros (ACE-Step 1.5, YuE2, Qwen3.5-4B, Gemma 4 E2B, Stable Diffusion 1.5 precompilado para QNN y un runtime NPU) redistribuidos para que las apps puedan descargarlos con mecanismos de respaldo (failsafe) si falla el repositorio original.

El contenido cubre la cadena completa de generación musical en dispositivo: modelos DiT de ACE-Step 1.5 en GGUF Q8_0 para generación de audio, modelos de lenguaje de 0,6 B y 1,7 B para el pipeline de letras/condicionamiento, codificadores de texto (Qwen3-Embedding-0.6B), VAE de audio, packs optimizados para NPU Qualcomm (Geode YuE2) y cuantizaciones MLX para iOS. El metadato del Hub indica 662.884.352 parámetros de pesos completos y un tamaño de repositorio de 46,9 GB, coherente con un conjunto de múltiples artefactos y no con un único modelo.

Su relevancia radica en que documenta una arquitectura de despliegue on-device realista para generación musical y letras en móvil, con cuantizaciones Q8_0, formatos GGUF/ONNX/safetensors/MLX y shims FastRPC/Hexagon para aceleración NPU en Snapdragon 8 Elite Gen 5. La licencia no está declarada en el repositorio; el propio README remite a las licencias de cada repositorio upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de artefactos: DiT (ACE-Step 1.5), LM transformer (0,6 B y 1,7 B), VAE de audio, codificador de texto Qwen3-Embedding-0.6B, YuE2 (AR + NAR), SD 1.5 (UNet) |
| Parametros totales | 662.884.352 (metadato Hub, agregado); por componente: ACE-Step DiT ~2,55 GB en Q8_0, LM 1,7 B y 0,6 B, Qwen3-Embedding-0.6B, YuE2 con `embed.bin` 756 MB, `ar_q8.bin` 1,9 GB, `nar_f16.bin` 2,93 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (GGUF), Q4 (packs Geode), int4-mixed-head, int4-head, qint8-all-head (MLX), f16/BF16, w8a16 (QNN ONNX) |
| Idiomas soportados | No disponible |
| Licencia | No disponible en el repositorio; el README indica que los pesos conservan las licencias de sus repositorios upstream |
| Formato de pesos | GGUF, safetensors, ONNX (QNN precompilado), MLX, binarios propios (`.bin` de Geode), `.so` (runtime NPU) |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: empaqueta y versiona artefactos de inferencia. Para Android incluye seis GGUF de ACE-Step 1.5 en la raíz (`acestep-v15-turbo-Q8_0.gguf` de 2.549.528.000 bytes para 8 pasos por defecto, `acestep-v15-sft-Q8_0.gguf` de 2.549.527.936 bytes para 50 pasos, los LM `acestep-5Hz-lm-1.7B-Q8_0.gguf` y `acestep-5Hz-lm-0.6B-Q8_0.gguf`, `Qwen3-Embedding-0.6B-Q8_0.gguf` como codificador de texto y `vae-BF16.gguf` como VAE de audio). El orden de respaldo está implementado en `AcestepModels.kt` y apunta a `Serveurperso/ACE-Step-1.5-GGUF` y `IVAdev/ace-step-1.5-gguf`.

Para NPU móvil se incluye el pack `android/geode-yue2/` con siete ficheros descargados por `Yue2Pack.kt` (`geode.json`, `tokenizer.bin`, `embed.bin`, `ar_q8.bin`, `ar_f16.bin`, `nar_f16.bin`, `vae.bin`), que corresponde a una arquitectura YuE2 con módulos autorregresivo (AR) y no autorregresivo (NAR) más VAE. También se empaquetan modelos de letras en `android/lyrics-models/` (packs Geode de Qwen3.5-4B y Gemma 4 E2B, con ficheros opcionales de refusal), un modelo SD 1.5 precompilado para QNN ONNX en cuantización w8a16 para Snapdragon 8 Elite Gen 5 (712.450.980 bytes, SHA-256 `6907dcc08adca8a09f7a28f57cb0e0b641a89ac5dde21edfd023f782f01accf7`) y el runtime NPU (`libgeode_npu.so`, `libgeode_npu_skel_v79.so`, `libgeode_npu_skel_v81.so`). Para iOS se incluyen tres cuantizaciones MLX de YuE2 (`int4-mixed-head`, `int4-head`, `qint8-all-head`), `yue2-vae/` y `sheetsage2-mlx-fp16/`. El repositorio publica un `SHA256SUMS` con 48 entradas.

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF/DPO de los modelos subyacentes, ya que el repositorio es únicamente un espejo de distribución.

## Capacidades

- Generación de audio musical mediante ACE-Step 1.5 (DiT con modo turbo de 8 pasos y modo SFT de 50 pasos).
- Generación y condicionamiento de letras con modelos de lenguaje de 0,6 B y 1,7 B, y con packs de Qwen3.5-4B y Gemma 4 E2B para la app de letras.
- Codificación de texto para prompts mediante Qwen3-Embedding-0.6B.
- Generación de portadas con Stable Diffusion 1.5 precompilado para NPU Qualcomm (w8a16).
- Inferencia acelerada en NPU Hexagon mediante el runtime Geode (`libgeode_npu.so` y skeletons v79/v81).
- Ejecución en iOS mediante cuantizaciones MLX (int4 e int8) de YuE2 y SheetSage2 en fp16.
- Descarga con mecanismos de respaldo (failsafe) entre repositorios espejo y upstream.
- Verificación de integridad mediante `SHA256SUMS` con 48 entradas.

## Casos de uso

- Generación musical on-device en apps Android: la app descarga `acestep-v15-turbo-Q8_0.gguf` y el VAE BF16 y ejecuta inferencia local en 8 pasos, lo que permite crear canciones sin conexión y sin enviar prompts a servidores externos.
- Generación musical en iOS: los packs MLX de YuE2 en int4 e int8 permiten ejecutar el pipeline AR/NAR en Apple Silicon móvil con menor huella de memoria que las versiones f16.
- Aceleración NPU en smartphones Snapdragon: el pack Geode YuE2 y el runtime FastRPC/Hexagon (skeletons v79 y v81) permiten descargar el cómputo del modelo a la NPU, reduciendo consumo y latencia frente a ejecución en CPU.
- Generación de portadas para pistas: el ZIP precompilado de SD 1.5 en QNN ONNX w8a16 para Snapdragon 8 Elite Gen 5 permite crear carátulas en el dispositivo sin depender de servicios de imagen en la nube.
- Asistencia de letras y refusal controlado: los packs de Qwen3.5-4B y Gemma 4 E2B, junto con los ficheros opcionales `refusal.gguf`/`refusal.json`, permiten generar letras y filtrar contenido no deseado localmente.
- Distribución resiliente de modelos: el patrón de failsafe documentado (`AcestepModels.kt`, `Yue2Pack.kt`) sirve como referencia para apps que necesitan descargar artefactos grandes desde múltiples espejos con verificación SHA-256.
- Reproducibilidad y auditoría de builds móviles: el `SHA256SUMS` con 48 entradas permite verificar que los binarios empaquetados en APK/IPA coinciden con los publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el pack completo de ACE-Step en Q8_0 suma aproximadamente 8,2 GB de pesos (2,55 GB DiT turbo + 2,55 GB DiT SFT + 1,98 GB LM 1,7 B + 0,71 GB LM 0,6 B + 0,78 GB Qwen3-Embedding + 0,34 GB VAE); en la práctica la app carga solo los componentes necesarios, por lo que un pipeline turbo con LM 0,6 B ronda los 4,5-5 GB.
- Pack Geode YuE2 Android: `embed.bin` 756 MB + `ar_q8.bin` 1,9 GB + `nar_f16.bin` 2,93 GB + `vae.bin` 265 MB, aproximadamente 5,8 GB si se cargan todos los módulos.
- Packs de letras: Qwen3.5-4B Geode ocupa 3.123.705.923 bytes; Gemma 4 E2B Geode ocupa 2.663.793.778 bytes.
- SD 1.5 QNN: 712.450.980 bytes, pensado para Snapdragon 8 Elite Gen 5 con NPU Hexagon.
- GPU recomendadas: no disponible para escritorio; el diseño está orientado a NPU Qualcomm (Hexagon v79/v81) en Android y a Apple Silicon (MLX) en iOS.
- Cabe en GPU consumer: no disponible; el repositorio no documenta despliegue en GPU de escritorio.
- Opciones de despliegue: GGUF (compatible con llama.cpp y runtimes GGUF), ONNX QNN (Qualcomm AI Hub), MLX (iOS), runtime Geode NPU propio. No se documenta compatibilidad con vLLM, TGI ni Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo único, sino un espejo de artefactos de varios proyectos (ACE-Step 1.5, YuE2, Qwen3.5-4B, Gemma 4 E2B, SD 1.5), por lo que una comparativa homogénea requeriría comparar cada componente con sus alternativas upstream, datos que no se proporcionan en la información disponible.

## Limitaciones y advertencias

- Licencia no declarada en el repositorio: el README indica que los pesos conservan las licencias de sus repositorios upstream, por lo que el uso comercial debe verificarse componente a componente (ACE-Step 1.5, YuE2, Qwen3.5-4B, Gemma 4 E2B, SD 1.5, Qualcomm AI Hub).
- El repositorio es un espejo, no un modelo entrenado por MusicForge; la autoría y responsabilidad sobre sesgos y calidad recaen en los proyectos upstream.
- Tamaño del repositorio de 46,9 GB: la descarga completa no es viable en dispositivos con almacenamiento limitado; las apps descargan subconjuntos por componente.
- Los ficheros `ar_q4.bin`, `geode.ar_q4.json`, `nar_q8.bin` y `geode.nar_q8.json` no están espejados y la app no los referencia; no deben asumirse disponibles.
- Los ficheros opcionales de refusal de Gemma 4 E2B no son cargados por la app, según el README.
- El modelo SD 1.5 QNN está precompilado específicamente para Snapdragon 8 Elite Gen 5 (w8a16); no es portable a otras NPU sin recompilación.
- No se documentan idiomas soportados, longitud de contexto ni benchmarks; no es posible evaluar calidad o cobertura lingüística a partir de la información disponible.
- Riesgo de alucinación y sesgos: no evaluables con los datos proporcionados; aplican los riesgos conocidos de los modelos upstream (DiT de audio, LM de letras, SD 1.5).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MusicForge/MusicBrewer
- Upstream ACE-Step 1.5 GGUF: https://huggingface.co/Serveurperso/ACE-Step-1.5-GGUF
- Espejo ACE-Step 1.5 GGUF alternativo: https://huggingface.co/IVAdev/ace-step-1.5-gguf
- Upstream Geode YuE2: https://huggingface.co/Maximilian228/Geode-YuE2
- Upstream Geode Qwen3.5-4B Agentic Coder: https://huggingface.co/Maximilian228/Geode-Qwen3.5-4B-Agentic-Coder
- Upstream Geode Gemma 4 E2B: https://huggingface.co/Maximilian228/Geode-Gemma-4-E2B
- Qualcomm AI Hub (SD 1.5 precompilado QNN): https://aihub.qualcomm.com/
