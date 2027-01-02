# cahlen/confrac-320m-swarm-specialists

## Resumen

Confrac-320M swarm specialists es un conjunto de cuatro checkpoints especialistas de 320 millones de parametros (247,7 M en el modelo base, 214,2 M sin embeddings) entrenados por el autor independiente cahlen sobre su arquitectura propietaria Confrac (Convergent Continued-Fraction Networks). El paquete ocupa 1,98 GB en BF16 sin cuantizar, porque cada especialista pesa 495,5 MB, de modo que los cuatro caben simultaneamente en la VRAM de una unica GPU de consumo.

El objetivo es la generacion de codigo Python en modo enjambre: en lugar de un unico modelo grande, se combinan cuatro especialistas distintos (generalista con SFT y RLVR, explorador RLVR, especialista en matematicas y rompecabezas, y especialista en problemas redactados y reparacion de trazas) con profundidad convergente en tiempo de inferencia (R en {2, 3}), busqueda Best-of-64 y verificacion sandbox guiada por doctests. El autor declara un salto de 28,66 % en modo greedy con un solo modelo a 52,44 % (86/164) en HumanEval con el enjambre completo.

Es relevante porque propone una alternativa al escalado horizontal de parametros: inteligencia algoritmica a partir de un entrenamiento realizado en una sola NVIDIA RTX 5090, con licencia Apache 2.0, pesos abiertos y un coste de despliegue de menos de 2 GB de VRAM. El modelo base declarado es cahlen/confrac-320m-base y el corpus de entrenamiento es cahlen/confrac-distill-verified-v12.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Confrac (Convergent Continued-Fraction Networks), hibrida 3:1 con bloques ConfracScan basados en SVD no abeliano sobre O(2) |
| Parametros totales | 320 M (247,7 M en el modelo base; 214,2 M sin embeddings) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 sin cuantizar (495,5 MB por checkpoint); no se documentan otros formatos |
| Idiomas soportados | Ingles (en) y codigo (code, Python) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt); no se distribuye safetensors ni GGUF |

## Arquitectura y entrenamiento

Confrac se presenta como una red disenada "de dentro hacia fuera": en vez de comprimir un modelo gigante entrenado con billones de tokens, se construye un modelo pequeno con mecanismos algorithmicamente ricos. Cada bloque de transferencia aplica un ConfracScan con SVD no abeliano sobre O(2) en una proporcion 3:1 respecto a los bloques restantes, segun la descripcion parcial disponible en la model card. La arquitectura unifica tres mecanismos formalmente verificados (la model card menciona pruebas en Lean 4 alojadas en el repositorio de GitHub), aunque el detalle completo de esos tres mecanismos no esta disponible en la informacion proporcionada.

El entrenamiento de los especialistas combina SFT sobre el corpus cahlen/confrac-distill-verified-v12 (declarado como corpus verificado sin fuga de datos) con RLVR (refuerzo con recompensa verificable) mediante GRPO binario puro y variantes "warm basin soup". No se informa del numero de tokens de entrenamiento ni de la composicion detallada del dataset. Los cuatro checkpoints incluidos son: soup_sft_u20_u80.pt (generalista SFT + RLVR), rlvr_u80.pt (explorador RLVR), spec_math_best.pt (matematicas, cadenas y rompecabezas de casos limite) y spec_word_sft.pt (problemas redactados sin tipado y reparacion de traceback); se incluyen ademas v12_sft_best.pt y rlvr_u20.pt para reproducir las ablaciones. La inferencia emplea profundidad convergente hibrida con R en {2, 3}, muestreo Best-of-64 con temperatura 0,75, una ronda de reparacion y reparacion guiada por doctests en sandbox.

## Capacidades

- Generacion de codigo Python, con enfasis declarado en problemas HumanEval sin tipado (mitad dificil, indices 62-163).
- Razonamiento numerico, combinatoria, cadenas y logica de casos limite mediante el especialista de matematicas y rompecabezas.
- Resolucion de enunciados en prosa sin tipado (word problems multi-paso) mediante el especialista spec_word_sft.
- Reparacion de codigo a partir de tracebacks y verificacion sandbox guiada por doctests (ronda de reparacion configurable).
- Comportamiento de enjambre multi-agente: los cuatro especialistas conviven en memoria y se consultan con Best-of-64 y profundidad convergente hibrida, ejecutada por el script scripts/eval_verify.py del repositorio.
- Aumento de computo en tiempo de inferencia (test-time compute) mediante la variante "hybrid test-time convergent depth".
- Capacidades multilingues limitadas a ingles y codigo; no se declaran capacidades de tool calling, function calling, agentes genericos, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Generacion de funciones Python en entornos con VRAM muy restringida: el enjambre completo ocupa 1,98 GB en BF16 sin perdida por cuantizacion, por lo que puede ejecutarse en tarjetas de gama de entrada o portatiles con GPU discreta donde no cabria un modelo de 4B cuantizado.
- Autocompletado y resolucion de katas de programacion en local: combinando el generalista y el explorador RLVR con Best-of-64 y reparacion guiada por doctests se obtiene la mayor tasa declarada en HumanEval (52,44 %), adecuado para herramientas de desarrollo sin conexion a la nube.
- Reparacion automatica de codigo en pipelines de CI: el especialista spec_word_sft apunta a la lectura de tracebacks y enunciados sin tipado, de modo que puede integrarse como paso de "auto-repair" tras fallos de tests, con la verificacion ejecutada en sandbox.
- Generacion de soluciones para problemas numericos y combinatorios en cuadernos o scripts educativos: el especialista spec_math_best esta orientado a logica numerica y de casos limite, y puede usarse como generador de candidatos en un flujo de validacion por tests unitarios.
- Investigacion en test-time compute y sistemas multi-agente de bajo coste: los seis checkpoints incluidos y el script de evaluacion permiten reproducir las ablaciones v1.0/v1.1/v1.2 y experimentar con composiciones propias de especialistas sin reentrenar.
- Prototipado de asistentes de codigo sobre hardware periferico (edge-ai): el tamano de 495,5 MB por modelo en BF16 encaja en capas de despliegue en el borde donde no se permiten llamadas a APIs externas.
- Banco de pruebas para evaluacion de verificadores: el flujo de doctest repair y Best-of-K es reutilizable como referencia para medir el efecto de un verificador externo sobre la tasa de exito de modelos pequenos.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados de forma independiente).

| Tarea / conjunto | Metrica | Valor |
|---|---|---|
| HumanEval (164 problemas, enjambre de 4 modelos BF16, Best-of-64 + doctest repair) | pass@64 | 52,44 % |
| HumanEval subconjunto 0-61 | Exactitud | 77,42 % |
| HumanEval subconjunto 62-163 (mitad dificil, sin tipado) | Exactitud | 37,25 % |

Progresion declarada del enjambre por generacion:

| Generacion | Huella co-residente | HumanEval | HE 0-61 | HE 62-163 |
|---|---:|---:|---:|---:|
| v1.0, enjambre de 2 modelos BF16 | 0,99 GB | 18,29 % (30/164) | no disponible | no disponible |
| v1.1, enjambre de 4 modelos BF16 | 1,98 GB | 25,61 % (42/164) | 56,5 % (35/62) | 6,9 % (7/102) |
| v1.2, enjambre de 4 modelos BF16 | 1,98 GB | 52,44 % (86/164) | 77,4 % (48/62) | 37,3 % (38/102) |

Referencias declaradas en la model card para los checkpoints individuales: 28,66 % en HumanEval con el modelo instruct en modo greedy (R = 3) y 48,25 % en MBPP greedy con R = 2. No se han publicado en la informacion disponible resultados de MMLU, GSM8K ni de comparativas independientes. Las metricas son de verificacion "false" en el model-index, es decir, autodeclaradas sin validacion externa.

## Requisitos de hardware

- VRAM para inferencia: 495,5 MB por especialista en BF16 sin cuantizar; el enjambre completo de cuatro agentes ocupa 1,98 GB. Los seis checkpoints incluidos en el repositorio (6,2 GB en total) solo requieren esos 1,98 GB si se cargan los cuatro agentes en memoria; el resto es material de ablacion.
- GPU recomendadas: el autor indica que el desarrollo y el entrenamiento se realizaron en una unica NVIDIA RTX 5090; para inferencia, cualquier GPU con al menos 2 GB de VRAM utilizable en BF16 resulta suficiente segun los datos del autor.
- GPU de consumo: si cabe en tarjetas de gama media y baja (por encima de 2 GB de VRAM) y, segun la declaracion del autor, ocupa menos que un 4B cuantizado.
- Opciones de despliegue: el flujo documentado es PyTorch con el paquete instalado via `pip install -e ".[hf]"` y la ejecucion de `scripts/eval_verify.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ni pesos en GGUF/safetensors que faciliten esos motores.
- Latencia y throughput: no disponibles. Si se conoce que la inferencia requiere decodificacion especulativa por profundidad convergente (R en {2, 3}), Best-of-64 y una ronda de reparacion, lo que multiplica el coste de computo respecto a una generacion greedy unica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Confrac-320M swarm specialists (4x BF16) | 320 M por agente (247,7 M en el base) | no disponible | 52,44 % HumanEval (Best-of-64 + doctest repair) | Apache 2.0 | Hugging Face, pesos .pt |
| Confrac-320M instruct (flagship del mismo autor) | 320 M | no disponible | 28,66 % HumanEval greedy (R = 3); 48,25 % MBPP greedy (R = 2) | Apache 2.0 | Hugging Face |
| Modelo 4B cuantizado de proposito general | aproximadamente 4.000 M | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de resultados de terceros (por ejemplo, modelos de 300-500 M de otros autores) que permitan una comparacion numerica directa. La unica referencia objetiva aportada por el autor es que el enjambre de cuatro agentes en 1,98 GB supera la huella de un 4B cuantizado y mejora la tasa de exito del modelo instruct individual.

## Limitaciones y advertencias

- Todas las cifras de HumanEval y MBPP son autodeclaradas por el autor y figuran como verificacion "false" en el model-index; no hay evaluacion independiente publicada.
- Los resultados del enjambre dependen fuertemente del procedimiento de inferencia (Best-of-64, temperatura 0,75, R en {2, 3}, una ronda de reparacion y ejecucion en sandbox con doctests); sin ese pipeline, la tasa cae al 28,66 % greedy del modelo individual.
- Ventana de contexto no documentada: cualquier caso de uso que requiera contexto largo debe validarse antes de asumir un limite concreto.
- Alcance idiomatico reducido a ingles y codigo; no hay soporte declarado de castellano ni de otros idiomas naturales.
- El modelo no declara tool calling, function calling ni capacidades de agente generalista; el termino "enjambre" se refiere a la composicion de cuatro checkpoints y no a un protocolo de agentes con herramientas.
- Riesgo de alucinacion en enunciados sin tipado: la propia progresion declarada muestra un 37,25 % de acierto en la mitad dificil de HumanEval, lo que implica una mayoria de fallos en ese subconjunto.
- Sesgo de dominio: el entrenamiento se centra en Python, matematicas y rompecabezas; no se documenta el comportamiento en otros lenguajes de programacion ni en tareas de texto general.
- La ejecucion de codigo generado requiere un sandbox aislado (como se hace en el pipeline de doctest repair); no debe ejecutarse directamente en entornos de produccion.
- La licencia Apache 2.0 permite uso comercial, pero el repositorio no publica safetensors ni GGUF, por lo que la portabilidad a motores como vLLM o llama.cpp no esta garantizada.
- La productividad del proyecto y del modelo es reciente (creado y actualizado el 2 de enero de 2027) y con cero descargas registradas en el momento de la consulta; la madurez del ecosistema es baja.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cahlen/confrac-320m-swarm-specialists
- Repositorio en GitHub (codigo, pruebas en Lean 4 y preprint): https://github.com/cahlen/confrac
- Web del proyecto: https://cahlen.github.io/confrac/
- Coleccion de Hugging Face: https://huggingface.co/collections/cahlen/confrac-320m-apache-20-6b3855b0dd64fcecef9215c6
- Demo interactiva (modelo individual y enjambre BF16 de 4 agentes): https://huggingface.co/spaces/cahlen/confrac-320m-demo
- Modelo instruct: https://huggingface.co/cahlen/confrac-320m-instruct
- Modelo base: https://huggingface.co/cahlen/confrac-320m-base
- Corpus de entrenamiento verificado: https://huggingface.co/datasets/cahlen/confrac-distill-verified-v12
- Experimento en BigCompute.Science: https://bigcompute.science/experiments/confrac-320m/
- Hallazgos en BigCompute.Science: https://bigcompute.science/findings/confrac-320m-single-gpu/
- Pagina del autor: https://cahlenhumphreys.com/confrac.html
- OSAI Defense: https://osaidefense.org/
- Video de arquitectura (1080p, incluido en el repositorio del modelo): ./confrac_curiosity_v2_1080p_web.mp4
