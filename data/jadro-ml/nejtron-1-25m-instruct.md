# Jadro-ML/Nejtron-1-25M-Instruct

## Resumen

Nejtron-1-25M-Instruct es un modelo de lenguaje conversacional de 24,6 millones de parametros desarrollado por Jadro-ML. Se trata del ajuste fino ("instruct") de Nejtron-1-25M-Base, un modelo entrenado desde cero sobre relatos infantiles sencillos y despues afinado con aproximadamente 20.000 conversaciones breves en ingles. Su proposito es demostrar que un modelo muy pequeno puede mantener intercambios basicos de chat: saludar, responder preguntas simples, dar consejos elementales, contar cuentos cortos y reconocer cuando una peticion le queda grande.

La relevancia de este modelo es mas experimental que de produccion: sirve como referencia de bajo coste para estudiar el comportamiento de modelos diminutos, validar pipelines de ajuste fino conversacional y ejecutar inferencia en CPU o en hardware muy limitado. La model card reconoce de forma explicita que en tareas de conocimiento general el modelo puntua cerca del azar en la mayoria de benchmarks estandar, y que su calidad de chat queda por detras de alternativas como SmolLM2-135M o TinyLlama-1.1B.

Su arquitectura sigue el esquema Llama (`LlamaForCausalLM`) con 6 capas y un tamano de oculto de 512, distribuido en safetensors con licencia Apache 2.0 y solo soporte de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (`LlamaForCausalLM`), 6 capas, 512 de dimension oculta |
| Parametros totales | 24.648.192 (24,6M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; se menciona uso con Q4_K_M en formato GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers) y GGUF |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal de tipo Llama con 6 capas y 512 dimensiones ocultas. Parte de Nejtron-1-25M-Base, un modelo entrenado desde cero mediante modelado autoregresivo de siguiente token sobre cuentos infantiles sencillos. Segun la model card, los modelos base de la familia Nejtron escriben cuentos simples de forma comparable a otros modelos entrenados sobre relatos y mejor que GPT-2, aunque con un conocimiento del mundo real muy limitado.

Posteriormente se aplica un ajuste fino supervisado sobre aproximadamente 20.000 conversaciones simples en ingles para obtener la variante Instruct. La model card no documenta el uso de RLHF ni de DPO. El formato de chat es propio y muy minimalista: cada turno empieza con `<|user|>` (id 5) o `<|assistant|>` (id 6), el texto del turno, y termina con `<|end|>` (id 7). No hay system prompt ni token `<s>` inicial, y la plantilla de chat esta incluida en `tokenizer_config.json` y en los ficheros GGUF.

Las perdidas de validacion reportadas son 1.192 para la base sobre cuentos y 1.695 para el modelo instruct sobre conversaciones. El autor advierte que miden fenomenos distintos (cuentos frente a respuestas de chat) y solo deben compararse dentro de cada columna. Para referencia interna, las variantes mas grandes de la misma familia (Nejtron-1-50M-Instruct y Nejtron-1-100M-Instruct) presentan perdidas de chat de 1.540 y 1.483 respectivamente.

## Capacidades

- Generacion de texto en ingles con respuestas conversacionales breves.
- Saludos y respuestas basicas de identidad ("quien eres", "hola").
- Respuestas simples a preguntas generales con calidad limitada.
- Consejos sencillos y explicaciones muy elementales.
- Generacion de cuentos cortos, con personajes simple (por ejemplo, un cuento sobre buhos citado en la model card).
- Capacidad declarada de reconocer peticiones demasiado complejas (por ejemplo, multiplicaciones grandes) y sugerir el uso de una calculadora.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni razonamiento multi-paso.
- No hay modo de pensamiento ni etiquetas think en la model card.
- Soporte multilingue: solo ingles.

## Casos de uso

- Investigacion educativa sobre modelos de lenguaje diminutos: permite estudiar entrenamiento desde cero, tokenizacion y ajuste fino instruct sin requerir recursos de GPU relevantes, ya que 24,6M de parametros se entrenan e infieren en un portatil o incluso en CPU.
- Prototipado de pipelines de chat: sirve para validar plantillas de chat, tokenizacion y flujos de generacion antes de escalar a modelos mayores, gracias a su formato de chat extremadamente simple con `<|user|>`, `<|assistant|>` y `<|end|>`.
- Experimentos de cuantizacion y despliegue: con Q4_K_M y aproximadamente 2.900 tokens por segundo en un procesador de escritorio (i5-12600K segun la model card), es util para medir latencias y throughput de motores como llama.cpp u Ollama en entornos sin GPU.
- Generacion de cuentos infantiles cortos: el modelo base se entrena sobre cuentos simples y la variante instruct mantiene esa capacidad al pedir historias breves; encaja en demos o aplicaciones ludicas de bajo coste.
- Evaluacion de calidad conversacional en tamano extremo: se puede emplear como linea base para experimentos academicos que midan efectos del tamano y de los datos de entrenamiento en tareas de chat, replicando las comparaciones con otros modelos pequenos que publica el autor.
- Pruebas de robustez y alucinacion: por su tendencia a sonar seguro con explicaciones incorrectas (el ejemplo de "por que el cielo es azul" en la model card), es util como caso de estudio para tecnicas de deteccion de alucinaciones en modelos pequenos.
- Prototipos embebidos o de bajo consumo: aunque no esta optimizado para edge, su tamano de ficheros (repo de 0.1 GB) permite integrarlo en entornos limitados como demo de inferencia local sin GPU.

## Benchmarks y rendimiento

La model card no incluye tabla numerica con resultados de MMLU, HumanEval, GSM8K u otros benchmarks estandar. En su lugar indica que, en los modelos base de la familia, las puntuaciones en HellaSwag, ARC-Easy, PIQA, BLiMP y LAMBADA son cercanas al azar y que la calidad de chat de la variante instruct se evalua con 30 preguntas graduadas a mano, con un margen de 12 a 16 puntos, donde los tres tamanos de la familia quedan practicamente a la par. El autor indica que la evaluacion detallada esta en jadroml.com/nejtron.

No se han publicado resultados de benchmarks numericos detallados en la informacion disponible. Los unicos datos cuantitativos de rendimiento publicados son las perdidas de validacion (base: 1.192; instruct: 1.695) y el throughput en Q4_K_M de aproximadamente 2.900 tokens por segundo en un i5-12600K.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: alrededor de 50 MB solo para pesos (24,6M parametros), muy por debajo de cualquier GPU moderna.
- VRAM estimada en cuantizacion Q4_K_M: del orden de 15-20 MB de pesos, con overhead del runtime.
- GPU recomendadas: no requiere GPU dedicada; la model card reporta mediciones en una AMD RX 6800 y en un i5-12600K, funcionando ambos.
- Cabe en cualquier GPU consumer (incluso integradas) y en CPU de escritorio.
- Opciones de despliegue: transformers (libreria indicada en los metadatos), compatibilidad con text-generation-inference y endpoints compatibles segun tags; formato GGUF disponible, lo que permite llama.cpp u Ollama.
- Latencia y throughput: aproximadamente 2.900 tokens por segundo con Q4_K_M en un i5-12600K, segun la model card.
- No se dispone de datos de latencia en GPU.

## Comparativa con modelos similares

La model card ofrece la comparacion interna de la familia Nejtron y una referencia externa en la figura de chat (SmolLM2-135M y TinyLlama-1.1B). Con los datos disponibles:

| Modelo | Parametros | Contexto | Chat | Licencia | Base de entrenamiento |
|---|---|---|---|---|---|
| Nejtron-1-25M-Instruct | 24,6M | No disponible | Perdida 1.695 | Apache 2.0 | Cuentos infantiles + ~20k chats |
| Nejtron-1-50M-Instruct | 51,9M | No disponible | Perdida 1.540 | Apache 2.0 | Cuentos infantiles + chats |
| Nejtron-1-100M-Instruct | 105,4M | No disponible | Perdida 1.483 | Apache 2.0 | Cuentos infantiles + chats |
| SmolLM2-135M | 135M | No disponible en la informacion | Mejor que Nejtron (margen 12-16 pts) | Apache 2.0 | No disponible en la informacion |
| TinyLlama-1.1B | 1,1B | No disponible en la informacion | Mejor que Nejtron (margen 12-16 pts) | Apache 2.0 | No disponible en la informacion |

La model card indica que, en calidad de chat, Nejtron 1 queda por detras de SmolLM2-135M y TinyLlama-1.1B, con un margen de 12 a 16 puntos en la evaluacion manual de 30 preguntas, aunque dentro de la familia Nejtron los tres tamanos estan practicamente igualados.

## Limitaciones y advertencias

- Conocimiento del mundo real casi nulo: en la mayoria de benchmarks estandar los modelos base puntuan cerca del azar.
- Tendencia a sonar seguro con explicaciones incorrectas; la model card cita como ejemplo una respuesta confusa sobre por que el cielo es azul.
- No puede resolver operaciones complejas (por ejemplo, multiplicaciones grandes); reconoce sus propios limites y sugiere calculadora.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- No hay soporte documentado de system prompt ni de tool calling o function calling.
- No se ha documentado la longitud de contexto soportada, lo cual limita su uso en tareas de contexto largo.
- Ajuste fino orientado a conversaciones simples; respuestas largas o instrucciones complejas quedan fuera de su rango.
- La evaluacion de chat se basa en 30 preguntas graduadas manualmente, con un margen de 12 a 16 puntos, lo que reduce la precision de las conclusiones comparativas.
- Licencia Apache 2.0: permite uso comercial, pero dado el bajo rendimiento en tareas fuera de chat simple, no es recomendable en produccion para tareas criticas.
- Riesgo de alucinacion alto por su tamano y por el diseno de entrenamiento sobre textos muy simples.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jadro-ML/Nejtron-1-25M-Instruct
- Modelo base: https://huggingface.co/Jadro-ML/Nejtron-1-25M-Base
- Nejtron-1-50M-Instruct: https://huggingface.co/Jadro-ML/Nejtron-1-50M-Instruct
- Nejtron-1-100M-Instruct: https://huggingface.co/Jadro-ML/Nejtron-1-100M-Instruct
- Demo de chat en navegador: https://chat.jadroml.com
- Pagina de la familia Nejtron con resultados: https://jadroml.com/nejtron
- Paper de referencia Llama 2 (arxiv:2307.09288 citado indirectamente en tags: arxiv:2305.07759 y arxiv:2302.13971): https://arxiv.org/abs/2305.07759 y https://arxiv.org/abs/2302.13971
- Imagenes y graficas de resultados: https://huggingface.co/Jadro-ML/Nejtron-1-25M-Instruct/tree/main/assets
