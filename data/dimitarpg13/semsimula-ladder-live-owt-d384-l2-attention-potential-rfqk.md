# dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk

## Resumen
`semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk` es un modelo de lenguaje de investigacion de 77,4M de parametros desarrollado por dimitarpg13 dentro del proyecto semsimula. Se trata de un modelo no-transformer basado en el mecanismo Fock-PARFLM con un campo de intercambio conservativo ("conservative exchange field") endurecido mediante normalizacion QK en el enrutado, con atencion conservativa y sin bloque de atencion clasico. Pertenece a la tercera generacion ("Gen 3") del estudio escalonado (ladder study) del autor, donde todos los caminos de gradiente aplicables estan activos.

El modelo se entrena sobre OpenWebText con un presupuesto fijo de 532.480.000 tokens (32.500 pasos x 32 de batch x 512 de contexto), identico al resto de brazos del ladder study, con el fin de hacer comparaciones controladas de mecanismos. Su relevancia radica en que sirve como punto de datos en una ablacion pre-registrada sobre campos de intercambio conservativos y mecanismos tipo atencion en arquitecturas fisicamente informadas (mecanica lagrangiana, modelo basado en energia).

La innovacion concreta de esta variante frente a la version sin endurecer es el enrutado QK-normalizado: las queries y keys se normalizan L2, de modo que cada score es un coseno multiplicado por una escala por cabeza sigma = min(exp lambda, 100) inicializada en 1/0,07 (ocho parametros nuevos, uno por cabeza), ademas de un clip de gradiente propio del campo de 0,3. El modelo obtiene una perplejidad de validacion de 52,90 en el bloque 512.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No-transformer; Fock-PARFLM con campo de intercambio conservativo (atencion conservativa, QK-normalizada), modelo basado en energia con potencial escalar |
| Parametros totales | 77,4M |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 512 (bloque de entrenamiento y evaluacion) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | No disponible en la informacion proporcionada (repositorio de 0,6 GB, libreria pytorch) |

## Arquitectura y entrenamiento
El modelo es una variante "ladder live" de generacion 3: todas las rutas de gradiente aplicables estan activas. Se apoya en el mecanismo Fock-PARFLM, con registros virtuales ("virtual registers"), canal inverso ("reverse channel") y un campo de intercambio conservativo con atencion conservativa. No emplea un bloque de atencion al estilo transformer; el enrutado del campo de intercambio usa similitudes coseno multiplicadas por una escala logaritmica aprendida y limitada por cabeza (sigma = min(exp lambda, 100), inicializada en 1/0,07). Respecto a la version sin endurecer (`...l2-attention-potential`), se anaden ocho parametros (uno por cabeza) y un clip de gradiente especifico del campo de 0,3. Ambos interruptores estan desactivados por defecto y, cuando estan apagados, son bit-identicos al codigo comprometido (logits, perdida y todos los gradientes).

El entrenamiento se realiza sobre OpenWebText con un presupuesto de 532.480.000 tokens (32.500 pasos x 32 x 512), el mismo corpus, tokenizador y lotes de validacion que el resto de modelos del ladder estudio. No se menciona RLHF ni DPO. El autor reporta un regimen de entrenamiento sano: 0 watchdog, 0 picos, 1,4% de clip-hit (9 de 650 pasos registrados, norma maxima 1,08, entre los pasos 19.700 y 26.000); la norma global de gradiente subio de 0,44 a 0,87 en la fase de learning rate constante y bajo a 0,71 en la decaida; una sesion de Colab, ejecucion desde cero, 1,67 s/paso. El monitor de fuga de causalidad SCAF dio CLEAN en las siete auditorias (5k a 30k, 32,5k), con perturbacion futura exactamente 0 y leak tax <= 1,9e-4 nats; en la auditoria del paso 32.500 la perplejidad honesta y estandar se imprimio como nan, aunque el test de perturbacion futura leyo exactamente 0. Una comprobacion independiente sobre los pesos finales dio perturbacion futura exactamente 0 en cinco puntos de corte, independencia de batch exactamente 0 y leak tax de prefijo de -1,4e-4 nats.

## Capacidades
- Generacion de texto autoregresiva en ingles (pipeline `text-generation`).
- Modelo de investigacion para ablaciones de mecanismos: comparacion controlada de campos de intercambio, registros virtuales y enrutado QK-normalizado con presupuesto de tokens fijo.
- Razonamiento sobre mecanica lagrangiana y modelos basados en energia a nivel arquitectonico (no como capacidad de chat).
- No se documentan soporte de tool calling, function calling, agentes, vision, audio ni modo de pensamiento ("thinking").
- Multilingue: no; solo ingles.
- Contexto operativo limitado a 512 tokens de bloque.

## Casos de uso
- Investigacion academica sobre arquitecturas no-transformer: el modelo sirve como brazo experimental para medir el efecto de normalizar QK en un campo de intercambio conservativo frente a la version sin endurecer, con el mismo presupuesto de tokens.
- Ablaciones pre-registradas de campos conservativos: permite comparar perplejidad en OpenWebText (52,90 frente a 54,21 de la version sin endurecer y 53,12 del modelo sin campo), aislando el impacto de cada interruptor.
- Estudio de sustitucion entre mecanismos: la comparativa del autor muestra que, sin los registros virtuales, el campo endurecido vale mucho mas (54,27 frente a 57,76 de la variante conservativa pura), lo que convierte al modelo en evidencia empirica para hipotesis de redundancia entre rutas de atencion.
- Reproduccion de experimentos en entorno Colab: con 77,4M de parametros y 1,67 s/paso en una sesion de Colab, es viable reproducir por completo el entrenamiento en recursos modestos.
- Evaluacion de causalidad y fuga de informacion futura: las auditorias SCAF y las comprobaciones independientes sobre pesos finales lo hacen util para validar metodologias de comprobacion de causalidad en arquitecturas no estandar.
- Docencia y formacion sobre modelos basados en energia: la combinacion de potencial escalar, enrutado coseno y clip de gradiente especifico sirve como caso practico de mecanica lagrangiana aplicada a modelos de lenguaje en cursos de investigacion.

## Benchmarks y rendimiento
Datos declarados por el autor (no verificados) sobre OpenWebText (split de validacion), perplejidad en bloque 512, "settled" como media de las tres ultimas evaluaciones:

| Modelo | Perplejidad (settled) | Vs. este modelo | Vs. GPT-2 | Parametros |
|---|---:|---:|---:|---:|
| **Este modelo** (L=2, QK-normalizado) | 52,90 | - | 1,062x | 77,4M |
| Sin exchange, mecanismo Fock activo, live, L=4 (Gen 3) | 50,10 | +5,6% | 1,006x | 76,8M |
| Sin exchange, mecanismo Fock activo, live, L=2 (Gen 3) | 53,12 | -0,4% | 1,066x | 76,8M |
| `attention_potential`, todo live, L=2 (Gen 3) sin endurecer | 54,21 | -2,4% | 1,088x | 77,4M |
| Solo conservativo, live, L=2 (Gen 3) | 57,76 | -8,4% | 1,160x | 76,6M |
| Brazo `gpt2-matched` (L=8) | 49,81 | +6,2% | 1,000x | 33,7M |

Notas del autor: settled = media de las tres ultimas evaluaciones (52,83; 53,05; 52,81); mejor 50,97 en el paso 31.000; final 52,81; las evaluaciones consecutivas difieren unos +/-2 de perplejidad. El endurecimiento recupera 2,4% frente a la version sin endurecer, pero el campo endurecido sigue sin aportar nada medible frente al modelo sin campo (0,4%, dentro del ruido), y los tres modelos L=2 con ruta de registros quedan dentro del 2,5%. La variante sin registros (`...rfqk-norc`) da 54,27, un 6,0% por debajo de la conservativa pura. En el paso 3.000: 113,52 frente a 118,14 (-3,9%) de la version sin endurecer y 123,59 del modelo L=2 sin exchange. Pre-registro: se predijo settled <= 52,1 (50% de confianza), resultado 52,90, fallo; se predijo gradiente del campo plano dentro de +/-25% de su valor en el paso 5.000 (70% de confianza), resultado: subio ~90% (0,43 -> 0,82), fallo, impulsado por la proyeccion de valores W_v, que la normalizacion QK no toca.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 77,4M de parametros y pesos en punto flotante de 16 bits se situa en el orden de centenares de MB, pero el autor no publica cifras de VRAM ni de cuantizacion.
- GPU recomendadas: no disponibles; la unica referencia del autor es una sesion de Colab con 1,67 s/paso durante el entrenamiento (32.500 pasos, 32 x 512 tokens por paso).
- GPU de consumo: presumiblemente cabe en cualquier GPU de consumo actual por tamano, aunque no se documenta.
- Opciones de despliegue: no se documentan soportes para vLLM, llama.cpp, Ollama o TGI; la libreria declarada es `pytorch` y la arquitectura es no-transformer, por lo que el despliegue estandar de runtime generico no esta garantizado.
- Latencia y throughput estimados: 1,67 s/paso en entrenamiento en Colab; sin datos de inferencia.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Perplejidad OWT (settled, 512) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Este modelo (L=2, QK-normalizado) | 77,4M | 512 | 52,90 | CC-BY-4.0 | HF: dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk |
| `...l2-attention-potential` (sin endurecer) | 77,4M | 512 | 54,21 | CC-BY-4.0 | HF (autor) |
| `...l2-none` (sin exchange) | 76,8M | 512 | 53,12 | CC-BY-4.0 | HF (autor) |
| `...l2-none-norc` (conservativo puro) | 76,6M | 512 | 57,76 | CC-BY-4.0 | HF (autor) |
| `gpt2-matched` (L=8) | 33,7M | 512 | 49,81 | CC-BY-4.0 | HF (autor) |

Todos los comparables pertenecen al mismo ladder study del autor, con mismo corpus, tokenizador y presupuesto de tokens; no se aportan comparaciones con modelos de terceros.

## Limitaciones y advertencias
- Solo soporta ingles (`language: en`) y un contexto de bloque de 512 tokens; no es adecuado para aplicaciones conversacionales o de contexto largo en produccion.
- Es un modelo de investigacion: la propia model card indica que el campo de intercambio endurecido no aporta una mejora medible frente al modelo sin campo (0,4%, dentro del ruido de evaluacion), y que ambas predicciones pre-registradas fallaron.
- El gradiente del campo de intercambio crecio ~90% durante la fase estable (0,43 -> 0,82), impulsado por W_v, que la normalizacion QK no controla; el autor contabiliza 1,4% de clip-hit (9 de 650 pasos) con norma maxima 1,08.
- La evaluacion de causalidad del paso 32.500 imprimio perplejidades honesta y estandar como nan, lo que supone una anomalia de instrumentacion no resuelta en la auditoria registrada.
- La perplejidad reportada es "declarada por el autor" y no verificada (`verified: false`); las evaluaciones consecutivas presentan ruido de +/-2 puntos de perplejidad.
- Al ser un modelo que no sigue la arquitectura transformer estandar, no hay garantia de compatibilidad con runtimes de inferencia comunes (vLLM, GGUF, Ollama), y no se indica el formato de pesos.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, sin restricciones adicionales documentadas, pero el modelo no esta disenado ni evaluado para tareas de produccion.
- No se han documentado sesgos, pero un entrenamiento exclusivo sobre OpenWebText en ingles hereda los sesgos del corpus.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk
- Modelo de referencia sin endurecer (`l2-attention-potential`): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential
- Variante sin registros (`...l2-attention-potential-rfqk-norc`): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk-norc
- Sin exchange, L=2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Sin exchange, L=4: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l4-none
- Solo conservativo, L=2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Coleccion Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
- Paper, blog, repositorio de codigo y demos: no disponibles en la informacion proporcionada.
