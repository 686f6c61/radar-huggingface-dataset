# jrubiosainz/microduck-tug-r297-8468269c

## Resumen

`jrubiosainz/microduck-tug-r297-8468269c` es una politica neuronal en formato ONNX publicada por el usuario `jrubiosainz` como entrada para la competicion Microduck Arena, en la modalidad Tug of War. No es un modelo de lenguaje ni un controlador para un robot real: la propia model card lo califica de «simulation only», pensado para ejecutarse dentro del entorno de simulacion de la Arena mantenido por Pollen Robotics.

El modelo es un *remix* construido mediante fusion (merge) de un conjunto de politicas ya publicadas por otros participantes, como `DenRakEiw/microduck-git-pull-force-*`, `alinalabaz/microduck-tug-rating-*` y `alinalabaz/microduck-tug-cup8`, entre otras. Su aportacion especifica es una busqueda local sobre las acciones finales de cada combate que, reproduciendo la trayectoria con el codigo de la Arena, acepta unicamente los cambios que mejoran la puntuacion. El resultado medio en las cinco semillas de rating es de 169,011205 cm.

Su relevancia es acotada pero ilustrativa: muestra un flujo de trabajo de ingenieria de politicas para robotica simulada basado en fusiones sucesivas, evaluacion automatizada y busqueda local sobre trayectorias, con evidencia reproducible (hash SHA-256 y fichero de replay). El tamaño del repositorio declarado es de 0,0 GB en la ficha de Hugging Face, lo que resulta coherente con una politica pequena y no con un modelo de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica neuronal serializada en ONNX; la model card no describe la arquitectura interna (no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; horizonte de accion limitado por el episodio de simulacion) |
| Tipos de cuantizacion | no disponible; se distribuye como grafo ONNX |
| Idiomas soportados | no disponible (no aplica; no procesa texto) |
| Licencia | no disponible. La model card indica que las fuentes declaran en su mayoria ninguna licencia, que el trabajo de `alexhegit` es Apache-2.0 (texto incluido) y que no se relicencia ningun trabajo de terceros |
| Formato de pesos | ONNX |
| Libreria | `microduck` |
| Pipeline | `robotics` |
| Tamano del repositorio | 0.0 GB |
| SHA-256 de la politica | `8468269c0d02f8132e8f02561b042f434f16ed96b878168b2c53312aec83fc07` |
| Fecha de creacion | 2026-12-27 |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura de red (tipos de capa, dimensiones de entrada y salida,numero de parametros) ni un proceso de entrenamiento en sentido clasico. Lo que si describe es el procedimiento de construccion: partir de las mejores puntuaciones publicadas para cada semilla de rating y aplicar una busqueda local sobre un numero reducido de acciones al final de cada combate. Concretamente, las primeras 26 acciones de cada combate quedan intactas y las modificaciones se limitan a la parte final; cada cambio se reproduce con el codigo propio de la Arena y solo se conserva si mejora la puntuacion.

Para el resto de combates (y por tanto para los combates de copa), la model card indica que la politica utilizada es la red de `microduck-tug-cup8-a66-g66-centre`: un ajuste fino de un ajuste fino previo (alinalabaz sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, a su vez basado en `DenRakEiw/microduck-songkran-duck-tug14`) con un pequeno ajuste adicional del autor. Las ganancias declaradas de la busqueda local son del orden de milesimas de centimetro: 0,000805 cm (semilla 1), 0,004983 cm (semilla 2), 0,000495 cm (semilla 3), 0,000650 cm (semilla 4) y 0 cm en puntuacion con 1 valor de accion ajustado (semilla 5).

La verificacion reportada consiste en dos procesos Linux x86_64 independientes en el runner 5 de la Arena, con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4, que produjeron las mismas cinco puntuaciones y la misma traza; se referencia el fichero `x86-replay-receipt.json`.

## Capacidades

- Generacion de acciones de control para la tarea de Tug of War dentro del simulador Microduck, no para ejecucion en hardware fisico.
- Inferencia a traves de un grafo ONNX por parte del runner de la Arena (ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0).
- Reproducibilidad verificada: las cinco semillas de rating y la traza de ejecucion coinciden entre dos procesos independientes.
- Fusion de politicas (merge) mediante `base_model_relation: merge` sobre 20 modelos base declarados.
- No dispone de generacion de texto, razonamiento verbal, codigo, matematicas, vision, audio, tool calling, modo thinking ni capacidades multilingues: se trata de una politica de control numerica.
- No es un controlador valido para un robot real, segun advertencia explicita de la model card.

## Casos de uso

- Evaluacion de politicas en Microduck Arena: el modelo se carga como entrada de la modalidad Tug of War y se ejecuta en el entorno de simulacion de la Arena; es su uso previsto y el unico respaldado por la documentacion.
- Reproduccion de experimentos de simulacion: a partir del hash SHA-256 y de `x86-replay-receipt.json`, un tercero puede recalcular las cinco puntuaciones de rating con el mismo stack (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) para auditar el resultado declarado.
- Linea base para experimentos de busqueda local en trayectorias: el resultado documentado demuestra el efecto de ajustar solo las ultimas acciones de un episodio (milesimas de centimetro con 1 a 5 acciones modificadas), lo que sirve como metodo barato de mejora sin reentrenar la red.
- Fusion de politicas (model merging) en robotica simulada: el modelo documenta una cadena de merges de 20 comprobantes de modelos publicados, util como ejemplo de combinacion de politicas de control en un entorno de competicion.
- Investigacion sobre comparativas entre participantes: los resultados por semilla (168,55804 a 169,47000 cm) permiten comparar politicas publicadas por otros usuarios en condiciones fijas de simulacion.
- Integracion en pipelines de evaluacion continua: un pipeline con ONNX Runtime puede ejecutar la politica de forma determinista y en CPU, lo que facilita su uso como caso de prueba en CI de un simulador.
- No se documenta ningun caso de uso en robotica fisica, en produccion ni en proceso de lenguaje natural.

## Benchmarks y rendimiento

| Semilla | Puntuacion (cm) | Origen base y aportacion de la busqueda |
|---|---|---|
| Seed 1 | 169.07224 | `DenRakEiw/git-pull-force-v17zs-169009` (169.07144 cm); +0.000805 cm |
| Seed 2 | 169.13193 | `DenRakEiw/git-pull-force-v17zp-169009` (169.12695 cm); +0.004983 cm |
| Seed 3 | 168.82381 | `alinalabaz/tug-rating-v23` (168.82331 cm); +0.000495 cm |
| Seed 4 | 169.47000 | `DenRakEiw/git-pull-force-v17zm-169009` (169.46935 cm); +0.000650 cm |
| Seed 5 | 168.55804 | `DenRakEiw/git-pull-force-v17zt-169011` (168.55804 cm); misma puntuacion, 1 valor de accion ajustado |
| Media | 169.011205 | — |

No se han publicado resultados de benchmarks de lenguaje (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, puesto que no aplican a esta politica de control.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo se ejecuta con ONNX Runtime sobre CPU, sin requisito de GPU documentado.
- GPU recomendadas: no disponible; la validacion reportada se hizo en Linux x86_64 sin mencionar GPU.
- Cabe en GPU de consumo: previsiblemente si, dado que el runner ejecuta el grafo en CPU con numpy y ONNX Runtime, aunque no se publica el tamano exacto del fichero ONNX (el repo declara 0.0 GB).
- Opciones de despliegue: ONNX Runtime 1.24.4 dentro del runner de Microduck Arena con MuJoCo 3.10.0 y numpy 2.4.1; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.
- Ejecucion en robot fisico: no soportada explicitamente; el modelo esta pensado solo para simulacion.

## Comparativa con modelos similares

| Modelo | Puntuacion media de rating | Contexto / tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r297-8468269c` | 169.011205 cm | Tarea Tug of War en simulacion Microduck | no disponible (sin licencia declarada; fuentes sin licencia y una Apache-2.0) | Publico en Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17zs-169009` | 169.07144 cm (semilla 1) | Tarea Tug of War, misma categoria | no disponible | Publico en Hugging Face |
| `alinalabaz/microduck-tug-rating-v23` | 168.82331 cm (semilla 3) | Tarea Tug of War, misma categoria | no disponible | Publico en Hugging Face |
| `alinalabaz/microduck-tug-cup8` | no disponible (base de la red de combates de copa) | Tarea Tug of War, misma categoria | no disponible | Publico en Hugging Face |

La comparativa se limita a puntuaciones por semilla, ya que ninguno de los modelos publica arquitectura, numero de parametros ni contexto. La ganancia del modelo respecto a sus fuentes directas es inferior a 0,005 cm en todas las semillas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no hay analisis de sesgo publicado.
- Riesgo de alucinacion: no aplica en el sentido habitual, pero si existe riesgo de sobreajuste al simulador: todos los resultados proceden de MuJoCo 3.10.0 con el codigo de la Arena y versiones fijas de dependencias.
- Limitaciones de contexto o idioma: no aplica; es una politica de control numerica sin entrada de texto.
- No es un controlador para robot real, advertencia explicita del autor.
- Restricciones de licencia: el modelo no declara licencia. La model card indica que las fuentes declaran en su mayoria ninguna licencia, que el trabajo de `alexhegit` es Apache-2.0 y que no se relicencia trabajo de terceros; ademas, el autor senala que no pidio permiso previo a los demas autores y que atenderia objeciones en la pagina de discusion del repositorio. Esto convierte el uso comercial en ambiguo y desaconsejable sin aclaracion previa.
- Evidencia limitada a un unico entorno: la reproducibilidad se verifico en dos procesos Linux x86_64 en el runner 5 de la Arena; no hay datos de otros entornos ni de otras versiones de MuJoCo u ONNX Runtime.
- El tamano del repositorio se declara como 0.0 GB, por lo que no se dispone de cifras fiables de pesos ni de consumo de memoria.
- El modelo depende de una cadena larga de merges de 20 modelos base, varios de ellos sin licencia, lo que complica la trazabilidad legal y la atribucion.
- La mejora declarada frente a las politicas fuente es marginal (del orden de milesimas de centimetro), por lo que el modelo no debe interpretarse como un salto cualitativo de capacidad.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r297-8468269c
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuente semilla 1: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zs-169009
- Fuente semilla 2: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zp-169009
- Fuente semilla 3: https://huggingface.co/alinalabaz/microduck-tug-rating-v23
- Fuente semilla 4: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zm-169009
- Fuente semilla 5: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zt-169011
- Repositorio con licencia Apache-2.0 citado: https://huggingface.co/alexhegit/microduck-tug-rocm
