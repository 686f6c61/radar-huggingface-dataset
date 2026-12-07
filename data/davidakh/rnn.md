# DavidAkh/RNN

## Resumen

RNN es un modelo de red neuronal recurrente publicado por DavidAkh en Hugging Face, concebido como linea base reproducible para tomografia de estados cuanticos mediante redes neuronales. Se trata de una implementacion propia de una GRU de dos capas con tamano oculto 256 y aproximadamente 0,8 millones de parametros, entrenada para reconstruir un estado cuantico oculto a partir de datos de medicion simulados. El autor lo presenta como reimplementacion de los metodos descritos por Carrasquilla et al. (Nature Machine Intelligence, 2019) e Hibat-Allah et al. (Physical Review Research, 2020), no como el codigo original de dichos autores.

El modelo forma parte del estudio Eidos, en el que se comparan cuatro aproximaciones (Eidos-1M, RNN, RBM-A1 y RBM-A4) sobre exactamente los mismos datos. Cada checkpoint del repositorio esta especializado en un unico estado cuantico y un unico numero de qubits, de modo que no es un modelo generativo de proposito general sino una familia de modelos cientificos de dominio muy restringido. El repositorio ocupa 0,1 GB y los pesos se distribuyen en formato safetensors en precision float32.

La relevancia actual es metodologica: sirve como referencia cuantitativa de fidelidad de reconstruccion frente a modelos mas expresivos como Eidos-1M o las maquinas de Boltzmann restringidas, y permite reproducir experimentos de tomografia cuantica neuronal en hardware Apple silicon mediante el framework MLX. No dispone de pipeline declarado, no reporta idiomas y no cuenta con descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente, GRU de 2 capas, tamano oculto 256 |
| Parametros totales | Aproximadamente 0,8 millones (unos 0,8M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en float32) |
| Idiomas soportados | No disponible (modelo cientifico sin procesamiento de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (float32), un checkpoint por estado y numero de qubits |

## Arquitectura y entrenamiento

La arquitectura es una GRU de dos capas con estado oculto de 256 unidades y alrededor de 0,8 millones de parametros, implementada en MLX y ejecutable en Mac con Apple silicon. El modelo aprende una funcion de onda neuronal: recorre la base computacional de 2^n amplitudes y asigna una amplitud (o amplitud positiva, segun la variante) a cada configuracion de espines, de manera que la red representa implicitamente el estado cuantico completo. La reconstruccion se realiza a partir de mediciones simuladas, siguiendo el enfoque de tomografia de estados cuanticos con redes neuronales.

El entrenamiento se efectua por separado para cada combinacion de estado y numero de qubits, con 100.000 mediciones y semilla 0, sobre los mismos datos empleados en el resto del estudio Eidos. El repositorio incluye, por cada modelo, el fichero `result.json` con la configuracion, la fidelidad alcanzada y el historial completo de entrenamiento, ademas del checkpoint seleccionado por perdida en validacion (`best_model.safetensors`). No se documentan en la informacion disponible detalles sobre regimen de optimizacion, numero de epocas, composicion exacta del dataset mas alla de las 100.000 mediciones ni uso de RLHF o DPO, que no aplican a este dominio.

## Capacidades

- Reconstruccion de estados cuanticos (tomografia) a partir de mediciones simuladas, devolviendo las 2^n amplitudes de la funcion de onda mediante `full_wavefunction`.
- Modelado de estados de espin concretos: GHZ, W, cadena de Ising critica, cadena de Heisenberg y W con fases ocultas.
- Escalado por numero de qubits: se proporcionan checkpoints para 4, 8, 12 y 16 qubits.
- Calculo de fidelidad de reconstruccion frente al estado objetivo, con valores registrados por configuracion.
- Ejecucion en Apple silicon mediante MLX, con carga de pesos en float32 desde safetensors.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso de proposito general, vision, audio ni generacion de texto en lenguaje natural.
- No dispone de capacidades multilingues ni de modo de razonamiento extendido.

## Casos de uso

- Reproduccion de resultados academicos: permite replicar las cifras de fidelidad del estudio Eidos sobre los mismos 100.000 disparos y semilla, sirviendo como referencia para validar implementaciones propias de tomografia neuronal.
- Linea base en comparativas de arquitecturas: al ser una GRU de 0,8M de parametros, se usa como cota inferior de rendimiento frente a Eidos-1M y las RBM, midiendo la ganancia real de modelos mas grandes en la misma tarea.
- Docencia y formacion en fisica cuantica computacional: el par `qst.states.make_state` y `qst.models.build_model` permite construir estados de prueba y visualizar la funcion de onda aprendida en un entorno controlado.
- Estudio del limite de representacion de estados con fases ocultas: la caida de fidelidad de 0,9992 (8 qubits) a 0,1179 (12 qubits) en el estado W con fases ocultas constituye un caso de analisis concreto sobre la dificultad de capturar signos y fases con una GRU.
- Prototipado rapido en portatiles Apple silicon: al ejecutarse con MLX y pesar 0,1 GB, permite iterar sobre experimentos de tomografia sin GPU dedicada ni infraestructura en la nube.
- Verificacion de pipelines de tomografia antes de escalar: sirve para comprobar la correccion del preprocesado de mediciones y del calculo de fidelidad con un modelo barato antes de lanzar entrenamientos con Eidos-1M.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son las fidelidades de reconstruccion (1,0 equivale a reconstruccion perfecta):

| Estado | 4 qubits | 8 qubits | 12 qubits | 16 qubits |
|---|---|---|---|---|
| GHZ | 1,0000 | 1,0000 | 1,0000 | 1,0000 |
| W | 0,9998 | 0,9998 | 0,9999 | 0,9998 |
| Cadena de Ising (critica) | 0,9999 | 0,9995 | 0,9992 | 0,9989 |
| Cadena de Heisenberg | 0,9995 | 0,9966 | 0,9946 | 0,9859 |
| W con fases ocultas | 0,9998 | 0,9992 | 0,1179 | 0,1190 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no aborda tareas de lenguaje.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para los pesos en float32 (0,8M de parametros, aproximadamente 3,2 MB de pesos) mas el coste de materializar las 2^n amplitudes; con 16 qubits son 65.536 amplitudes, manejables en memoria unificada.
- GPU recomendadas: no se requieren GPU dedicadas; el autor indica ejecucion en Mac con Apple silicon mediante MLX. No se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en cualquier GPU con mas de 1 GB de memoria, aunque la via soportada oficialmente es Apple silicon.
- Opciones de despliegue: MLX con el codigo del repositorio GitHub del autor (`qst.models`, `qst.states`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad destacada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RNN (este modelo) | ~0,8M | No aplica | 0,9859 en Heisenberg a 16 qubits; 0,1179 en W con fases ocultas a 12 qubits | MIT | Hugging Face y GitHub del autor |
| Eidos-1M | No disponible | No aplica | No disponible en la informacion | No disponible | Estudio Eidos (GitHub del autor) |
| RBM-A1 | No disponible | No aplica | No disponible en la informacion | No disponible | Estudio Eidos (GitHub del autor) |
| RBM-A4 | No disponible | No aplica | No disponible en la informacion | No disponible | Estudio Eidos (GitHub del autor) |

Los tres comparadores pertenecen al mismo estudio y se entrenaron sobre datos identicos, pero la informacion proporcionada no incluye sus parametros ni sus fidelidades, por lo que la comparacion cuantitativa completa debe consultarse en el repositorio GitHub del autor.

## Limitaciones y advertencias

- Cada checkpoint reconstruye un unico estado cuantico y un unico numero de qubits; no es un modelo generalizable a otros estados ni a otros tamanos sin reentrenar.
- Fidelidad muy degradada en el estado W con fases ocultas a partir de 12 qubits (0,1179 y 0,1190), lo que evidencia una limitacion estructural de la GRU para capturar fases relativas.
- Dependencia estricta del codigo del repositorio GitHub y del framework MLX; no funciona como un modelo autonomo cargable con transformers.
- Requiere hardware Apple silicon para la via soportada; no se documenta compatibilidad con CUDA.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no debe evaluarse con benchmarks de NLP.
- Riesgo de alucinacion no aplica en el sentido habitual, pero si existe riesgo de extrapolacion incorrecta si se usa fuera del rango de qubits y estados entrenados.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia MIT, que permite uso comercial y modificacion con atribucion; aun asi, el autor declara explicitamente que no es el codigo original de Carrasquilla et al. ni de Hibat-Allah et al., por lo que la citacion academica debe dirigirse a los trabajos originales y al estudio Eidos.
- El repositorio no declara pipeline, idiomas ni descargas, lo que refleja un caracter experimental y no un artefacto listo para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/DavidAkh/RNN
- Repositorio de codigo y resultados del estudio Eidos: https://github.com/davidakh/Quantum-Tomography
- Paper de referencia (Carrasquilla et al., Nature Machine Intelligence 1, 155, 2019): no disponible en la informacion proporcionada
- Paper de referencia (Hibat-Allah et al., Physical Review Research 2, 023358, 2020): no disponible en la informacion proporcionada
