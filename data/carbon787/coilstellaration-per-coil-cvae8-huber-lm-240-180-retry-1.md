# Carbon787/coilstellaration-per-coil-cvae8-huber-lm-240-180-retry-1

## Resumen
El modelo `coilstellaration-per-coil-cvae8-huber-lm-240-180-retry-1`, desarrollado por el usuario Carbon787, es un VAE condicional (CVAE) por bobina disenado para el problema de CoilStellaration: la generacion y refinamiento de la geometria de bobinas magneticas en configuraciones de fusión estelarator. El modelo predice los coeficientes de Fourier y la corriente de cada bobina condicionado por la frontera del plasma, cuatro objetivos de ingenieria, la topologia y la ranura (slot) de la bobina, usando un latente gaussiano de ocho dimensiones independiente por ranura.

La innovacion principal es un esquema de dos intentos ("retry") con semillas PCG64 fijas embebidas en el grafo ONNX: un primer muestreo con hasta 240 actualizaciones de Levenberg-Marquardt (seed 87032) y, si la peor relacion estimada entre error de campo, curvatura y las dos restricciones de holgura supera uno, un segundo muestreo con hasta 180 actualizaciones (seed 93417), reteniendo el de menor peor relacion. El modelo se distribuye como ONNX autocontenido con las semillas fijas, lo que garantiza reproducibilidad bit a bit en inferencia.

Es relevante por su caracter de entrada de referencia para el benchmark CoilStellaration, un problema de optimizacion inversa con restricciones fisicas duras (error de campo, curvatura, holguras). El repositorio es de 0.0 GB, sin descargas ni likes, y la model card no documenta resultados de benchmarks oficiales, por lo que su evaluacion publica queda pendiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conditional VAE (CVAE) por bobina con decodificador compartido y solver LM integrado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo geometrico, no de texto) |
| Tipos de cuantizacion | no disponible (formato ONNX, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento
La arquitectura es un VAE condicional con decodificador compartido por bobina. Cada ranura usa un latente estandar normal independiente de ocho dimensiones; el decodificador condiciona sobre la frontera del plasma, cuatro objetivos de ingenieria, la topologia y el indice de ranura, y predice los coeficientes de Fourier y la corriente de la bobina. Para el refinamiento se retienen los modos de Fourier de -6 a +6 y se normalizan las corrientes activas por su valor absoluto medio.

El CVAE se entreno sobre 145.164 disenos de forma variable. La funcion de reconstruccion usa Huber con umbral de una unidad estandarizada y coeficiente KL de dos. El checkpoint seleccionado corresponde a la actualizacion 43.000, elegida mediante energia de validacion con cuatro muestreos. La seleccion de hiperparametros uso 51 casos de desarrollo provenientes de particiones de frontera del lado de entrenamiento; la comparacion publica de 102 casos se realizo despues de congelar la seleccion. El solver LM nativo y el verificador de frontera estan adaptados de `a-hernandez/coilstellaration-net-lm` bajo licencia MIT, y la representacion de bobina sigue el MLP por bobina publicado por Proxima Fusion. Los topes de actualizacion (240 y 180) coinciden con la entrada de referencia de forma variable.

## Capacidades
- Prediccion de coeficientes de Fourier y corriente por bobina condicionada por geometria de plasma y objetivos de ingenieria.
- Muestreo latente gaussiano de ocho dimensiones por ranura, con independencia entre bobinas.
- Refinamiento iterativo mediante Levenberg-Marquardt con hasta 240 y 180 actualizaciones en dos intentos.
- Mecanismo de reintento con semillas fijas (87032 y 93417) embebidas en el grafo ONNX para reproducibilidad.
- Verificacion de restricciones fisicas: error de campo, curvatura y dos holguras de separacion.
- Soporte de formas fijas y variables en la misma entrada de benchmark.
- No soporta tool calling, agentes, texto, vision ni audio; es un modelo geometrico especializado.

## Casos de uso
- Optimizacion inversa de bobinas en diseno de estelarators: dado un contorno de plasma y objetivos de ingenieria, el modelo genera geometrias de bobina candidatas y las refina con LM para minimizar el error de campo.
- Exploracion de espacio de diseno: el muestreo latente de ocho dimensiones permite generar familias de configuraciones de bobinas sin reentrenar, util para estudios de sensibilidad.
- Verificacion de factibilidad fisica: el verificador de frontera integrado evalua curvatura y holguras, descartando disenos inviables antes de simulaciones de mayor coste.
- Generacion de inicializaciones para solvers de mayor fidelidad: las salidas del CVAE pueden servir como punto de partida para optimizadores magnetohidrodinamicos externos.
- Benchmark CoilStellaration: entrada de referencia para comparar metodos en las pistas de forma fija y variable.
- Reproducibilidad en pipelines cientificos: al tener semillas fijas en el grafo ONNX, los resultados son deterministas, adecuado para validacion y auditoria.
- Prototipado rapido en CPU/GPU consumer: al ser ONNX de 0.0 GB, puede desplegarse en entornos ligeros para pruebas de concepto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que la evaluacion oficial proviene del benchmark independiente y que se realizo una comparacion publica de 102 casos tras congelar la seleccion, pero no se incluyen cifras numericas en la informacion proporcionada.

## Requisitos de hardware
- VRAM estimada: no disponible; el tamano del repo es 0.0 GB, lo que sugiere un modelo muy ligero (probablemente < 100 MB), pero no se confirma.
- GPU recomendadas: no disponible; por el tamano, es probable que quepa en cualquier GPU consumer, pero no hay datos oficiales.
- Cabe en GPU consumer: probablemente si, dado el tamano del repo, aunque no se especifica.
- Opciones de despliegue: ONNX Runtime (formato nativo), potencialmente con aceleracion CUDA o CPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| coilstellaration-per-coil-cvae8-huber-lm-240-180-retry-1 | no disponible | no aplica | no disponible | MIT | Hugging Face (ONNX) |
| a-hernandez/coilstellaration-net-lm | no disponible | no aplica | no disponible | MIT | Hugging Face |
| MLP por bobina de Proxima Fusion | no disponible | no aplica | no disponible | no disponible | Referencia en model card |

No se dispone de datos numericos de rendimiento para ninguno de los comparables en la informacion proporcionada.

## Limitaciones y advertencias
- Sin resultados de benchmarks publicados en la informacion disponible; el rendimiento real frente a alternativas no esta cuantificado.
- Repositorio sin descargas ni likes, lo que reduce la validacion comunitaria.
- Las semillas fijas embebidas en el grafo ONNX limitan la diversidad de muestreo: el modelo no explora el espacio latente de forma estocastica en inferencia.
- Es un modelo geometrico especializado; no sirve para tareas de lenguaje, codigo, vision ni agentes.
- La seleccion de hiperparametros uso 51 casos de desarrollo y la comparacion publica se hizo tras congelar la seleccion, lo que mitiga pero no elimina el riesgo de sobreajuste al benchmark.
- Dependencia de la representacion de bobina de Proxima Fusion y del solver de `a-hernandez/coilstellaration-net-lm`; cambios en esas dependencias pueden afectar la reproducibilidad.
- Licencia MIT permite uso comercial, pero el autor no documenta restricciones adicionales ni sesgos conocidos.
- No se documentan idiomas ni sesgos porque el modelo no opera sobre texto.

## Enlaces
- Hugging Face: https://huggingface.co/Carbon787/coilstellaration-per-coil-cvae8-huber-lm-240-180-retry-1
- Solver LM de referencia: https://huggingface.co/a-hernandez/coilstellaration-net-lm/tree/f731426d0018617d100332691b1054d390c74c20
- Entrada de referencia de forma variable: https://huggingface.co/a-hernandez/coilstellaration-net-lm/tree/0f1fdf0c7abe0e84782c07f96917eb6a0471600c
- Dataset: proxima-fusion/coilstellaration (referenciado en la model card)
