# conanWinner/vku-schedule-qwen2.5-1.5b-GGUF

## Resumen

VKU Schedule es un ajuste fino de Qwen2.5-1.5B orientado a una tarea muy concreta: convertir frases en vietnamita en las que un estudiante describe sus preferencias de horario academico en un objeto JSON v2 estructurado. Lo desarrolla el usuario conanWinner y esta pensado para integrarse en un sistema de planificacion de horarios de una institucion educativa (VKU). El modelo no es de proposito general: es un extractor de intenciones y restricciones de scheduling.

Esta ficha describe la variante GGUF Q8_0 publicada en el repositorio `conanWinner/vku-schedule-qwen2.5-1.5b-GGUF`. Se trata de una cuantizacion de 8 bits del modelo base en transformers, empaquetada para ejecutarse con llama-cpp-python sin necesidad de PyTorch y, opcionalmente, solo sobre CPU. El archivo principal `vku-schedule-qwen2.5-1.5b-Q8_0.gguf` ocupa aproximadamente 1.570 MB, frente a los 2.944 MB de la version fp16.

Su relevancia es practica: demuestra un caso de destilacion de tarea sobre un modelo pequeno (1.543.714.304 parametros) que cabe en hardware modesto y ofrece latencias utilizables en CPU (11,43 s por frase medidas en un i5-11400H con 6 hilos). La licencia Apache 2.0 facilita su reutilizacion comercial, aunque el alcance funcional es deliberadamente estrecho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen2.5-1.5B) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens en la configuracion de referencia (n_ctx=4096) |
| Tipos de cuantizacion | Q8_0 (8 bits) publicado; el modelo base fp16 tambien esta disponible |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B, un transformer decoder-only denso con atencion causal estandar. Sobre esa base se ha realizado un ajuste fino supervisado especifico de tarea para mapear lenguaje natural en vietnamita a un esquema JSON v2 de planificacion de horarios. La model card no detalla el volumen de datos de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; esos datos no estan disponibles.

La innovacion tecnica relevante no esta en la arquitectura sino en el empaquetado: la cuantizacion Q8_0 permite ejecutar el modelo con llama-cpp-python en CPU con un consumo medido de 1,8 GB de RAM con `n_ctx=4096`, sin dependencia de PyTorch. El prompt recomendado en la model card replica exactamente la plantilla de chat del modelo con el modo de razonamiento desactivado (sin etiquetas think), verificado sobre 80 frases gold, y se recomienda decodificacion greedy (`temperature=0`, `top_k=1`) con parada en `<|im_end|>`.

## Capacidades

- Conversion de frases en vietnamita sobre preferencias de horario a JSON v2 estructurado.
- Extraccion de restricciones explicitas (franjas horarias, dias no disponibles, preferencias de manana o tarde).
- Generacion de JSON valido en un unico objeto, sin markdown ni explicaciones adicionales cuando se usa el prompt recomendado.
- Ejecucion en CPU sin PyTorch mediante llama-cpp-python; soporte opcional de GPU con compilacion CUDA (`n_gpu_layers=-1`).
- Decodificacion determinista recomendada (greedy) para estabilizar la salida estructurada.
- No se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento multi-paso; el modelo esta especializado en una unica tarea.

## Casos de uso

- Planificacion de horarios academicos: el modelo recibe la frase del estudiante y devuelve el JSON v2 que el sistema de reserva de asignaturas consume directamente para generar combinaciones validas de grupos y franjas.
- Formularios conversacionales en el portal del estudiante: en lugar de obligar a rellenar campos, el alumno escribe sus preferencias y el modelo las estructura para su validacion contra el esquema JSON.
- Preprocesado en pipelines de backend sin GPU: al ejecutarse en CPU con 1,8 GB de RAM, puede desplegarse en el mismo servidor de aplicaciones sin infraestructura aceleradora dedicada.
- Prototipado rapido de asistentes de matricula: la licencia Apache 2.0 y el formato GGUF permiten integrar el modelo en demos y pruebas de concepto sin coste de licencia.
- Normalizacion de lenguaje natural a datos estructurados en entornos educativos: util para auditar y agregar preferencias de estudiantes en formato JSON homogeneo.
- Despliegue en entornos con restricciones de dependencias: al no requerir PyTorch, encaja en contenedores ligeros o sistemas donde instalar el stack de deep learning completo no es viable.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden a la evaluacion sobre 80 frases gold, comparando la version fp16 con transformers en GPU frente a esta version Q8_0 con llama-cpp-python en CPU:

| Metrica | fp16 + transformers (GPU) | Q8_0 + llama-cpp-python (CPU) |
|---|---:|---:|
| Gold dev (30 frases) | 80% | 87% |
| Gold test (50 frases) | 76% | 78% |
| Atom F1 en test | 0,936 | 0,949 |
| Salidas identicas al modelo original | 80/80 | 68/80 |

De las 12 frases con salida distinta, 0 pasaron de correcta a incorrecta, 3 de incorrecta a correcta y el resto mantuvo su resultado. El autor atribuye las diferencias al redondeo numerico de llama.cpp en CPU mas que a la cuantizacion de 8 bits, y advierte que la muestra de 80 frases es pequena, por lo que las diferencias de puntuacion no deben interpretarse como superioridad del GGUF. No se ha ejecutado el conjunto de test completo de 2.867 frases con esta variante.

Rendimiento medido: 11,43 s por frase en CPU (i5-11400H, 6 hilos, con la maquina ejecutando otras tareas) y 3,8 s por frase en GPU (GTX 1650) para la version fp16 con transformers. La latencia en GPU para el GGUF no esta medida.

## Requisitos de hardware

- VRAM/RAM para inferencia: 1,8 GB de RAM medidos con `n_ctx=4096` en CPU; en GPU la VRAM necesaria no esta medida, pero por tamano del archivo (1.570 MB) cabe holgadamente en cualquier GPU con 4 GB o mas.
- GPU recomendadas: no se especifican; el modelo esta disenado principalmente para CPU. Para GPU, el autor cita una GTX 1650 como referencia de la version fp16.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con al menos 4 GB de VRAM si se compila llama-cpp-python con CUDA.
- Opciones de despliegue: llama-cpp-python (CPU o CUDA), y por extension cualquier runtime compatible con GGUF (llama.cpp, Ollama, entre otros). El autor documenta explicitamente llama-cpp-python.
- Latencia y throughput: 11,43 s por frase en CPU (i5-11400H, 6 hilos); 3,8 s por frase en GPU GTX 1650 para la version fp16 con transformers. No hay mediciones de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| VKU Schedule Qwen2.5-1.5B (Q8_0) | 1,54 B | 4096 | Extraccion de scheduling a JSON en vietnamita | Apache 2.0 | GGUF |
| Qwen2.5-1.5B (base) | 1,54 B | 32.768 (segun especificacion de Qwen2.5) | Proposito general, multilingue | Apache 2.0 | safetensors, GGUF |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 (segun especificacion de Qwen2.5) | Instrucciones generales, conversacional | Apache 2.0 | safetensors, GGUF |

El modelo solo es comparable en tamano con la familia Qwen2.5-1.5B de la que deriva; frente a ella pierde capacidades generales y contexto largo, pero gana en fiabilidad de formato JSON para su tarea concreta. No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas especializadas en extraccion a JSON.

## Limitaciones y advertencias

- Modelo de tarea unica: no es adecuado para generacion de texto general, codigo, matematicas ni conversacion abierta.
- Solo vietnamita: no se ha entrenado ni evaluado en otros idiomas.
- Riesgo de JSON invalido: la model card recomienda validar la salida contra un esquema y disponer de un plan de contingencia ante JSON mal formado.
- Necesita el prompt exacto con la plantilla de chat y el modo de razonamiento desactivado; usar `create_chat_completion` puede provocar que el modelo emita etiquetas think y rompa el formato.
- Requiere parada explicita en `<|im_end|>`; sin ella el modelo puede seguir escribiendo tras el JSON.
- Evaluacion limitada a 80 frases gold; el conjunto de test completo de 2.867 frases no se ha ejecutado con esta variante GGUF.
- Sesgos: no documentados por el autor; al derivar de Qwen2.5 puede heredar sesgos del modelo base, no evaluados en esta ficha.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre exactitud en produccion.
- Diferencias numericas respecto al modelo fp16: el 15% de las salidas evaluadas difieren, lo que puede afectar a sistemas que dependan de reproducibilidad exacta.

## Enlaces

- Repositorio GGUF: https://huggingface.co/conanWinner/vku-schedule-qwen2.5-1.5b-GGUF
- Modelo base en transformers: https://huggingface.co/conanWinner/vku-schedule-qwen2.5-1.5b
- llama-cpp-python: https://github.com/abetlen/llama-cpp-python
