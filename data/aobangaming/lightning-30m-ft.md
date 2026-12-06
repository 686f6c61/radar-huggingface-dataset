# Aobangaming/lightning-30m-ft

## Resumen

Lightning 30M FT es un modelo de lenguaje autoregresivo de tipo decoder-only, desarrollado por AobanZ (publicado bajo la cuenta Aobangaming), concebido como un experimento de generacion de texto a muy pequena escala. Con 28.800.512 parametros totales, se posiciona como un modelo de investigacion orientado a la experimentacion y al ajuste fino, no como una alternativa a modelos de gran tamano en produccion. Su arquitectura emplea atencion multi-cabeza (MHA) con FlashAttention y un tokenizador propio de aproximadamente 50.000 entradas.

El modelo parte de una base previa (lightning-30m) y se ha ajustado sobre el conjunto de datos BookSum, un corpus de resumenes de libros, con una longitud de secuencia de 160 tokens. Su proposito declarado es generar continuaciones de texto coherentes a corto plazo, con la limitacion explicita de una ventana de contexto muy reducida y una capacidad de representacion (embedding) limitada. Es relevante ahora unicamente como banco de pruebas educativo o como pieza de investigacion sobre arquitecturas pequenas, no por su rendimiento.

La ficha se basa exclusivamente en la informacion publicada en Hugging Face y en la model card del autor. No se dispone de resultados de benchmarks ni de datos de evaluacion independientes, por lo que las secciones correspondientes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only autoregresivo con MHA y FlashAttention |
| Parametros totales | 28.800.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 160 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

Lightning es un transformer causal decoder-only con 4 capas, dimension de modelo (d_model) de 256, 4 cabezas de atencion y un vocabulario de aproximadamente 50.000 tokens. Utiliza atencion multi-cabeza estandar (MHA) con FlashAttention y el optimizador AdamW. La model card indica una dimension por cabeza de 64, coherente con d_model=256 y 4 cabezas. El modelo se entrena en precision FP32, con learning rate 5e-4 y batch size 32.

El entrenamiento se realizo en una unica GPU RTX 3050 de 6 GB durante aproximadamente 1,5 horas, con un consumo estimado de 0,06 kg de CO2eq. El procedimiento consistio en un entrenamiento inicial sobre un corpus amplio y un posterior ajuste fino sobre el conjunto BookSum (aproximadamente 300 MB de texto de libros). No se documenta el numero total de tokens procesados ni la composicion detallada del dataset, ni se menciona el uso de RLHF, DPO u otras tecnicas de alineacion. Tampoco se documentan innovaciones tecnicas adicionales mas alla del uso de FlashAttention.

## Capacidades

- Generacion de texto autoregresiva en ingles, orientada a continuaciones breves y coherentes a corto plazo.
- Conversacion basica (el modelo se etiqueta como `conversational`), aunque sin garantias de coherencia multi-turno.
- Generacion creativa de historias y continuaciones de texto, segun el uso previsto por el autor.
- Ajuste fino sobre nuevos corpus de texto en ingles para tareas de continuacion.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles; el autor indica que el modelo procesa exclusivamente texto en ingles.
- No se documenta modo de razonamiento (thinking), vision ni audio.

## Casos de uso

- Experimentacion educativa con arquitecturas transformer: util para estudiar el comportamiento de un decoder-only de 4 capas y 256 dimensiones en entornos docentes o de investigacion, dado su reducido coste de entrenamiento (1,5 horas en una RTX 3050).
- Generacion de continuaciones breves de texto: adecuado para prototipos de autocompletado o continuacion de frases en ingles donde la longitud generada no supere unas pocas decenas de tokens.
- Banco de pruebas para pipelines de ajuste fino: sirve para validar flujos de entrenamiento, tokenizacion y despliegue con `transformers` antes de escalar a modelos mayores.
- Generacion de historias cortas y ejercicios creativos: el modelo puede producir texto narrativo simple en ingles, siempre con revision humana posterior.
- Pruebas de integracion de FlashAttention y MHA: util para verificar configuraciones de atencion eficiente en hardware modesto.
- Demostraciones de inferencia local en CPU o GPU de gama baja: su tamano (0,2 GB de repo) permite ejecutarlo en entornos con recursos minimos para pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 dado el tamano de 28,8M de parametros; en la practica cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el propio autor lo entreno en una RTX 3050 de 6 GB.
- Cabe en GPU consumer: si, incluidas GTX 1050, RTX 3050, RTX 4060 y similares; tambien es viable en CPU.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `trust_remote_code=True`; no se documenta soporte verificado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Lightning 30M FT | 28,8M | 160 tokens | MIT | Hugging Face |
| Modelos tipo GPT-2 small | 124M | 1024 tokens | MIT | Hugging Face |
| Modelos tipo TinyLlama | 1,1B | 2048 tokens | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativos publicados para Lightning 30M FT. La comparativa se limita a parametros, contexto y licencia; los modelos alternativos citados son referencias genericas de la misma categoria de tamano pequeno y no se han evaluado frente a este modelo en la informacion disponible.

## Limitaciones y advertencias

- Ventana de contexto muy reducida (160 tokens), lo que impide mantener coherencia en conversaciones o documentos largos.
- Capacidad de embedding limitada, segun el propio autor, lo que restringe la calidad de las representaciones y la coherencia a medio plazo.
- Entrenado exclusivamente en ingles; no soporta otros idiomas.
- Riesgo elevado de alucinacion, repeticion y salidas incoherentes; el autor advierte que las salidas pueden ser incompletas, inexactas o no relacionadas con la entrada.
- No apto para trabajo pesado ni para integracion en ecosistemas de produccion, segun la model card.
- No destinado a asesoramiento profesional ni a escritura real.
- Licencia MIT: permite uso comercial, pero sin garantias de ningun tipo.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio; conviene auditar dicho codigo antes de usarlo en entornos sensibles.
- No se documentan sesgos especificos, pero al entrenarse sobre BookSum puede heredar sesgos del corpus literario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aobangaming/lightning-30m-ft
- Modelo base: https://huggingface.co/Aobangaming/Lightning-30M/tree/main
- Dataset BookSum: https://huggingface.co/datasets/kmfoda/booksum
- Paper de estimacion de emisiones (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact
