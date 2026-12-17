# dimitarpg13/semsimula-ladder-live-owt-d384-l4-none

## Resumen

semsimula-ladder-live-owt-d384-l4-none es un modelo de lenguaje experimental de tipo "conservative language model" (modelo de lenguaje conservativo) desarrollado por el usuario dimitarpg13 dentro de su programa de investigacion semsimula. No es un transformer: se trata de un modelo libre de atencion (attention-free) basado en un potencial escalar y mecanica lagrangiana, con inferencia de memoria constante, entrenado sobre OpenWebText con un presupuesto fijo de 532,48 millones de tokens.

El modelo pertenece a la "Generacion 3" del programa, en la que todos los caminos de gradiente estan activos ("live gradients"). Es la variante L=4 sin campo de intercambio (no-exchange) del Fock-PARFLM con canal inverso activado. Su relevancia radica en que demuestra que, con gradientes vivos, la inversion de profundidad observada en la generacion anterior desaparece: este modelo L=4 alcanza una perplejidad de validacion de 50,10, mejor que todos los modelos L=2 del programa y practicamente a la par de un GPT-2 emparejado en tokens (49,81).

Con 76,8 millones de parametros y un tamano de repositorio de 0,6 GB, es un modelo de investigacion de escala pequena, disenado para estudios de ablacion de mecanismos pre-registrados, no para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fock-PARFLM no-transformer, libre de atencion, modelo de lenguaje conservativo con potencial escalar lagrangiano, geometria riemanniana (metrica de Jacobi), potencial gaussiano anisotropo, integrador BAOAB con fuerza cFC |
| Parametros totales | 76,8 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado a bloque de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (libreria pytorch; formato de archivo concreto no disponible) |

## Arquitectura y entrenamiento

La arquitectura es un Fock-PARFLM (Fock-space Parallel/Partitioned... el acronimo exacto no se detalla en la informacion disponible) con registros virtuales, canal inverso y potencial gaussiano anisotropo. No emplea atencion ni mecanismo transformer: la dinamica del modelo se formula mediante un potencial escalar Vθ(ξ, h) + Vφ del que se derivan fuerzas, integradas con el esquema BAOAB y una fuerza cFC. La inferencia tiene memoria constante, lo que la diferencia estructuralmente de los transformers cuyo coste de atencion crece con la longitud de contexto. Incorpora geometria riemanniana con metrica de Jacobi y un espacio de Fock con registros virtuales.

El entrenamiento se realizo sobre Skylion007/openwebtext con un presupuesto exacto de 532.480.000 tokens (32.500 pasos × 32 × 512), identico al de todos los brazos Gen 2 y al GPT-2 emparejado de la comparativa. La innovacion clave de esta Generacion 3 es que los gradientes llegan a tokens anteriores a traves de Vφ (como fuentes de pares) y de ξ (canales de contexto), mediante `vphi_grad_path='live'` y `xi_grad_path='live'`. En la Generacion 2 esas fuentes estaban desconectadas (detached), por lo que los tokens anteriores nunca se entrenaban como contexto. El entrenamiento se ejecuto en dos sesiones de Colab, reanudado desde el checkpoint del paso 27.000 con estado de optimizador, con 0 fallos de watchdog, 0 picos y un 0,5 % de clip-hit (3 de 650 pasos registrados, norma maxima 1,96).

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Modelado de lenguaje con perplejidad competitiva frente a GPT-2 emparejado en tokens.
- Inferencia con memoria constante gracias a la ausencia de atencion.
- Mecanismo de contexto mediante canal inverso y registros virtuales (Fock space).
- No dispone de tool calling ni function calling documentado.
- No dispone de capacidades de agente ni razonamiento multi-paso documentadas.
- Soporte multilingue limitado al ingles.
- No dispone de modo de pensamiento (thinking), vision ni audio.
- Capacidad de investigacion: sirve como brazo de un estudio de ablacion pre-registrado con gradientes vivos.

## Casos de uso

- Estudio de ablacion de mecanismos: el modelo esta disenado para comparar el efecto de gradientes vivos frente a fuentes desconectadas en un mismo presupuesto de tokens, con resultados pre-registrados (punto 57, banda 52-63, obtenido 50,10).
- Investigacion en arquitecturas libres de atencion: permite evaluar si un modelo no-transformer con potencial escalar puede igualar a un GPT-2 a igualdad de tokens, sirviendo de linea base para futuros desarrollos de la familia semsimula.
- Experimentos de inferencia de memoria constante: adecuado para validar tecnicas de despliegue en entornos con memoria fija, ya que el coste no crece con la longitud de contexto.
- Reproduccion de resultados academicos: al publicar el presupuesto exacto de tokens, el corpus, el tokenizador y los lotes de validacion, permite reproducir la perplejidad de 50,10 en OpenWebText.
- Prototipado de modelos fisicamente informados: util para quien investigue modelos de energia con mecanica lagrangiana y metricas riemannianas aplicadas al lenguaje.
- Evaluacion comparativa de profundidad: sirve para verificar la eliminacion de la inversion de profundidad (L=4 mejor que L=2), un fenomeno de interes en el diseno de arquitecturas profundas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (perplejidad de validacion en OpenWebText, split validation, bloque 512, media de las tres ultimas evaluaciones de 500 pasos):

| Modelo | Perplejidad (settled) | Ratio vs GPT-2 | Parametros |
|---|---:|---:|---:|
| semsimula-ladder-live-owt-d384-l4-none (este modelo) | 50,10 | 1,006× | 76,8 M |
| semsimula-ladder-live-owt-d384-l2-none (Gen 3, L=2) | 53,12 | 1,066× | 76,8 M |
| attention_potential, todo live (Gen 3, L=2) | 54,21 | 1,088× | 77,4 M |
| attention_potential con routing endurecido, todo live (Gen 3, L=2) | 52,90 | 1,062× | 77,4 M |
| conservative-only, gradientes vivos (Gen 3, L=2) | 57,76 | 1,160× | 76,6 M |
| attention_potential, campo de intercambio live (Gen 2 probe, L=2) | 61,11 | 1,227× | 77,4 M |
| brazo attention (Gen 2, L=2) | 63,51 | 1,275× | 77,4 M |
| brazo no-exchange (Gen 2, L=2) | 66,98 | 1,345× | 76,8 M |
| run 4, mismo modelo con fuentes detached (Gen 2, L=4) | 71,75 | 1,440× | 76,8 M |
| brazo gpt2-matched (L=8) | 49,81 | 1,000× | 33,7 M |

Notas del autor: la perplejidad settled es la media de las tres ultimas evaluaciones (50,05; 50,77; 49,48); el mejor y final fue 49,48 en el paso 32.500, y la ejecucion seguia mejorando al terminar. El modelo mejora un 30,2 % a su gemelo Gen 2 por la convencion de gradientes, y un 13,3 % al modelo L=2 Gen 3. La paridad con el GPT-2 emparejado en tokens esta dentro del ruido de evaluacion (diferencia de 0,29 PPL frente a un rebote de 1-3 PPL), pero el numero de parametros no esta emparejado (2,3×; unos 19 M de la diferencia corresponden a la cabeza de salida no atada), la linea base no esta ajustada y es el doble de profunda (L=8), y es una sola semilla. No se ha ejecutado una linea base emparejada en parametros. En el paso 3.000: 119,77 frente a 138,94 de run 4 (−13,8 %). A igualdad de mecanismo y convencion, el modelo L=2 Fock-PARFLM live obtuvo 53,12, por lo que este L=4 es un 5,7 % mejor con un coste por paso de 1,9× (3,12 frente a 1,64 s/paso).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 76,8 M de parametros y un repositorio de 0,6 GB, la inferencia en precision completa ocupa aproximadamente 0,3 GB de pesos mas overhead, por lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no hay recomendaciones del autor; por tamano, cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU es suficiente.
- Cabe en GPU consumer: si, por el tamano de parametros.
- Opciones de despliegue: la model card indica libreria pytorch y pipeline text-generation; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al ser una arquitectura no-transformer es probable que no sean compatibles sin adaptacion.
- Latencia y throughput: no disponibles; el autor solo reporta coste de entrenamiento de 3,12 s/paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (OpenWebText) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| semsimula-ladder-live-owt-d384-l4-none | 76,8 M | no disponible | 50,10 | cc-by-4.0 | Hugging Face |
| semsimula-ladder-live-owt-d384-l2-none | 76,8 M | no disponible | 53,12 | cc-by-4.0 | Hugging Face |
| semsimula-ladder-owt-d384-l2-gpt2-matched | 33,7 M | no disponible | 49,81 | cc-by-4.0 | Hugging Face |
| semsimula-ladder-owt-d384-l2-none (Gen 2) | 76,8 M | no disponible | 66,98 | cc-by-4.0 | Hugging Face |

La comparativa se limita a los brazos del propio programa semsimula, ya que no se proporcionan datos de modelos externos comparables. El GPT-2 emparejado en tokens (33,7 M, L=8) es la linea base de referencia del estudio, con una perplejidad de 49,81, practicamente identica a la de este modelo dentro del ruido de evaluacion.

## Limitaciones y advertencias

- Modelo de investigacion: no esta pensado para uso en produccion ni para aplicaciones de usuario final.
- Solo ingles: no soporta otros idiomas.
- Riesgo de alucinacion: no se han evaluado tasas de alucinacion; al ser un modelo de lenguaje generativo de escala pequena, el riesgo es alto.
- Sesgos: no se documentan analisis de sesgos; el entrenamiento sobre OpenWebText hereda los sesgos del corpus.
- Licencia cc-by-4.0: permite uso comercial con atribucion, pero el modelo no ha sido validado para ello.
- Emparejamiento de parametros: la comparacion con GPT-2 no esta emparejada en parametros (2,3×), la linea base no esta ajustada y es el doble de profunda, y los resultados son de una sola semilla.
- Resultados no verificados: el model-index marca la metrica como `verified: false`.
- Pre-registracion: el resultado (50,10) quedo por debajo de la banda pre-registrada (52-63), lo que el autor califica como un fallo por el lado bueno.
- Compatibilidad de despliegue: al ser una arquitectura no-transformer, las herramientas estandar (vLLM, llama.cpp, Ollama, TGI) probablemente no son compatibles sin adaptacion.
- Longitud de contexto: no se documenta la ventana maxima; las evaluaciones se realizaron a bloque de 512 tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l4-none
- Coleccion Gen 3 (live gradients): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Modelo L=2 Fock-PARFLM live: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Modelo attention_potential, todo live: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential
- Modelo attention_potential con routing endurecido: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk
- Modelo conservative-only, gradientes vivos: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Modelo attention_potential, campo de intercambio live: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential-rglive
- Brazo attention (Gen 2): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention
- Brazo no-exchange (Gen 2): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
