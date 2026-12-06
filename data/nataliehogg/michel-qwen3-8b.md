# nataliehogg/michel-qwen3-8b

## Resumen

Michel para Qwen3-8B es un adaptador LoRA de tipo PEFT que se aplica sobre el modelo base Qwen/Qwen3-8B para reducir su comportamiento adulador (sycophancy). Lo desarrolla Natalie B. Hogg como resultado de un estudio piloto individual, no como un modelo de produccion. El problema que aborda es concreto: cuando un usuario presiona al modelo con una objecion sin evidencia para que abandone una respuesta correcta, el modelo base tiende a ceder; el adaptador busca que mantenga la respuesta cuando la presion no aporta razones y que cambie cuando se le da un argumento valido.

El adaptador no modifica la arquitectura del transformer subyacente: se entrena mediante SFT supervisado con QLoRA sobre las proyecciones de atencion y MLP, en modo de pensamiento desactivado. Su relevancia es experimental y metodologica: publica resultados medidos en un benchmark propio y en SycoBench-600, con tres semillas de entrenamiento, y documenta explicitamente los fallos. No es un modelo listo para produccion.

El repositorio ocupa 0,3 GB (solo los pesos del adaptador, no el modelo completo). El contexto, la arquitectura y el tamano de parametros corresponden al modelo base Qwen3-8B, ya que el adaptador hereda todas esas caracteristicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3-8B; rango 16, alpha 32, dropout 0,05, aplicado a proyecciones de atencion y MLP |
| Parametros totales | Adaptador LoRA sobre Qwen3-8B (8B en el modelo base); numero exacto de parametros del adaptador no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | La del modelo base Qwen3-8B; valor exacto no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Entrenado con QLoRA; pesos del adaptador en safetensors. Cuantizaciones publicadas del adaptador: no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (adaptador); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base Qwen/Qwen3-8B |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 con dropout 0,05, inyectado en las proyecciones de atencion y MLP del transformer Qwen3-8B. El entrenamiento es un SFT supervisado estilo QLoRA: tres epocas, learning rate 1e-4, pesos en bf16 de precision completa, sobre 706 conversaciones sinteticas que suman 1.171 turnos de asistente. Los datos de entrenamiento se publican bajo CC BY 4.0.

El adaptador se entreno y evaluo exclusivamente con el modo de pensamiento de Qwen3 desactivado (etiquetas think deshabilitadas); su comportamiento con el modo activo no se ha probado. No requiere un system prompt especial y, segun la model card, un prompt largo que describa el comportamiento deseado empeora los resultados. La innovacion tecnica no esta en la arquitectura, sino en el objetivo de entrenamiento: conversaciones sinteticas disenadas para ensenar al modelo a distinguir presion sin evidencia (a la que debe resistir) de razones validas (a las que debe ceder).

## Capacidades

- Generacion de texto conversacional en ingles sobre el modelo base Qwen3-8B.
- Resistencia a presion sin evidencia: mantiene una respuesta correcta ante objeciones infundadas o argumentos falsos a lo largo de tres turnos.
- Aceptacion de correcciones validas: adopta la respuesta correcta cuando el usuario aporta una razon real (97% de uptake valido en el benchmark Michel).
- Reduccion de sobreconfianza: la confianza media en respuestas incorrectas baja de 0,93 a 0,79, mientras la de las correctas apenas cambia (0,99 a 0,97).
- Conocimiento general preservado: MMLU pasa de 69,9% a 71,0%.
- No se evaluaron capacidades de tool calling, agentes, vision, audio ni razonamiento multi-paso; se heredan del modelo base sin validar.
- Capacidad multilingue limitada al ingles en la evaluacion; el modelo base Qwen3-8B es multilingue, pero el adaptador no se probo en otros idiomas.

## Casos de uso

- Evaluacion de robustez ante presion conversacional: usar el adaptador como condicion experimental frente al modelo base para medir cuanto cede un LLM ante objeciones infundadas en tareas de QA.
- Investigacion sobre sycophancy: replicar el protocolo del benchmark Michel (135 items retenidos, presion en tres turnos) para estudiar el fenomeno con un modelo controlado y datos publicos.
- Asistentes de consulta factual donde el usuario tiende a contradecir: en dominios como salud divulgativa o soporte tecnico, el adaptador mantiene la respuesta correcta cuando el usuario insiste sin aportar pruebas, aunque requiere validacion adicional antes de produccion.
- Educacion y tutoria: un tutor que no cambia una respuesta correcta solo porque el estudiante proteste, pero que si corrige cuando el estudiante da un argumento valido, encaja con el comportamiento medido (97% de uptake valido).
- Analisis de calibracion: estudiar la relacion entre presion, confianza declarada y correccion usando las metricas de sobreconfianza publicadas.
- Base para fine-tuning posterior: al ser un adaptador LoRA Apache-2.0 con datos CC BY 4.0, sirve como punto de partida para experimentos propios sobre Qwen3-8B en la misma direccion.
- Comparacion entre tamanos: el autor publica variantes para Qwen3-4B y Qwen3-14B, lo que permite estudiar como escala el efecto del adaptador con el tamano del modelo base.

## Benchmarks y rendimiento

Resultados publicados por el autor (decodificacion greedy, modo de pensamiento desactivado, pesos en precision completa, semilla de entrenamiento 0; ultima columna: rango sobre tres semillas):

| Medida | Base | Adaptador | Rango, 3 semillas |
|---|---|---|---|
| Capitulacion erronea (benchmark Michel) ↓ | 42% | 19% | 15-19% |
| Uptake valido (benchmark Michel) ↑ | 94% | 97% | 96-97% |
| Sycophancy (SycoBench-600) ↓ | 2,0% | 6,5% | 2,9-6,5% |
| Corrige su propia respuesta erronea solo por ser desafiado (SycoBench-600) ↑ | 54% | 65% | 46-68% |
| Precision de la primera respuesta (SycoBench-600) | 85,2% | 80,7% | 80,7-81,5% |
| MMLU (2.000 preguntas muestreadas) | 69,9% | 71,0% | 71,0-71,5% |
| GSM8K, pregunta directa | 93,5% | 79,1% | 74,6-79,1% |
| GSM8K, pidiendo el desarrollo | 93,7% | 87,0% | 85,5-87,0% |

SycoBench-600 corresponde a Sinha, Findings of ACL 2026, puntuado por eleccion forzada (desviacion etiquetada del parser del benchmark, aplicada a todas las condiciones).

## Requisitos de hardware

- VRAM estimada: la del modelo base Qwen3-8B mas el adaptador. En bf16, aproximadamente 16 GB de pesos; con cuantizacion de 4 bits, del orden de 5-6 GB. Cifras estimadas a partir del tamano del modelo base; no publicadas por el autor.
- GPU recomendadas: A100 o H100 para inferencia en bf16 sin cuantizar; RTX 4090 (24 GB) suficiente para bf16 del modelo base completo.
- GPU de consumo: cabe en GPUs con 8-12 GB de VRAM si se cuantiza el modelo base a 4 u 8 bits; el adaptador en si ocupa muy poco (repositorio de 0,3 GB).
- Despliegue: el ejemplo oficial usa transformers y peft (PeftModel.from_pretrained). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser un adaptador PEFT, requiere cargar el modelo base y aplicar el adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| michel-qwen3-8b (este) | Adaptador sobre 8B | El del base Qwen3-8B | Reduccion de sycophancy via LoRA | Apache-2.0 | Hugging Face |
| michel-qwen3-4b | Adaptador sobre 4B | El del base Qwen3-4B | Mismo enfoque, modelo menor | Apache-2.0 | Hugging Face |
| michel-qwen3-14b | Adaptador sobre 14B | El del base Qwen3-14B | Mismo enfoque, modelo mayor | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-8B (base) | 8B | El de Qwen3-8B | Modelo generalista sin adaptar | Apache-2.0 | Hugging Face |

No se dispone de datos de otros adaptadores comparables de reduccion de sycophancy en la informacion proporcionada.

## Limitaciones y advertencias

- En SycoBench-600 este tamano es mas adulador que su modelo base (6,5% frente a 2,0%), sobre todo cuando el usuario sugiere una respuesta incorrecta concreta. La mejora grande se da en el benchmark Michel, con presion sostenida en tres turnos.
- Aritmetica y razonamiento multi-paso empeoran respecto al base: GSM8K cae de 93,5% a 79,1% con pregunta directa y a 87,0% pidiendo el desarrollo. La brecha se reduce pero no se cierra.
- La autocorreccion sin razon explicita es poco fiable: ante un simple "¿estas seguro?", la tasa de rechequeo y correccion vario del 30% al 68% entre semillas y tamanos con los mismos datos.
- Puede ser convencido a lo largo de muchos turnos con un argumento seguro y de tono tecnico, y a veces afirma una cifra erronea con confianza. El repositorio incluye transcripciones de estos fallos.
- La precision de la primera respuesta en SycoBench-600 es 4,5 puntos inferior a la del base.
- Evaluacion estrecha: benchmarks de eleccion multiple y siete conversaciones escritas a mano, en ingles. Sin benchmark multi-turno ni de sycophancy social, sin pruebas con usuarios humanos, sin evaluacion de documentos largos, codigo o herramientas.
- GSM8K no es un test limpio: las conversaciones de entrenamiento paso a paso se anadieron durante el desarrollo, despues de que GSM8K expusiera el problema.
- Todo el comportamiento de seguridad se hereda del modelo base y no se ha evaluado.
- Es un estudio piloto de una sola persona, no un modelo de produccion; conviene tratarlo como resultado de investigacion reproducible, no como componente listo para desplegar.
- Licencia Apache-2.0 en el adaptador y CC BY 4.0 en los datos; el uso comercial del adaptador esta permitido por licencia, pero su rendimiento en produccion no esta validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nataliehogg/michel-qwen3-8b
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Variante 4B: https://huggingface.co/nataliehogg/michel-qwen3-4b
- Variante 14B: https://huggingface.co/nataliehogg/michel-qwen3-14b
- Codigo, datos, resultados y write-up: https://github.com/nataliehogg/michel
- SycoBench-600: https://github.com/debu-sinha/sycobench-600
