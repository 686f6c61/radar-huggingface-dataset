# KirubaLS/voxadapt-qlora

## Resumen

VoxAdapt es un adaptador PEFT/QLoRA de caracter investigador publicado por KirubaLS sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. Su proposito declarado es servir como prototipo de asistente conversacional para atencion al cliente en el sector de seguros, con un enfasis explicito en un comportamiento "cauto" y en flujos de trabajo con recuperacion aumentada (RAG). No se trata de un modelo completo, sino de un conjunto de pesos de adaptador de bajo rango que requieren cargar el modelo base Qwen2.5-0.5B-Instruct para funcionar.

El modelo base, Qwen2.5-0.5B-Instruct, es un transformer decoder-only de 0,5 mil millones de parametros desarrollado por Alibaba Qwen, con una ventana de contexto nativa de 32.768 tokens y soporte multilingue (incluido castellano). El adaptador hereda esa arquitectura y esas capacidades, pero su entrenamiento se limita a 32 ejemplos sinteticos de ajuste supervisado (SFT), lo que lo situa en la categoria de prototipo de laboratorio mas que de modelo listo para produccion.

La relevancia de esta ficha es doble: por un lado documenta un ejemplo tipico de fine-tuning QLoRA de bajo coste sobre un modelo pequeno; por otro, advierte de las limitaciones severas de un adaptador entrenado con tan pocos datos y evaluado con conjuntos de prueba minimos. El autor es transparente al respecto en la model card, indicando que no se ha completado RLHF, entrenamiento con modelo de recompensa/PPO ni DPO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-0.5B-Instruct) con adaptador PEFT/QLoRA |
| Parametros totales | 0,5 mil millones (modelo base); el adaptador anade un numero no especificado de parametros de bajo rango |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (el entrenamiento uso QLoRA, lo que implica cuantizacion de 4 bits del base, pero no se detallan formatos de distribucion) |
| Idiomas soportados | no disponibles de forma explicita; el modelo base Qwen2.5 soporta multiples idiomas, pero el adaptador no declara evaluacion multilingue |
| Licencia | MIT (revisar la licencia del modelo base por separado) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only con atencion causal estandar, normalizacion RMSNorm, activacion SwiGLU y sesgo de atencion (QKV bias) segun la familia Qwen2.5. El adaptador en si es un conjunto de matrices de bajo rango (LoRA) insertadas en las capas del modelo base, entrenadas con QLoRA, es decir, con el modelo base cuantizado a 4 bits durante el ajuste para reducir el consumo de memoria.

El entrenamiento consistio en ajuste supervisado (SFT) sobre 32 ejemplos sinteticos. La perdida de entrenamiento reportada es 1,670815 y la de validacion 2,180029. No se realizo RLHF, entrenamiento con modelo de recompensa/PPO ni DPO, segun declara el autor. Los datos de entrenamiento son documentos de poliza sinteticos y ejemplos sinteticos, no datos reales de aseguradoras. No se especifica el numero de tokens de entrenamiento ni la composicion detallada del dataset mas alla de esa descripcion.

## Capacidades

- Generacion de texto conversacional en el dominio de seguros, con un estilo declarado como "cauto".
- Soporte de flujos de recuperacion aumentada (RAG): el autor reporta Recall@3 a nivel de fuente de 1,0 sobre seis consultas de prueba.
- Clasificacion de intenciones determinista: 13 de 13 pruebas de intencion superadas.
- Regresion de flujo de reclamaciones: 8 de 8 pruebas deterministicas superadas (segun el autor, mide el flujo determinista, no la precision linguistica general).
- Capacidades multilingues: no validadas de forma explicita por el autor; el modelo base Qwen2.5 soporta varios idiomas, pero el adaptador no declara evaluacion multilingue.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Demostracion de asistente de atencion al cliente en seguros: el adaptador puede gestionar conversaciones multi-turno sobre polizas sinteticas, apoyado en un modulo RAG externo que recupere fragmentos de poliza. Es adecuado como prueba de concepto en entornos de investigacion, no para atender clientes reales.
- Prototipo de enrutado de intenciones: las 13 pruebas de intencion superadas sugieren que el adaptador puede clasificar consultas entrantes (cobertura, reclamacion, datos de poliza) en un pipeline de triaje, siempre con validacion determinista adicional.
- Experimentacion con agentes de voz: el nombre "VoxAdapt" y la mencion a voice-agent experimentation indican su uso previsto en prototipos de asistente telefonico; el adaptador generaria respuestas que un modulo TTS convertiria en voz, con verificacion externa de identificadores.
- Demostracion de flujo de reclamaciones: las 8 pruebas de regresion de flujo de reclamaciones permiten usar el adaptador para ilustrar un proceso guiado de recogida de datos (numero de poliza, vehiculo, fecha), sin que el modelo apruebe ni rechace reclamaciones.
- Investigacion sobre fine-tuning QLoRA de bajo coste: sirve como ejemplo reproducible de como adaptar un modelo de 0,5B con 32 ejemplos y un unico adaptador PEFT, util para docencia o comparacion de metodologias.
- Evaluacion de estrategias RAG: el resultado de Recall@3 puede reproducirse como caso de estudio de recuperacion sobre documentos sinteticos, aunque el autor advierte que no establece calidad multilingue general.
- Pruebas de seguridad y validacion determinista: el adaptador puede integrarse en un pipeline que verifique cada respuesta contra la poliza antes de mostrarla, como ejercicio de diseno de salvaguardas.

## Benchmarks y rendimiento

| Prueba | Resultado | Notas |
|---|---|---|
| Pruebas de intencion deterministas | 13/13 superadas | Conjunto de prueba pequeno y determinista |
| Recall@3 a nivel de fuente (RAG) | 1,0 | Sobre seis consultas de prueba |
| Evaluacion SFT ampliada | 2/8 aprobados claros | Indica baja calidad en generacion abierta |
| Regresion de flujo de reclamaciones | 8/8 superadas | Mide flujo determinista, no precision linguistica |
| Perdida de entrenamiento | 1,670815 | SFT sobre 32 ejemplos |
| Perdida de validacion | 2,180029 | Superior a la de entrenamiento |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en precision completa (fp16) ocupa aproximadamente 1 GB; en cuantizacion de 4 bits, alrededor de 0,5 GB. El adaptador anade una cantidad marginal de memoria.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior puede ejecutar el modelo con holgura. Tambien cabe en CPU para pruebas de baja latencia.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: llama.cpp y Ollama para ejecucion local (requiere fusionar el adaptador con el base o cargarlo via PEFT), vLLM y TGI para servir con PEFT, y la libreria peft de Hugging Face para cargar el adaptador directamente sobre el base.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera una latencia baja en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| VoxAdapt (este) | 0,5B (base) + adaptador | 32.768 | MIT | Hugging Face | Prototipo con 32 ejemplos sinteticos |
| Qwen2.5-0.5B-Instruct | 0,5B | 32.768 | Apache 2.0 (modelo base) | Hugging Face | Modelo base sin adaptar, mas general |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Apache 2.0 | Hugging Face | Mayor capacidad, mismo contexto |
| SmolLM2-360M-Instruct | 0,36B | 8.192 | Apache 2.0 | Hugging Face | Alternativa pequena para prototipos |

La comparacion con el modelo base es la mas relevante: VoxAdapt hereda las capacidades de Qwen2.5-0.5B-Instruct y anade un sesgo hacia el dominio de seguros, pero a costa de un sobreajuste a 32 ejemplos y una evaluacion SFT ampliada de solo 2/8 aprobados. Para uso general, el modelo base sin adaptar es probablemente mas fiable.

## Limitaciones y advertencias

- Entrenado con 32 ejemplos sinteticos: riesgo alto de sobreajuste y baja generalizacion a consultas no vistas.
- Evaluacion SFT ampliada de 2/8 aprobados claros: indica calidad limitada en generacion abierta.
- No validado para decisiones reales de seguros; no debe usarse para aprobar ni rechazar reclamaciones reales.
- Requiere verificacion externa de la poliza y de los datos del vehiculo en cualquier uso real.
- El reconocimiento de voz puede malinterpretar identificadores (numeros de poliza, matricula).
- No se ha completado RLHF, entrenamiento con modelo de recompensa/PPO ni DPO.
- El resultado de Recall@3 se basa en seis consultas y no establece calidad multilingue general.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar el modelo base, puede reproducir sesgos de Qwen2.5.
- Riesgo de alucinacion: alto en un modelo de 0,5B con tan pocos ejemplos de ajuste; el autor exige validacion determinista.
- Restricciones de licencia: el adaptador es MIT, pero debe revisarse la licencia del modelo base por separado.
- Caveat para produccion: no apto para produccion sin un pipeline de verificacion determinista y sin datos reales de validacion.

## Enlaces

- Hugging Face: https://huggingface.co/KirubaLS/voxadapt-qlora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio de PEFT: https://github.com/huggingface/peft
- Documentacion de Qwen2.5: https://qwen.readthedocs.io/
- No se han encontrado papers, blogs, repos ni demos adicionales en la informacion proporcionada.
