# Anshmaan29/Kisko-local-control

## Resumen

Kisko-local-control es un adaptador LoRA de PEFT entrenado por el usuario Anshmaan29 sobre el modelo base Qwen/Qwen3.5-0.8B. Su proposito es clasificar conversaciones cortas de reparto escritas en hindi romanizado e ingles en una de tres categorias: asignar el mensaje a uno de dos destinatarios posibles, indicar que se espere, o solicitar aclaracion. Se trata de una tarea de enrutamiento y control conversacional muy acotada, no de un modelo de proposito general.

El adaptador se entreno localmente con PEFT sobre filas ficticias de entrenamiento del proyecto Kisko, y el autor indica que se usaron Adaption Blueprint y Visualize para inspeccionar el dataset, mientras que AutoScientist no genero estos pesos. En una evaluacion de 80 pares de contraste reservados, el Qwen base acerto ambos mensajes en 11 pares, el adaptador en 46 y el modelo fusionado recargado en 47, lo que muestra una mejora sustancial pero lejos de la perfeccion.

El modelo es relevante como ejemplo de adaptacion ligera de un modelo pequeno (0.8B) a una tarea de control local con datos sinteticos y evaluacion pareada reproducible, con codigo, predicciones y limitaciones publicadas en el repositorio del proyecto. Su licencia Apache 2.0 y su tamano reducido lo hacen facil de desplegar en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-0.8B |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 0.8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Hindi romanizado (hi) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de PEFT acoplado a Qwen/Qwen3.5-0.8B, un transformer de 0.8B de parametros. El autor indica que el entrenamiento se realizo localmente con PEFT sobre filas ficticias de entrenamiento del proyecto Kisko, y que se emplearon Adaption Blueprint y Visualize para inspeccionar el dataset. No se especifican hiperparametros de LoRA (rango, alpha, modulos objetivo), numero de pasos, tokens de entrenamiento ni si hubo etapas de RLHF o DPO. Tampoco se detalla la composicion exacta del dataset mas alla de que son conversaciones cortas de reparto en hindi romanizado e ingles con etiquetas de destinatario, espera o aclaracion.

La innovacion principal no es arquitectonica sino metodologica: la evaluacion se realiza sobre 80 pares de contraste reservados, comparando el modelo base, el adaptador y el modelo fusionado recargado. Los resultados (11, 46 y 47 pares correctos respectivamente) indican que el adaptador captura la tarea de clasificacion, aunque el rendimiento absoluto sigue siendo limitado. El autor recomienda cargar el adaptador con el modelo base en la revision 2fc06364715b967f1860aea9cf38778875588b17 mediante PEFT.

## Capacidades

- Clasificacion de mensajes cortos de conversaciones de reparto en hindi romanizado e ingles en tres categorias: destinatario 1, destinatario 2, espera o aclaracion.
- Enrutamiento de mensajes a uno de dos destinatarios posibles dentro de un flujo conversacional acotado.
- Deteccion de mensajes ambiguos que requieren aclaracion o de casos en los que conviene esperar.
- Procesamiento multilingue limitado a hindi romanizado e ingles.
- No se documentan capacidades de generacion abierta, codigo, matematicas, vision, tool calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Enrutamiento de mensajes en un chat de reparto local: el adaptador clasifica cada mensaje entrante como dirigido al repartidor A, al repartidor B, como espera o como solicitud de aclaracion, permitiendo automatizar la asignacion en conversaciones de baja complejidad.
- Triaje de conversaciones ambiguas: cuando el mensaje no encaja claramente en un destinatario, el modelo emite la etiqueta de aclaracion para que un operador humano intervenga, reduciendo asignaciones erroneas.
- Filtrado previo en pipelines de atencion al cliente: el adaptador actua como primera capa de clasificacion sobre mensajes cortos en hindi romanizado e ingles antes de pasarlos a un modelo mayor o a un operador.
- Prototipado de asistentes conversacionales locales: al ser un LoRA de 0.8B, permite experimentar con tecnicas de adaptacion ligera y evaluacion pareada en maquinas sin GPU de gran capacidad.
- Investigacion sobre datos sinteticos y evaluacion pareada: el repositorio del proyecto publica codigo, predicciones y limitaciones, lo que lo convierte en un caso reproducible para estudiar como un adaptador pequeno mejora una tarea de control concreta.
- Clasificacion de mensajes en entornos con restricciones de privacidad: al ejecutarse localmente sobre un modelo de 0.8B, puede desplegarse en dispositivos o servidores modestos sin enviar conversaciones a servicios externos.

## Benchmarks y rendimiento

| Evaluacion | Qwen base | Adaptador LoRA | Modelo fusionado recargado |
|---|---|---|---|
| Pares de contraste correctos (de 80) | 11 | 46 | 47 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica reportada es la evaluacion pareada sobre 80 pares de contraste reservados descrita en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre un modelo base de 0.8B, la huella es reducida y cabe en GPUs de consumo, aunque no se publican cifras concretas.
- GPU recomendadas: no disponible; por el tamano del modelo base, es viable en GPUs de consumo como RTX 3060, RTX 4060 o superiores, y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en consumer GPU: si, previsiblemente en cualquier GPU con al menos unos pocos GB de VRAM, aunque el autor no especifica requisitos.
- Opciones de despliegue: carga mediante PEFT con el modelo base en la revision 2fc06364715b967f1860aea9cf38778875588b17; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kisko-local-control (LoRA sobre Qwen3.5-0.8B) | 0.8B base + adaptador | No disponible | 46/80 pares correctos (adaptador) | Apache 2.0 | Hugging Face (20 descargas) |
| Qwen/Qwen3.5-0.8B (base) | 0.8B | No disponible | 11/80 pares correctos | No disponible en la informacion | Hugging Face |
| Alternativas de clasificacion de texto en hindi romanizado | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables especificos para esta tarea de clasificacion de conversaciones de reparto en hindi romanizado e ingles.

## Limitaciones y advertencias

- El modelo no verifica identidad ni autoriza entregas; el autor lo indica explicitamente en la model card.
- Los ejemplos de entrenamiento son ficticios, por lo que el comportamiento sobre conversaciones reales no esta validado.
- El rendimiento absoluto es limitado: el adaptador acierta 46 de 80 pares de contraste, y el modelo fusionado 47 de 80, lo que deja un margen de error considerable.
- No se documentan sesgos conocidos, pero al entrenarse sobre datos sinteticos y en un dominio muy acotado, es probable que generalice mal fuera de ese dominio.
- El alcance linguistico se limita a hindi romanizado e ingles; no se garantiza soporte para hindi en devanagari ni para otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-0.8B tiene su propia licencia que debe verificarse por separado.
- No se especifican hiperparametros de entrenamiento, composicion del dataset ni proceso de evaluacion mas alla de los 80 pares de contraste, lo que dificulta reproducir el entrenamiento.
- El repositorio tiene 0.0 GB y 20 descargas, lo que sugiere un proyecto experimental sin validacion en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Anshmaan29/Kisko-local-control
- Repositorio del proyecto: https://github.com/Anshmaan29/adaptionLabs
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
