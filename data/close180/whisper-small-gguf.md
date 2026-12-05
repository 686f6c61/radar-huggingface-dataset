# Close180/whisper-small-gguf

## Resumen

Close180/whisper-small-gguf es una conversion al formato GGUF y cuantizacion Q8_0 del modelo openai/whisper-small, publicado por el usuario Close180 para su uso dentro de la aplicacion de escritorio Close180 Desktop. No se trata de un modelo entrenado desde cero ni de un ajuste fino: es una redistribucion de los pesos originales de OpenAI transformados al formato GGUF, sin reentrenamiento, segun declara el propio autor en la model card.

El modelo subyacente, Whisper Small, es un sistema de reconocimiento automatico del habla (ASR) de tipo encoder-decoder transformer, con 241.751.392 parametros totales y entrenado por OpenAI sobre una gran coleccion de audio supervisado debilmente. Su interes practico reside en que cubre transcripcion multilingue en mas de 90 idiomas y traduccion al ingles, con un tamano lo suficientemente reducido como para ejecutarse en CPU o en GPU de consumo mediante llama.cpp u otros runtimes compatibles con GGUF.

La relevancia de esta ficha concreta es acotada: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su publicacion responde a una necesidad interna de una aplicacion concreta. Para la mayoria de casos de produccion conviene acudir al modelo original en safetensors o a conversiones GGUF mas establecidas, pero esta version es util si se necesita un artefacto GGUF Q8_0 de Whisper Small verificado por hash.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), con atencion estandar |
| Parametros totales | 241.751.392 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (ventana de audio de 30 s en Whisper Small original) |
| Tipos de cuantizacion | Q8_0 (unico fichero publicado) |
| Idiomas soportados | mas de 90 idiomas, incluidos es, en, fr, de, it, pt, zh, ja, ar, hi, ru, entre otros |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`whisper-small-Q8_0.gguf`) |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper Small original de OpenAI: un transformer encoder-decoder que procesa espectrogramas Mel de audio de 30 segundos y genera tokens de transcripcion de forma autoregresiva. El encoder consume la representacion acustica y el decoder produce texto condicionado por tokens especiales de idioma y tarea (transcripcion o traduccion). No hay innovaciones adicionales introducidas por Close180: la model card indica explicitamente que los pesos originales se convirtieron a GGUF y se cuantizaron a Q8_0, sin reentrenamiento.

El entrenamiento del modelo base fue realizado por OpenAI sobre un corpus de audio supervisado debilmente de gran escala (680.000 horas segun la documentacion publica de Whisper), complementado con datos de ajuste fino. Esta version hereda esas caracteristicas sin modificacion alguna; cualquier cambio respecto al original se limita a la perdida de precision asociada a la cuantizacion Q8_0.

## Capacidades

- Transcripcion de voz a texto en mas de 90 idiomas, con deteccion automatica de idioma.
- Traduccion de audio a texto en ingles desde cualquiera de los idiomas soportados.
- Manejo de audio con ruido moderado y acentos diversos, gracias al entrenamiento multilingue del modelo base.
- Generacion de marcas de tiempo a nivel de segmento (capacidad del modelo Whisper original).
- No soporta tool calling ni function calling: es un modelo puramente ASR.
- No soporta razonamiento multi-paso ni modo de pensamiento.
- No procesa vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion de reuniones y notas de voz en local: al ser un GGUF Q8_0 de 241 M de parametros, puede ejecutarse en CPU sin GPU dedicada, lo que permite transcribir audio confidencial sin enviar datos a la nube.
- Subtitulado automatico de videos en castellano y otros idiomas: el modelo genera segmentos con marcas de tiempo que se pueden volcar a formatos SRT o VTT.
- Integracion en aplicaciones de escritorio: es precisamente el proposito declarado por el autor, que lo publica para Close180 Desktop; sirve como motor ASR embebido en apps nativas.
- Preprocesado de audio para pipelines de NLP: transcribir entrevistas, podcasts o llamadas antes de pasarlas a un modelo de lenguaje para analisis, resumen o extraccion de entidades.
- Traduccion de audio a ingles en entornos sin conectividad: util en escenarios de campo o en despliegues air-gapped donde no se puede usar un servicio en la nube.
- Prototipado rapido de funcionalidades de voz: al ser un unico fichero GGUF de unos 0,3 GB, se puede integrar en un prototipo en minutos con llama.cpp.
- Accesibilidad: generacion de transcripciones en tiempo casi real para personas con discapacidad auditiva en aplicaciones de videoconferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de WER (word error rate) ni comparaciones con el modelo original. Cabe esperar un WER ligeramente superior al de openai/whisper-small en safetensors debido a la cuantizacion Q8_0, pero no se dispone de mediciones que lo cuantifiquen.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF Q8_0 ocupa aproximadamente 0,3 GB, por lo que la huella de memoria es inferior a 1 GB en la mayoria de configuraciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona bien en GTX 1650, RTX 3060, RTX 4090, A100 o H100, aunque el modelo es tan pequeno que la GPU aporta poco frente a la CPU.
- Cabe en cualquier GPU de consumo actual e incluso en CPU modesta (4 nucleos son suficientes para transcripcion no interactiva).
- Opciones de despliegue: llama.cpp (soporte nativo de GGUF para Whisper), whisper.cpp, y cualquier runtime que acepte GGUF de Whisper. No es compatible con vLLM ni TGI, que no soportan este formato para ASR.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Close180/whisper-small-gguf | 241 M | 30 s por ventana | mas de 90 | Apache 2.0 | GGUF Q8_0 |
| openai/whisper-small | 241 M | 30 s por ventana | mas de 90 | Apache 2.0 | safetensors |
| openai/whisper-base | 74 M | 30 s por ventana | mas de 90 | Apache 2.0 | safetensors |
| openai/whisper-medium | 769 M | 30 s por ventana | mas de 90 | Apache 2.0 | safetensors |

La comparativa directa mas relevante es con el modelo original en safetensors: misma arquitectura y mismos pesos, pero sin la perdida de precision de la cuantizacion. Frente a whisper-base, esta version ofrece mayor precision a costa de mas computo; frente a whisper-medium, es mas ligera y rapida pero con menor exactitud en idiomas y acentos dificiles.

## Limitaciones y advertencias

- La cuantizacion Q8_0 introduce una perdida de precision respecto al modelo original; no se han publicado mediciones del impacto en WER.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni validacion externa de la conversion.
- El autor declara que la conversion se hizo para una aplicacion concreta (Close180 Desktop); no hay garantia de mantenimiento ni de actualizaciones.
- Whisper Small tiene un rendimiento notablemente inferior al de modelos mas grandes en audio con ruido, acentos marcados o idiomas de bajos recursos.
- Riesgo de alucinacion: Whisper puede inventar texto en segmentos de silencio o audio ininteligible, comportamiento conocido del modelo base que esta version hereda.
- Ventana de audio limitada a 30 segundos por pasada; para audios largos es necesario segmentar.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar que la redistribucion cumple con los terminos de OpenAI para el modelo base.
- No apto para tareas que no sean ASR: no soporta razonamiento, codigo ni tool calling.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Close180/whisper-small-gguf
- Modelo base: https://huggingface.co/openai/whisper-small
- Repositorio oficial de Whisper en OpenAI: https://github.com/openai/whisper
- whisper.cpp (runtime GGUF para Whisper): https://github.com/ggerganov/whisper.cpp
