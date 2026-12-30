# klooloo/Lux-Unitary-LLM-Stack

## Resumen

Lux-Unitary-LLM-Stack es un repositorio de Hugging Face publicado por el autor klooloo (Kevin Lewis) que no contiene un modelo entrenado con pesos listos para inferencia, sino una propuesta de arquitectura y un conjunto de recursos asociados: un whitepaper de cuatro paginas, codigo fuente en GitLab con 53 pruebas y referencias a dos checkpoints de 3,2B derivados de Llama-3.2-3B (uno en BF16 y otro cuantizado a 4 bits en MLX). El repositorio principal ocupa 0,0 GB, no tiene descargas ni likes y se creo y actualizo el 29 de diciembre de 2026.

La propuesta tecnica, denominada Lux, plantea una arquitectura unitaria unificada para todo el ciclo de vida de un LLM: backbone, optimizador, adaptadores de ajuste fino, cuantizador de baja precision, cache especulativa y bucle de razonamiento. El elemento distintivo es el uso de redes reversibles basadas en grupos de Lie y en la retícula E8, que permiten reconstruir las activaciones de capas anteriores de forma analitica con memoria de activacion O(1) y sin autograd, lo que habilita el entrenamiento paralelo de multiples trayectorias.

Es relevante ahora porque aborda dos cuellos de botella conocidos en el entrenamiento de LLM: el coste de memoria de las activaciones durante la retropropagacion, que crece con el numero de capas, y el olvido catastrofico al adaptar modelos preentrenados. Los resultados que reporta el autor son preliminares y proceden de experimentos a escala reducida (100K tokens de entrenamiento en los experimentos de lenguaje), por lo que deben interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red unitaria reversible basada en grupos de Lie y retícula E8; el autor la describe como "pila de ondas unitarias que conserva la energia" |
| Parametros totales | No disponible para el repositorio Lux; los checkpoints de referencia citados son de 3,2B (Llama-3.2-3B-U128-SpinorMuon-10k) |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits en MLX para Apple Silicon (checkpoint de 1,7 GB); el autor menciona "sub-2-bit on-the-fly upscaling" sin especificar metodo |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible para el repositorio Lux; los checkpoints citados usan BF16 y MLX 4 bits |
| Libreria | mlx |
| Tamano del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

Lux se presenta como una arquitectura unitaria en la que representacion, transicion de estado y regla de aprendizaje comparten la misma geometria. En lugar de matrices euclideas sin restriccion, el autor propone transformaciones unitarias (que conservan la norma) parametrizadas mediante grupos de Lie, y menciona la retícula E8 como estructura geometrica de soporte. La propiedad central es la reversibilidad: como cada capa no lineal conserva la intensidad de la onda, la red puede deshacerse analiticamente desde su salida final sin almacenar activaciones intermedias. El autor reporta una verificacion de "unwind" en 64 capas no lineales con un error de 1,17e-6 y una reduccion de memoria de activaciones de 64 veces.

El entrenamiento propuesto sustituye la retropropagacion clasica por lo que el autor llama "gradientes de onda sin backprop": interferencia contrastiva de dos ondas sin calculo de jacobianos, que segun el texto coincide con autograd con una similitud coseno de 0,9999999. Al eliminar la cinta de activaciones de complejidad O(L), un mismo dispositivo puede ejecutar entre 4 y 32 trayectorias de aprendizaje en paralelo y fusionarlas periodicamente mediante geodesicas en espacio curvo. Los datos de entrenamiento no estan disponibles: los experimentos de lenguaje reportados usan 100K tokens con un vocabulario de 12.800 tokens, y los estudios de adaptacion sobre Llama-3.2-3B-Instruct usan 160.000 ejemplos de codigo sin repeticion (replay 0%) y sobre Mistral-Small-24B 595.200 muestras tambien sin repeticion. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto: el autor reporta experimentos de modelado de lenguaje con perplejidad sobre un corpus de 100K tokens (66,05 PPL con Lux reversible de una trayectoria frente a 66,26 PPL con retropropagacion estandar).
- Razonamiento y clasificacion: resultados en tareas XOR no lineales de 10 capas (99,15% con interferencia fisica de dos ondas) y en un problema de cavidad de doble estado de 8 capas (99,56%).
- Aprendizaje paralelo multi-trayectoria: ejecucion simultanea de K=4 a K=32 trayectorias con fusion geodesica; en el experimento de lenguaje, K=4 con consenso a 10K tokens alcanzo 61,95 PPL frente a 66,05 PPL de una sola trayectoria.
- Enrutamiento por resonancia de onda sin etiquetas de dominio: en un experimento de 6 dominios con K=32 modelos de 12 capas en 2,40 GB totales, el autor reporta 1.632 PPL frente a 3.058 PPL de un modelo global (1,87 veces mejor).
- Cartuchos de habilidades sin olvido: adaptacion modular sobre modelos preentrenados de 3,2B a 24B con 0% de replay, reportada con 4x a 8x menos RAM de estado (27 MB empaquetado frente a 216 MB de OFTv2).
- Fusion de cartuchos sin datos: el autor afirma fusion de habilidades en menos de 2 segundos y sin datos adicionales.
- Cache autoespeculativa sin perdida para modelos preentrenados de 3B a 24B: mencionada como capacidad, sin detalles cuantitativos.
- Escalado al alza en inferencia por debajo de 2 bits: mencionado ("sub-2-bit on-the-fly upscaling"), sin metodologia descrita.
- Soporte de tool calling, function calling, agentes, vision y audio: no disponibles en la informacion proporcionada.
- Multilingue: no disponible.

## Casos de uso

- Entrenamiento de LLM con memoria de activaciones reducida: el mecanismo de reversibilidad permite reconstruir activaciones capa a capa durante el backward, lo que segun el autor reduce la memoria de activaciones de 12L a 1L en su experimento de lenguaje. Resulta adecuado para entornos donde la VRAM limita el tamano de lote o la profundidad del modelo.
- Ajuste fino de modelos preentrenados sin olvido catastrofico: los cartuchos unitarios se aplicaron sobre Llama-3.2-3B-Instruct con 160.000 ejemplos de codigo y 0% de replay, evaluados en las 500 suites de tests unitarios de MBPP y las 14.042 preguntas de MMLU. Util para equipos que adaptan un modelo base a un dominio concreto sin degradar capacidades previas.
- Fusion de habilidades sin datos: el autor reporta fusion de cartuchos en menos de 2 segundos sin datos adicionales, con 0,0% de sobrecoste en inferencia (33,79 frente a 33,87 ms/token en A100). Aplicable en entornos donde cada cliente o dominio necesita un adaptador y no se dispone de datos de fusion.
- Servicio multi-dominio con enrutamiento por resonancia: con K=32 modelos especializados de 12 capas en 2,40 GB y enrutamiento sin etiquetas de dominio, el autor reporta 1.632 PPL frente a 3.058 PPL de un modelo global. Escenario de despliegue multi-skill en una sola maquina.
- Exploracion paralela de hiperparametros y trayectorias de aprendizaje: la ausencia de cinta de activaciones permite lanzar K trayectorias simultaneas (K=4 a K=32) y fusionar las mejores ramas por geodesicas. Util para busqueda de regimenes de entrenamiento sin multiplicar el coste de memoria.
- Prototipado en Apple Silicon: el checkpoint de 3,2B cuantizado a 4 bits en MLX ocupa 1,7 GB y el autor reporta +20,0 puntos porcentuales en MBPP en M1 con MLX 4 bits. Adecuado para desarrolladores en portatiles Apple que quieren evaluar el enfoque sin clusters.
- Aprendizaje continuo sin replay: en el estudio sobre Mistral-Small-24B con 37.200 pasos y 0% de replay, el autor reporta reduccion de la NLL de MBPP de 1,123 a 0,478 (60,0% pass@1) usando 70 MB de estado. Escenario de actualizacion continua de un modelo en produccion sin almacenar el dataset original.

## Benchmarks y rendimiento

El autor no publica comparativas con modelos de referencia (MMLU, HumanEval, GSM8K) en el repositorio. Los datos disponibles son experimentos internos de validacion de la arquitectura:

| Experimento | Modo | Memoria de activaciones | Resultado | Deriva en la variedad |
|---|---|---|---|---|
| XOR no lineal, 10 capas | Interferencia fisica de 2 ondas, sin jacobianos | 1L (10x menor) | 99,15% / 99,02% | 8,3e-6 |
| Cavidad de doble estado, 8 capas | Superposicion (+chi, -chi) | 1L (8x menor) | 99,56% | 1,0e-5 |
| LM 100K tokens (vocab 12,8K) | Retropropagacion estandar (control) | 12L | 66,26 PPL | 1,40e-4 |
| LM 100K tokens (vocab 12,8K) | Lux reversible, 1 trayectoria | 1L (12x menor) | 66,05 PPL | 1,40e-4 |
| LM 100K tokens (vocab 12,8K) | Lux K=4 en paralelo + consenso 10K | 4L (3x menor) | 61,95 PPL | 1,46e-7 |
| 6 dominios, K=32 modelos de 12 capas | Enrutamiento por onda | 2,40 GB en total | 1.632 PPL frente a 3.058 PPL | 3,24e-7 |

Otros datos reportados: el ajuste fino con cartuchos sobre Llama-3.2-3B-Instruct mejora la retencion en MMLU STEM con p_Holm <= 5,0e-7 frente a todos los rivales euclideos; el sobrecoste de inferencia tras fusionar el cartucho es de 0,0% (33,79 frente a 33,87 ms/token en A100).

## Requisitos de hardware

- VRAM para el repositorio Lux: no disponible, ya que el repositorio no contiene pesos (0,0 GB).
- Checkpoint de referencia Llama-3.2-3B-U128-SpinorMuon-10k en BF16: 3,2B parametros implican aproximadamente 6,4 GB en BF16 para pesos, mas KV cache y overhead.
- Checkpoint en MLX 4 bits: 1,7 GB, cabe en Apple Silicon con memoria unificada de 8 GB o superior; el autor reporta pruebas en M1.
- GPU recomendadas: el autor menciona estudios en A100 para el ajuste fino de Llama-3.2-3B-Instruct y Mistral-Small-24B; no se reportan pruebas en H100, RTX 4090 ni otras GPU de consumo.
- Cabe en GPU de consumo: el formato MLX 4 bits de 1,7 GB si cabe en Apple Silicon de 8 GB o mas; no hay datos para GPU NVIDIA de consumo.
- Opciones de despliegue: libreria MLX (formato nativo del checkpoint 4 bits); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: 33,79 ms/token en A100 para el modelo de 3,2B con cartucho fusionado, segun el autor. El estudio de Mistral-Small-24B reporta un sobrecoste de 1,4% por paso de entrenamiento con 70 MB de estado. No hay datos de throughput agregado.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con modelos de la misma categoria en la informacion proporcionada. Los unicos puntos de referencia son los controles internos del propio autor:

| Comparacion | Lux | Alternativa | Fuente |
|---|---|---|---|
| Ajuste fino modular | Cartucho Lux: 27 MB de estado empaquetado, 4x-8x menos RAM | OFTv2: 216 MB de estado | Estudio del autor sobre Llama-3.2-3B-Instruct |
| Enrutamiento multi-dominio | K=32 modelos, 1.632 PPL, 2,40 GB | Modelo global, 3.058 PPL | Experimento del autor con 6 dominios |
| Entrenamiento de LM (100K tokens) | Lux K=4: 61,95 PPL, 4L de memoria | Backprop estandar: 66,26 PPL, 12L de memoria | Experimento del autor con vocabulario de 12,8K |

## Limitaciones y advertencias

- El repositorio principal no contiene pesos: es una propuesta de arquitectura con whitepaper y codigo, no un modelo desplegable. Los checkpoints de 3,2B citados estan en repositorios separados y no se han verificado en esta ficha.
- Los resultados de lenguaje se obtuvieron con 100K tokens de entrenamiento y un vocabulario de 12,8K, muy por debajo de la escala de un LLM de produccion; la generalizacion a escalas reales no esta demostrada.
- Cero descargas, cero likes y creacion el mismo dia de la consulta (29 de diciembre de 2026): no existe validacion externa ni revision por pares del whitepaper.
- El autor es un unico firmante (Kevin Lewis) y las afirmaciones de superioridad frente a autograd (7 nueves de similitud coseno, 99,15% en XOR) proceden unicamente de su propio material.
- No hay datos sobre sesgos, tasas de alucinacion, idiomas soportados ni comportamiento en contextos largos.
- No se describe metodologia de cuantizacion mas alla de "4-bit MLX" y "sub-2-bit on-the-fly upscaling"; la calidad tras cuantizar no esta medida.
- El soporte de tool calling, agentes y multimodalidad no se menciona; no debe asumirse.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin garantias, pero al no haber pesos verificados no hay nada que desplegar bajo esa licencia salvo el codigo.
- Los formatos de pesos y el pipeline no estan disponibles, lo que impide integrar el repositorio en flujos estandar de Hugging Face.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/klooloo/Lux-Unitary-LLM-Stack
- Whitepaper (PDF en Hugging Face): https://huggingface.co/klooloo/Lux-Unitary-LLM-Stack/resolve/main/Lux_Unitary_LLM_Stack.pdf
- Whitepaper (PDF en GitLab): https://gitlab.com/klooloo-group/spinor-muon/-/blob/main/paper/Lux_Unitary_LLM_Stack.pdf
- Codigo fuente y tests en GitLab: https://gitlab.com/klooloo-group/spinor-muon
- Checkpoint 3,2B en BF16: https://huggingface.co/klooloo/Llama-3.2-3B-U128-SpinorMuon-10k
- Checkpoint 3,2B en MLX 4 bits: https://huggingface.co/klooloo/Llama-3.2-3B-U128-SpinorMuon-10k-MLX-4bit
- Contacto del autor: kloolooML@pm.me
