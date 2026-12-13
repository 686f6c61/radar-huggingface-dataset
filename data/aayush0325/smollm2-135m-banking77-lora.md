# aayush0325/smollm2-135m-banking77-lora

## Resumen

El modelo `aayush0325/smollm2-135m-banking77-lora` es un adaptador LoRA de clasificación de intenciones entrenado sobre el modelo base `HuggingFaceTB/SmolLM2-135M-Instruct`. Lo desarrolla el usuario aayush0325 y resuelve un problema acotado y muy concreto: enrutar mensajes cortos de soporte bancario en inglés hacia una de las 77 intenciones del conjunto de datos BANKING77, emitiendo como salida un objeto JSON del tipo `{"intent":"card_swallowed"}`. No responde al cliente, no accede a cuentas ni ejecuta acciones: es exclusivamente un clasificador generativo.

La relevancia práctica está en que demuestra que un modelo de 135 millones de parámetros, con un adaptador de apenas 9,77 millones de parámetros entrenables, puede superar ampliamente a un prompt few-shot sobre el modelo sin ajustar en una tarea de enrutamiento real. El adaptador se publica bajo licencia Apache 2.0 y se integra mediante PEFT y Transformers, lo que facilita su despliegue en infraestructura modesta.

Se trata de un adaptador, no de un modelo completo: requiere el modelo base en la revisión `12fd25f` y su uso previsto es la generación de texto estructurado para clasificación, no la conversación abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2-135M-Instruct) con adaptador LoRA |
| Parametros totales | 134.515.008 (modelo base) + 9.768.960 (adaptador entrenable) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el benchmark usa BF16 tras fusion en FP32) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | HuggingFaceTB/SmolLM2-135M-Instruct (revision 12fd25f77366fa6b3b4b768ec3050bf629380bac) |
| Dataset de entrenamiento | PolyAI/banking77 (revision 1846984189f2bc0ac51c6fc3a600fa9e1714e0c6, CC BY 4.0) |
| Libreria | peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre SmolLM2-135M-Instruct, un transformer decoder-only de 134,5 millones de parámetros. El ajuste se realiza mediante LoRA con 9.768.960 parámetros entrenables, es decir, en torno al 7,3 % del total del modelo base. La tarea se formula como generación de texto: las etiquetas de referencia se formatean como completaciones JSON y el modelo aprende a producir un único campo `intent` con la etiqueta correcta.

El entrenamiento utiliza el conjunto BANKING77 en su revisión oficial: de los 10.003 mensajes de entrenamiento se reservaron 9.386 para ajuste y 617 para validación, manteniendo juntos los duplicados normalizados dentro de cada partición. Los prompts de sistema y los ejemplos fijos fueron redactados específicamente para el estudio. La evaluación se hace con generación greedy, sin reintentos, sin recuperación y sin decodificación restringida; las salidas inválidas cuentan como fallo. Para el benchmark, el adaptador se fusiona en el modelo base en FP32 y se convierte a BF16.

Una innovación destacable es la doble variante de prompt: una con definiciones completas de las 77 intenciones y otra con una lista compacta de etiquetas que reduce un 64 % los tokens de entrada. Ambas alcanzan una precisión muy similar, lo que permite elegir el compromiso entre coste y contexto según el caso de uso.

## Capacidades

- Clasificación de intenciones bancarias en inglés entre 77 categorías del conjunto BANKING77.
- Generación de salida estructurada en JSON con un único campo `intent`.
- Enrutamiento de tickets de soporte de una sola interacción (un ticket entra, una decisión sale).
- Funcionamiento con dos plantillas de prompt: definiciones completas o lista compacta de etiquetas.
- Inferencia determinista mediante generación greedy, adecuada para pipelines reproducibles.
- No soporta tool calling ni function calling más allá del formato JSON de salida.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- Capacidad multilingüe limitada al inglés.
- No responde a clientes ni ejecuta acciones: es un clasificador, no un asistente.

## Casos de uso

- Enrutamiento de tickets en mesas de soporte bancario: cada mensaje entrante se clasifica en una de las 77 intenciones y se deriva al equipo correspondiente; el modelo es adecuado por su bajo coste y su alta precisión en esta tarea concreta.
- Triaje previo a un sistema de respuesta: usar la intención predicha como señal para seleccionar plantillas de respuesta o bases de conocimiento, sin que el modelo genere la respuesta al cliente.
- Procesamiento por lotes de alto volumen: con la plantilla de lista de etiquetas procesa 34,7 tickets/s en una L4 con batch 40, lo que lo hace apto para colas de correo o chat a gran escala.
- Clasificación en entornos con recursos limitados: al caber en una GPU de consumo y ejecutarse incluso en CPU, permite desplegar el enrutador en el borde o en servidores modestos.
- Etiquetado asistido de datos: generar intenciones candidatas sobre mensajes no etiquetados para revisión humana posterior, validando siempre el JSON y la etiqueta contra el catálogo.
- Filtrado y monitorización de calidad: clasificar conversaciones históricas para construir métricas de distribución de intenciones y detectar cambios en la demanda de soporte.
- Prototipado rápido de enrutadores específicos de dominio: servir como plantilla reproducible (código de entrenamiento y benchmark publicados) para adaptar el mismo esquema a otros catálogos de intenciones.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre las 3.080 muestras oficiales de test de BANKING77 (precisión exacta de intención, JSON válido obligatorio):

| Condición | Correctos / 3.080 | Precisión exacta | JSON de intención válido |
|---|---:|---:|---:|
| Sin ajuste + lista de etiquetas | 0 | 0,00 % | 0,00 % |
| Sin ajuste + definiciones | 0 | 0,00 % | 0,00 % |
| Sin ajuste + definiciones + ocho ejemplos fijos | 264 | 8,57 % | 58,83 % |
| **LoRA SFT + definiciones** | **2.837** | **92,11 %** | **99,81 %** |
| LoRA SFT + lista de etiquetas | 2.832 | 91,95 % | 99,77 % |

La comparación frente al prompt few-shot sin ajuste arroja una mejora de +83,54 puntos porcentuales (intervalo de confianza bootstrap del 95 % emparejado: +82,21 a +84,90 pp). La comparación con prompt equivalente (sin ajuste frente a SFT con definiciones) pasa de 0,00 % a 92,11 %. El autor advierte que, dado que el modelo sin ajuste no devolvía objetos de intención válidos, la ganancia mide el enrutamiento de extremo a extremo y no el reconocimiento de intenciones aislado. En una L4 con batch 40, la plantilla de lista de etiquetas procesa 34,7 tickets/s frente a 14,6 tickets/s con definiciones; la latencia con batch 1 en caliente es similar.

## Requisitos de hardware

- VRAM estimada para inferencia: muy inferior a 1 GB en BF16 para el modelo fusionado de 135M parámetros; en FP32, en torno a 0,5-0,6 GB de pesos más el overhead de activaciones.
- GPU recomendadas: cualquier GPU moderna sirve; el benchmark se ejecutó en una NVIDIA L4. También es viable en A100, H100, RTX 4090, RTX 3090 y GPUs de gama media.
- Cabe holgadamente en GPU de consumo, incluidas RTX 3060, RTX 4060 y similares, e incluso puede ejecutarse en CPU para volúmenes moderados.
- Opciones de despliegue: Transformers + PEFT (flujo documentado por el autor), fusión del adaptador y exportación a otros runtimes; vLLM, llama.cpp, Ollama o TGI no están documentados en la información disponible.
- Throughput medido: 34,7 tickets/s con plantilla de lista de etiquetas y 14,6 tickets/s con definiciones en una L4 con batch 40; latencia similar con batch 1 en caliente.
- La fusión del adaptador debe hacerse en FP32 y convertir a BF16 en CUDA; en hardware sin soporte BF16 se mantiene FP32.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smollm2-135m-banking77-lora | 134,5M base + 9,77M adaptador | no disponible | Clasificación de 77 intenciones bancarias (JSON) | Apache 2.0 | Hugging Face (adaptador) |
| SmolLM2-135M-Instruct sin ajustar | 135M | no disponible | Generación de texto general | Apache 2.0 | Hugging Face |
| Clasificadores BERT-base sobre BANKING77 | ~110M | 512 tokens típicos | Clasificación de intenciones | según modelo | Hugging Face |

La comparación cuantitativa con clasificadores BERT sobre BANKING77 no está disponible en la información proporcionada. El dato más directo es la comparación interna del autor entre el modelo sin ajustar y el adaptador, que pasa de 0,00 % a 92,11 % de precisión exacta.

## Limitaciones y advertencias

- Solo inglés: no se ha evaluado ni se declara soporte para otros idiomas.
- Dominio restringido: únicamente las 77 intenciones de BANKING77; cualquier mensaje fuera de ese catálogo no tiene una etiqueta válida.
- No es un asistente: no responde a clientes, no accede a cuentas y no ejecuta acciones; usarlo como generador conversacional produciría resultados fuera de su propósito.
- Riesgo de salidas inválidas: aunque el 99,81 % de las salidas fueron JSON válido en test, el autor recomienda validar el JSON y la etiqueta contra el catálogo de intenciones antes de usarlo.
- Riesgo de alucinación de etiquetas: el modelo puede generar una intención plausible pero incorrecta; la validación contra `intents.json` es obligatoria en producción.
- Sesgos: no se documentan análisis de sesgo en la información disponible; al entrenarse con un corpus bancario en inglés, puede heredar sesgos del dataset y del modelo base.
- Restricciones de licencia: el adaptador es Apache 2.0, pero el dataset BANKING77 es CC BY 4.0 y exige atribución; conviene revisar también la licencia del modelo base.
- Dependencia de revisión: el adaptador está entrenado contra la revisión concreta `12fd25f` del modelo base; usar otra revisión puede degradar el rendimiento.
- Sin verificación independiente: las métricas del model-index están marcadas como no verificadas y proceden del propio autor.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/aayush0325/smollm2-135m-banking77-lora
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct/tree/12fd25f77366fa6b3b4b768ec3050bf629380bac
- Código de entrenamiento: https://github.com/aayush0325/sft-classification-llm-lora
- Informe del experimento: https://github.com/aayush0325/sft-classification-llm-lora/blob/main/RESULTS.md
- Benchmark a nivel de fila: https://github.com/aayush0325/sft-classification-llm-lora/tree/main/results/runs/main/report
- Catálogo de intenciones: https://huggingface.co/aayush0325/smollm2-135m-banking77-lora/blob/main/intents.json
- Dataset BANKING77: https://huggingface.co/datasets/PolyAI/banking77/tree/1846984189f2bc0ac51c6fc3a600fa9e1714e0c6
- Paper de BANKING77 (Casanueva et al.): https://arxiv.org/abs/2003.04807
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
