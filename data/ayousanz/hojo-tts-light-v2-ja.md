# ayousanz/Hojo-TTS-Light-V2-ja

## Resumen

Hojo-TTS-Light-V2-ja es un modelo de síntesis de voz (text-to-speech) en japonés obtenido mediante entrenamiento continuado del modelo base HojoAI/Hojo-TTS-Light-V2. Lo publica el usuario ayousanz y no es una distribución oficial de HojoAI. El modelo convierte texto en audio a 24 kHz con clonación de voz zero-shot: basta una grabación de referencia para imitar el timbre del hablante. Además del japonés, conserva capacidades en inglés y chino.

La arquitectura emplea flow matching y está disponible tanto en PyTorch (CUDA) como en ONNX (CPU), con soporte de streaming. El repositorio ocupa 2,4 GB y la licencia es Apache 2.0, lo que permite uso comercial. El interés principal reside en que el modelo base no hablaba japonés de forma fiable (CER del 83,1 % antes del ajuste) y esta versión lo reduce al 4,8 % en un conjunto propio de 120 frases, manteniendo la similitud de hablante en 0,914 sobre voces no vistas.

Para el japonés es obligatorio preprocesar el texto con el frontend Mecari (`hojo_jp.text`), que convierte la frase a katakana con notación de acento. El inglés y el chino se pasan directamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching para síntesis de voz; pesos en PyTorch (safetensors) y ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (síntesis por fragmentos; recomendado 1 frase en japonés, 40 caracteres máximo) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos ONNX y safetensors sin cuantizar) |
| Idiomas soportados | ja, en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |
| Frecuencia de muestreo de salida | 24 kHz |
| Tamano del repositorio | 2,4 GB |
| Modelo base | HojoAI/Hojo-TTS-Light-V2 (finetune) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Hojo-TTS-Light-V2, basada en flow matching para generar audio a partir de texto y una referencia de voz. La adaptación al japonés consistió en un entrenamiento continuado en cuatro fases: primero japonés, después una mezcla con inglés y chino, luego con un 20 % de inglés y chino, y finalmente una fase de parada sin añadir silencio. El entrenamiento completo se ejecutó en una única H100 durante aproximadamente 8,6 horas.

Se añadieron 43 caracteres kana al tokenizador para cubrir el inventario japonés. El frontend Mecari (pymecari) se encarga de la lectura y la notación de acento antes de pasar el texto al modelo. La evaluación del autor usa kotoba-whisper-v2.0 para el japonés (convirtiendo la salida a lectura) y whisper-large-v3 para inglés y chino; la similitud de hablante se mide con wavlm-base-plus-sv. La velocidad de inferencia es equivalente a la del modelo base, ya que la estructura es la misma salvo el tokenizador ampliado.

## Capacidades

- Síntesis de voz en japonés, inglés y chino con salida a 24 kHz.
- Clonación de voz zero-shot: imita el timbre de una grabación de referencia sin entrenamiento adicional.
- Streaming de audio.
- Modo de inferencia en CPU mediante ONNX y en GPU mediante PyTorch.
- Segmentación automática por idioma (`chunk_max_chars="auto"`): una frase en japonés (hasta 40 caracteres), 10 caracteres en chino y 30 en inglés.
- Parámetro de parada configurable (`stop_threshold`, por defecto 0,3) para controlar cuándo termina la generación.
- Normalización de ruido opcional de la referencia (`ref_denoise=True`), recomendada solo si la grabación tiene ruido de fondo.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de visión o audio de entrada distintas de la referencia de voz.

## Casos de uso

- Audiolibros y narración en japonés: el modelo lee texto japonés con la voz de un narrador de referencia, segmentando frase a frase para mantener la fidelidad de lectura (CER del 4,8 % en el conjunto de prueba del autor).
- Doblaje y localización de contenidos: permite generar versiones en japonés, inglés y chino de un mismo guion usando una referencia de voz por idioma, con la advertencia de usar solo voces autorizadas.
- Asistentes de voz en producción: la inferencia ONNX en CPU y el soporte de streaming permiten integrar síntesis en servicios sin GPU dedicada, con latencia controlable mediante fragmentación.
- Accesibilidad y lectura de pantalla: convierte artículos o notificaciones en audio con una voz personalizada para usuarios que necesitan lectura en japonés.
- Prototipado de personajes o avatares: la clonación zero-shot permite probar voces distintas sin reentrenar, cambiando únicamente el archivo de referencia.
- Generación de contenido educativo multilingüe: un mismo material puede narrarse en japonés, inglés y chino manteniendo coherencia de voz dentro de cada idioma.
- Evaluación de pipelines TTS: el modelo sirve como punto de partida para medir CER/WER y similitud de hablante antes de adoptar una solución propia.

## Benchmarks y rendimiento

| Metrica | Este modelo | Antes del ajuste / pesos publicos |
|---|---|---|
| CER de lectura en japones (120 frases propias, corte a 40 caracteres) | 4,8 % | 83,1 % (antes del entrenamiento) |
| CER / similitud de hablante en voces no vistas (Common Voice ja test, 69 frases) | 5,2 % / 0,914 | 86,8 % / 0,937 (antes del entrenamiento) |
| WER en ingles (41 frases, modo auto) | 2,1-2,8 % | 0,2 % (pesos publicados) |
| CER en chino (35 frases, modo auto) | 5,4-5,8 % | 0,7-1,1 % (pesos publicados) |

Los datos provienen de la model card del autor. El ajuste al japonés degrada ligeramente el rendimiento en inglés y chino respecto al modelo base, como muestra la tabla. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio pesa 2,4 GB, por lo que la huella de memoria será del orden de esa cifra más el estado de inferencia.
- GPU recomendadas: no se especifican; el autor entrenó en una H100, pero la inferencia PyTorch usa CUDA genérica.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; el tamaño del repositorio (2,4 GB) sugiere que cabe en tarjetas con 8 GB o más, aunque no hay dato oficial.
- Despliegue: PyTorch con CUDA (`infer.py`) y ONNX para CPU (`onnx/infer.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica que la velocidad es igual a la del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / fragmentacion | Rendimiento en japones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hojo-TTS-Light-V2-ja (este modelo) | no disponible | 1 frase japonesa, 40 caracteres max. | CER 4,8 % (conjunto propio), 5,2 % en voces no vistas | Apache 2.0 | Hugging Face, ONNX y PyTorch |
| HojoAI/Hojo-TTS-Light-V2 (base) | no disponible | Igual que el ajustado | CER 83,1 % antes del ajuste japones | Apache 2.0 | Hugging Face |
| Otros modelos TTS zero-shot multilingues | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros en la información proporcionada para comparar con modelos como XTTS, Bark o similares; la única comparación documentada es frente al modelo base.

## Limitaciones y advertencias

- El modelo no es una distribución oficial de HojoAI; es una modificación de los pesos originales bajo Apache 2.0.
- El japonés requiere obligatoriamente el frontend Mecari (`hojo_jp.text`) para convertir el texto a katakana con notación de acento; sin ese paso la síntesis no es fiable.
- Sin segmentación (`chunk_max_chars="auto"`) aumentan los fallos de lectura y las generaciones que no terminan, especialmente en frases largas y en inglés o chino.
- La referencia de voz debe estar en el mismo idioma que el texto a sintetizar.
- El ajuste degrada el inglés y el chino frente al modelo base (WER de 2,1-2,8 % frente a 0,2 %; CER de 5,4-5,8 % frente a 0,7-1,1 %).
- `ref_denoise=True` reduce la similitud de voz cuando la grabación de referencia es limpia; solo debe activarse con ruido de fondo.
- Riesgo de alucinación y de errores de pronunciación en texto fuera de dominio: no hay datos publicados sobre sesgos concretos.
- Restricciones éticas: no se permite clonar voces sin consentimiento explícito y legal, ni suplantar identidades, ni identificar a los hablantes del conjunto de entrenamiento. Debe indicarse que el audio es sintético cuando pueda confundirse con una grabación real.
- Se deben respetar también las condiciones de uso del modelo base HojoAI/Hojo-TTS-Light-V2.
- La licencia Apache 2.0 permite uso comercial, pero las obligaciones de atribución y aviso deben cumplirse (ver NOTICE.md del repositorio).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ayousanz/Hojo-TTS-Light-V2-ja
- Modelo base: https://huggingface.co/HojoAI/Hojo-TTS-Light-V2
- Repositorio de entrenamiento y evaluación (rama dev/japanese-adaptation): https://github.com/ayutaz/Hojo-TTS-Light-V2/tree/dev/japanese-adaptation
- Informe técnico de Hojo-TTS-Light V2: https://arxiv.org/pdf/2612.20795
- Detalle de la evaluación EXP-014: https://github.com/ayutaz/Hojo-TTS-Light-V2/blob/dev/japanese-adaptation/docs/experiments/EXP-014-nj-no-jsut.md
- Corpus de referencia tsukuyomi-chan: https://tyc.rei-yumesaki.net/material/corpus/
- Licencia Apache 2.0 en el repositorio: LICENSE-APACHE-2.0.txt
- Atribución de datos de entrenamiento: NOTICE.md
