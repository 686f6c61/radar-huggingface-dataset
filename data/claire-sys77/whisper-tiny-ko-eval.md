# claire-sys77/whisper-tiny-ko-eval

## Resumen

whisper-tiny-ko-eval es un ajuste fino (fine-tune) del modelo de reconocimiento automatico del habla Whisper Tiny de OpenAI, desarrollado por el usuario claire-sys77. El modelo parte de la arquitectura encoder-decoder transformer de Whisper, con aproximadamente 39 millones de parametros en su version tiny, y ha sido entrenado durante 10 epocas sobre fragmentos cortos de conversacion en coreano, muestreados a 16 kHz mono. Su proposito es la transcripcion de audio conversacional coreano en dominios de habla breve.

La relevancia de este modelo es acotada: se trata de un artefacto de evaluacion publicado en Hugging Face sin descargas registradas y con documentacion minima. No obstante, resulta util como referencia para quienes quieran comparar el comportamiento de Whisper Tiny en coreano frente al modelo base original, o como punto de partida para experimentos de ajuste fino en idiomas de bajos recursos dentro de la familia Whisper.

La model card solo aporta tres datos tecnicos concretos: el modelo base, el numero de epocas y una perdida de evaluacion de 0.95. No se especifican el tamano del dataset, la composicion de los datos, la longitud media de los clips ni los resultados en benchmarks estandar de ASR como WER o CER.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | no disponible (el modelo base Whisper Tiny tiene aproximadamente 39 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | coreano (fine-tune); el modelo base soporta multilingue |
| Licencia | MIT |
| Formato de pesos | no disponible (libreria transformers; presumiblemente safetensors o bin) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Whisper Tiny: un transformer encoder-decoder con atencion completa, disenado para transcribir audio representado como espectrogramas mel logaritmicos de 80 canales sobre ventanas de 30 segundos. Whisper Tiny es la variante mas pequena de la familia y esta pensada para inferencia de baja latencia y bajo coste computacional.

El ajuste fino se realizo durante 10 epocas sobre clips cortos de conversacion en coreano, en formato de 16 kHz mono. La model card reporta una perdida de evaluacion de 0.95, pero no detalla el conjunto de validacion, el numero de tokens de audio procesados, la composicion del dataset ni si se aplicaron tecnicas de regularizacion o aumento de datos. Tampoco se documenta si hubo limpieza de transcripciones o normalizacion de texto, factores criticos en ASR. No se dispone de informacion sobre el uso de RLHF, DPO ni otras tecnicas de alineacion, algo que en un modelo ASR resulta irrelevante en la practica.

## Capacidades

- Reconocimiento automatico del habla (ASR) en coreano sobre clips conversacionales cortos.
- Transcripcion de audio mono a 16 kHz, el formato estandar de entrada de Whisper.
- Hereda del modelo base la capacidad de procesar ventanas de audio de hasta 30 segundos por inferencia.
- Soporte potencial de deteccion de actividad de voz y marcas temporales, si el pipeline de transformers lo expone para este checkpoint (no confirmado en la model card).
- Capacidades multilingues: no confirmadas para este fine-tune; el modelo base es multilingue, pero el ajuste en coreano puede haber degradado otros idiomas.
- Tool calling / function calling: no soportado (no es un modelo de lenguaje generativo de proposito general).
- Modo thinking, vision o audio generativo: no disponible.

## Casos de uso

- Transcripcion de notas de voz cortas en coreano: el modelo puede convertir mensajes de audio de pocos segundos en texto, aprovechando el ajuste sobre clips conversacionales. Adecuado por su bajo coste computacional, aunque la perdida de evaluacion de 0.95 sugiere calidad limitada.
- Prototipado de asistentes de voz para coreano: sirve como primer eslabon en un pipeline ASR + LLM para validar la viabilidad de un producto antes de invertir en modelos mayores.
- Evaluacion comparativa de fine-tuning: util como referencia para medir cuanto mejora (o empeora) un ajuste de 10 epocas sobre Whisper Tiny frente al modelo base en un dominio concreto.
- Subtitulado automatico de clips cortos: para videos de menos de 30 segundos en coreano, con revision humana posterior dado el riesgo de errores.
- Investigacion en ASR de bajos recursos: punto de partida reproducible para experimentos con datos conversacionales coreanos, dado que la licencia MIT facilita su reutilizacion.
- Filtrado y clasificacion de audio a gran escala: transcripcion aproximada de grandes volumenes de audio para busqueda o etiquetado, donde la precision exacta no es critica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es una perdida de evaluacion de 0.95, sin contexto sobre el conjunto de validacion ni comparacion con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa para Whisper Tiny (aproximadamente 39 M de parametros); en la practica cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tambien funciona en CPU con latencia aceptable para clips cortos.
- Cabe en GPU consumer: si, incluidas GTX 1050, RTX 2060, RTX 3060 y superiores.
- Opciones de despliegue: transformers (pipeline de automatic-speech-recognition), ademas de los runners compatibles con checkpoints Whisper en formato transformers; no se confirma disponibilidad de GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles; para un modelo de este tamano se espera latencia de decenas a cientos de milisegundos por clip de pocos segundos en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-tiny-ko-eval | ~39 M (base) | ventanas de 30 s | coreano (fine-tune) | MIT | Hugging Face, 0 descargas |
| openai/whisper-tiny | ~39 M | ventanas de 30 s | multilingue | MIT | Hugging Face, ampliamente usado |
| openai/whisper-base | ~74 M | ventanas de 30 s | multilingue | MIT | Hugging Face, ampliamente usado |
| openai/whisper-small | ~244 M | ventanas de 30 s | multilingue | MIT | Hugging Face, ampliamente usado |

La comparacion con Whisper Base y Small es relevante porque, aunque este fine-tune este especializado en coreano, su tamano reducido limita la precision frente a variantes mayores del mismo modelo base. No se dispone de datos de WER que permitan cuantificar esa diferencia.

## Limitaciones y advertencias

- Perdida de evaluacion de 0.95 sin contexto: no permite estimar la calidad real de transcripcion (WER/CER) ni comparar con el modelo base.
- Dataset de entrenamiento no documentado: se desconoce el volumen, la procedencia y la calidad de las transcripciones, lo que impide evaluar sesgos y cobertura dialectal del coreano.
- Riesgo de sobreajuste: 10 epocas sobre clips cortos de conversacion pueden degradar el rendimiento en otros dominios (lectura, conferencias, audio con ruido).
- Posible degradacion multilingue: el ajuste especifico en coreano puede haber reducido la capacidad del modelo base para otros idiomas.
- Riesgo de alucinacion en ASR: como todos los modelos Whisper, puede generar texto plausible en segmentos de silencio o ruido.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- Sin descargas ni validacion de la comunidad: no hay evidencia externa de su comportamiento; tratarlo como artefacto experimental.
- Sin informacion sobre cuantizaciones ni formatos alternativos: la integracion en pipelines ligeros (por ejemplo, llama.cpp) no esta confirmada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/claire-sys77/whisper-tiny-ko-eval
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
- Repositorio oficial de Whisper en GitHub: https://github.com/openai/whisper
