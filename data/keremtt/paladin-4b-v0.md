# KeremTT/paladin-4b-v0

## Resumen

Paladin 4B v0 es un ajuste fino (fine-tuning) del modelo Qwen3-4B-Instruct-2507, desarrollado por el usuario KeremTT, orientado a asistencia educativa en turco. Se trata de la primera version experimental de la familia Paladin, una serie de modelos derivados del mismo base que ha ido evolucionando hasta la version v5. El modelo se distribuye bajo licencia Apache 2.0 y esta pensado para generacion de texto conversacional en turco e ingles.

El modelo parte de una arquitectura transformer densa de 4.022.468.096 parametros (aproximadamente 4B), heredada integramente de Qwen3-4B-Instruct-2507. Sobre esa base se aplico un ajuste QLoRA con rango 16 y alpha 32 sobre todas las capas lineales, con el objetivo de especializar el modelo en tareas de aprendizaje y tutoria en lengua turca. El repositorio incluye tanto los pesos en safetensors como una cuantizacion GGUF Q4_K_M de aproximadamente 2,5 GB y los adaptadores LoRA por separado.

Es relevante ahora principalmente como referencia historica y como ejemplo de adaptacion ligera de un modelo base moderno a un dominio concreto (educacion en turco) mediante tecnicas de bajo coste computacional. El propio autor marca el repositorio como archivado y remite a la version v5 como la vigente. Para nuevos desarrollos no se recomienda usar esta v0, sino la version mas reciente de la familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3-4B-Instruct-2507, no especificada en la model card) |
| Tipos de cuantizacion | GGUF Q4_K_M (≈2,5 GB); pesos completos en safetensors; adaptadores LoRA en precision original |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, adaptadores LoRA |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Metodo de ajuste | QLoRA (r=16, alpha=32, todas las capas lineales) |
| Tamano del repositorio | 2,6 GB |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4B parametros con atencion estandar (no se documenta atencion lineal ni arquitectura hibrida en la informacion disponible). Sobre esta base se aplico un ajuste supervisado mediante QLoRA, con rango 16, alpha 32 y aplicado a todas las capas lineales del modelo. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en esta version (la mencion a SFT + DPO aparece asociada a la version v5, no a la v0).

El resultado del ajuste se distribuye de dos formas: como adaptadores LoRA independientes en el directorio `lora/` y como una cuantizacion GGUF Q4_K_M lista para usar con Ollama o llama.cpp. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, modos de razonamiento explicitos ni variantes de atencion) mas alla de las inherentes al modelo base. La model card incluye la plantilla de chat necesaria para la inferencia con los adaptadores.

## Capacidades

- Generacion de texto conversacional en turco e ingles, con especializacion en contextos educativos y de tutoria.
- Razonamiento y respuesta a preguntas derivados de las capacidades del modelo base Qwen3-4B-Instruct-2507.
- Soporte de conversaciones multi-turno mediante plantilla de chat incluida en el repositorio.
- Capacidad multilingue limitada a turco e ingles segun la model card.
- No se documenta soporte explicito de tool calling o function calling en esta version (la model card menciona entrenamiento con ejemplos de herramientas y fuentes citadas solo a partir de la v3).
- No se documenta soporte de agentes, vision, audio ni modo de razonamiento extendido en esta version.
- Capacidades de generacion de codigo y matematicas: no documentadas especificamente para este ajuste.

## Casos de uso

- Tutoria educativa en turco: el modelo puede mantener conversaciones de apoyo al estudio en lengua turca, explicando conceptos y respondiendo dudas de alumnos, gracias a su especializacion mediante QLoRA sobre el base Qwen3.
- Asistente de refuerzo escolar: uso en aplicaciones de repaso y ejercicios para estudiantes turcoparlantes, con respuestas en turco y capacidad de cambiar a ingles si se requiere.
- Prototipado rapido en local: la cuantizacion GGUF Q4_K_M (≈2,5 GB) permite desplegar el modelo en equipos de gama media para pruebas de concepto sin infraestructura dedicada.
- Base para experimentos de ajuste fino: los adaptadores LoRA publicados sirven como punto de partida para investigaciones sobre personalizacion de modelos de 4B en dominios educativos.
- Generacion de material didactico breve: redaccion de explicaciones, resumenes y preguntas de practica en turco para plataformas de e-learning.
- Evaluacion comparativa de versiones: util como referencia para medir la evolucion de la familia Paladin (v0 frente a v5) en tareas de tutoria y uso de herramientas.
- Chatbot de soporte en turco para entornos educativos: conversaciones multi-turno con contexto moderado, siempre que se valide la calidad de las respuestas antes de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB con la cuantizacion GGUF Q4_K_M; en torno a 8 GB en bf16/fp16 para los pesos completos (4B parametros).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM para la version Q4_K_M (por ejemplo, RTX 3060, RTX 4060, RTX 4090); para precision completa, GPUs con 8-16 GB (RTX 3080, RTX 4080, A10).
- Cabe en GPU consumer: si, tanto en la cuantizacion Q4_K_M como, con margen, en precision completa en GPUs de 8 GB o mas.
- Opciones de despliegue: llama.cpp y Ollama con el archivo GGUF; vLLM o TGI para los pesos safetensors; los adaptadores LoRA requieren cargarse sobre el modelo base.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Paladin 4B v0 | 4,02B | no disponible | Apache 2.0 | Hugging Face (archivado) | Ajuste QLoRA educativo en turco, version inicial |
| Qwen3-4B-Instruct-2507 | ≈4B | no disponible | Apache 2.0 | Hugging Face | Modelo base sin especializar; mayor cobertura general |
| Paladin v5 | no disponible | no disponible | no disponible | Hugging Face | Version vigente de la familia, con SFT + DPO y soporte de 13 herramientas |

La comparacion cuantitativa de rendimiento entre estos modelos no esta disponible en la informacion proporcionada. Frente al base Qwen3-4B-Instruct-2507, Paladin v0 anade especializacion en turco educativo a costa de posibles regresiones en tareas generales; frente a Paladin v5, la v0 carece de las mejoras posteriores en citacion de fuentes y uso de herramientas.

## Limitaciones y advertencias

- Version archivada: el autor recomienda explicitamente usar Paladin v5 en lugar de esta v0 para cualquier uso nuevo.
- Modelo experimental: se trata de la primera version de la familia, sin validacion documentada de calidad.
- Riesgo de alucinacion: al ser un ajuste de un modelo de 4B, puede generar informacion incorrecta, especialmente en contenido educativo donde la precision es critica.
- Sesgos conocidos: no documentados en la model card; se heredan los sesgos del modelo base y del dataset de ajuste, no descrito.
- Limitaciones de idioma: solo se declaran turco e ingles; el rendimiento en otros idiomas no esta garantizado.
- Contexto: la longitud de contexto no se especifica en la model card, por lo que no debe asumirse la del base sin verificacion.
- Uso comercial: permitido bajo Apache 2.0, pero sin garantias del autor ni evaluacion de calidad en produccion.
- Sin soporte documentado de tool calling ni agentes en esta version, lo que limita su integracion en pipelines automatizados complejos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KeremTT/paladin-4b-v0
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Version vigente (v5): https://huggingface.co/KeremTT/paladin-v5
- Version v1: https://huggingface.co/KeremTT/paladin-4b-v1
- Version v2: https://huggingface.co/KeremTT/paladin-4b-v2
- Version v3: https://huggingface.co/KeremTT/paladin-v3
- Version v4: https://huggingface.co/KeremTT/paladin-v4
- Version v4 combinada en bf16: https://huggingface.co/KeremTT/paladin-4b-v4
