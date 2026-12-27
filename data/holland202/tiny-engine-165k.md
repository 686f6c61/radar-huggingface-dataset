# holland202/tiny-engine-165k

## Resumen

tiny-engine-165k es un transformer de investigacion de 165.120 parametros (0,66 MB) publicado por el usuario de Hugging Face holland202 (Chad Holland) bajo licencia MIT. No es un modelo de lenguaje sobre palabras, sino un modelo entrenado sobre tokens abstractos para estudiar in-context learning, induction heads y generalizacion en longitud: aprende a continuar patrones, recuperar hechos y copiar cadenas directamente a partir de lo presente en el contexto de entrada. El repositorio incluye tres versiones del modelo, cada una con seis semillas de entrenamiento.

La relevancia actual es metodologica: el autor publica predicciones y umbrales registrados antes del entrenamiento (en su repositorio GitHub principia-artificialis), compara dos variantes de datos de copia y documenta fallos concretos, como la debilidad con alfabetos muy repetitivos. La version 3 (2026-11-20) anade cadenas de copia con simbolos repetidos (alfabetos de 2 a 127 simbolos) y evalua generalizacion hasta 1.024 tokens, ocho veces la longitud maxima de entrenamiento (128 tokens).

El modelo esta solo en formato PyTorch/safetensors, con 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni idiomas soportados. Su valor es como banco de pruebas reproducible de mecanismos de atencion, no como modelo desplegable en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer solo de atencion (sin MLPs), 2 capas x 2 cabezas, ancho 128; capa 0 con posiciones rotatorias, capa 1 sin codificacion posicional; capa de salida separada |
| Parametros totales | 165.120 (0,66 MB) |
| Parametros activos | No aplicable (no es MoE) |
| Longitud de contexto | Entrenado con entradas de 32 a 128 tokens; evaluado con generalizacion hasta 1.024 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors de precision estandar de PyTorch; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible; opera sobre tokens abstractos, no sobre palabras |
| Licencia | MIT |
| Formato de pesos | safetensors (weights/engine3_seed{11..16}.safetensors, engine2_seed{1..6}.safetensors, engine_seed{1..6}.safetensors) |

## Arquitectura y entrenamiento

El modelo es un transformer de 2 capas y 2 cabezas, anchura 128, sin capas MLP (solo atencion), con una capa de salida separada. La capa 0 utiliza codificacion de posicion rotatoria y la capa 1 prescinde por completo de posiciones, de modo que opera solo por coincidencia de contenido; este diseno procede de Yang et al. (arXiv 2501.18795) y fue el cambio principal de la version 2, que elevo la copia de cadenas de 127 tokens de 0,53-0,77 a 0,996-0,999 por token. La version 1 usaba posiciones rotatorias en ambas capas y fallo en copias largas; se conserva solo como registro historico.

Se entreno desde cero sobre CPU con AdamW durante 6.000 pasos, con una mezcla de tres tareas sinteticas sobre 127 tokens de contenido y entradas de 32 a 128 tokens. La version 3 modifica unicamente los datos de copia: la mitad de las cadenas de copia incluye ahora simbolos repetidos (alfabetos de 2 a 127 simbolos), frente a cadenas con simbolos siempre distintos en versiones anteriores. La evaluacion de la version 3 se hizo con seis semillas nuevas (11 a 16), entrenando ambas variantes y contrastandolas con un umbral registrado de antemano (REGISTRATION_003.md); las cinco predicciones registradas se cumplieron.

## Capacidades

- Continuacion de patrones: mantiene patrones periodicos nunca vistos en entrenamiento, como un periodo 19 tras 900 tokens (38/38 tokens correctos en el demo de la semilla 12).
- Recuperacion de hechos en contexto: aprende pares clave-valor y los responde tras cientos de tokens intermedios (63/63 correctos con contexto de unos 830 tokens).
- Copia de cadenas: copia intacta de cadenas de 127 tokens (2x la longitud maxima de entrenamiento) en la semilla 12.
- Generalizacion en longitud: precisión por token de 0,9944-0,9995 al continuar patrones a 1.024 tokens y de 0,9995-1,0000 al recuperar hechos a 1.024 tokens.
- Manejo de alfabetos con simbolos repetidos: la version 3 mejora la copia con alfabetos pequenos (0,8214-0,8679 por token con 8 simbolos y 63 tokens, frente a 0,6546-0,6891 en version 2).
- Sin soporte de tool calling, function calling, agentes ni razonamiento multi-paso documentado.
- Sin capacidades multilingues, de vision, audio ni modo de razonamiento explicito; no hay etiquetas think en la model card.
- Entrada exclusivamente de tokens abstractos: no procesa texto natural ni palabras.

## Casos de uso

- Investigacion de induction heads: el modelo sirve para reproducir y aislar el mecanismo de copia por coincidencia de contenido y su degradacion con simbolos repetidos, usando los scripts eval3.py y score3.py sobre las seis semillas.
- Estudio de generalizacion en longitud: permite medir de forma controlada como decae la precision por token al pasar de 128 a 1.024 tokens, con resultados ya registrados para comparar contra nuevas arquitecturas.
- Validacion de protocolos de pre-registro: el par REGISTRATION_003.md y los resultados de results/003 ofrecen un caso real de comparacion entre predicciones registradas y resultados observados.
- Banco de pruebas de codificacion posicional: comparar capas con y sin posiciones (versiones 1, 2 y 3) aisla el efecto de la codificacion posicional en tareas de copia.
- Docencia de mecanismos de atencion: con 165.120 parametros y 0,66 MB, el modelo entero puede recorrer y analizarse en un portatil o en cualquier CPU, sin GPU, como ejemplo minimo de in-context learning.
- Referencia negativa en evaluacion de tareas de copia: las tasas de 0,00 en copias exactas de 63 tokens con alfabeto de 8 simbolos sirven como caso documentado de limite de un modelo de 2 capas y 2 cabezas.
- Reproduccion de experimentos: los checksums (SHA256SUMS_v3) y las semillas fijas (11 a 16 recomendadas, con la 12 para demos) permiten repetir los resultados en Linux CPU.

## Benchmarks y rendimiento

Resultados publicados en la model card para la version 3 comparados con la version 2, sobre seis semillas:

| Prueba | Version 2 | Version 3 |
|---|---|---|
| Copiar cadena de 8 simbolos, 63 tokens (por token) | 0,6546-0,6891 | 0,8214-0,8679 |
| Copiar cadena de 32 simbolos, 127 tokens (por token) | 0,8789-0,9181 | 0,9464-0,9793 |
| Cadenas de 127 tokens escritas enteras y exactas (generacion libre) | 0,7100-0,9000 | 0,6800-1,0000 (5 semillas >= 0,94) |
| Continuar patron nunca entrenado a 1.024 tokens (por token) | 0,9940-0,9983 | 0,9944-0,9995 |
| Recuperar hechos a 1.024 tokens (por token) | 0,9997-1,0000 | 0,9995-1,0000 |

Resultados de generacion libre en versiones 1 y 2 (100 intentos por prueba, results/002/freerun_v1_v2.txt):

| Respuesta completa exacta | Version 1 | Version 2 |
|---|---|---|
| Continuar patron de longitud nunca entrenada (periodo 19) | 74-85% | 98-100% |
| Copiar 63 tokens | 99-100% | 95-100% |
| Copiar 127 tokens | 0% | 58-85% |

Otras medidas citadas: las copias no entrenadas puntuan por debajo de 0,05 por token; con alfabeto de 8 simbolos, ninguna copia de 63 tokens salio exacta en generacion libre en ninguna semilla de la version 3 (0,00); copias de 127 tokens desde 8 simbolos quedan en 0,5680-0,7018 por token. No hay benchmarks estandar (MMLU, HumanEval, GSM8K) por tratarse de un modelo sobre tokens abstractos.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 0,66 MB, por lo que la inferencia cabe en cualquier GPU y en CPU.
- GPU recomendadas: no aplica; el entrenamiento se realizo integramente en CPU y la inferencia se demuestra en CPU.
- Cabe en cualquier GPU de consumo y en CPUs modestas; el autor indica que solo se probo en Linux CPU y no se midio en movil.
- Despliegue: PyTorch (pip install torch safetensors numpy) con los scripts demo2.py, score3.py y eval3.py del repositorio; no hay integracion con vLLM, llama.cpp, Ollama ni TGI, ni formato GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-engine-165k (v3) | 165.120 | Entrenado 32-128, evaluado 1.024 | Tokens abstractos: copia, lookup, continuacion | MIT | Hugging Face, 0 descargas |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la informacion proporcionada otros modelos de la misma categoria (transformer minimo de investigacion sobre tokens abstractos con induccion y generalizacion en longitud) con los que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Repeticiones intensas: con alfabeto de 8 simbolos, ninguna copia de 63 tokens en generacion libre salio exacta en la version 3 (0,00). El experimento posterior TINY-ENGINE-004 lo corrigio (0,88-1,00 en seis semillas), pero 4 de 6 semillas quedaron por debajo del umbral de la version 2 en patrones y lookup; la prediccion fallo y la version 3 sigue siendo la publicada.
- Copias de 127 tokens con 8 simbolos siguen siendo debiles (0,5680-0,7018 por token), lo que el autor atribuye al limite de un modelo de 2 capas y 2 cabezas.
- La semilla 16 es debil: 0,68 en copias exactas de 127 tokens (frente a 0,90 en version 2 con la misma semilla) y solo 10/38 tokens correctos en el demo de periodo 19; se recomienda usar la semilla 12 para demos.
- No es un modelo de lenguaje: opera sobre tokens abstractos, no sobre palabras, y no tiene idiomas ni tokenizer de texto natural.
- Mecanismos no novedosos: induction heads, codificaciones posicionales mixtas y copia por coincidencia de contenido son conocidos; la copia por contenido presenta dificultades conocidas con repeticiones (Jelassi et al., ICML 2024).
- Validacion: el propio autor senala que un modelo de IA (Claude Opus 5.5, Anthropic) diseno, entreno y evaluo el modelo, y que no se ha realizado validacion humana ni reproduccion independiente.
- Entorno: solo probado en Linux CPU; no se ha medido en movil.
- Uso comercial: la licencia MIT lo permite sin restricciones de uso, pero su naturaleza de tokenizacion abstracta y sus fallos documentados lo hacen inadecuado para tareas de produccion sobre texto.
- Riesgo de alucinacion: no aplica en el sentido habitual; el modo de fallo documentado es la copia erronea o la perdida de precision por token en secuencias largas o muy repetitivas.

## Enlaces

- Hugging Face: https://huggingface.co/holland202/tiny-engine-165k
- Repositorio del proyecto: https://github.com/holland202/principia-artificialis
- Registro previo al entrenamiento (version 3): https://github.com/holland202/principia-artificialis/blob/main/experiments/tiny_engine/REGISTRATION_003.md
- Resultados del experimento posterior TINY-ENGINE-004: https://github.com/holland202/principia-artificialis/blob/main/experiments/tiny_engine/RESULTS_004.md
- Referencia sobre codificacion posicional mixta: Yang et al., arXiv 2501.18795 (https://arxiv.org/abs/2501.18795)
- Referencia sobre copia con repeticiones: Jelassi et al., ICML 2024 (enlace no disponible en la informacion proporcionada)
