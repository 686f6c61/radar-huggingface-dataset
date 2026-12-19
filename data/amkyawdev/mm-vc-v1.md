# amkyawdev/mm-vc-v1

## Resumen

mm-vc-v1 es un paquete de síntesis de voz (text-to-speech) para birmano (myanmar) publicado por el usuario amkyawdev en Hugging Face. El repositorio, de unos 0,1 GB, no contiene un modelo único sino dos voces ONNX: una voz MMS-TTS en birmano cuantizada a INT8 a 16 kHz (derivada de facebook/mms-tts-mya) y una vista previa de un modelo Piper/VITS multihablante de seis voces a 22,05 kHz entrenado durante 20 épocas sobre un conjunto de datos propio.

El problema que aborda es la escasez de voces TTS funcionales y desplegables para birmano en formatos ligeros compatibles con ONNX Runtime. La relevancia es limitada: el propio autor advierte de que la voz Piper es una validación del pipeline de entrenamiento, no una voz natural, y que la ejecución completa de 2.000 épocas requiere GPU de clase A100/H100. El modelo base declarado es YeeNyunn/nara-mini-v1 y la licencia es mixta (Apache-2.0 para el código y CC BY-NC 4.0 para los pesos MMS).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (MMS-TTS) y Piper/VITS multihablante; exportación a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS; entrada por caracteres/fonemas) |
| Tipos de cuantizacion | INT8 (voz MMS); pesos flotantes en Piper |
| Idiomas soportados | birmano (my) |
| Licencia | mixta: Apache-2.0 (código) y CC BY-NC 4.0 (pesos MMS); Piper es GPL-3.0 |
| Formato de pesos | ONNX (onnxruntime) |

## Arquitectura y entrenamiento

La voz MMS es un VITS text-to-audio exportado a ONNX y cuantizado a INT8, con salida a 16 kHz y un único hablante. Procede de facebook/mms-tts-mya (código Apache-2.0, pesos CC BY-NC 4.0) y se acompaña de un vocabulario de caracteres y un envoltorio Python (myanmar_tts/mms.py) que gestiona la tokenización.

La voz Piper es un modelo VITS multihablante de seis voces a 22,05 kHz, entrenado durante 20 épocas en una Kaggle T4 partiendo de un checkpoint medio de Piper. El autor indica que 20 épocas equivalen a unas 2 pasadas del vocoder, frente a las ~150 que Piper necesita, por lo que la voz no es natural todavía. El conjunto de datos amkyawdev/zero-vc-lite contiene 2.773 clips y 3,25 horas a 24 kHz, con tres voces masculinas y tres femeninas (thiha, min_khant, zayar, thinzar, nway_nway, yadanar). El kit de entrenamiento incluye preparación de datos, mapa de fonemas de 126 símbolos, entrenamiento, exportación a ONNX y verificación; la ejecución completa de 2.000 épocas se estima en 10-12 horas en una H100. Una innovación destacable es el plegado de consonante más asat en un único token de coda (34 codas en el rango U+E000-U+E021), junto con la normalización de consonantes apiladas, kinzi y ordenación de asat, para que la voz exportada funcione en Piper estándar.

## Capacidades

- Síntesis de voz en birmano a partir de texto, con salida WAV.
- Voz MMS de un solo hablante a 16 kHz, cuantizada a INT8.
- Voz Piper multihablante con seis personas (speaker_id 0-5) a 22,05 kHz (vista previa no natural).
- Control de parámetros de síntesis: length_scale (velocidad), noise_scale (variación de voz), noise_w (ritmo y duración de fonemas), speaker_id y volume.
- Plegado automático de codas asat y normalización ortográfica birmana mediante myanmar_tts.phonemes.to_phonemes().
- Interfaz de línea de comandos (myanmar-tts speak / info) y API Python (MMSVoice, MyanmarVoice, SynthesisParams).
- No dispone de tool calling, razonamiento, visión ni capacidades de agente; es exclusivamente un modelo TTS.

## Casos de uso

- Lectura de texto birmano en aplicaciones de accesibilidad: la voz MMS INT8 de 57 MB puede integrarse en aplicaciones de escritorio o móviles con ONNX Runtime para leer en voz alta contenido en birmano sin depender de servicios en la nube.
- Generación de avisos y notificaciones de voz: con la CLI myanmar-tts speak se pueden producir archivos WAV pregrabados para sistemas de megafonía, transporte o alertas en birmano.
- Prototipado de asistentes conversacionales en birmano: la voz Piper multihablante permite probar seis personas distintas (tres masculinas y tres femeninas) en un pipeline de diálogo antes de disponer de una voz natural definitiva.
- Investigación en TTS de bajos recursos: el kit piper_finetune (preparación de datos, mapa de fonemas, entrenamiento, exportación ONNX y verificación) sirve como base reproducible para experimentar con birmano en Colab o Kaggle.
- Evaluación de pipelines de cuantización: la comparación entre la voz MMS INT8 y la Piper en flotante permite medir el impacto de la cuantización en calidad y latencia dentro de ONNX Runtime.
- Generación de audiolibros o narraciones de prueba: la voz MMS a 16 kHz es adecuada para borradores de narración en birmano donde prima la ligereza sobre la fidelidad acústica.
- Integración en sistemas embebidos: el tamaño reducido de la voz MMS (57 MB, INT8) facilita su despliegue en dispositivos con recursos limitados que ejecuten ONNX Runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Voz MMS INT8: 57 MB de pesos; cabe holgadamente en CPU y en cualquier GPU consumer, con huella de VRAM inferior a 1 GB.
- Voz Piper (vista previa): tamaño no disponible; por su naturaleza VITS a 22,05 kHz se espera que quepa en GPU consumer, aunque el dato no está confirmado.
- Entrenamiento completo (2.000 épocas): el autor estima 10-12 horas en una H100; la vista previa de 20 épocas se entrenó en una Kaggle T4.
- Despliegue: ONNX Runtime (librería declarada), con envoltorio CLI y API Python; la voz Piper exportada es compatible con Piper estándar tras el plegado de fonemas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Tamano | Licencia | Estado |
|---|---|---|---|---|---|
| mm-vc-v1 (MMS INT8) | VITS ONNX INT8, 16 kHz, 1 hablante | birmano | 57 MB | CC BY-NC 4.0 (pesos) | funcional |
| mm-vc-v1 (Piper preview) | VITS/Piper ONNX, 22,05 kHz, 6 hablantes | birmano | no disponible | mixta (Apache-2.0 / GPL-3.0) | vista previa no natural |
| facebook/mms-tts-mya | VITS (origen de la voz MMS) | birmano | no disponible | CC BY-NC 4.0 (pesos) | publicado |
| Piper (voces estándar) | VITS ONNX multihablante | varios (no birmano estándar) | variable | GPL-3.0 | publicado |

## Limitaciones y advertencias

- La voz Piper es una vista previa de 20 épocas y el autor la describe explícitamente como no natural; no debe usarse en producción sin un entrenamiento completo.
- Los pesos de la voz MMS están bajo CC BY-NC 4.0, lo que prohíbe el uso comercial; sería necesario sustituirlos por pesos con licencia permisiva.
- Piper está bajo GPL-3.0, lo que impone obligaciones de copyleft si se distribuye junto con el modelo.
- El modelo solo cubre birmano; no hay soporte multilingüe declarado.
- No hay benchmarks publicados que permitan evaluar calidad objetiva (MOS, WER) frente a alternativas.
- El repositorio tiene 0 descargas y 0 likes, sin validación comunitaria; la fecha de creación indicada (2026-12-11) es posterior a la fecha actual, lo que sugiere metadatos inconsistentes.
- La documentación menciona un modelo base (YeeNyunn/nara-mini-v1) y un kit legacy nara_finetune sin detalles de calidad.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí de pronunciación incorrecta en textos birmanos con ortografía compleja no cubierta por el plegado de codas.

## Enlaces

- Hugging Face: https://huggingface.co/amkyawdev/mm-vc-v1
- Modelo base MMS: https://huggingface.co/facebook/mms-tts-mya
- Conjunto de datos: https://huggingface.co/datasets/amkyawdev/zero-vc-lite
- Licencia de pesos MMS: https://huggingface.co/amkyawdev/zero-lite-v1/blob/main/onnx/mms/LICENSE
- Modelo base declarado: https://huggingface.co/YeeNyunn/nara-mini-v1
