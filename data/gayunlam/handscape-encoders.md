# GayunLam/handscape-encoders

## Resumen

Handscape encoders es un conjunto de tres codificadores de entrada preentrenados en simulacion para el seguimiento de la pose y la forma de un objeto durante la manipulacion diestra dentro de la mano (in-hand manipulation). Lo desarrolla el usuario GayunLam y se publica en Hugging Face como pesos de PyTorch en formato safetensors, con una pipeline declarada de robotica y etiquetas de manipulacion diestra, tactil y nube de puntos.

El paquete incluye tres modulos independientes: un codificador de morfologia de mano con su decodificador de funcion de distancia con signo (7,72 M de parametros), un codificador tactil con su decodificador de deformacion (3,42 M) y un codificador de nube de puntos de objeto (3,86 M). El repositorio ocupa unos 0,1 GB y los archivos contienen state dicts planos en float32.

Su relevancia es limitada por el momento: el codigo que carga los pesos no es publico, no se ha evaluado ningun codificador con datos de sensores reales y no se concede licencia para los pesos. Aun asi, los resultados en simulacion son concretos y utiles como referencia para quien trabaje en percepcion tactil y estimacion de estado en manipulacion robotica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (codificadores con decodificadores asociados: SDF, deformacion) |
| Parametros totales | 7,72 M (morph) + 3,42 M (tactile) + 3,86 M (cloud) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en float32) |
| Idiomas soportados | No disponible (modelo de robotica, no linguistico) |
| Licencia | No disponible; el autor indica que no se concede licencia para los pesos |
| Formato de pesos | safetensors (state dicts planos de PyTorch, float32) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de los codificadores. Se describen como codificadores de entrada preentrenados en simulacion, cada uno acompanado de un decodificador: el de morfologia predice una funcion de distancia con signo de la mano, el tactil predice deformacion y el de nube de puntos procesa la geometria del objeto. Los pesos se distribuyen como state dicts de PyTorch en float32, sin codigo de carga publico.

Los datos de preentrenamiento varian por modulo. El codificador de morfologia se entreno durante 30k pasos con 11 manos reales y 1024 manos procedurales. El tactil se entreno 100k pasos con 4 manos y sensores virtuales aleatorizados. El de nube de puntos se entreno 100k pasos con 11.880 objetos y oclusion aleatoria. Las fuentes citadas incluyen modelos de proveedor de las manos, dex-urdf, SPIDER, Dexonomy (objetos DGN y Objaverse) y Google Scanned Objects. Parte de los datos esta bajo terminos no comerciales: el codificador de morfologia se entreno, entre otros, con un modelo de mano MANO (CC-BY-NC).

## Capacidades

- Codificacion de la morfologia de la mano a partir de su geometria, con decodificador de funcion de distancia con signo.
- Codificacion de senales tactiles con decodificador de deformacion de la superficie de contacto.
- Codificacion de nubes de puntos de objetos para estimar su forma.
- Seguimiento de pose y forma de objeto durante manipulacion diestra en simulacion.
- Generalizacion a manos procedurales no vistas: el codificador de morfologia mantiene el error en 32 manos procedurales no vistas.
- Robustez a oclusion aleatoria en el codificador de nube de puntos (entrenado con oclusion aleatoria).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingues.

## Casos de uso

- Estimacion de estado en manipulacion diestra simulada: usar los tres codificadores como entrada de un policy de control para seguir pose y forma del objeto dentro de la mano, aprovechando que el error de nube de puntos es de 0,39-0,42 mm en agarres registrados.
- Percepcion tactil en simulacion: emplear el codificador tactil para reconstruir la deformacion de la superficie en contactos con manos como Sharpa Wave o XHAND1, con IoU de contacto de 0,88 y 0,79 respectivamente.
- Modelado de morfologia de manos roboticas: usar el codificador de morfologia para obtener una representacion de la geometria de la mano y su SDF, con error de 0,49 mm dentro de 5 mm de la superficie, y aplicarlo a manos procedurales nuevas.
- Generacion de datos sinteticos de entrenamiento: combinar los decodificadores para producir pares de entrada-salida (tactil-deformacion, nube de puntos-forma) que alimenten el entrenamiento de policies en simulacion.
- Investigacion en transferencia sim-a-real: utilizar los codificadores como linea base en simulacion antes de portar el pipeline a sensores reales, dado que no hay evaluacion con datos reales.
- Evaluacion comparativa de sensores tactiles: medir el IoU de contacto por mano (Sharpa Wave, XHAND1, Allegro con XELA uSkin, Revo3) para decidir que configuracion de sensores conviene en un montaje simulado.
- Prototipado de estimacion de forma de objeto: usar el codificador de nube de puntos para reconstruir objetos con oclusion parcial en escenas de agarre.

## Benchmarks y rendimiento

| Modulo | Metrica | Resultado | Condiciones |
|---|---|---|---|
| morph | Error de SDF dentro de 5 mm de la superficie | 0,49 mm | 11 manos de entrenamiento y 32 manos procedurales no vistas |
| tactile | IoU de contacto (umbral 0,1 mm) | 0,88 (Sharpa Wave) | Movimientos reservados |
| tactile | IoU de contacto (umbral 0,1 mm) | 0,79 (XHAND1) | Movimientos reservados |
| tactile | IoU de contacto (umbral 0,1 mm) | 0,48 (Allegro con XELA uSkin) | Movimientos reservados |
| tactile | IoU de contacto (umbral 0,1 mm) | 0,83 (Revo3) | Movimientos reservados |
| cloud | Error mediano del objeto completo | 0,39-0,42 mm | Agarres registrados; objetos del conjunto de entrenamiento |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de estas metricas de simulacion. Ningun codificador se ha evaluado con datos de sensores reales.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja. Los tres modulos suman unos 15 M de parametros en float32 (aproximadamente 60 MB de pesos); en la practica caben en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU con al menos 1-2 GB de VRAM es suficiente, incluida una RTX 4090 o GPUs de gama de entrada.
- Cabe en GPU consumer: si, en practicamente todas.
- Opciones de despliegue: no se documentan. Al ser state dicts de PyTorch, la carga se hace con `safetensors.torch.load_file` tras descargar con `huggingface_hub`; no consta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de codificadores tactiles o de morfologia de mano preentrenados en simulacion con los que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Los pesos no tienen licencia concedida: el autor indica explicitamente que no se concede licencia y que hay que revisar los terminos de las fuentes.
- Parte del entrenamiento usa datos no comerciales: el codificador de morfologia se entreno con un modelo de mano MANO (CC-BY-NC), lo que condiciona el uso comercial.
- El codigo que carga los pesos no es publico, por lo que la integracion requiere reconstruir el pipeline de inferencia.
- Ningun codificador se ha evaluado con datos de sensores reales; todos los resultados son de simulacion.
- El codificador de morfologia se entreno con todas las manos reales evaluadas, de modo que su rendimiento en manos reales nuevas no esta medido.
- El codificador de nube de puntos se evaluo con objetos que formaban parte del conjunto de entrenamiento, lo que limita la validez de la metrica de 0,39-0,42 mm como medida de generalizacion.
- El rendimiento tactil es muy dependiente de la mano: el IoU cae a 0,48 en Allegro con XELA uSkin frente a 0,88 en Sharpa Wave.
- No hay informacion sobre sesgos, idiomas ni comportamiento fuera de la tarea de robotica; el modelo no es linguistico.
- No se documentan requisitos de version de PyTorch ni dependencias del codigo de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/GayunLam/handscape-encoders
- Repositorio de pesos: https://huggingface.co/GayunLam/handscape-encoders/tree/main
- No se han encontrado otros enlaces (papers, blogs, repositorios de codigo o demos) en la informacion disponible.
