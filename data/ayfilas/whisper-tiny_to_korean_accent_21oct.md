# ayfilaS/whisper-tiny_to_korean_accent_21oct

## Resumen

Whisper tiny Korean es un ajuste fino (fine-tuning) del modelo openai/whisper-tiny, un sistema de reconocimiento automatico del habla (ASR) basado en la arquitectura encoder-decoder de tipo transformer que OpenAI publico originalmente en 2022. El autor del ajuste es el usuario de Hugging Face ayfilaS, y el modelo se ha entrenado sobre el dataset denominado Korean English, presumiblemente con el objetivo de mejorar la transcripcion de audio en ingles hablado con acento coreano. El modelo conserva la licencia Apache 2.0 del modelo base y se distribuye en formato safetensors dentro de la libreria transformers.

Se trata de un modelo muy pequeno: 37.760.640 parametros totales (unos 38 millones), lo que lo situa en la gama ultraligera de los sistemas ASR. Esta pensado para escenarios donde el coste computacional y la latencia importan mas que la precision absoluta, como transcripcion en dispositivos de borde, prototipado rapido o pipelines de bajo volumen. El contexto de audio de Whisper tiny es de 30 segundos por segmento, con una ventana de procesamiento fija heredada del modelo original.

La relevancia de esta ficha es acotada: se trata de un ajuste experimental con muy poca traccion en la comunidad (21 descargas y 0 likes en el momento de la consulta), una model card generada automaticamente y sin documentacion sustantiva sobre el dataset, el proceso de entrenamiento o las limitaciones. Aun asi, resulta un ejemplo representativo de los fine-tunes de Whisper orientados a acentos especificos y sirve para ilustrar las decisiones tecnicas y los riesgos asociados a este tipo de adaptaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 37.760.640 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por segmento (heredado de Whisper tiny) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en fp32/fp16; no se documentan variantes GGUF u otras) |
| Idiomas soportados | en (ingles), segun la model card; el ajuste esta orientado a acento coreano |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper tiny: un transformer encoder-decoder con mecanismo de atencion estandar, disenado para mapear espectrogramas de mel (80 canales, ventanas de 30 segundos) a secuencias de tokens de texto. El modelo base fue entrenado por OpenAI con 680.000 horas de audio multilingue y multitarea (transcripcion, traduccion, deteccion de idioma, alineacion temporal), pero el ajuste aqui documentado parte exclusivamente de la variante tiny, la mas pequena de la familia.

El entrenamiento del fine-tune se realizo con los siguientes hiperparametros declarados en la model card: learning rate de 1e-05, batch size de entrenamiento de 2, batch size de evaluacion de 1, semilla 42, optimizador AdamW (variante torch fused) con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal con 500 pasos de calentamiento y un total de 2000 pasos de entrenamiento. El dataset empleado se denomina Korean English y aparece referenciado como `dataset:Korean_english`, pero no se detalla su composicion, numero de horas, procedencia ni criterios de particion. La model card indica explicitamente "More information needed" en las secciones de descripcion del modelo, usos previstos, limitaciones y datos de entrenamiento y evaluacion. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales; se trata de un ajuste supervisado convencional.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ingles, con especializacion en audio con acento coreano segun la intencion declarada del ajuste.
- Transcripcion de segmentos de audio de hasta 30 segundos, limite impuesto por la arquitectura Whisper tiny.
- Generacion de texto a partir de audio; no se documentan capacidades de traduccion, deteccion de idioma ni alineacion temporal en este fine-tune concreto.
- No se documenta soporte de tool calling ni function calling (no aplica a un modelo ASR).
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas: la model card declara unicamente el idioma `en`, aunque el ajuste se orienta a un acento no nativo.
- No se documentan modos especiales como thinking mode, vision ni audio de salida.

## Casos de uso

- Transcripcion de reuniones y entrevistas con hablantes coreanos de ingles: el ajuste busca reducir el error en audio con acento coreano, por lo que encaja en entornos corporativos con equipos mixtos donde el ingles no es la lengua nativa de los participantes.
- Subtitulado de contenido audiovisual de baja latencia: al tener solo 38 millones de parametros, el modelo puede ejecutarse en tiempo real o casi real en hardware modesto, lo que lo hace adecuado para generar subtitulos preliminares en videos cortos.
- Prototipado de pipelines ASR: sirve como modelo de referencia rapido para validar una arquitectura de transcripcion (preprocesado de audio, chunking de 30 segundos, postprocesado) antes de invertir en modelos mayores.
- Despliegue en dispositivos de borde: su tamano reducido permite integracion en moviles, Raspberry Pi o navegadores mediante ONNX o transformers.js, aunque no se documentan conversiones oficiales.
- Evaluacion comparativa de acentos: util como linea base en estudios sobre robustez de ASR frente a acentos no nativos, comparando su WER con el de whisper-tiny original sobre el mismo corpus.
- Filtrado y busqueda de audio en archivos pequenos: transcripcion masiva de grabaciones de bajo valor critico donde el coste por hora de GPU es el factor dominante y se tolera un WER cercano al 9 %.

## Benchmarks y rendimiento

Los unicos datos disponibles son los declarados por el autor en el model-index y en la tabla de resultados de entrenamiento. No estan verificados (`verified: false`) y no se aportan comparaciones con el modelo base ni con alternativas.

| Metrica | Dataset / split | Valor |
|---|---|---|
| WER | Korean English, split test | 9,2547 |
| WER basic | Korean English (evaluacion) | 9,2439 |
| WER raw | Korean English (evaluacion) | 9,7317 |
| Validation loss (paso 2000, epoca 2,03) | Korean English | 0,1876 |
| Training loss (paso 2000, epoca 2,03) | Korean English | 0,0690 |

En el punto de control intermedio (paso 1000, epoca 1,02) el WER fue de 9,1807, ligeramente inferior al final, lo que sugiere un posible sobreajuste leve en la segunda epoca. No se han publicado resultados de benchmarks estandar (LibriSpeech, Common Voice, FLEURS) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (38 M de parametros ocupan unos 150 MB de pesos) y en torno a 300-500 MB con buffers de activacion para segmentos de 30 segundos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o incluso una GTX 1650 pueden ejecutar el modelo con holgura. En A100 o H100 el modelo esta infrautilizado.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas de los ultimos diez anos, y tambien en CPU para transcripcion por lotes con latencia aceptable.
- Opciones de despliegue: transformers (pipeline `automatic-speech-recognition`), vLLM no aplica de forma nativa a Whisper, llama.cpp no soporta Whisper, Ollama no soporta Whisper. Alternativas realistas: transformers, faster-whisper (si se convierte a CTranslate2), WhisperX y ONNX Runtime.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera un throughput alto en GPU y una latencia de decodificacion de decenas de milisegundos por segmento de 30 segundos, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ayfilaS/whisper-tiny_to_korean_accent_21oct | 37,8 M | 30 s | 9,25 (Korean English, no verificado) | Apache 2.0 | Hugging Face |
| openai/whisper-tiny | 37,8 M | 30 s | no disponible en esta ficha (referencia del modelo base) | Apache 2.0 | Hugging Face, OpenAI |
| openai/whisper-base | 74,4 M | 30 s | no disponible en esta ficha | Apache 2.0 | Hugging Face, OpenAI |
| openai/whisper-small | 244 M | 30 s | no disponible en esta ficha | Apache 2.0 | Hugging Face, OpenAI |

La comparacion cuantitativa con el modelo base no es posible con los datos aportados: el autor no reporta el WER de openai/whisper-tiny sobre el mismo split de Korean English, por lo que no se puede afirmar que el ajuste mejore al original. La unica ventaja estructural frente a whisper-base y whisper-small es el menor coste computacional, a cambio de una precision previsiblemente inferior en condiciones generales.

## Limitaciones y advertencias

- Model card generada automaticamente y sin completar: las secciones de descripcion, usos previstos, limitaciones y datos de entrenamiento dicen literalmente "More information needed".
- El WER de 9,25 no esta verificado (`verified: false`) y procede de un dataset privado o no estandarizado (Korean English) cuya composicion se desconoce, lo que impide reproducir la evaluacion.
- No se reporta el WER del modelo base sobre el mismo split, por lo que no hay evidencia de que el fine-tune mejore a openai/whisper-tiny.
- El ligero empeoramiento del WER entre el paso 1000 (9,18) y el paso 2000 (9,25) sugiere sobreajuste; conviene evaluar puntos de control intermedios.
- La model card declara unicamente el idioma `en`; no hay garantia de comportamiento correcto en coreano escrito ni en otros idiomas, a pesar del nombre del modelo.
- Riesgo de alucinacion textual: como todos los modelos Whisper, puede generar transcripciones plausibles pero inexactas en audio ruidoso o silencioso.
- Sesgos desconocidos: al no documentarse la procedencia del dataset Korean English, no se puede evaluar el sesgo de genero, edad, dialecto o dominio.
- Licencia Apache 2.0 permisiva para uso comercial, heredada del modelo base, pero sin garantias del autor del fine-tune.
- Traccion minima en la comunidad (21 descargas, 0 likes): no hay evidencia de uso en produccion ni de validacion independiente.
- Sin conversiones oficiales a GGUF, ONNX o CTranslate2: el despliegue eficiente requiere trabajo adicional por parte del integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ayfilaS/whisper-tiny_to_korean_accent_21oct
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
- Repositorio oficial de OpenAI Whisper: https://github.com/openai/whisper
- Documentacion de transformers para ASR: https://huggingface.co/docs/transformers/tasks/asr
- faster-whisper (CTranslate2): https://github.com/SYSTRAN/faster-whisper
- WhisperX: https://github.com/m-bain/whisperX
