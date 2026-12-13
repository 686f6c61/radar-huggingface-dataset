# Bayernator/horst-2-preview

## Resumen

HORST 2 Preview es un checkpoint de vista previa del modelo HORST, desarrollado por el usuario Bayernator, especializado en correccion gramatical y ortografica del aleman. Se trata de un modelo seq2seq de tipo transformer entrenado desde cero (from-scratch), con una arquitectura encoder-decoder de 6+6 capas y una configuracion interna de 1024/4096/16, un vocabulario de 32.000 tokens y una longitud maxima de secuencia de 1024. El checkpoint publicado corresponde al paso 15.330 del entrenamiento y se distribuye con pesos en fp16.

El modelo resuelve la tarea de correccion de errores gramaticales y ortograficos en textos alemanes, un problema clasico de procesamiento del lenguaje natural con aplicaciones directas en edicion, ensenanza de idiomas y control de calidad de textos. Su relevancia actual es limitada: se trata de un checkpoint intermedio, no de un modelo final, y el propio autor advierte de que esta version deja pasar errores y produce salidas truncadas o corruptas en algunos casos.

La informacion disponible es escasa: no se detallan los datos de entrenamiento, el numero de tokens procesados ni los resultados en benchmarks estandar. El modelo se publica bajo licencia Apache 2.0 y esta disenado exclusivamente para el idioma aleman. El repositorio ocupa 0,4 GB y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq), 6+6 capas |
| Parametros totales | no disponible (configuracion interna 1024/4096/16, vocabulario 32.000) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (max_len) |
| Tipos de cuantizacion | no disponible; pesos publicados en fp16 |
| Idiomas soportados | aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | .pt (PyTorch) |
| Vocabulario | 32.000 tokens (tokenizer SentencePiece, spm.model) |
| Checkpoint | paso 15.330 del entrenamiento |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

HORST 2 Preview emplea una arquitectura transformer encoder-decoder clasica de tipo seq2seq, con 6 capas en el encoder y 6 en el decoder. La configuracion interna se describe como 1024/4096/16, que corresponde presumiblemente a la dimension del modelo (1024), la dimension de la capa feed-forward (4096) y el numero de cabezas de atencion (16). El vocabulario es de 32.000 tokens y se utiliza un tokenizer SentencePiece compartido (spm.model). La longitud maxima de secuencia es de 1024 tokens y los pesos se distribuyen en fp16.

El modelo se entrena desde cero (from-scratch), sin partir de un modelo preentrenado, y esta especializado en la tarea de correccion gramatical y ortografica del aleman. No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, el uso de tecnicas de RLHF o DPO, ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El checkpoint publicado es intermedio (paso 15.330) y su metrica interna F0.5 de 0,981 se calculo sobre el conjunto de validacion propio del autor, por lo que no es directamente comparable con resultados de benchmarks publicos.

## Capacidades

- Correccion gramatical y ortografica de textos en aleman, con salida de la frase corregida.
- Generacion de texto seq2seq limitada a la tarea de correccion; no es un modelo generativo de proposito general.
- Manejo de secuencias de hasta 1024 tokens.
- Soporte de decodificacion por beam search (el autor menciona beam 5 en sus pruebas manuales).
- Capacidad multilingue: no disponible; solo aleman.
- Tool calling / function calling: no soportado.
- Razonamiento multi-paso o agentes: no soportado.
- Modo thinking, vision o audio: no soportado.

## Casos de uso

- Correccion de textos academicos y periodisticos en aleman: el modelo puede recibir una frase o parrafo y devolver la version corregida, aunque su fiabilidad es limitada en esta version de vista previa y se recomienda usar el modelo final horst-ai para produccion.
- Preprocesado de corpus alemanes: util para normalizar texto antes de tareas posteriores de NLP, aunque el propio autor advierte de salidas truncadas en algunos casos.
- Asistencia a la edicion en entornos controlados: integrado como sugeridor de correcciones que un humano revisa, no como corrector automatico sin supervision.
- Ensenanza de aleman como lengua extranjera: generacion de correcciones de ejercicios con revision humana posterior.
- Evaluacion comparativa de checkpoints: util para investigadores que quieran analizar la evolucion del entrenamiento de HORST entre el paso 15.330 y el modelo final.
- Pruebas de infraestructura de inferencia: al ser un modelo pequeno (0,4 GB, fp16), sirve para validar pipelines de despliegue de modelos seq2seq en CPU o GPU de gama baja.
- Control de calidad de formularios o entradas de usuario en aleman: deteccion y correccion de errores tipicos, siempre con validacion humana dada la tasa de fallo documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de rendimiento es la metrica interna del autor:

| Metrica | Valor | Conjunto |
|---|---|---|
| F0.5 interno | 0,981 | Validacion propia del autor |
| Precision exacta en prueba manual (16 frases, beam 5) | 10/16 | Prueba manual del autor |
| Precision exacta de horst-ai en la misma prueba | 16/16 | Prueba manual del autor |

El propio autor documenta fallos concretos: deja pasar errores de coma en construcciones con "dass", errores con "uns" y dobles emes, y en algunas frases genera salidas truncadas o corruptas. Estos datos no son comparables con benchmarks publicos y deben interpretarse como una evaluacion interna preliminar.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 0,4 GB en fp16, la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o mas de VRAM; en CPU es viable para frases cortas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 4 GB de VRAM.
- Opciones de despliegue: el autor proporciona codigo propio (model.py, evaluate.py, prepare.py) y carga mediante huggingface_hub y evaluate.load_model; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, y el formato .pt no es directamente compatible con estas herramientas sin conversion.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. La comparacion natural es con el modelo final del mismo autor, HORST (horst-ai), que comparte arquitectura y tokenizer:

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| HORST 2 Preview | no disponible | 1024 | Apache 2.0 | Checkpoint intermedio (paso 15.330) |
| HORST (horst-ai) | no disponible (misma arquitectura) | 1024 | Apache 2.0 | Modelo final recomendado por el autor |

No se conocen otros modelos de correccion gramatical del aleman con los que establecer una comparacion cuantitativa a partir de la informacion disponible.

## Limitaciones y advertencias

- Es un checkpoint de vista previa, no un modelo final: el autor recomienda explicitamente usar horst-ai para textos reales.
- Deja pasar errores concretos documentados: coma en construcciones con "dass", errores con "uns" y dobles emes.
- Genera salidas truncadas o corruptas en algunas frases, segun el propio autor.
- Solo soporta aleman; no hay capacidades multilingues.
- Ventana de contexto limitada a 1024 tokens, insuficiente para documentos largos sin fragmentacion.
- No se documentan los datos de entrenamiento, por lo que no es posible evaluar sesgos ni la composicion del corpus.
- Riesgo de alucinacion y de correcciones incorrectas: al ser un modelo seq2seq especializado, puede alterar texto correcto o introducir errores nuevos; requiere revision humana en cualquier uso en produccion.
- Licencia Apache 2.0: permite uso comercial, pero al tratarse de un checkpoint intermedio con fallos documentados, no es adecuado para produccion sin el modelo final.
- Sin descargas ni validacion externa: no hay evidencia de uso por parte de la comunidad.
- El formato .pt y el codigo propio del autor limitan la integracion con herramientas estandar de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bayernator/horst-2-preview
- Modelo final HORST (horst-ai): https://huggingface.co/Bayernator/horst-ai
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Bayernator/HORST
