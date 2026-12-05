# Mitroshenkov87/voxprint-mirror-qwen3-tts-12hz-1.7b-ru-stress-cf

## Resumen

voxprint-mirror-qwen3-tts-12hz-1.7b-ru-stress-cf es un espejo de respaldo (backup mirror) sin modificaciones del modelo shib79/qwen3-tts-12hz-1.7b-ru-stress-cf, un ajuste fino de Qwen/Qwen3-TTS-12Hz-1.7B-Base orientado a síntesis de voz en ruso que respeta las marcas de acentuación (tilde combinante U+0301) presentes en el texto, incluso cuando contradicen el diccionario. Lo publica el usuario Mitroshenkov87 como fuente de descarga alternativa para su aplicación VOXPrint Audiobook Builder, que intenta primero este espejo y después el repositorio original.

El modelo resuelve un problema concreto de la síntesis de voz en ruso: los homógrafos y las palabras con acentuación ambigua (за́мок frente a замо́к, сто́ит frente a стои́т) requieren que el sistema TTS coloque el acento donde el texto lo indica y no donde lo impone un diccionario interno. El ajuste fino consigue seguir marcas contrarias al diccionario en el 96 % de los casos, frente al 17 % del modelo base y el 77 % de un adaptador LoRA previo.

Arquitectura y tamaño: se trata de un modelo de texto a voz de 1.928.677.440 parámetros (aproximadamente 1,7 B en la nomenclatura comercial), derivado de la familia Qwen3-TTS con tokenizador de habla a 12 Hz. El repositorio ocupa 4,5 GB y se distribuye en safetensors con licencia Apache-2.0. Está especializado exclusivamente en ruso y su relevancia actual radica en que demuestra que un ajuste fino con pérdida contrafactual puede hacer que un TTS obedezca marcas de acentuación explícitas, algo crítico para audiolibros, doblaje y materiales didácticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de texto a voz (familia Qwen3-TTS, tokenizador de habla a 12 Hz); checkpoint fusionado con LoRA r=16, alpha=32 sobre atención y MLP del talker |
| Parametros totales | 1.928.677.440 (aproximadamente 1,7 B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (el checkpoint se distribuye en safetensors; existe una variante GGUF del adaptador voicy, no de este modelo) |
| Idiomas soportados | ruso (ru) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint fusionado, tokenizador y tokenizador de habla) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-TTS-12Hz-1.7B-Base, un TTS de la familia Qwen3 con tokenizador de habla a 12 Hz. El ajuste fino se realizó con LoRA de rango 16 y alpha 32 aplicado a la atención y al MLP del módulo talker, con una pérdida compuesta por la entropía cruzada del codebook 0 más 0,3 veces la entropía cruzada del predictor de códigos. Los datos de entrenamiento son aproximadamente 12 horas de ruso de Russian LibriSpeech con marcas de RUAccent en el 70 % de las palabras, más frases sintéticas con acentos deliberadamente desplazados, todo en el formato de clonación de voz en contexto (audio de referencia más su transcripción) con `language="Russian"`.

La innovación técnica destacable es la pérdida contrafactual de marca (counterfactual mark loss): para cada ejemplo se puntúa el mismo audio con la marca de una palabra movida a otra vocal, y la NLL sumada del codebook 0 debe ser al menos 5 nats superior a la de la marca verdadera (pérdida hinge con peso 0,1). El autor justifica este diseño señalando que en habla natural una marca repite lo que la palabra ya dice, de modo que la pérdida de validación es idéntica con y sin marcas y el acento cambia solo 3 o 4 fotogramas de cada 100; sin una señal contrafactual, el ajuste fino convencional se estanca. El adaptador LoRA se fusionó en el checkpoint raíz, que es un reemplazo directo del modelo base en `qwen_tts` o vLLM-Omni.

## Capacidades

- Síntesis de voz en ruso con clonación de voz en contexto: recibe audio de referencia y su transcripción y genera habla con la voz clonada.
- Respeto de marcas de acentuación explícitas: interpreta la tilde combinante U+0301 tras la vocal acentuada y coloca el acento donde el texto lo indica, incluso en contra del diccionario.
- Manejo de homógrafos rusos (за́мок/замо́к, му́ки/муки́) con una tasa de seguimiento del 98-100 % según la evaluación del autor.
- Lectura de palabras sin marca mediante el criterio propio del modelo.
- Integración con RUAccent (MIT) para el marcado automático de textos, convirtiendo su «+» previo a la vocal en U+0301 posterior.
- Despliegue como modelo Base estándar en vLLM-Omni v0.30.0 y en la librería `qwen_tts`.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio de entrada distinto a la referencia de clonación ni modos de razonamiento.

## Casos de uso

- Construcción de audiolibros en ruso: el modelo permite marcar manualmente los acentos de palabras ambiguas y homógrafos para que la narración sea correcta, algo esencial en VOXPrint Audiobook Builder, la aplicación para la que se creó este espejo.
- Doblaje y locución profesional: en guiones con nombres propios, tecnicismos o extranjerismos, el editor puede forzar la acentuación con U+0301 y el modelo la respetará en el 96 % de los casos frente al diccionario, reduciendo las regrabaciones.
- Material didáctico de ruso como lengua extranjera: el profesor puede marcar cada palabra para que el alumnado escuche la acentuación correcta, aprovechando que el modelo sigue las marcas en el 100 % de los casos cuando coinciden con el diccionario.
- Clonación de voz para accesibilidad: con unas pocas muestras de referencia y su transcripción, se genera habla personalizada en ruso para lectores de pantalla o sistemas de comunicación aumentativa.
- Preproducción de pódcasts y vídeos: generación de voces en off temporales con acentuación controlada antes de la locución definitiva, usando el checkpoint fusionado como reemplazo directo del base en vLLM-Omni.
- Evaluación y limpieza de corpus: el detector de acento meter2 incluido en el repositorio original (no copiado en este espejo) permite verificar la acentuación del audio generado y filtrar datos de entrenamiento.
- Pruebas de robustez de sistemas TTS: investigadores pueden comparar el seguimiento de marcas contra el modelo base y el adaptador voicy con las tablas de `eval/` del repositorio original.

## Benchmarks y rendimiento

Resultados publicados por el autor del modelo original, juzgados a partir del audio por un detector de acento (meter2), sobre 130 frases y aproximadamente 730 marcas contra el diccionario, con dos semillas de muestreo e intervalo del 95 % de ±1,5 puntos:

| Modelo | Sigue marca en vocal del diccionario | Sigue marca contra el diccionario |
|---|---|---|
| Qwen3-TTS-12Hz-1.7B-Base | 65 % | 17 % |
| voicy ru-stress LoRA | 100 % | 77 % |
| Este modelo | 100 % | 96 % |

En texto ordinario marcado por RUAccent, el modelo se desvía de las marcas en el 0,1 % de las palabras (voicy, 0,6 %), con CER del 2,9 % medido con Whisper (voicy, 4,4 %). Los homógrafos se siguen en el 98-100 % de los casos en todos los ajustes finos, incluido voicy. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, dado que se trata de un modelo de síntesis de voz.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1,93 B parámetros en bfloat16 el peso ronda los 3,9 GB, por lo que se estima un consumo de 5-7 GB incluyendo cachés y el tokenizador de habla, aunque esta cifra es una estimación y no un dato del autor.
- GPU recomendadas: no disponible en la información proporcionada; el ejemplo de uso emplea `device_map="cuda:0"` con `dtype=torch.bfloat16`.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 8 GB o más de VRAM (RTX 3060 Ti, RTX 4060, RTX 4070 y superiores), aunque no se confirma en la documentación.
- Opciones de despliegue: librería `qwen_tts` (ejemplo oficial de la model card) y vLLM-Omni v0.30.0, con el que el autor sirve el modelo en producción como modelo Base.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Seguimiento de marca contra diccionario | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (espejo de shib79/qwen3-tts-12hz-1.7b-ru-stress-cf) | 1,93 B | no disponible | 96 % | Apache-2.0 | Hugging Face (espejo) |
| Qwen/Qwen3-TTS-12Hz-1.7B-Base | 1,7 B (aprox.) | no disponible | 17 % | Apache-2.0 | Hugging Face |
| voicy ru-stress LoRA (sknyazev/qwen3-tts-12hz-1.7b-ru-stress-gguf) | adaptador LoRA sobre el base | no disponible | 77 % | no disponible | Hugging Face (incluye GGUF) |

## Limitaciones y advertencias

- Es un espejo sin modificaciones: no corrige errores del modelo original y no está afiliado a sus autores; los derechos pertenecen a shib79 y a Qwen.
- Solo soporta ruso; no se documenta ningún otro idioma.
- El seguimiento de marcas contra el diccionario es del 96 %, no del 100 %: queda un 4 % de casos en los que el acento no se respeta.
- La evaluación se basa en un detector de acento automático (meter2) sobre 130 frases, no en una evaluación perceptiva humana a gran escala.
- El detector meter2 del repositorio original se entrenó con audio de un TTS no comercial, según advierte la model card, por lo que sus métricas pueden no ser extrapolables.
- Los errores restantes de RUAccent (2-3 % de las palabras) se propagan al audio cuando se usa el marcado automático.
- Se recomienda pasar a minúsculas las palabras en Title-case antes de RUAccent: el autor mide un 95,2 % de acierto en palabras capitalizadas tal cual frente a un 97,4 % en minúsculas.
- Riesgo de alucinación acústica y de pronunciación incorrecta en palabras fuera del dominio de entrenamiento (Russian LibriSpeech más frases sintéticas); no se documentan sesgos específicos.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar la sección «License and data» del repositorio original para la atribución y las notas sobre datos.
- No se copiaron en este espejo las carpetas `lora/`, `scripts/`, `meter/` ni `eval/` del original, por lo que el adaptador LoRA, el código de entrenamiento y las tablas de evaluación solo están disponibles en el repositorio original.
- No se documentan requisitos de hardware ni latencias, lo que dificulta el dimensionamiento en producción sin pruebas propias.

## Enlaces

- Espejo en Hugging Face: https://huggingface.co/Mitroshenkov87/voxprint-mirror-qwen3-tts-12hz-1.7b-ru-stress-cf
- Repositorio original: https://huggingface.co/shib79/qwen3-tts-12hz-1.7b-ru-stress-cf
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Adaptador voicy ru-stress (GGUF): https://huggingface.co/sknyazev/qwen3-tts-12hz-1.7b-ru-stress-gguf
- Repositorio de voicy (receta de entrenamiento): https://github.com/olluorg/voicy
- Aplicación VOXPrint Audiobook Builder: https://github.com/Mitroshenkov87/voxprint-audiobook-builder
- RUAccent (acentuador, MIT): https://huggingface.co/ruaccent/accentuator
