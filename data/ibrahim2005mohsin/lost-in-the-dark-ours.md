# Ibrahim2005Mohsin/lost-in-the-dark-ours

## Resumen

`lost-in-the-dark-ours` es un modelo de política para exploración robóxima autónoma en laberintos, publicado por Ibrahim Mohsin (usuario `Ibrahim2005Mohsin`) como parte de un proyecto universitario que compara tres artículos de exploración. Se trata de un ajuste fino (*finetune*) del modelo Large-Scale de Cao et al. (IEEE RA-L 2024), entrenado con aprendizaje por refuerzo (soft actor-critic) sobre 5.401 laberintos de los autores originales, 200 de los cuales se reservaron como conjunto de prueba.

Su particularidad es que el ajuste se realizó sobre laberintos cuyas paredes cambian durante la ejecución (en la mitad de los episodios se eliminaron o rompieron entre 3 y 6 paredes). El propio autor reconoce en la model card que el entrenamiento adicional **no mejoró de forma medible** los resultados respecto al original, y publica el modelo para que el resultado pueda verificarse. El modelo se distribuye en formato ONNX, con licencia MIT y orientado exclusivamente a inferencia de política en simulador.

No es un modelo de lenguaje: carece de parámetros de lenguaje natural, contexto textual o capacidades generativas. Es una red neuronal que produce log-probabilidades sobre un conjunto de movimientos posibles a partir de una representación en grafo del mapa explorado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política sobre grafo (entrada `node_inputs` [1, n, 4], `edge_mask` [1, n, n], `current_index`, `edge_inputs`, `edge_padding_mask`); salida `logp` [1, 20] |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (n depende del grafo del mapa; el README no fija un valor máximo) |
| Tipos de cuantizacion | no disponible (distribucion en float32/ONNX; sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (modelo sin componente de lenguaje) |
| Licencia | MIT (derivado de trabajo con copyright de MARMot Lab @ NUS-ME) |
| Formato de pesos | ONNX (`ours.onnx`) |

## Arquitectura y entrenamiento

El modelo es una política neuronal que opera sobre una representación en grafo del mapa construido por el simulador del autor. La entrada combina nodos con cuatro atributos normalizados (posición `x/640`, `y/640`, utilidad `utility/50` y flag `visited`), una máscara de aristas (`edge_mask`, 0 donde existe arista y 1 en caso contrario), el índice del nodo actual del explorador, las posibles acciones (`edge_inputs`, 20 slots) y su máscara de relleno. La salida es un vector `logp` de dimensión 20 con la log-probabilidad de cada movimiento. Es decir, se trata de una red de política de decisión sobre grafo, coherente con el enfoque de exploración a gran escala de Cao et al.

El entrenamiento usa soft actor-critic con un crítico que tiene acceso al mapa verdadero, y se realizó durante 1.000 episodios de práctica (7.808 actualizaciones), aproximadamente 2 horas en una Google Colab T4. En la mitad de los episodios se eliminaron o rompieron entre 3 y 6 paredes para simular entornos dinámicos. Se entrenó sobre 5.401 laberintos de los autores originales, reservando 200 para evaluación. Respecto al original, el autor introduce un cambio en la heurística de fronteras: se ignoran los puntos que muestran menos de 4 nuevos puntos de frontera (el original usaba 5).

## Capacidades

- Planificación de política de exploración sobre mapas en grafo para robots en laberintos.
- Decisiones discretas de movimiento sobre un máximo de 20 acciones candidatas por paso, expresadas como log-probabilidades.
- Manejo de entornos con cambios topológicos (paredes eliminadas o rotas durante la ejecución).
- Filtrado de fronteras de baja utilidad mediante el umbral configurado (4 puntos de frontera).
- Inferencia vía `onnxruntime`, compatible con el simulador del propio repositorio.
- Evaluación reproducible frente a los 200 laberintos reservados.
- No soporta tool calling, agentes multi-paso en texto, visión, audio ni capacidades multilingües.

## Casos de uso

- **Exploración robótica en mapas desconocidos:** el modelo decide el siguiente movimiento en función de la utilidad de las fronteras y de las aristas disponibles; su salida en log-probabilidad permite muestrear rutas o seleccionar la acción más probable en un bucle de control.
- **Simulación comparativa de artículos de investigación:** al incluir el simulador y los laberintos reservados, permite reproducir la comparativa entre tres artículos de exploración y verificar que el ajuste adicional no aporta mejora medible.
- **Prueba de robustez ante cambios de topología:** los laberintos con paredes eliminadas o rotas reproducen escenarios de derrumbe o apertura de pasadizos; el modelo se emplea para medir la tasa de finalización en esos casos.
- **Referencia para investigación en RL aplicado a robótica:** su código de entrenamiento (soft actor-critic con crítico que ve el mapa real) sirve como plantilla reutilizable para experimentos similares con presupuesto reducido (2 horas en T4).
- **Despliegue ligero en ONNX Runtime:** al estar en ONNX y tener pesos de tamaño reducido (el repo ocupa 0,0 GB en el momento de la ficha), es adecuado para integraciones de bajo coste en pipelines de simulación o en sistemas embebidos con ONNX Runtime.
- **Evaluación de heurísticas de fronteras:** permite comparar en tiempo de ejecución umbrales 4 frente a 5 sin reentrenamiento, tal como muestra la tabla de resultados del autor.

## Benchmarks y rendimiento

Resultados en los 200 laberintos reservados por el autor:

| Version | Laberintos cambiados finalizados | Laberintos sin cambios finalizados |
|---|---|---|
| Original (umbral 5) | 195 | 199 |
| Original, umbral 4, sin entrenamiento | 197 | 198 |
| Este modelo (umbral 4) | 198 | 198 |

El autor indica que la diferencia entre las dos últimas filas es estadísticamente despreciable y que las rutas son aproximadamente un 1 % más largas que las del original. También advierte que los laberintos reservados se excluyeron de su entrenamiento, pero que los autores originales podrían haber incluido esos mapas en el entrenamiento del modelo base, y que este modelo no se ha probado en los 300 laberintos de test propios. No hay datos de MMLU, HumanEval ni GSM8K al tratarse de un modelo de refuerzo para robótica.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el entrenamiento mencionado se realizó en una Google Colab T4 (16 GB), y la inferencia en ONNX Runtime sobre entradas pequeñas (`node_inputs` [1, n, 4]) es ligera.
- GPU recomendadas: no disponibles; por el coste de entrenamiento documentado, una T4 o una RTX 30xx/40xx son suficientes para inferencia.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer con soporte ONNX Runtime; el tamaño real del fichero `.onnx` no se indica en la información disponible (el repo figura con 0,0 GB).
- Opciones de despliegue: `onnxruntime` (Python), con dependencias `numpy`, `scipy`, `pillow` y `huggingface_hub`; no se documentan servidores de inferencia tipo vLLM, TGI, Ollama o llama.cpp por no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles; el README no reporta tiempos por decisión ni pasos por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (laberintos cambiados/sin cambios) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Original (Cao et al., umbral 5) | Política RL sobre grafo, RA-L 2024 | no disponible | no disponible | 195 / 199 | no disponible en la información | Código en marmotlab/large-scale-DRL-exploration; pesos no constan |
| Original con umbral 4, sin entrenamiento | Variante | no disponible | no disponible | 197 / 198 | no disponible | Configuración del mismo código original |
| Este modelo (`lost-in-the-dark-ours`) | Finetune SAC en ONNX | no disponible | no disponible | 198 / 198 | MIT | Hugging Face, `ours.onnx` |
| Lost in the Dark Large-Scale (`Ibrahim2005Mohsin/lost-in-the-dark-large-scale`) | Modelo base del autor | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No hay datos de parámetros ni de contexto en la información disponible para ninguno de los modelos de la categoría.

## Limitaciones y advertencias

- El autor reconoce que el entrenamiento adicional **no aporta una mejora medible** frente al original con el mismo umbral de fronteras (198 frente a 197 en laberintos cambiados, 198 frente a 198 en sin cambios).
- Las rutas son aproximadamente un 1 % más largas que las del original.
- El modelo no se ha evaluado en los 300 laberintos de test propios del proyecto; solo en los 200 reservados de los autores originales.
- Posible solapamiento con los datos de entrenamiento del modelo base: el propio README advierte que los autores originales podrían haber entrenado con los laberintos reservados.
- La inferencia requiere un grafo generado por el simulador del proyecto; no es un modelo autónomo y necesita integrarse con el pipeline `darklab`.
- No soporta lenguaje natural, visión ni tool calling; cualquier uso como asistente general sería incorrecto.
- Licencia MIT, pero derivada de código y trabajo con copyright de MARMot Lab @ NUS-ME; conviene revisar el fichero `LICENSE` antes de uso comercial.
- Repositorio sin descargas ni likes en el momento de la ficha (0/0), publicado el 26 de diciembre de 2026: no hay evidencia de uso en producción ni soporte comunitario.
- Falta documentación sobre tamaños de grafo máximos (`n`), número de parámetros de la red y latencias; conviene validar el rendimiento en el entorno objetivo antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/Ibrahim2005Mohsin/lost-in-the-dark-ours
- Modelo base: https://huggingface.co/Ibrahim2005Mohsin/lost-in-the-dark-large-scale
- Paper de referencia: https://doi.org/10.1109/LRA.2024.3379804
- Código de los autores originales: https://github.com/marmotlab/large-scale-DRL-exploration
- Proyecto y código del autor: https://github.com/ibrahimmohsin2005/lost-in-the-dark
- Demo de carrera 3D: https://ibrahimmohsin2005.github.io/lost-in-the-dark/
