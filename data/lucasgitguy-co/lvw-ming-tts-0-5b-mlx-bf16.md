# Lucasgitguy-co/LvW-Ming-TTS-0.5B-MLX-bf16

## Resumen

LvW-Ming-TTS-0.5B-MLX-bf16 es una conversión al formato MLX (Apple Silicon) del modelo de síntesis de voz LvW-Ming-TTS-0.5B, un sistema text-to-speech con capacidad de clonación de voz desarrollado por el usuario Lucasgitguy-co. La conversión se realizó con la herramienta `mlx_audio.convert` de la librería mlx-audio en versión 0.6.6, manteniendo los pesos en bfloat16 sin modificar. El resultado es un modelo ejecutable de forma nativa en hardware Apple mediante el framework MLX.

El modelo es un fine-tune del mismo autor sobre una base previa, orientado a síntesis multilingüe en siete idiomas (chino, inglés, alemán, español, francés, coreano y japonés). Pese a su nombre comercial "0.5B", el recuento real de parámetros en los safetensors es de aproximadamente 1.479 millones, es decir, cerca de 1.5B. El repositorio ocupa 3.0 GB.

Es relevante principalmente por dos motivos: es una de las pocas alternativas de TTS con clonación de voz empaquetadas para MLX, y su model card documenta con transparencia inusual que el fine-tune **no supera al modelo base** en las pruebas de retención (release gate fallido). El autor lo publica para inspección y recomienda usar el modelo base para producción real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Densa (tag `dense`); arquitectura TTS con encoder de hablante CAM++ y código personalizado (`custom_code`) |
| Parametros totales | 1.479.454.868 (~1.5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (esta version); no se documentan otras en la informacion disponible |
| Idiomas soportados | zh, en, de, es, fr, ko, ja |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, bfloat16); incluye `campplus.safetensors` para el encoder de hablante |

## Arquitectura y entrenamiento

El modelo es un sistema text-to-speech denso con un encoder de hablante basado en CAM++ (empleado para la clonación de voz), empaquetado con código personalizado (`custom_code`) y convertido a MLX. La conversión a bfloat16 no altera los pesos originales; el encoder `campplus.safetensors` se convirtió con el conversor propio de mlx-audio. La model card no detalla la arquitectura interna del decodificador acústico ni el vocoder.

Respecto al entrenamiento, la información disponible es limitada: se trata de un fine-tune del modelo base `Lucasgitguy-co/LvW-Ming-TTS-0.5B`, con documentación de calibración en `calibration/README.md` y de entrenamiento en el directorio `training/` del repositorio. No se especifican el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card sí documenta el resultado de la evaluación: el fine-tune no mejora al base (error medio 7.11% frente a 6.99%), aumenta los fallos de parada (3/420 frente a 2/420) y empeora el español más de lo permitido por las reglas predefinidas.

## Capacidades

- Síntesis de voz (text-to-speech) en siete idiomas: chino, inglés, alemán, español, francés, coreano y japonés.
- Clonación de voz mediante audio de referencia y su transcripción exacta (`--ref_audio` y `--ref_text`).
- Voces integradas predefinidas (por ejemplo, `US_Emma`).
- Selección de idioma mediante el parámetro `--lang_code` (de, es, fr, ko, ja).
- Ejecución nativa en Apple Silicon a través de MLX y la librería mlx-audio.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión ni audio de entrada más allá de la referencia de clonación.

## Casos de uso

- Generación de audiolibros y narración: el modelo permite sintetizar texto largo en varios idiomas con voces integradas, adecuado para prototipos en Mac con Apple Silicon.
- Doblaje y localización de contenido: con soporte para siete idiomas y selección vía `--lang_code`, se puede generar una misma locución en distintos idiomas para vídeos o podcasts.
- Clonación de voz para proyectos creativos: usando `--ref_audio` y `--ref_text` se puede reproducir el timbre de una voz propia o autorizada en producciones de ficción.
- Asistentes de voz en aplicaciones macOS: al ejecutarse sobre MLX, puede integrarse en apps nativas de Apple sin depender de servicios en la nube.
- Accesibilidad: conversión de texto a voz para lectores de pantalla o interfaces habladas en entornos locales con privacidad de datos.
- Investigación en TTS: el repositorio incluye material de calibración y entrenamiento que permite estudiar el proceso de fine-tune y reproducir la evaluación.
- Pruebas de concepto de pipelines de voz: útil para validar flujos de TTS en MLX antes de migrar al modelo base en producción.

## Benchmarks y rendimiento

La model card reporta métricas de error de síntesis (probablemente tasa de error de palabras o caracteres) sobre conjuntos retenidos, no benchmarks estándar de TTS como MMLU o HumanEval:

| Metrica | Base | Este modelo | Resultado |
|---|---|---|---|
| Error medio (conjunto retenido) | 6.99% | 7.11% | FAIL |
| Fallos de parada | 2/420 | 3/420 | FAIL |
| Empeoramiento por idioma (>10% o +0.5 pt) | — | es empeora | FAIL |
| Error medio en formato (30 frases en/zh) | 6.91% (PyTorch) | 8.90% (MLX) | FAIL |

No se han publicado resultados de benchmarks estándar de TTS (como MOS, WER o similares) en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: al tratarse de un modelo de ~1.5B parámetros en bf16, los pesos ocupan aproximadamente 3 GB; se recomienda al menos 6-8 GB de memoria unificada para inferencia con margen.
- GPU recomendadas: hardware Apple Silicon (series M1, M2, M3, M4) por ser una conversión MLX; no está pensado para GPU NVIDIA.
- Cabe en equipos consumer Apple: sí, en Mac con 8 GB o más de memoria unificada, aunque 16 GB ofrece más holgura.
- Opciones de despliegue: `mlx_audio.tts.generate` (mlx-audio >= 0.6.1); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LvW-Ming-TTS-0.5B-MLX-bf16 | ~1.5B | 7 | MIT | safetensors (MLX) | Fine-tune con release gate fallido; recomendado usar el base |
| LvW-Ming-TTS-0.5B (base) | ~1.5B | 7 | MIT | safetensors | Mejor error medio (6.99%) y menos fallos de parada |
| Otras alternativas TTS | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información |

## Limitaciones y advertencias

- El fine-tune no supera al modelo base: error medio superior, más fallos de parada y degradación del español. El autor recomienda el modelo base para uso real.
- El control de formato falla: error medio de 8.90% frente a 6.91% del modelo PyTorch en las mismas frases.
- mlx-audio 0.6.0 y anteriores cargan el modelo pero generan palabras incorrectas; es obligatorio usar 0.6.1 o superior.
- Los embeddings de hablante CAM++ no se extraen automáticamente en mlx-audio.
- La normalización de texto no está portada: los números deben escribirse como palabras.
- Riesgo de uso indebido de la clonación de voz: no se debe suplantar a personas reales sin consentimiento ni engañar; etiquetar el audio sintético cuando pueda confundirse con una grabación real.
- Riesgo de alucinación o errores de pronunciación inherente a los sistemas TTS, no cuantificado en la información disponible.
- Licencia MIT permite uso comercial, pero las restricciones de uso responsable del modelo base se heredan.
- No se documentan sesgos específicos ni limitaciones de contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/LvW-Ming-TTS-0.5B-MLX-bf16
- Modelo base: https://huggingface.co/Lucasgitguy-co/LvW-Ming-TTS-0.5B
- Librería mlx-audio: https://github.com/Blaizzy/mlx-audio
- Herramienta de calibración: https://github.com/Gitguy268/lvw-calibrate
