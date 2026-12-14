# myjellylabs/Swan-1.1

## Resumen

Swan 1.1 es un modelo de síntesis de voz (text-to-speech) de pesos abiertos desarrollado por MyJellyLabs, presentado como la evolución de mayor volumen de datos de Swan 1.0. Se trata de un modelo de aproximadamente 2.290 millones de parámetros que genera audio a 48 kHz y forma parte de la serie Bird del autor, junto con Swift 1.0 y Wren 1.0. Su propuesta principal es ofrecer voz sintética expresiva y clonación de voz en hindi, hinglish, inglés indio, inglés global y chino, con licencia Apache-2.0 íntegra y sin restricciones de uso comercial.

El modelo se construye sobre la arquitectura de latentes continuos sin tokenizador de OpenBMB VoxCPM2, que combina un modelo de lenguaje MiniCPM-4-1B con un módulo LocDiT y un códec AudioVAE V2 que eleva la señal de 16 kHz a 48 kHz. El ajuste fino se realizó sobre aproximadamente 15.100 clips curados de cinco fuentes con licencias compatibles (CC-BY-4.0 y Apache-2.0), con un énfasis claro en la prosodia del hindi y el hinglish para casos de atención al cliente y agentes de voz.

Su relevancia actual radica en tres factores: la licencia Apache-2.0 sin cláusulas adicionales, la capacidad de clonación de voz zero-shot y streaming en tiempo real, y la inclusión de una auditoría objetiva de olvido catastrófico mediante CER/WER con Whisper. Está pensado para desarrolladores que necesitan un TTS multilingüe desplegable en producción con vLLM-Omni, Nano-vLLM o llama.cpp-omni.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VoxCPM2 sin tokenizador: MiniCPM-4-1B (LM) + LocDiT + AudioVAE V2 (16 kHz a 48 kHz) |
| Parametros totales | 2.290.004.544 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (por defecto), FP16 (para GPUs pre-Ampere), GGUF Q8_0 + F16 acústico para llama.cpp-omni |
| Idiomas soportados | Hindi (hi), inglés (en), chino (zh), multilingüe (30 idiomas base heredados de VoxCPM2) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors + config.json + audiovae.pth); GGUF disponible vía conversión |

## Arquitectura y entrenamiento

Swan 1.1 hereda la arquitectura de latentes continuos sin tokenizador de VoxCPM2. El pipeline combina un modelo de lenguaje MiniCPM-4-1B que modela la secuencia de latentes acústicos, un módulo de difusión LocDiT que refina la representación y un códec AudioVAE V2 que decodifica a 48 kHz partiendo de una representación interna de 16 kHz. Esta combinación permite síntesis de alta fidelidad sin depender de un tokenizador discreto de audio, lo que facilita la expresividad y la clonación zero-shot.

El ajuste fino se realizó sobre aproximadamente 15.100 clips curados, con 7.000 pasos y unas 7,65 épocas a una tasa de aprendizaje de 8e-5. La composición del dataset incluye 5.200 clips de 18 hablantes de hindi de estudio, 3.500 clips de hinglish (MUCS-Hinglish), 2.200 clips de inglés indio (svarah_indian_en), 3.600 clips de inglés global (LibriTTS-R) y 600 clips de chino (WenetSpeech-S) como replay anti-olvido. Todos los clips se recortaron de silencio con menos de 0,5 s de relleno para mitigar artefactos de inicio y de fin de secuencia (EOS runaway). El modelo se fusionó con WiSE-FT a un factor de 0,75 para reforzar la prosodia del hindi y el hinglish sin degradar el diseño de voz en inglés, chino y hindi ni los 30 idiomas base. No se documenta en la información disponible el uso de RLHF o DPO.

## Capacidades

- Generación de voz a 48 kHz con síntesis de latentes continuos y superresolución mediante AudioVAE V2.
- Clonación de voz zero-shot mediante `reference_wav_path` aislado y clonación por continuación.
- Diseño de voz por descripción en lenguaje natural en inglés, chino e hindi, anteponiendo la descripción entre paréntesis ASCII al texto.
- Streaming en tiempo real por chunks con `generate_streaming()`, con streaming unidireccional fragmentado por frases.
- Tres modos de velocidad: `fast` (6 pasos, cfg 1.8), `balanced` (8 pasos, cfg 2.0) y `studio` (10 pasos, cfg 2.0).
- Presets de estilo para atención al cliente en hindi, hinglish e inglés indio, además de un preset en chino.
- Capacidades multilingües heredadas de VoxCPM2: 30 idiomas base, con especialización en hindi, hinglish, inglés indio, inglés global y chino.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Atención al cliente en hindi y hinglish: los presets `support_female_hi` y `support_male_hi` generan voces conversacionales naturales para agentes de voz que gestionan consultas de pedidos, con la prosodia ajustada específicamente sobre 5.200 clips de hindi de estudio y 3.500 de hinglish.
- Agentes de voz en tiempo real: el modo `fast` con 6 pasos de inferencia y `generate_streaming()` permite emitir audio por chunks con latencia reducida, adecuado para asistentes telefónicos y sistemas de respuesta interactiva.
- Soporte en inglés indio: el preset `support_indian_en` y los 2.200 clips de `svarah_indian_en` permiten construir líneas de atención al cliente para el mercado indio en inglés con acento y entonación locales.
- Clonación de voz para narración de marca: la clonación zero-shot con `reference_wav_path` permite generar locuciones con una voz corporativa concreta a partir de una muestra de referencia, sin reentrenamiento.
- Diseño de voz para asistentes personalizados: la descripción en lenguaje natural permite definir el timbre, el género y el registro (por ejemplo, `(cheerful, expressive female Hindi voice)`) sin necesidad de muestras de audio.
- Audiolibros y contenido educativo multilingüe: los 30 idiomas base y el modo `studio` a 10 pasos permiten generar narraciones de alta fidelidad a 48 kHz para cursos, pódcast y material formativo.
- Despliegue en CPU y Apple Silicon: la conversión a GGUF con `llama.cpp-omni` (Q8_0 BaseLM + F16 acústico) permite ejecutar el modelo en entornos de borde sin GPU dedicada.

## Benchmarks y rendimiento

La información disponible incluye una auditoría objetiva de olvido catastrófico (`eval_samples/asr_antiforgetting_report.json`) que mide CER/WER con `openai/whisper-small` antes y después del ajuste fino en hindi, hinglish, inglés indio, inglés global, diseño de voz en chino, clonación zero-shot y español. Sin embargo, no se proporcionan los valores numéricos de dicha auditoría ni resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a un modelo TTS.

Como referencia de rendimiento, la model card indica un RTF de aproximadamente 0,132 con vLLM-Omni y de aproximadamente 0,13 con Nano-vLLM-VoxCPM en GPUs Ampere, Ada y Hopper.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2.290 millones de parámetros en BF16, el peso de los pesos ronda los 4,6 GB, por lo que se necesita margen adicional para el códec y los buffers de difusión.
- GPU recomendadas: Ampere o superior (A100, H100, RTX 30/40) para BF16 nativo; Tesla T4 (`sm_75`) requiere cambiar `"dtype"` a `"float16"` en `config.json` para evitar la emulación software de BF16.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 de 12 GB o superiores, aunque el dato exacto de VRAM no está confirmado en la información disponible.
- Opciones de despliegue: vLLM-Omni (`vllm serve myjellylabs/Swan-1.1 --omni`), Nano-vLLM-VoxCPM, llama.cpp-omni para CPU y Apple Silicon, y la librería `voxcpm>=2.0.2` en PyTorch.
- Latencia y throughput: RTF aproximado de 0,132 en vLLM-Omni y 0,13 en Nano-vLLM-VoxCPM; el modo `fast` con 6 pasos reduce la latencia frente a `balanced` (8 pasos) y `studio` (10 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas destacados | Licencia | Despliegue |
|---|---|---|---|---|---|
| Swan 1.1 | 2.290 M | no disponible | Hindi, hinglish, inglés indio, chino, 30 base | Apache-2.0 | vLLM-Omni, Nano-vLLM, llama.cpp-omni |
| VoxCPM2 (OpenBMB) | no disponible | no disponible | Multilingüe base | no disponible en la información | voxcpm, vLLM-Omni |
| Swift 1.0 (MyJellyLabs) | no disponible | no disponible | no disponible | no disponible en la información | no disponible |
| Wren 1.0 (MyJellyLabs) | no disponible | no disponible | no disponible | no disponible en la información | no disponible |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado métricas numéricas de la auditoría anti-olvido; el informe existe pero sus valores no están en la información disponible, por lo que no se puede verificar cuantitativamente la degradación en los idiomas base.
- El ajuste fino se concentra en hindi, hinglish e inglés indio; el rendimiento en los 30 idiomas base puede haberse degradado y solo se mitiga con 600 clips de replay en chino.
- El modo `fast` con 6 pasos y cfg 1.8 prioriza latencia sobre calidad; para producción con requisitos de fidelidad conviene `balanced` o `studio`.
- En GPUs pre-Ampere como la Tesla T4 es necesario modificar manualmente `config.json` a `"dtype": "float16"`; de lo contrario se ejecuta emulación software de BF16 con la penalización de rendimiento correspondiente.
- En llama.cpp-omni se recomienda Q8_0 para el BaseLM y F16 para el acústico; el uso de Q4_K_M en utterances largas puede producir artefactos.
- Riesgo de alucinación acústica y artefactos de inicio o fin de secuencia, mitigado con el recorte de silencio del dataset pero no eliminado.
- La clonación de voz zero-shot plantea riesgos de suplantación y uso indebido; aunque la licencia Apache-2.0 permite uso comercial, el despliegue debe incorporar controles de consentimiento y verificación de identidad.
- No se documentan sesgos demográficos específicos más allá de la composición del dataset (18 hablantes de hindi, predominantemente de estudio), lo que puede limitar la diversidad de voces.
- El modelo es TTS: no soporta tool calling, razonamiento multi-paso ni generación de texto, por lo que no debe evaluarse con benchmarks de LLM.

## Enlaces

- Hugging Face: https://huggingface.co/myjellylabs/Swan-1.1
- Repositorio VoxCPM (OpenBMB): https://github.com/OpenBMB/VoxCPM
- Nano-vLLM-VoxCPM: https://github.com/a710128/nanovllm-voxcpm
- llama.cpp-omni: https://github.com/tc-mb/llama.cpp-omni
