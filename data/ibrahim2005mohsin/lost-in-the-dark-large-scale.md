# Ibrahim2005Mohsin/lost-in-the-dark-large-scale

## Resumen

`Ibrahim2005Mohsin/lost-in-the-dark-large-scale` es una red de politica (policy network) para exploracion autonoma de robots en laberintos 2D desconocidos, distribuida en formato ONNX. No es un modelo entrenado por el autor del repositorio: se trata de la red de politica publicada por los autores del articulo "Deep Reinforcement Learning-Based Large-Scale Robot Exploration" (MARMot Lab, National University of Singapore), convertida a ONNX para ejecutarla tanto en Python como en navegador web, sin reentrenamiento.

La tarea que resuelve es la exploracion y mapeo de un laberinto 2D desconocido minimizando la distancia recorrida. La red pertenece a la misma familia que ARiADNE y se entrena con un critico que tiene acceso al mapa verdadero completo (entrenamiento con informacion privilegiada), lo que permite aprender politicas de exploracion mas eficientes que las basadas solo en observaciones parciales.

Su relevancia practica es acotada pero concreta: es un artefacto pequeno (1.450.624 parametros, 6,0 MB) y ligero, facil de integrar en simuladores, pipelines de investigacion en robotica y demostraciones web, y ofrece resultados medidos sobre 300 laberintos de prueba con distintos regimenes de perturbacion del entorno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de politica basada en grafo (familia ARiADNE), entrenada con Soft Actor-Critic y critico con acceso al mapa verdadero |
| Parametros totales | 1.450.624 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica; entrada por grafo de nodos y aristas) |
| Tipos de cuantizacion | no disponible (pesos ONNX en float32; sin variantes cuantizadas publicadas) |
| Idiomas soportados | no disponible (modelo de control numerico, sin capacidades linguisticas) |
| Licencia | MIT (copyright MARMot Lab @ NUS-ME) |
| Formato de pesos | ONNX (`large.onnx`, 6,0 MB) |

## Arquitectura y entrenamiento

La red es una politica de exploracion basada en grafo del mismo tipo que ARiADNE. Recibe un grafo construido a partir del mapa parcial que el robot ha descubierto: `node_inputs` (float32, forma `[1, n, 4]`) con las coordenadas normalizadas del nodo (x/640, y/640), la utilidad (utility/50) y el indicador de visitado; `edge_mask` (float32, `[1, n, n]`) con 0 donde existe arista y 1 en caso contrario; `current_index` (int64, `[1, 1, 1]`) con el nodo actual del explorador; `edge_inputs` (int64, `[1, 1, 20]`) con el nodo del explorador, sus movimientos y relleno de ceros; y `edge_padding_mask` (int64, `[1, 1, 20]`) con 1 en la posicion 0 y en las ranuras no usadas. La salida es `logp` (float32, `[1, 20]`): el logaritmo de la probabilidad de cada movimiento candidato.

El entrenamiento se realizo con Soft Actor-Critic y un critico que observa el mapa verdadero completo durante el entrenamiento, una forma de aprendizaje con informacion privilegiada (privileged information) que no esta disponible en inferencia. La model card no detalla el numero de tokens, el tamano del dataset de entrenamiento ni la composicion de los entornos de entrenamiento; indica unicamente que la red fue entrenada por los autores del articulo IEEE RA-L y que este repositorio se limita a la conversion a ONNX. El modelo no dispone de fases de RLHF ni DPO, al no ser un modelo de lenguaje.

## Capacidades

- Seleccion de movimientos en un grafo de exploracion 2D: emite log-probabilidades sobre hasta 20 movimientos candidatos.
- Exploracion autonoma de laberintos desconocidos minimizando la distancia recorrida.
- Robustez ante cambios del entorno durante la ejecucion: la model card reporta resultados con muros eliminados y muros destruidos a mitad de recorrido.
- Ejecucion en Python mediante `onnxruntime` y en navegador web (formato ONNX).
- Integracion con el simulador del proyecto *Lost in the Dark*, que construye el grafo de entrada a partir del mapa del explorador.
- Sin capacidades de generacion de texto, razonamiento linguistico, codigo, vision, audio ni tool calling: es un modelo de control numerico.

## Casos de uso

- Simulacion e investigacion en robotica: ejecutar la politica en el simulador del proyecto para reproducir los resultados de exploracion y comparar variantes de politica sobre los mismos laberintos.
- Demostracion web interactiva: gracias al formato ONNX, la politica puede cargarse en un navegador y usarse en la carrera 3D publicada por el proyecto sin infraestructura de servidor.
- Benchmarking de exploracion: usar la red como linea base frente a otras politicas (por ejemplo, heuristicas de frontera o redes de la misma familia) sobre los 300 laberintos de prueba con las mismas reglas de finalizacion.
- Estudio de robustez: evaluar el comportamiento de la politica cuando el mapa cambia a mitad de ejecucion (muros eliminados o destruidos), un escenario directamente cubierto por las metricas publicadas.
- Pruebas de integracion en pipelines de robotica: al pesar 6,0 MB y ejecutarse en CPU con `onnxruntime`, es adecuada para pruebas de humo y validacion de interfaces de observacion-accion en entornos de desarrollo.
- Docencia y prototipado: ejemplo compacto de aprendizaje por refuerzo con informacion privilegiada y de despliegue de politicas en ONNX, con codigo y pruebas publicados en el repositorio del proyecto.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre 300 laberintos de prueba con sensor de 80 px, promediando rutas sobre los laberintos que todos los exploradores comparados completaron. Se advierte de que usan el simulador y la regla de finalizacion del propio proyecto, por lo que difieren de las cifras del articulo.

| Escenario | Laberintos completados | Ruta media (px) |
|---|---|---|
| Muros sin cambios | 99,3% | 1177 |
| Muros eliminados a mitad de recorrido | 87,0% | 1186 |
| Muros destruidos a mitad de recorrido | 99,3% | 1184 |
| Ambos (eliminados y destruidos) | 94,7% | 1190 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de benchmarks estandar de modelos de lenguaje, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no disponible como requisito de GPU; el modelo pesa 6,0 MB en float32 y se ejecuta en CPU con `onnxruntime`.
- GPU recomendadas: no disponible; no se especifican requisitos de aceleracion.
- Ejecucion en GPU de consumo: no disponible; por su tamano es viable en cualquier equipo, incluido un portatil sin GPU dedicada.
- Opciones de despliegue: `onnxruntime` en Python (dependencias indicadas: numpy, scipy, pillow, onnxruntime, huggingface_hub), carga directa en navegador web y el simulador del repositorio `lost-in-the-dark`.
- Latencia y throughput: no disponibles en la informacion proporcionada; la salida son log-probabilidades sobre 20 movimientos candidatos por decision.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tarea | Licencia | Resultados publicados |
|---|---|---|---|---|---|
| lost-in-the-dark-large-scale | 1.450.624 | ONNX | Exploracion 2D basada en grafo (SAC) | MIT | 99,3% de laberintos completados, 1177 px de ruta media |
| ARiADNE (misma familia) | no disponible | no disponible | Exploracion 2D basada en grafo | no disponible | no disponible en la informacion proporcionada |
| Politicas de referencia del articulo IEEE RA-L | no disponible | no disponible | Exploracion 2D a gran escala | no disponible | Comparadas en el articulo, no en la model card |
| Otros modelos comparados en la carrera del proyecto | no disponible | no disponible | Exploracion 2D | no disponible | Solo se indica que las rutas se promedian sobre los laberintos completados por todos |

La model card senala que esta red es "del mismo tipo que ARiADNE", pero no se facilitan cifras de ARiADNE ni de las otras politicas comparadas, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un modelo generativo de texto: no tiene capacidades linguisticas, de codigo ni de razonamiento simbologico general.
- La entrada debe ser un grafo construido a partir del mapa del explorador con la normalizacion exacta indicada (x/640, y/640, utility/50, visited); un grafo mal construido o con otra escala produce salidas invalidas.
- La salida son log-probabilidades sobre 20 movimientos candidatos; requiere muestreo o argmax y no incluye una garantia de seguridad ni de factibilidad de movimiento.
- Los resultados publicados usan el simulador y la regla de finalizacion del proyecto, y difieren de las cifras del articulo original; no son directamente comparables con los de otros bancos de prueba.
- La caida de completitud al eliminar muros a mitad de recorrido (87,0%) indica una robustez limitada ante ese tipo de perturbacion.
- Sesgos conocidos y riesgo de alucinacion: no disponibles en la informacion proporcionada; en este dominio el riesgo relevante es la eleccion de movimientos suboptimos o bucles de exploracion.
- Licencia MIT heredada de MARMot Lab; la model card no impone restricciones adicionales de uso comercial, pero conviene consultar el archivo LICENSE del repositorio.
- Requiere el entorno del simulador (`darklab`) para construir las entradas; el modelo no es autonomo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ibrahim2005Mohsin/lost-in-the-dark-large-scale
- Articulo: Y. Cao, R. Zhao, Y. Wang, B. Xiang, G. Sartoretti, "Deep Reinforcement Learning-Based Large-Scale Robot Exploration", IEEE RA-L 9(5), 2024: https://doi.org/10.1109/LRA.2024.3379804
- Codigo y pesos originales (MARMot Lab): https://github.com/marmotlab/large-scale-DRL-exploration
- Proyecto Lost in the Dark (codigo y pruebas): https://github.com/ibrahimmohsin2005/lost-in-the-dark
- Carrera 3D en vivo: https://ibrahimmohsin2005.github.io/lost-in-the-dark/
