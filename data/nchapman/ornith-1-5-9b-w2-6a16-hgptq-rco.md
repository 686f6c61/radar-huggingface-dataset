# nchapman/Ornith-1.5-9B-W2.6A16-HGPTQ-RCO

## Resumen

Ornith-1.5-9B-W2.6A16-HGPTQ-RCO es una cuantizacion mixta de 2 y 4 bits del modelo denso multimodal Ornith-1.5-9B, desarrollado originalmente por Ornith AI sobre la arquitectura hibrida de la familia Qwen (tag `qwen3_5`). La version cuantizada la publica el usuario nchapman, autor tambien de la herramienta de inferencia warp34, y su objetivo es comprimir un modelo de 8.514.350.832 parametros (8,5 mil millones) hasta unos 5,55 GiB en disco, frente a los 18,0 GiB que ocupa en BF16, lo que supone una reduccion de 3,2 veces.

El interes practico de esta ficha esta en que consigue meter el modelo completo, incluyendo la torre de vision y la cabeza de borrador especulativo (Native MTP), en una sola GPU de 8 GB de la gama RTX 30/40. Para ello aplica cuantizacion GPTQ con rotacion de Hadamard y un esquema mixto que mantiene el 36,75 % de los pesos mas sensibles del backbone, mas la vision y el MTP, en 4 bits con cabeza de salida en 8 bits, mientras que el resto se comprime a 2 bits simetricos.

Se distribuye con licencia MIT y formato `compressed-tensors` compatible con vLLM 0.34 o superior. Es una opcion relevante para quien quiera evaluar modelos multimodales con decodificacion especulativa en hardware de consumo, aunque conviene tener presente que se trata de una cuantizacion agresiva por debajo de 3 bits y que la model card no aporta datos de benchmarks de calidad del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido de la familia Qwen (tag `qwen3_5`), con torre de vision y cabeza de borrador especulativo (Native MTP); multimodal image-text-to-text |
| Parametros totales | 8.514.350.832 (8,5 mil millones) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ mixta: 2 bits simetricos para la mayor parte del backbone; 4 bits para el 36,75 % de pesos sensibles, vision y Native MTP; 8 bits para la cabeza de salida. Formatos exclusivos de 2/4/8 bits (W2.6A16, W4A16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors con `compressed-tensors` (repo de 11,9 GB; pesos cuantizados de 5,55 GiB en disco) |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-9B es un transformer denso de unos 8,5 mil millones de parametros construido sobre la arquitectura hibrida de Qwen, segun indica el tag `qwen3_5` y la propia model card. Incorpora tres componentes diferenciados: el backbone de lenguaje, una torre de vision que lo habilita como modelo image-text-to-text y una cabeza de borrador especulativo denominada Native MTP, que permite decodificacion especulativa integrada para acelerar la generacion. La model card describe el modelo base como un "self-improvement model" ligero de Ornith AI, aunque no detalla el pipeline de entrenamiento, el volumen de tokens ni si hubo fases de RLHF o DPO.

La cuantizacion la realiza nchapman con GPTQ y rotacion de Hadamard (HGPTQ) mediante la herramienta `warp34-quant-lab`. El esquema es mixto: se selecciona el 36,75 % de los pesos del backbone considerados mas sensibles y se mantienen en 4 bits, junto con la torre de vision y el MTP, mientras que el resto del backbone se comprime a 2 bits simetricos; la cabeza de salida se conserva en 8 bits. Segun el autor, esta configuracion preserva el 98,0 % de concordancia top-1 en vision aislada (97,0 % en la prueba de guarda de UI/OCR) y el 94,6 % de concordancia del borrador MTP aislado. Los formatos se restringen a 2, 4 y 8 bits para que el despliegue en GPU no requiera flags adicionales.

## Capacidades

- Generacion de texto y conversacion multi-turno, con pipeline declarado `image-text-to-text`.
- Comprension de imagenes: la torre de vision se conserva en 4 bits, con una concordancia top-1 del 98,0 % respecto al modelo sin cuantizar en evaluacion aislada.
- Lectura de documentos e interfaces: la prueba de guarda de UI/OCR mantiene un 97,0 % de concordancia.
- Razonamiento y codigo: capacidades heredadas del modelo base, si bien la model card no las detalla ni aporta evaluaciones.
- Decodificacion especulativa integrada mediante la cabeza Native MTP, con un 94,6 % de concordancia del borrador aislado.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento explicito (thinking): no confirmado en la informacion disponible.

## Casos de uso

- Prototipado multimodal en GPU de consumo: un desarrollador con una RTX 3060, 3070 o 4060 de 8 GB puede levantar el modelo completo, vision incluida, con `warp34 serve` y evaluar respuestas sobre imagenes sin alquilar hardware en la nube.
- Procesamiento local de capturas de pantalla e interfaces: gracias a la conservacion del 97,0 % de concordancia en la guarda de UI/OCR, sirve para extraer texto y describir elementos de interfaz en herramientas de automatizacion o testing de accesibilidad.
- Asistente de escritorio con privacidad de datos: al caber en una unica GPU de 8 GB, permite desplegar un chatbot multimodal en una estacion de trabajo sin enviar imagenes ni texto a servicios externos.
- Generacion asistida con baja latencia: la cabeza Native MTP habilita decodificacion especulativa dentro del propio modelo, lo que reduce el coste por token en entornos interactivos donde la latencia importa mas que la calidad maxima.
- Evaluacion comparativa de cuantizaciones: junto con la variante W4A16 del mismo autor (6,67 GiB), permite medir en un mismo equipo el compromiso entre huella de memoria y calidad para decidir que version desplegar.
- Educacion e investigacion: util para estudiar el efecto de la cuantizacion sub-3-bit en un modelo multimodal con rotacion de Hadamard, replicando los experimentos del repositorio `warp34-quant-lab` en hardware asequible.
- Backend de inferencia en produccion pequena: vLLM 0.34 o superior reconoce el formato `compressed-tensors`, de modo que puede servirse como API compatible con OpenAI en un nodo con GPU de 8 a 12 GB.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de la cuantizacion respecto al modelo base, no resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros).

| Metrica | Resultado |
|---|---|
| Concordancia top-1 en vision aislada | 98,0 % |
| Concordancia en guarda UI/OCR | 97,0 % |
| Concordancia del borrador MTP aislado | 94,6 % |
| Reduccion de tamano frente a BF16 | 3,2x (5,55 GiB frente a 18,0 GiB) |
| Porcentaje de backbone en 4 bits | 36,75 % |

No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo cabe en una GPU de 8 GB, con espacio para cache KV, entradas de vision y decodificacion especulativa, segun el autor. Los pesos ocupan 5,55 GiB en disco.
- GPU recomendadas: RTX 30/40-series de 8 GB (por ejemplo, RTX 3060 Ti, 3070, 4060 Ti) con la herramienta warp34. Para vLLM se recomienda una GPU con al menos 8 GB; con 12 GB o mas es preferible la variante W4A16 (6,67 GiB).
- GPU de centro de datos: A100, H100 y similares pueden ejecutar el modelo, pero su capacidad queda muy desaprovechada; tiene sentido solo para servir muchas instancias concurrentes.
- Cabe en GPU de consumo: si, en modelos de 8 GB o mas.
- Opciones de despliegue: warp34 (`warp34 serve`) y vLLM 0.34 o superior con `--trust-remote-code`. No se menciona soporte de llama.cpp, Ollama ni TGI, y el formato `compressed-tensors` no es compatible con GGUF.
- Latencia y throughput: no disponibles. La decodificacion especulativa con Native MTP deberia reducir la latencia por token frente a generacion autoregresiva pura, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Tamano en disco | Licencia | Notas |
|---|---|---|---|---|---|---|
| Ornith-1.5-9B-W2.6A16-HGPTQ-RCO (este) | 8,5 mil millones | no disponible | 2/4/8 bits mixta | 5,55 GiB | MIT | Vision y MTP preservados; orientado a GPU de 8 GB |
| Ornith-1.5-9B-W4A16-HGPTQ | 8,5 mil millones | no disponible | 4 bits | 6,67 GiB | MIT | Misma familia, calidad completa en 4 bits; requiere 12 GB o mas |
| ornith-ai/Ornith-1.5-9B (base) | 8,5 mil millones | no disponible | BF16 | 18,0 GiB | MIT | Referencia sin cuantizar; necesita GPU de 24 GB o mas |

No se dispone de datos de rendimiento en benchmarks para establecer una comparacion cuantitativa con modelos de otras familias.

## Limitaciones y advertencias

- Cuantizacion sub-3-bit agresiva: la mayor parte del backbone opera a 2 bits, lo que puede degradar el razonamiento complejo, las matematicas y la generacion de codigo aunque la vision y el MTP se conserven bien. Las cifras de concordancia publicadas son aisladas y no equivalen a una evaluacion de calidad global.
- Sesgos: no documentados en la informacion disponible; al heredarse del modelo base, pueden persistir los sesgos de su dataset de entrenamiento.
- Alucinacion: riesgo no cuantificado. La compresion a 2 bits puede aumentar la probabilidad de respuestas plausibles pero incorrectas, especialmente en tareas de conocimiento factual.
- Contexto e idiomas: la longitud de contexto y los idiomas soportados no se especifican, por lo que no deben asumirse ventanas largas ni cobertura multilingue sin verificacion empirica.
- Dependencia de herramientas concretas: el autor la optimiza para warp34 y vLLM 0.34 o superior; otros runners pueden no interpretar correctamente el esquema mixto de `compressed-tensors`.
- Requiere `--trust-remote-code` en vLLM, lo que implica ejecutar codigo del repositorio; conviene revisarlo antes de desplegar en produccion.
- Licencia MIT: permite uso comercial y modificacion, pero el aviso de copyright debe conservarse. Verificar la licencia del modelo base enlazada en la model card.
- Madurez: el repositorio tiene 112 descargas y ningun "like", y la ficha se creo en noviembre de 2026; es un artefacto reciente con poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nchapman/Ornith-1.5-9B-W2.6A16-HGPTQ-RCO
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Licencia del modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B/blob/main/LICENSE
- Variante W4A16 del mismo autor: https://huggingface.co/nchapman/Ornith-1.5-9B-W4A16-HGPTQ
- Herramienta de inferencia warp34: https://github.com/nchapman/warp34
- Laboratorio de cuantizacion warp34-quant-lab: https://github.com/nchapman/warp34-quant-lab
- Informe tecnico de la cuantizacion: TECHNICAL.md dentro del repositorio del modelo
