# Jay2500/whisper-base-ceb-lora

## Resumen

whisper-base-ceb-lora es un ajuste fino mediante LoRA del modelo de reconocimiento automatico del habla openai/whisper-base, orientado a cebuano con mezcla de codigo (code-switching) hacia filipino e ingles. Lo desarrolla el usuario Jay2500 y se publica con licencia Apache 2.0. El problema que aborda es concreto: Whisper base original tiene un rendimiento muy pobre en cebuano, un idioma sin token propio en el vocabulario de la familia Whisper, y el autor resuelve la carencia forzando el token de javanes para entrenar y decodificar todo el material cebuano.

El modelo parte de los 72,6 millones de parametros de Whisper base (arquitectura encoder-decoder transformer con espectrograma log-Mel) y aplica un adaptador LoRA que posteriormente se fusiona en los pesos finales. El repositorio incluye tanto los pesos fusionados en safetensors como el adaptador LoRA aislado y una conversion a ggml para whisper.cpp y whisper.rn.

Su relevancia es practica y limitada: demuestra que un ajuste LoRA ligero puede reducir el WER en cebuano de 73,9 % a 27,9 % y en ingles de 94,3 % a 15,3 % sobre el modelo base decodificado con el mismo token de idioma. No obstante, el propio autor advierte que no se ha entrenado con datos reales de code-switching, sino con concatenaciones artificiales de clips, lo que infla la calidad aparente en ese escenario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper base) con adaptador LoRA fusionado |
| Parametros totales | 72.593.920 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana (ventana estandar de Whisper) |
| Tipos de cuantizacion | no disponible en la model card; se distribuye ggml-base-ceb.bin para whisper.cpp |
| Idiomas soportados | ceb (cebuano), fil (filipino), en (ingles); decodificacion forzada con token de javanes |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos fusionados), adaptador LoRA en `adapter/`, ggml (whisper.cpp / whisper.rn) |

## Arquitectura y entrenamiento

La base es Whisper base de OpenAI: un transformer encoder-decoder que procesa espectrogramas log-Mel de 80 canales en ventanas de 30 segundos y genera tokens de texto de forma autoregresiva, con tokens especiales de idioma y de tarea. Sobre esta base se entrena un adaptador LoRA de bajo rango que despues se fusiona en los pesos, de modo que la inferencia no requiere cargar el adaptador por separado.

El entrenamiento usa google/fleurs en sus subconjuntos ceb_ph, fil_ph y en_us, complementado con utterances mixtas construidas por concatenacion de clips de cebuano con clips de filipino o ingles, con un maximo del 40 % de material no cebuano por muestra. No se emplearon datos reales de code-switching. La innovacion tecnica principal es el uso del token de idioma de javanes para todo el material cebuano, ya que Whisper no dispone de token para cebuano; todas las muestras, incluidas las de filipino e ingles, se entrenan bajo ese token para que el modelo escriba esas palabras dentro de una frase cebuana. No se documentan fases de RLHF ni DPO.

## Capacidades

- Reconocimiento automatico del habla en cebuano, con insercion de palabras en filipino e ingles dentro de la transcripcion.
- Transcripcion de audio en ingles y filipino cuando se decodifica bajo el token de javanes, con el WER indicado en la tabla de benchmarks.
- Manejo de utterances mixtas cebuano-filipino-ingles, aunque entrenado solo con concatenaciones artificiales.
- Decodificacion con idioma fijo: requiere `language="jw"` de forma obligatoria; no admite autodeteccion de idioma.
- Conversion a ggml para inferencia en whisper.cpp y whisper.rn, lo que habilita despliegue en movil y en CPU.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion de entrevistas y testimonios en cebuano: el modelo reduce el WER del 73,9 % al 27,9 % frente al Whisper base con el mismo token, por lo que es util para digitalizar audio de campo con hablantes de cebuano, siempre que se acepte una tasa de error cercana al 28 %.
- Subtitulado de contenido audiovisual filipino-ingles: con un WER del 15,3 % en ingles bajo el token de javanes, sirve para generar subtitulos preliminares que despues se revisan manualmente, evitando el coste de un modelo mayor.
- Procesamiento en dispositivos moviles: la conversion ggml-base-ceb.bin permite ejecutar la transcripcion en whisper.cpp o whisper.rn sin GPU, lo que encaja en aplicaciones de grabacion de voz offline para comunidades cebuano-parlantes.
- Investigacion sobre code-switching: el modelo sirve como punto de partida y referencia para estudiar tecnicas de adaptacion LoRA en idiomas sin token propio en Whisper, dado que el autor documenta el truco del token de javanes.
- Moderacion y busqueda de contenido en plataformas regionales: la transcripcion de audio en cebuano con mezcla de filipino e ingles permite indexar y buscar fragmentos hablados, aceptando la necesidad de correccion posterior por el WER del 27 % en el escenario mixto.
- Prototipado rapido de asistentes de voz para Filipinas: al ser un modelo de 72,6 millones de parametros con licencia Apache 2.0, se puede integrar en pipelines de ASR de bajo coste y sustituir despues por un modelo mayor si la calidad no basta.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card. Zero-shot corresponde a Whisper base original decodificado con el token de javanes; 300 utterances de test por idioma.

| Conjunto de test | WER % zero-shot | WER % LoRA |
|---|---|---|
| Cebuano | 73,9 | 27,9 |
| Filipino | 65,9 | 34,2 |
| Ingles | 94,3 | 15,3 |
| Mixto (concatenado) | 79,0 | 27,0 |

El autor menciona ademas una linea base de cebuano de estilo antiguo (zero-shot con token de tagalo) con un WER de 65,6. El conjunto mixto se construye uniendo clips solo en sus fronteras, por lo que es mas facil que el code-switching real y los resultados no deben extrapolarse a conversaciones mezcladas de forma natural.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 72,6 millones de parametros; en fp32 ocupa aproximadamente 0,3 GB y en fp16 unos 0,15 GB, mas el coste de activaciones y del espectrograma. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) es mas que suficiente, y tambien en Apple Silicon mediante whisper.cpp.
- Cabe en GPU consumer: si, en todas las gamas, incluida la integrada en muchos casos.
- Opciones de despliegue: whisper.cpp y whisper.rn mediante ggml-base-ceb.bin; transformers con los pesos safetensors; el adaptador LoRA en `adapter/` para reutilizarlo sobre openai/whisper-base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-base-ceb-lora | 72,6 M | 30 s por ventana | ceb, fil, en (token jw) | Apache 2.0 | Hugging Face, ggml |
| openai/whisper-base | 74 M aprox. | 30 s por ventana | multilingue (sin cebuano) | MIT | Hugging Face, whisper.cpp |
| openai/whisper-small | 244 M aprox. | 30 s por ventana | multilingue (sin cebuano) | MIT | Hugging Face, whisper.cpp |

Frente a whisper-base, el ajuste mejora drasticamente el WER en cebuano e ingles bajo el token de javanes, pero pierde la autodeteccion de idioma y queda atado a una decodificacion fija. Frente a whisper-small, este ultimo ofrece mayor capacidad general y probablemente mejor WER en idiomas con token propio, aunque no dispone de token de cebuano y no esta ajustado a ese idioma; no se dispone de cifras comparativas publicadas entre ambos en cebuano.

## Limitaciones y advertencias

- El modelo no se entreno con datos reales de code-switching; las utterances mixtas son concatenaciones en las fronteras de clips, por lo que el WER del 27 % en el conjunto mixto sobreestima la calidad en conversaciones mezcladas de forma natural.
- Obliga a decodificar con `language="jw"`; la autodeteccion de idioma no es valida y producira resultados incorrectos.
- El WER en cebuano sigue siendo del 27,9 %, alto para produccion sin revision humana; en filipino empeora respecto al zero-shot en algunos casos (34,2 % frente a 65,9 %, aunque la mejora es real, el valor absoluto es elevado).
- El uso del token de javanes es un apaño: el modelo puede confundir la salida de javanes real con cebuano si se le presenta audio en javanes.
- Riesgo de alucinacion tipico de Whisper en segmentos con silencio o ruido, agravado por el ajuste a un dominio limitado.
- Sesgos derivados de FLEURS: dominio de lectura y vocabulario acotado, con posible infrarepresentacion de registros coloquiales, acentos regionales y habla espontanea.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Whisper de OpenAI se distribuye bajo MIT; conviene verificar la compatibilidad de ambas licencias en el producto final.
- El repositorio tiene un tamano de 0,9 GB y solo 30 descargas, sin likes; no hay evidencia de validacion por terceros ni de mantenimiento a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jay2500/whisper-base-ceb-lora
- Modelo base: https://huggingface.co/openai/whisper-base
- Dataset de entrenamiento: https://huggingface.co/datasets/google/fleurs
- Repositorio whisper.cpp: https://github.com/ggerganov/whisper.cpp
- Repositorio whisper.rn: https://github.com/mybigday/whisper.rn
