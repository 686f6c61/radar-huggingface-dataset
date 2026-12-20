# ExclusiveMoviesOfficial/MR-EX-ASI-Ising-Boltzmann-arz

## Resumen

MR-EX-ASI-Ising-Boltzmann-arz es un modelo de densidad muy pequeno (27 parametros) sobre unidades binarias, inspirado en mecanica cuantica pero estrictamente clasico, publicado por ExclusiveMoviesOfficial. No es un modelo de lenguaje: modela la distribucion empirica del nibble alto (4 bits) de los bytes de un corpus de Tatoeba en arabe, asignando una probabilidad a cada una de las 16 configuraciones posibles mediante una maquina de Boltzmann con 4 unidades visibles y 2 ocultas, mas un campo transversal.

El interes no esta en su capacidad generativa, que no existe, sino en su valor como demostracion reproducible de un entrenamiento con gradientes exactos: usa la derivada de Frechet de la exponencial del operador de energia (formula de Duhamel) y descenso de gradiente por lotes completos con backtracking. Todo el codigo es numpy puro y el entrenamiento completo (400 epocas) se ejecuta en 8,3 segundos en CPU.

Es relevante ahora por su caracter de pieza pedagogica y verificable: pesos de 2.656 bytes, hashes de datos y checkpoint publicados, y una metrica de densidad (NLL en held-out) que alcanza practicamente la entropia empirica del marginal modelado. Conviene leerlo como un experimento de juguete bien documentado, no como un componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Maquina de Boltzmann de unidades ocultas inspirada en Ising, con campo transversal; 4 unidades visibles y 2 ocultas, 15 aristas no dirigidas |
| Parametros totales | 27 (6 campos `h`, 15 acoplamientos `J`, 6 campos transversales `gamma`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; puntua configuraciones de 4 bits) |
| Tipos de cuantizacion | No disponible (pesos en coma flotante dentro de un archivo `.npz`) |
| Idiomas soportados | Arabe (`ar`), unicamente como estadistica de bytes de Tatoeba Arabic |
| Licencia | `exclusive-movies-ltd` (etiqueta `other` en Hugging Face) |
| Formato de pesos | Archivo numpy `.npz` (`row11_ising.npz`, 2.656 bytes), sin objetos serializados con pickle |

## Arquitectura y entrenamiento

El modelo define un operador de energia `H = -sum_q gamma_q X_q + sum_q h_q Z_q + sum_q<v J_uv Z_u Z_v` sobre 6 unidades (4 visibles, 2 ocultas) y las 15 aristas no dirigidas posibles. La distribucion visible se obtiene como marginal exacta `p(v) = sum_h <v,h| exp(-H)/Z |v,h>`, calculada mediante una unica descomposicion espectral de una matriz densa de 64x64. Las matrices de Pauli se emplean exclusivamente como bloques matriciales clasicos: no se uso hardware cuantico ni se reclama ventaja cuantica alguna.

El entrenamiento utiliza `HiddenUnitIsingTrainer`, descenso de gradiente por lotes completos sobre gradientes exactos derivados de la derivada de Frechet de `exp(-H)` (formula de Duhamel), con reduccion del paso por backtracking: solo se acepta un paso si la NLL no aumenta. No hay aproximaciones de cota, ni muestreo, ni diferencias finitas en la ruta de entrenamiento. Los datos son el nibble alto de cada byte del split de Tatoeba Arabic: 2.723.676 bytes de entrenamiento y 305.557 bytes de held-out, con suavizado de Laplace de 0,5 sobre las 16 configuraciones. El entrenamiento completo consta de 400 epocas con tasa de aprendizaje 0,1, en 8,3 segundos sobre CPU con numpy.

## Capacidades

- Estimacion de densidad sobre configuraciones de 4 bits (16 resultados posibles): asigna una probabilidad a cada nibble alto.
- Evaluacion de log-verosimilitud negativa exacta sobre distribuciones empiricas, sin muestreo.
- Marginalizacion exacta de unidades ocultas mediante diagonalizacion densa.
- Entrenamiento con gradientes exactos (derivada de Frechet / Duhamel) y backtracking.
- No genera texto, no realiza razonamiento, no ejecuta codigo ni matematicas simbolicas.
- No soporta tool calling, function calling ni flujos de agentes.
- No dispone de modo de razonamiento ni etiquetas think.
- No tiene capacidades de vision, audio ni multimodalidad.
- Capacidad multilingue limitada al arabe como estadistica de bytes; no hay modelado linguistico.

## Casos de uso

- Docencia de maquinas de Boltzmann: sirve para ilustrar en clase la energia de Ising con campo transversal y la marginalizacion exacta sobre un espacio de 64 estados, con un coste computacional trivial.
- Validacion de implementaciones de gradientes exactos: al conocerse la entropia empirica del marginal (1,5229401071384356 nats), se puede comprobar en segundos si un entrenador replica el resultado publicado.
- Analisis estadistico de corpus arabes: el modelo cuantifica la distribucion del nibble alto de los bytes de Tatoeba Arabic, util como diagnostico de sesgo de codificacion o de composicion del corpus.
- Pruebas de reproducibilidad en pipelines de investigacion: el checkpoint de 2.656 bytes con sha256 publicado permite verificar extremo a extremo la cadena datos-hashes-entrenamiento-metrica.
- Referencia de linea base en experimentos de densidad: cualquier modelo mas grande sobre el mismo marginal de 16 resultados puede compararse contra esta NLL de held-out (1,5408321597305479 nats).
- Prototipado de modelos inspirados en cuantica sin infraestructura cuantica: permite experimentar con campos transversales y acoplamientos en numpy puro antes de escalar a arquitecturas mayores.
- Auditoria de licencias y trazabilidad: al estar todo el codigo fuente referenciado con hashes de blob (`7c29487c`, `0d567121`), se puede auditar que el artefacto publicado corresponde al codigo declarado.

## Benchmarks y rendimiento

Los unicos datos publicados son metricas de ajuste de densidad sobre el marginal de 16 configuraciones, no comparables con benchmarks de lenguaje (MMLU, HumanEval, GSM8K) ni con otras filas del mismo estate.

| Metrica | Antes del entrenamiento | Despues del entrenamiento |
|---|---|---|
| NLL en held-out (nats por configuracion) | 2,772588722239781 | 1,5408321597305479 |
| Entropia cruzada en held-out (bits por configuracion) | 4,000 | 2,2229509156854927 |
| Distancia de variacion total en held-out | 0,6562513295043608 | 0,024892004773778877 |
| NLL de entrenamiento (nats) | 2,772588722239781 | 1,5425931164617726 |

La entropia empirica del marginal en held-out es 1,5229401071384356 nats (2,197 bits); el modelo entrenado queda 0,0179 nats (0,026 bits) por encima. El autor advierte explicitamente de que 27 parametros ajustando una distribucion de 16 resultados constituyen un ajuste sobreparametrizado por construccion, por lo que un buen ajuste es esperable y no debe interpretarse como una capacidad de benchmark.

## Requisitos de hardware

- VRAM: practicamente nula; el modelo ocupa 2.656 bytes en disco y la matriz a diagonalizar es de 64x64 en coma flotante de doble precision.
- GPU recomendadas: ninguna; el entrenamiento publicado se ejecuto en CPU con numpy en 8,3 segundos.
- Cabe en cualquier GPU consumer, e incluso en CPU de un solo nucleo sin problema.
- Opciones de despliegue: no hay servidores de inferencia aplicables (vLLM, llama.cpp, Ollama o TGI no soportan este formato). La carga se realiza con numpy: reconstruir `HiddenUnitIsingModel(4, 2, edges, initial_gamma=0.5)` y asignar `h`, `J` y `gamma` desde el `.npz`.
- Latencia y throughput: la evaluacion de la marginal exacta requiere una diagonalizacion de 64x64, del orden de microsegundos a milisegundos en CPU; no se publican cifras de latencia ni throughput.

## Comparativa con modelos similares

No se han publicado comparativas con modelos equivalentes en la informacion disponible. Como referencia estructural, este modelo no es comparable con modelos de lenguaje de ningun tamano: su tarea es el ajuste de una distribucion de 16 resultados, y el propio autor senala que las metricas de otras filas del estate (bits por byte, MSE sobre ventanas de bytes, entropia cruzada de clasificacion de nodos o de tokens enmascarados) no son comparables con esta.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MR-EX-ASI-Ising-Boltzmann-arz | 27 | No aplica | Densidad sobre 16 configuraciones de 4 bits | `exclusive-movies-ltd` | Hugging Face, `.npz` de 2.656 bytes |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde a prompts; solo puntua configuraciones de 4 bits.
- No es un resultado cuantico: no se uso hardware cuantico ni se reclama ventaja cuantica; las matrices de Pauli son bloques matriciales clasicos.
- No es un benchmark de capacidad: con 27 parametros sobre 16 resultados el ajuste esta sobreparametrizado por construccion.
- Un solo tamano y un solo split: 4 bits visibles, 2 unidades ocultas, sin inicializacion aleatoria (`h = J = 0`, `gamma = 0.5`); no se midieron otros tamanos ni particiones.
- Sesgos de datos: la distribucion aprendida refleja exclusivamente la composicion del split de Tatoeba Arabic utilizado; no hay evaluacion fuera de ese corpus.
- Riesgo de alucinacion: no aplica en el sentido habitual, pero el modelo no tiene mecanismo de calibracion fuera de la distribucion de entrenamiento.
- Licencia restrictiva: `exclusive-movies-ltd` (etiqueta `other`), con enlace a la cuenta del autor; no se detallan en la informacion disponible los terminos de uso comercial, por lo que deben consultarse antes de cualquier despliegue.
- Fecha de creacion y actualizacion declaradas en 2026-12-20; el repositorio registra 0 descargas y 0 likes, sin senales de adopcion ni mantenimiento.
- El pipeline no esta definido en Hugging Face y la libreria declarada es `numpy`, por lo que las herramientas estandar de inferencia no son aplicables.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/MR-EX-ASI-Ising-Boltzmann-arz
- Perfil del autor y licencia: https://huggingface.co/ExclusiveMoviesOfficial
- Codigo fuente referenciado en la model card (blobs `7c29487c` y `0d567121`): `neural_networks/generative/hidden_unit_ising_evaluation.py` y `neural_networks/generative/hidden_unit_ising_training.py` (no se proporciona URL directa en la informacion disponible)
- Checkpoint: `row11_ising.npz`, sha256 `a3ba61e010b619ef3a28f099e70ba6d2c9e9fed92dcb1e3998032a4639f15855`
- Hash de conteos de datos: `0f156c17c2a04746692e6ce26d1c6f545ab8cac96a33718f63ec2c640c2efd97`
