# ayousanz/CuteTTS-jp

## Resumen

CuteTTS-jp es un modelo de síntesis de voz (text-to-speech) en japonés obtenido por ajuste fino del modelo base OPPOer/CuteTTS, desarrollado por el usuario ayousanz (ayutaz). Parte de una arquitectura de aproximadamente 230 millones de parámetros que genera audio a 24 kHz con capacidad de generación secuencial, y ha sido reentrenado sobre 325,9 horas de audio en japonés para especializarlo en esa lengua.

El modelo resuelve el problema de la síntesis de voz natural en japonés con clonación de voz a partir de una muestra de referencia. Su rasgo más distintivo es el frontend de texto: convierte automáticamente la entrada a una representación en katakana completa con marcas de posición del acento tonal, que es el formato con el que fue entrenado. Esta conversión es determinante para la calidad: sin ella, la tasa de error de lectura se degrada notablemente respecto al 7,12 % medido con el frontend activo.

Es relevante para desarrolladores que necesiten TTS japonés con control de prosodia y clonación de voz en un modelo ligero (repo de 1,2 GB en fp32) que se puede reentrenar en una sola GPU de consumo. Sus limitaciones son explícitas: la prosodia y el acento aún no alcanzan nivel humano, el chino se degrada severamente y el estilo de habla es más interpretativo (diálogo de anime y videojuegos) que de locución neutra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basada en CuteTTS (OPPOer/CuteTTS), con codec de audio Descript Audio Codec y componentes de F5-TTS y Qwen3; generación secuencial |
| Parametros totales | aproximadamente 230 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | japonés (ja); inglés funcional; chino degradado |
| Licencia | CC BY-SA 4.0 (pesos); código Apache 2.0 |
| Formato de pesos | safetensors (fp32) |
| Frecuencia de muestreo | 24 kHz |
| Modelo base | OPPOer/CuteTTS |
| Datos de entrenamiento | 325,9 horas de audio en japonés |
| Tamano del repositorio | 1,2 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de CuteTTS, un sistema de TTS que combina un modelo de lenguaje (con componentes de Qwen3) con el códec de audio Descript Audio Codec para producir formas de onda a 24 kHz, apoyándose en técnicas de F5-TTS. Soporta generación secuencial, lo que permite emitir audio de forma incremental. El ajuste fino se realizó sobre el checkpoint OPPOer/CuteTTS durante 30.000 pasos de actualización (4 frases por paso) con una tasa de aprendizaje de 2e-5, empleando 325,9 horas de audio japonés.

Un detalle técnico relevante es que el entrenamiento se hizo en fp32: según el autor, entrenar en bf16 deja sin actualizar el 91 % de los pesos. El preprocesado de texto utiliza el frontend `accent`, que transcribe toda la entrada a katakana y añade marcas de acento tonal (por ejemplo, `価格は千二百八十円` pasa a `カカクワセ'ンニヒャクハチジュ'ーエン`), incluyendo la apertura de numerales kanji. La configuración del frontend se registra en `config.json` bajo `japanese_frontend`. El entrenamiento completo se reproduce en aproximadamente 1,4 horas en una RTX 3090 a partir de 2 GB de datos preprocesados.

## Capacidades

- Síntesis de voz en japonés a 24 kHz con generación secuencial de audio.
- Clonación de voz a partir de una muestra de referencia (`--reference-audio`) para imitar el timbre.
- Transferencia de prosodia: si se aporta una grabación humana de la misma frase (`--prosody-reference`), el modelo replica el contorno de entonación, con una mejora medida de +0,104.
- Conversión automática de texto a la notación de entrenamiento (katakana con marcas de acento), configurable mediante `--frontend`.
- Expansión de numerales kanji a lectura fonética durante la conversión.
- Diferenciación de lecturas homógrafas mediante la posición de la marca de acento (por ejemplo, `ハシ'` para «puente» y `ハ'シ` para «palillos»).
- Manejo funcional del inglés (tasa de error de palabra del 1,7 %).
- No se documenta soporte de tool calling, agentes ni otras modalidades.

## Casos de uso

- Doblaje de personajes en videojuegos y animación: el modelo está entrenado sobre diálogos de anime y videojuegos, por lo que su registro interpretativo encaja de forma natural en la producción de voces de personaje con timbre clonado.
- Prototipado de asistentes de voz en japonés: permite generar locuciones de prueba con distintas voces de referencia sin infraestructura pesada, dado su tamaño de 230 millones de parámetros.
- Audiolibros y contenido narrado con control de entonación: usando `--prosody-reference` con una grabación de la misma frase se puede aproximar el contorno melódico deseado, aunque el estilo resultante tiende a la actuación más que a la lectura neutra.
- Localización de contenido audiovisual: generación de pistas de voz en japonés para subtítulos o guiones, con conversión automática de numerales y unidades a su lectura oral.
- Investigación en TTS y prosodia japonesa: el modelo sirve como punto de partida reproducible (entrenamiento en 1,4 horas en RTX 3090) para experimentos de ajuste fino y evaluación de acento tonal.
- Generación de datos sintéticos de voz para entrenamiento o aumento de corpus: producción de muestras con voces controladas para pipelines de ASR u otros modelos de audio.
- Accesibilidad: lectura en voz alta de contenido textual en japonés con voz personalizada a partir de una muestra del usuario.

## Benchmarks y rendimiento

Evaluación sobre 600 frases de conversación cotidiana. La columna «humano» corresponde a audio real procesado con el mismo procedimiento automático y representa el error de medición del propio método.

| Metrica | Antes del ajuste | CuteTTS-jp | Humano (referencia) |
|---|---:|---:|---:|
| Tasa de error de caracteres | 35,86 % | 16,39 % | 10,42 % |
| Tasa de error de lectura | 30,94 % | 7,12 % | 5,59 % |
| Errores en sokuon, hatsuon, vocal larga y ensordecimiento | 46,9 % | 2,43 % | no disponible |
| Proporción de habla que no termina (se prolonga) | 3,2 % | 0,5 % | no disponible |
| Coincidencia de posición del acento con humano | no disponible | 43,6 % | 64,5 % (entre humanos) |
| Mejora por transferencia de prosodia | no disponible | +0,104 | no disponible |
| Tasa de error de caracteres en chino | 11,5 % | 77,2 % | no disponible |
| Tasa de error de palabra en inglés | no disponible | 1,7 % | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 1,2 GB en fp32; la inferencia requiere un margen adicional para el códec de audio y el modelo de lenguaje asociado, aunque no se publica una cifra oficial de VRAM.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM debería ser suficiente para el modelo en fp32; una RTX 3090 se ha validado para el reentrenamiento completo.
- Cabe en GPU de consumo: sí, el entrenamiento se ejecutó en una RTX 3090 en aproximadamente 1,4 horas.
- Opciones de despliegue: scripts propios del repositorio ayutaz/CuteTTS-jp gestionados con `uv`; la librería es `cutetts`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| CuteTTS-jp | aproximadamente 230 M | no disponible | ja (principal), en, zh degradado | CC BY-SA 4.0 (pesos), Apache 2.0 (codigo) | Ajuste fino especializado en japonés con frontend de acento |
| OPPOer/CuteTTS | aproximadamente 230 M | no disponible | no disponible | Apache 2.0 | Modelo base; sin especialización en japonés |
| F5-TTS | no disponible | no disponible | no disponible | no disponible | Componente técnico citado como referencia por el autor |

## Limitaciones y advertencias

- La prosodia y el acento tonal no alcanzan nivel humano: la coincidencia de posición del acento es del 43,6 % frente al 64,5 % entre hablantes humanos.
- El rendimiento depende críticamente del frontend `accent`; desactivar la conversión a katakana con marcas de acento degrada la precisión de forma significativa.
- El chino está gravemente degradado (tasa de error de caracteres del 77,2 % frente al 11,5 % previo); no debe usarse para esa lengua.
- Debilidad con números, fechas y unidades: solo el 1,3 % de las frases de entrenamiento contenían cifras.
- El estilo de habla es interpretativo (diálogo de anime y videojuegos), no de locución neutra; puede no ser adecuado para lectura informativa.
- Pasar una grabación de prosodia con una frase distinta a la sintetizada empeora el acento.
- Licencia CC BY-SA 4.0 en los pesos: obliga a atribución y a compartir bajo la misma licencia las obras derivadas, lo que condiciona el uso comercial.
- Riesgo de alucinación acústica y de pronunciaciones incorrectas en vocabulario fuera del dominio de entrenamiento.
- No se documentan sesgos demográficos específicos ni evaluaciones de robustez más allá de las métricas citadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ayousanz/CuteTTS-jp
- Repositorio de código y procedimiento de entrenamiento: https://github.com/ayutaz/CuteTTS-jp
- Modelo base: https://huggingface.co/OPPOer/CuteTTS
- CuteTTS (OPPO-Mente-Lab): https://github.com/OPPO-Mente-Lab/CuteTTS
- Descript Audio Codec: https://github.com/descriptinc/descript-audio-codec
- F5-TTS: https://github.com/SWivid/F5-TTS
- Qwen3: https://github.com/QwenLM/Qwen3
- pyopenjtalk-plus: https://github.com/tsukumijima/pyopenjtalk-plus
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/deed.ja
