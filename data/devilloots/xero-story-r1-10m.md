# devilloots/xero-story-r1-10m

## Resumen

xero-story-r1-10m es un modelo de lenguaje de pequeno tamano (5,24 millones de parametros) especializado en generacion de narrativa con razonamiento explicito, desarrollado por el usuario devilloots y publicado bajo licencia Apache 2.0. El modelo se presenta como un "Blueprint-First story reasoning model", es decir, un generador de historias que primero planifica un esquema (blueprint) y despues desarrolla el texto, empleando etiquetas think para hacer visible el proceso de razonamiento intermedio.

Segun la model card, el entrenamiento combina tres fases: un preentrenamiento sobre 20 millones de tokens limpios, un ajuste supervisado (SFT) con "Open-Vocabulary Blueprint", y una fase de aprendizaje por refuerzo denominada Xero-RLOO (una variante de RLOO, REINFORCE Leave-One-Out) sin referencias. El resultado es un modelo orientado a la coherencia estructural en narrativa corta mas que a la amplitud de conocimiento general.

Su relevancia practica es limitada por el tamano: con 5,24M de parametros y un repositorio de 0,0 GB (solo pesos en FP16 de 10 MB), es un modelo de investigacion y experimentacion, adecuado para estudiar tecnicas de razonamiento explicito y RL en modelos diminutos, no para tareas de produccion con requisitos de calidad o conocimiento factual. La informacion publica disponible es muy escasa: no se detallan arquitectura exacta, contexto ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de lenguaje; detalles no publicados) |
| Parametros totales | 5,24 M (5.240.000 aproximadamente) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 0,0 GB; la model card indica 10,00 MB en FP16) |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura interna (numero de capas, dimension del modelo, tipo de atencion ni tokenizador). Lo que si se documenta es el pipeline de entrenamiento en tres etapas: primero un preentrenamiento sobre 20 millones de tokens "limpios"; despues un ajuste supervisado con lo que el autor llama "Open-Vocabulary Blueprint SFT", orientado a que el modelo aprenda a generar un esquema narrativo abierto antes del texto final; y por ultimo una fase de aprendizaje por refuerzo sin referencias basada en Xero-RLOO, una variante de RLOO (REINFORCE Leave-One-Out) que estima la ventaja comparando la recompensa de cada muestra con la media del resto del grupo, sin necesidad de un modelo de recompensa entrenado con pares de referencia.

La innovacion destacable es el enfoque "Blueprint-First" combinado con razonamiento explicito mediante etiquetas think: el modelo produce primero un plan estructurado y despues la narracion, lo que en teoria mejora la coherencia a costa de mas tokens generados. No se han publicado detalles sobre la composicion del dataset, el numero de pasos de RL, la funcion de recompensa ni hiperparametros de entrenamiento.

## Capacidades

- Generacion de texto narrativo en ingles: cuentos, relatos cortos y ficcion estructurada.
- Razonamiento explicito mediante etiquetas think antes de la respuesta final.
- Planificacion narrativa "Blueprint-First": genera un esquema previo a la historia.
- Ajuste por refuerzo (Xero-RLOO) para optimizar la calidad de las historias sin referencias.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Experimentacion academica con RL para generacion de texto: el modelo sirve como banco de pruebas de bajo coste para estudiar Xero-RLOO y el efecto del razonamiento explicito en modelos de 5M de parametros, ya que entrena y ejecuta en CPU.
- Generacion de esquemas narrativos: dado un tema, el modelo puede producir un blueprint de trama (personajes, conflicto, desenlace) que un humano o un modelo mayor desarrolle despues; su entrenamiento especifico en blueprint lo hace adecuado para esta subtarea.
- Prototipado rapido de pipelines de storytelling: util para validar la integracion de un generador de historias con formato de razonamiento think en herramientas de escritura asistida antes de invertir en modelos mayores.
- Docencia sobre tecnicas de SFT y RL: al ser diminuto y de licencia permisiva, permite ilustrar en clase el ciclo completo preentrenamiento, SFT y RL sin infraestructura GPU.
- Generacion de microficcion y prompts de ejemplo: puede producir borradores muy cortos de historias en ingles para demostraciones o datasets sinteticos de arranque, siempre con revision humana.
- Pruebas de robustez y evaluacion de alucinacion en modelos pequenos: su tendencia esperable a inventar hechos lo convierte en un caso de estudio para disenar filtros y metricas de calidad narrativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16 (pesos de 10 MB); en la practica cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU consumer (por ejemplo, GTX 1060 o superior) es mas que suficiente. A100 o H100 no aportan ventaja relevante a este tamano.
- Cabe en GPU consumer: si, en practicamente todas, y tambien en Raspberry Pi y telefonos.
- Opciones de despliegue: llama.cpp, Ollama u otros runners ligeros si el formato de pesos es compatible (no confirmado); al no publicarse el formato, la integracion con vLLM o TGI no esta garantizada.
- Latencia y throughput estimados: no disponibles; por el tamano, la latencia deberia ser de milisegundos en hardware moderno, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de datos verificables de modelos comparables de 5M de parametros orientados a storytelling con RL, ni de benchmarks del modelo. La comparacion cuantitativa no esta disponible.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| xero-story-r1-10m | 5,24 M | no disponible | Apache 2.0 | Storytelling con blueprint y Xero-RLOO |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | No se identifican comparables publicados con datos verificables |

## Limitaciones y advertencias

- Capacidad muy limitada: con 5,24M de parametros, el conocimiento factual y la fluidez estaran muy por debajo de modelos de miles de millones de parametros; no es apto para tareas que requieran precision factual.
- Riesgo alto de alucinacion: al ser un modelo pequeno entrenado en un corpus reducido (20M de tokens), es probable que invente hechos, nombres y detalles sin base.
- Solo ingles: no hay soporte declarado de castellano ni de otros idiomas.
- Contexto desconocido: no se publica la ventana de contexto, por lo que no se puede garantizar el manejo de historias largas.
- Informacion tecnica incompleta: la model card no detalla arquitectura, tokenizador ni formato de pesos, lo que dificulta la reproducibilidad y el despliegue estandar.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion; aun asi, la calidad del modelo hace desaconsejable su uso en produccion orientada al cliente sin supervision.
- Fecha de creacion futura en los metadatos (2026-12-01): conviene verificar la autenticidad y vigencia del repositorio antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/devilloots/xero-story-r1-10m
- Paper, blog, repositorio o demo adicionales: no disponible en la informacion proporcionada.
