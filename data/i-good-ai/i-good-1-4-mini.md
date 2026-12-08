# i-good-ai/I.Good-1.4-mini

## Resumen

I.Good-1.4-mini es un modelo de lenguaje de muy pequeno tamano (34,62 millones de parametros segun la model card, 40,9 millones segun los pesos en safetensors) desarrollado por i-good-ai, entrenado desde cero y posteriormente ampliado a partir de I.Good-1.3-max. Se trata de una SLM (small language model) de tipo conversacional y experimental, especializada exclusivamente en ruso, cuyo objetivo no es ser un asistente util, sino mantener dialogos cortos con un tono desafiante y respuestas impredecibles.

El modelo emplea una arquitectura transformer densa de 16 capas, dimension oculta de 384 y 6 cabezas de atencion, con un tokenizador BPE de 16.000 tokens y una ventana de contexto de solo 1.024 tokens. Fue entrenado con 120,6 millones de tokens procedentes de dialogos y de Wikipedia en ruso, sin pasar por procesos de SFT ni de alineamiento, lo que explica su comportamiento erratico.

Su relevancia es limitada y de caracter experimental: resulta interesante como caso de estudio de entrenamiento de modelos minimos desde cero en un idioma concreto, y por su capacidad de ejecutarse en hardware muy modesto. No esta pensado para produccion ni para tareas de fiabilidad factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (16 capas, hidden 384, 6 cabezas) |
| Parametros totales | 34.615.680 (model card) / 40.907.136 (safetensors) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | GGUF disponible en el repo; cuantizaciones concretas no disponibles |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer denso de tipo decoder-only con 16 capas, dimension oculta de 384 y 6 cabezas de atencion, tokenizador BPE de 16.000 tokens y contexto de 1.024 tokens. Segun la model card, fue entrenado desde cero con 120,6 millones de tokens compuestos por dialogos y texto de Wikipedia en ruso. El mejor checkpoint se alcanzo en el paso 14.750 con una perdida de validacion de 3,9494, y el entrenamiento finalizo en el paso 15.796.

No se menciona el uso de RLHF, DPO ni SFT; de hecho, la model card indica explicitamente que el modelo no ha pasado por SFT ni por alineamiento. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. Se trata, por tanto, de un preentrenamiento basico sobre datos conversacionales y enciclopedicos, ampliado posteriormente a partir de una version anterior (I.Good-1.3-max).

## Capacidades

- Generacion de texto conversacional corto en ruso.
- Mantenimiento de dialogos breves de pocos turnos.
- Respuesta con tono adaptativo (responde con descaro a un tono descarado, con disculpa a una disculpa).
- Formulacion de preguntas de vuelta y evasion de respuestas directas.
- Produccion ocasional de frases inesperadas pero contextualmente aceptables.
- Ejecucion en hardware muy limitado gracias a su reducido tamano.
- No dispone de soporte documentado de tool calling ni de function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de vision, audio ni modo de razonamiento explicito.
- Multilingue: no, solo ruso.

## Casos de uso

- Prototipado de chatbots de tono informal en ruso: el modelo puede generar respuestas breves con caracter desafiante para experimentar con personalidad conversacional sin coste computacional elevado.
- Pruebas de infraestructura de inferencia en hardware de gama baja: con 34,62 millones de parametros cabe en CPU y en GPUs integradas, lo que permite validar pipelines de despliegue (transformers, llama.cpp) antes de pasar a modelos mayores.
- Investigacion sobre modelos minimos desde cero: sirve como referencia para estudiar el efecto del tamano, los datos y la ausencia de alineamiento en la calidad del dialogo.
- Generacion de respuestas de relleno en demos y entornos de prueba: util para poblar interfaces conversacionales de prueba donde no se requiere correccion factual.
- Educacion y divulgacion: ejemplo didactico de como se entrena y despliega una SLM en un idioma concreto con recursos limitados.
- Experimentos de estilo y tono: permite explorar tecnicas de prompting para modular el registro (descaron, evasion, disculpa) en un modelo sin alineamiento.
- Benchmarking de cuantizacion: la disponibilidad de pesos GGUF permite medir el impacto de la cuantizacion en la calidad de un modelo de menos de 50 millones de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de validacion (3,9494 en el paso 14.750).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (unos 164 MB para 40,9 millones de parametros); en cuantizacion de 4 bits, decenas de MB.
- GPU recomendadas: cualquier GPU consumer moderna o incluso CPU; no requiere A100 ni H100.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, GTX 1650, GPUs integradas) y en CPU.
- Opciones de despliegue: transformers (segun el ejemplo de la model card), llama.cpp y Ollama mediante los pesos GGUF del repo.
- Latencia y throughput: no disponibles de forma oficial; por el tamano del modelo se espera una latencia muy baja en cualquier hardware, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| I.Good-1.4-mini | 34,62 M (card) / 40,9 M (safetensors) | 1.024 | Ruso | Apache 2.0 | Hugging Face |
| Modelos SLM rusos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- No es un asistente: no ha pasado por SFT ni por alineamiento, por lo que no sigue instrucciones de forma fiable.
- Puede confundir roles, cortar ideas y generar respuestas vacias.
- No mantiene coherencia en dialogos largos (contexto de solo 1.024 tokens).
- No es adecuado para tareas factuales, generacion de codigo, medicina ni produccion.
- Puede generar frases inapropiadas o groseras.
- Solo soporta ruso; no hay capacidades multilingues documentadas.
- Riesgo elevado de alucinacion y de respuestas sin sentido.
- La licencia Apache 2.0 permite uso comercial, pero el autor advierte explicitamente de que no debe esperarse calidad de asistente.
- Existe una discrepancia entre el numero de parametros de la model card (34.615.680) y el de los pesos safetensors (40.907.136), que conviene verificar antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/i-good-ai/I.Good-1.4-mini
