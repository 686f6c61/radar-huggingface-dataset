# aiparkmsg/silero-tts-v5_6-ru

## Resumen

Silero TTS v5.6 (ruso) es un sistema de síntesis de voz neuronal desarrollado originalmente por Silero Team. Esta entrada de Hugging Face, publicada por el usuario `aiparkmsg`, no es el checkpoint original, sino un paquete derivado y reempaquetado para el motor móvil de la aplicación AIPark. El modelo base `v5_6_ru.pt` se ha dividido en módulos TorchScript Lite y ExecuTorch, y se ha complementado con un conjunto ONNX completo y módulos de preprocesado de texto (acentuación, homógrafos, «ё», números).

El paquete resuelve el problema de ejecutar TTS ruso de calidad en dispositivos móviles sin cargar un checkpoint PyTorch completo. La arquitectura subyacente es la de Silero v5.6: un modelo acústico texto-a-mel seguido de un vocoder con iSTFT que produce audio PCM a 48 kHz. El paquete incluye cinco voces rusas (`aidar`, `baya`, `kseniya`, `eugene`, `xenia`) y soporte de énfasis lógico mediante la sintaxis `*palabra*` con intensidad de 0 a 3.

Es relevante ahora porque ofrece una vía práctica de despliegue TTS en Android mediante ExecuTorch/XNNPACK y ONNX Runtime, con control explícito de tipos de frase (afirmación, pregunta wh, pregunta general, pregunta alternativa, tag question, exclamación) y un conjunto completo de artefactos verificables por SHA256. El repositorio ocupa aproximadamente 0,4 GB y contiene 19 archivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo acústico texto-a-mel + vocoder con cabeza iSTFT (Silero v5.6) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen módulos TorchScript Lite, ExecuTorch y ONNX; no se documentan niveles de cuantización) |
| Idiomas soportados | Ruso (`ru`) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | TorchScript Lite (`.ptl`), ExecuTorch (`.pte`), ONNX (`.onnx`); no incluye el `.pt` original |

## Arquitectura y entrenamiento

El paquete deriva del checkpoint original `v5_6_ru.pt` de Silero TTS v5.6. La inferencia se descompone en etapas: `tts_mel.ptl` convierte texto en mel-espectrograma; `backbone.pte` implementa el backbone del vocoder en ExecuTorch con XNNPACK y concentra aproximadamente el 77 % del tiempo de cómputo; `head.ptl` aplica la cabeza iSTFT que genera PCM a 48 kHz. El preprocesado de texto se apoya en `onnx/silero_stress.onnx` (acentuación, «ё» y homógrafos) y `onnx/ngram_core.onnx` (n-gramas), ambos obligatorios junto al paquete en el motor ET.

El paquete incorpora módulos adicionales de refinamiento: `accentor.ptl` (acentos y «ё» para v5.6), `homo.ptl` (homógrafos, 39 MB), `dur.ptl` y `pitch.ptl` (ajuste de duraciones y tono). El conjunto ONNX alternativo incluye `acoustic_v5_6_ru.onnx`, `dur_predictor_v5_6_ru.onnx`, `pitch_predictor_v5_6_ru.onnx` y `vocoder_v5_6_ru.onnx` (150,8 MB), lo que permite ejecutar sin ExecuTorch sobre ONNX Runtime en C++ o Android. El forward del motor ET acepta 14 argumentos, incluyendo identificadores de tipo de frase y una máscara de énfasis con desplazamiento de 6. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Síntesis de voz en ruso con cinco voces: `aidar`, `baya`, `kseniya`, `eugene`, `xenia` (por defecto `xenia`).
- Generación de audio WAV a 48 kHz; la aplicación admite también 8, 24 y 48 kHz.
- Control de tipo de frase: afirmación, pregunta wh, pregunta general, pregunta alternativa, tag question y exclamación.
- Énfasis lógico por palabra mediante la sintaxis `*palabra*` con intensidad de 0 a 3.
- Preprocesado lingüístico integrado: acentuación, «ё», expansión de números y resolución de homógrafos.
- Ajuste de duraciones y de altura tonal mediante módulos dedicados.
- Dos rutas de ejecución: ExecuTorch/XNNPACK (prioritaria en modo AUTO) y ONNX Runtime.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Lectura por voz en aplicaciones Android: integración del paquete completo en `Android/data/com.aipark/files/models/tts/silero-tts-v5_6-ru/` para que el motor AIPark cargue los módulos ET y sintetice texto en ruso sin conexión.
- Asistentes conversacionales en ruso: el control de tipos de frase permite entonación adecuada en preguntas y exclamaciones, lo que mejora la naturalidad en diálogos multi-turno.
- Accesibilidad y lectores de pantalla: generación de audio a 48 kHz con énfasis por palabra para resaltar términos clave en la locución.
- Despliegue en servidores C++ o Android con ONNX Runtime: uso de `acoustic_v5_6_ru.onnx` junto con los predictores y el vocoder para evitar la dependencia de ExecuTorch.
- Preprocesado de textos rusos para TTS: reutilización de `silero_stress.onnx` y `ngram_core.onnx` para acentuar y desambiguar homógrafos antes de cualquier motor de síntesis.
- Pruebas de integración en pipelines móviles: verificación de integridad con `sha256sum -c SHA256SUMS` y validación del manifiesto `MANIFEST.json` antes de desplegar el paquete en dispositivos.
- Generación de avisos y notificaciones locutadas: el tamaño contenido de los módulos individuales (por ejemplo, `tts_mel.ptl` de 26,9 MB) facilita su empaquetado en aplicaciones móviles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El paquete está orientado a ejecución móvil y no se documentan requisitos de memoria.
- GPU recomendadas: no disponible. El diseño apunta a CPU móvil mediante ExecuTorch/XNNPACK y ONNX Runtime.
- Cabe en GPU de consumo: no disponible; el objetivo declarado es Android.
- Opciones de despliegue: aplicación AIPark (motor ET), ExecuTorch con XNNPACK, ONNX Runtime en C++ o Android. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card indica que el backbone del vocoder concentra aproximadamente el 77 % del tiempo de cómputo, sin cifras absolutas.
- Almacenamiento: aproximadamente 450 MB y 19 archivos; es obligatorio descargar el repositorio completo.

## Comparativa con modelos similares

| Modelo | Idioma | Formato | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| silero-tts-v5_6-ru (este paquete) | Ruso | TorchScript Lite, ExecuTorch, ONNX | CC BY-NC-SA 4.0 | AIPark, ET, ONNX Runtime | Paquete derivado con énfasis y 5 voces |
| Silero TTS v5.6 original (`snakers4/silero-models`) | Ruso y otros | PyTorch (`.pt`) | CC BY-NC-SA 4.0 | `torch.hub`, Colab, escritorio | Checkpoint de referencia; no incluye los módulos ET ni el conjunto ONNX de este paquete |
| Alternativas TTS rusas | Ruso | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Este repositorio no es el checkpoint original de Silero; los archivos no funcionan con `snakers4/silero-models`, Colab ni `torch.hub`.
- Es obligatorio descargar el repositorio completo: el paquete no funciona cargando archivos sueltos.
- `pack.json` debe estar en la raíz del directorio de instalación; no se deben renombrar ni eliminar archivos.
- Los módulos `silero_stress.onnx` y `ngram_core.onnx` son obligatorios junto al paquete; su ausencia impide el arranque (partial-load).
- Solo soporta ruso; no se documentan otros idiomas.
- La licencia CC BY-NC-SA 4.0 prohíbe el uso comercial sin licencia separada de Silero y exige atribución y compartir derivados bajo los mismos términos.
- No se documentan sesgos, tasas de alucinación ni límites de contexto; al ser un modelo TTS, el riesgo principal es la pronunciación incorrecta de términos no cubiertos por los módulos de acentuación y homógrafos.
- No se ofrecen garantías de latencia ni de rendimiento en dispositivos concretos.
- La fecha de creación del repositorio (2026-11-14) y la de actualización (2026-12-03) figuran en los metadatos; verificar su coherencia antes de desplegar en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aiparkmsg/silero-tts-v5_6-ru
- Repositorio original de Silero: https://github.com/snakers4/silero-models
- Modelos originales de Silero: https://models.silero.ai
