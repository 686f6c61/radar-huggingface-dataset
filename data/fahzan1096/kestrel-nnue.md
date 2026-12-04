# Fahzan1096/kestrel-nnue

## Resumen

kestrel-nnue es un conjunto de pesos NNUE (red neuronal para evaluación de posiciones) para rkestrel, un motor de ajedrez escrito en Rust que funciona solo con la biblioteca estándar y sin dependencias externas. Lo desarrolla Fahzan1096 y se distribuye a través de Hugging Face con el identificador Fahzan1096/kestrel-nnue. No se trata de un modelo de lenguaje: es una red neuronal específica para ajedrez que evalúa posiciones y sustituye a la función de evaluación clásica de un motor de búsqueda alfa-beta.

El modelo se ha entrenado mediante destilación de Stockfish 17: una red estudiante se ajusta con etiquetas (centipeones relativos al lado que mueve) generadas por el motor de referencia. El resultado es un fichero de pesos de 426 KB denominado `weights-sf-distilled.bin`, con una arquitectura muy compacta: 768 planos de entrada por acumulador de lado (128 unidades), una capa oculta de 128 unidades y una capa de salida.

Su relevancia es acotada pero clara para el nicho de motores de ajedrez ligeros: demuestra que una red de menos de medio megabyte, destilada de Stockfish, reduce el RMSE de validación de 390 cp (etiquetas de self-play) a 170,5 cp, manteniendo un rendimiento de 178k nps en el benchmark interno del motor. Es un artefacto de investigación reproducible más que un producto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NNUE (red neuronal de evaluación para ajedrez); entrada de 768 planos por lado, acumulador de 128 unidades, una capa oculta de 128 unidades y una capa de salida |
| Parametros totales | no disponible (pesos en fichero de 426 KB; recuento exacto no publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (formato binario propietario `.bin` del motor rkestrel) |
| Idiomas soportados | no aplica (modelo de ajedrez) |
| Licencia | other (ver limitaciones) |
| Formato de pesos | binario propietario `weights-sf-distilled.bin` (426 KB); no safetensors ni GGUF |

## Arquitectura y entrenamiento

La red sigue el esquema NNUE habitual en motores de ajedrez: la posición se codifica en 768 planos de entrada por lado (representación de piezas y casillas), se acumula en 128 unidades por lado, se combina en una capa oculta de 128 unidades y se proyecta a una salida escalar que representa la evaluación en centipeones relativa al lado que mueve. El motor rkestrel está escrito en Rust usando únicamente la biblioteca estándar, sin dependencias, y la inferencia de la red se integra en su búsqueda alfa-beta.

El entrenamiento es una destilación desde Stockfish 17: el conjunto de datos (Fahzan1096/kestrel-sf-distill) contiene posiciones etiquetadas por Stockfish, y la red estudiante se ajusta con Adam, recorte de gradiente de 5,0, decaimiento de pesos de 1e-4, tamaño de lote 256, tasa de aprendizaje 1,5e-4 y 8 épocas por ronda de ajuste fino. Cada ronda se valida antes de desplegar: solo se adopta el modelo si mejora el RMSE de validación con hash estable. El pipeline de entrenamiento vive en `train_pipeline.py` del repositorio del motor.

## Capacidades

- Evaluación estática de posiciones de ajedrez en centipeones relativos al lado que mueve.
- Integración con la búsqueda alfa-beta del motor rkestrel mediante el protocolo UCI (`rkestrel --weights weights-sf-distilled.bin --uci`).
- Sustitución de la función de evaluación clásica del motor por una red entrenada con etiquetas de Stockfish 17.
- Verificación táctica: el autor reporta `--tactics` correcto (tres mate-en-1 y un mate-en-2).
- Verificación de integridad: `--perft` y `--hashcheck` en verde según la model card.
- Rendimiento de benchmark de 178k nps en la máquina del autor.
- No soporta tool calling, agentes, generación de texto, visión ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Motor de ajedrez de bolsillo para entornos embebidos: al ocupar 426 KB y no tener dependencias, puede integrarse en aplicaciones Rust con presupuesto de memoria mínimo, usando el binario rkestrel como motor UCI.
- Análisis de partidas en herramientas locales: combinado con una GUI compatible con UCI, permite evaluar posiciones y sugerir jugadas sin conexión a servicios externos.
- Investigación sobre destilación de motores de ajedrez: el pipeline y los pesos sirven para reproducir el experimento de destilar Stockfish 17 en una red de 128 unidades y medir la brecha de RMSE (390 cp a 170,5 cp).
- Pruebas de integración de motores UCI: útil como motor de referencia ligero en suites de test que validan el protocolo UCI, perft y hash de tablas.
- Enseñanza de NNUE: el tamaño reducido y el código en Rust sin dependencias facilitan explicar la codificación de entrada, los acumuladores y la inferencia en un curso o taller.
- Benchmarking de hardware: con 178k nps reportados, sirve como carga de trabajo reproducible para comparar rendimiento de CPU en tareas de búsqueda con evaluación neuronal.
- Bot de ajedrez para servidores de bajo consumo: su huella mínima permite desplegarlo en instancias pequeñas o contenedores ligeros para partidas informales, aceptando un nivel de juego modesto.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| RMSE de validación con etiquetas de self-play | 390 cp |
| RMSE de validación con etiquetas de Stockfish (tras destilar) | 170,5 cp |
| Benchmark interno (`bench`) | 178k nps |
| Tácticas (`--tactics`) | correcto (mate-en-1 x3, mate-en-2) |
| Perft y hashcheck | correctos |

El autor menciona un A/B de 12 partidas contra Stockfish con nivel de habilidad 3 (400 ms para rkestrel, profundidad ~3 de Stockfish) documentado en AGENTS.md del repositorio, pero no se proporcionan los resultados numéricos de ese enfrentamiento en la información disponible. No se han publicado resultados de benchmarks estándar de ajedrez (Elo, SPRT, CCRL) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es en CPU y los pesos ocupan 426 KB en disco.
- GPU recomendadas: no aplica; el motor rkestrel es CPU-only según la información disponible.
- GPU de consumo: irrelevante para este modelo; cualquier CPU moderna puede ejecutarlo.
- Memoria RAM: mínima, muy por debajo de 1 GB para el motor y los pesos.
- Opciones de despliegue: binario rkestrel con `--uci` y el fichero `weights-sf-distilled.bin`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: 178k nps en el benchmark del autor; el tiempo por jugada depende de la gestión de tiempo configurada en la GUI o el cliente UCI (el A/B usó 400 ms por jugada para rkestrel).

## Comparativa con modelos similares

| Modelo | Tipo | Tamano de pesos | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kestrel-nnue (este) | NNUE para motor Rust sin dependencias | 426 KB | Destilación de Stockfish 17 | other | Hugging Face, repo GitHub |
| Redes NNUE de Stockfish | NNUE para Stockfish | no disponible en la informacion | Entrenamiento propio y datos de Stockfish | GPLv3 (Stockfish) | Repos oficiales de Stockfish |
| Redes NNUE de motores ligeros (p. ej. variantes tipo nodchi) | NNUE para motores pequeños | no disponible en la informacion | Diversas | variable | Repositorios de cada proyecto |

No se dispone de datos comparativos de fuerza (Elo) ni de RMSE de las alternativas en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural ni soporta tool calling; cualquier uso fuera de la evaluación de ajedrez no está soportado.
- La licencia es "other" sin texto adicional en la información disponible; antes de un uso comercial hay que consultar el repositorio del autor para conocer los términos exactos.
- El RMSE de validación de 170,5 cp sigue siendo alto en términos absolutos; la red es una aproximación destilada, no una copia de la evaluación de Stockfish 17.
- Los resultados de fuerza son preliminares: el A/B de 12 partidas contra Stockfish nivel 3 es una muestra muy pequeña y no equivale a una calibración Elo.
- El formato de pesos es binario propietario del motor rkestrel; no es portable a otros motores sin conversión.
- Solo se ha validado en la máquina del autor; el rendimiento de 178k nps puede variar según la CPU.
- Riesgo de sobreajuste a la distribución de posiciones del dataset de destilación; el autor mitiga con validación por hash, pero no se documentan análisis de sesgo posicional.
- No hay información sobre sesgos (en el sentido de modelos de lenguaje) ni sobre idiomas, porque no aplican a este artefacto.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Fahzan1096/kestrel-nnue
- Dataset de destilación: https://huggingface.co/datasets/Fahzan1096/kestrel-sf-distill
- Repositorio del motor rkestrel: https://github.com/fahzan1296/kestrel
- Documentación del A/B y pipeline (AGENTS.md, dentro del repositorio): https://github.com/fahzan1296/kestrel/blob/main/AGENTS.md (ruta indicada por el autor; no verificada)
- Stockfish 17 (motor de referencia para la destilación): https://stockfishchess.org/
