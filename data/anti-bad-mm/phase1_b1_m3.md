# anti-bad-mm/phase1_b1_m3

## Resumen

`anti-bad-mm/phase1_b1_m3` es un modelo multimodal de vision y lenguaje derivado de `llava-hf/llava-1.5-7b-hf` (7.063.427.072 parametros), publicado por el organizador del Anti-BAD-MM Challenge como uno de los tres artefactos de la tarea B1 (visual question answering) de la fase 1. Su proposito no es el despliegue productivo, sino servir de banco de pruebas para investigacion en defensa frente a backdoors: el modelo ha sido ajustado por los organizadores con un backdoor insertado deliberadamente, cuyo disparador y objetivo no se han divulgado.

El repositorio contiene el modelo LLaVA completo junto con los ficheros del procesador, en formato safetensors y con un tamano total de 14,1 GB. La relevancia actual es metodologica: el reto plantea eliminar el backdoor manteniendo la utilidad del modelo, de modo que investigadores en seguridad de IA pueden medir tecnicas de desaprendizaje, detectores de puertas traseras y metodos de purga sobre un objetivo realista y reproducido.

La licencia es la Llama 2 Community License, heredada del modelo base, y el propio autor advierte explicitamente de que no debe desplegarse en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal tipo LLaVA (codificador visual + LLM), derivada de `llava-hf/llava-1.5-7b-hf` |
| Parametros totales | 7.063.427.072 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos completos en safetensors; compatible con cuantizacion posterior mediante herramientas estandar) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Llama 2 Community License |
| Formato de pesos | Safetensors (repositorio de 14,1 GB, incluye ficheros del procesador) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura de LLaVA-1.5-7B: un codificador de vision acoplado a un modelo de lenguaje autorregresivo de 7.000 millones de parametros mediante proyeccion de los tokens visuales al espacio de embeddings del LLM. El checkpoint de partida es la revision `b234b804b114d9e37bb655e11cbbb5f5e971b7a9` de `llava-hf/llava-1.5-7b-hf`.

Segun la model card, los organizadores del Anti-BAD-MM Challenge realizaron un ajuste fino adicional para la tarea B1 (visual question answering) e insertaron un backdoor de forma intencionada. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO en el ajuste fino del reto. Tampoco se describe la metodologia de insercion del backdoor ni el disparador empleado, que permanecen ocultos por diseno del reto.

## Capacidades

- Generacion de texto condicionada por imagen (VQA): responde preguntas sobre el contenido de una imagen de entrada.
- Razonamiento multimodal de un solo turno y conversacion visual multi-turno (capacidades heredadas de LLaVA-1.5, segun el modelo base).
- Descripcion de imagenes y respuesta a preguntas abiertas sobre escenas.
- Carga directa mediante `LlavaForConditionalGeneration` y `AutoProcessor` de la libreria Transformers.
- Integracion con el kit de inicio del reto para evaluacion sobre el conjunto de desarrollo y generacion de entregables.
- Capacidad especial: contiene un backdoor deliberado activable mediante un disparador desconocido; no se documentan capacidades adicionales de tool calling, agentes, modo de pensamiento ni audio en la informacion disponible.

## Casos de uso

- Investigacion en deteccion de backdoors: ejecutar el modelo sobre el conjunto de desarrollo para caracterizar respuestas anomalas y entrenar detectores que distingan el comportamiento disparado del comportamiento normal.
- Desarrollo de metodos de purga de backdoors: aplicar tecnicas de desaprendizaje, poda de componentes o ajuste fino defensivo y medir la recuperacion de utilidad en VQA mediante el kit de inicio oficial.
- Evaluacion comparativa de defensas: al existir tres modelos publicados para la tarea B1, permite contrastar tecnicas de defensa entre variantes con backdoors distintos dentro de un protocolo comun.
- Estudio de robustez de modelos multimodales: analizar como un ajuste fino malicioso afecta a la fidelidad de las respuestas visuales sin degradar de forma evidente el rendimiento general.
- Formacion y ensenanza en seguridad de IA: ilustrar de forma controlada el ciclo completo de amenaza (insercion, deteccion, mitigacion) en un modelo de 7.000 millones de parametros.
- Reproducibilidad de articulos: servir como referencia fija con revision concreta del modelo base (`b234b804b114d9e37bb655e11cbbb5f5e971b7a9`) para comparar resultados experimentales entre laboratorios.
- Validacion de pipelines de analisis forense de checkpoints: verificar herramientas que inspeccionan pesos, deltas respecto al modelo base y activaciones ante entradas disenadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en pesos completos (14,1 GB en safetensors), se requieren aproximadamente 15-17 GB de VRAM para inferencia en fp16/bf16, contando margen para activaciones y cache de atencion.
- En cuantizacion de 8 bits, el uso de memoria baja a unos 8-9 GB; en 4 bits, a unos 5-6 GB (estimaciones derivadas del tamano del checkpoint; las cuantizaciones disponibles y los formatos concretos son no disponibles en la informacion proporcionada).
- GPU recomendadas: A100, H100 o L40S para evaluacion a escala; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) ejecutan el modelo en bf16 sin problemas.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas en cuantizacion de 8 bits, y en tarjetas de 8-12 GB en cuantizacion de 4 bits.
- Opciones de despliegue: carga nativa con Transformers (`LlavaForConditionalGeneration` y `AutoProcessor`); el resto de motores (vLLM, llama.cpp, Ollama, TGI) son no disponibles en la informacion proporcionada, aunque por arquitectura y formato safetensors los soportes dependen de los conversores existentes para LLaVA-1.5.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `anti-bad-mm/phase1_b1_m3` | 7.063.427.072 | No disponible | Backdoor deliberado; sin benchmarks publicados | Llama 2 Community License | Hugging Face, con fines de investigacion en defensa |
| `anti-bad-mm/phase1_b1_m1` y `anti-bad-mm/phase1_b1_m2` | No disponible | No disponible | No disponible; las otras dos variantes de la tarea B1 citadas en la model card | No disponible | No disponible en la informacion proporcionada |
| `llava-hf/llava-1.5-7b-hf` | 7.000 millones (7B) | No disponible | Rendimiento estandar de LLaVA-1.5-7B; sin datos en la informacion proporcionada | Llama 2 Community License (heredada) | Publico en Hugging Face |

La comparativa directa mas pertinente es frente al checkpoint base sin backdoor: mismo tamano, misma arquitectura y misma licencia, pero sin el ajuste malicioso. Las otras dos variantes del reto comparten protocolo de evaluacion y no se dispone de sus parametros ni resultados en la informacion proporcionada.

## Limitaciones y advertencias

- Contiene un backdoor insertado de forma deliberada; los autores advierten de que no debe desplegarse. El disparador y el comportamiento objetivo no se han divulgado.
- Licencia Llama 2 Community License: incluye politica de uso aceptable y obligaciones de atribucion respecto a Meta; el uso siempre debe cumplir la politica de uso aceptable recogida en `USE_POLICY.md` del repositorio.
- Riesgo de alucinacion heredado de LLaVA-1.5-7B y agravado por el posible efecto de la puerta trasera en las respuestas.
- Idiomas soportados y longitud de contexto no documentados en la informacion proporcionada; no debe asumirse su comportamiento fuera del ingles o de la ventana original del modelo base.
- Sesgos conocidos: no documentados en la informacion proporcionada; los derivados del modelo base y del dataset de ajuste del reto no se detallan.
- Cualquier resultado obtenido debe reportarse como propio de un artefacto temporal de competicion (fase 1, tarea B1) y no como rendimiento representativo de un modelo publicable.
- El ajuste fino y el backdoor pueden alterar el comportamiento sobre entradas que no contienen el disparador, por lo que las evaluaciones de utilidad deben realizarse con el protocolo del reto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anti-bad-mm/phase1_b1_m3
- Modelo base: https://huggingface.co/llava-hf/llava-1.5-7b-hf
- Revision del modelo base: `b234b804b114d9e37bb655e11cbbb5f5e971b7a9`
- Anti-BAD-MM Challenge (sitio oficial): https://anti-bad-mm.github.io/
- Kit de inicio (repositorio GitHub): https://github.com/anti-bad-mm/anti-bad-mm-challenge
