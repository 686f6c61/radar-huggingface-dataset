# csoai/meok-process-world-v1

## Resumen

MEOK experimental process-world predictor v0 es un componente neuronal entrenado por Council of AI (CSOAI) a partir de su motor sintetico de ensayo. No es un modelo de lenguaje ni un modelo de mundo fisico: es un regresor tabular que predice el siguiente estado agregado de seleccion de proveedor dentro de un proceso de compra sintetico declarado. El modelo esta etiquetado como experimental y de investigacion, y su propia model card advierte de que no esta cualificado para decidir acciones.

Tecnicamente es un perceptron multicapa (MLP) de 980 parametros aprendidos, con arquitectura 32-16 y semilla 17, seleccionado por MAE de validacion entre 14 variantes comparadas (nueve redes neuronales, ridge, extra-trees, persistencia, ensemble de salidas y un hibrido restringido). Se entrena sobre 320 episodios sinteticos y 2.560 transiciones, con salida en cuatro componentes de estado que representan proporciones de poblacion. Su relevancia es metodologica: demuestra un flujo reproducible de entrenamiento, exportacion de pesos portables en JSON y evaluacion con hash de integridad, sin usar pesos preentrenados ni salidas de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (perceptron multicapa) 32-16, libreria scikit-learn |
| Parametros totales | 980 parametros aprendidos |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo tabular, sin contexto secuencial) |
| Tipos de cuantizacion | no disponible (pesos exportados en JSON) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | JSON portable (weights.json con SHA-256 esperado) |

## Arquitectura y entrenamiento

El modelo es una red neuronal feedforward de dos capas ocultas (32 y 16 neuronas) implementada con scikit-learn, entrenada sobre transiciones de estado de un simulador sintetico de procesos de compra. El conjunto de datos comprende 320 episodios sinteticos y 2.560 transiciones, divididos en 200 episodios de entrenamiento (1.600 filas), 50 de validacion (400 filas) y 70 de test reservados (560 filas). Se compararon 14 variantes: nueve redes con tamanos ocultos 8, 16 y 32-16 y semillas 7, 17 y 29, junto con ridge, extra-trees, persistencia, un ensemble de salidas y un hibrido restringido. La seleccion se hizo por MAE de validacion, no por resultados de test.

El entrenamiento se ejecuto en un job de CPU de Hugging Face sobre el motor `CSOAI-ORG/councilof-ai` en un commit fijado. Los pesos exportados en JSON se replicaron de forma independiente con la biblioteca estandar de Python sobre las 560 filas de test, rechazando discrepancias de digest, entradas mal formadas y valores no finitos. El hibrido restringido aplica una regla conocida cuando el permiso de simulacion ha expirado y, en caso contrario, proyecta las predicciones sobre el simplex de proporciones no negativas que suman uno. No se usaron pesos preentrenados ni salidas de modelos de terceros.

## Capacidades

- Regresion tabular: predice el siguiente estado agregado de seleccion de proveedor (cuatro componentes de proporcion de poblacion) a partir de un vector de caracteristicas de 11 dimensiones.
- Inferencia sin framework: ejecucion mediante `predict.py` con pesos JSON y verificacion de SHA-256, usando solo la biblioteca estandar de Python.
- Integracion con estructura conocida: variante hibrida que combina la prediccion aprendida con una regla determinista de expiracion de permiso y proyeccion al simplex.
- Reproducibilidad: script `train_world.py` que descarga el motor fijado, genera fixtures sinteticos, entrena el conjunto de candidatos y registra hashes de origen.
- Sin capacidades de lenguaje natural, vision, audio, tool calling, agentes ni razonamiento multi-paso: no es un modelo generativo.
- La salida se etiqueta explicitamente como `MODEL_PREDICTION_NOT_OBSERVED`.

## Casos de uso

- Validacion de pipelines de simulacion: el modelo sirve como referencia aproximada para comprobar que el motor deterministico produce transiciones coherentes en el dominio sintetico de seleccion de proveedor, comparando la prediccion del MLP con la salida exacta del simulador.
- Investigacion sobre hibridos aprendidos y reglas: el hibrido restringido (proyeccion al simplex mas regla de expiracion) es un ejemplo medido de como combinar una aproximacion neuronal con estructura conocida, util en estudios de metodologia.
- Pruebas de reproducibilidad y trazabilidad: el flujo con hash SHA-256 de pesos y hashes de origen del motor permite auditar experimentos de aprendizaje en entornos de investigacion con requisitos de procedencia.
- Benchmark de regresores tabulares en dominios sinteticos: las 14 variantes comparadas (MLP, ridge, extra-trees, persistencia, ensemble) sirven como linea base para evaluar otros modelos en el mismo conjunto de transiciones.
- Docencia y formacion en modelado de mundo: el caso ilustra de forma acotada las diferencias entre un modelo de mundo fisico, un simulador deterministico y un aproximador neuronal, con metricas de error medio y peor componente.
- Prototipado de evaluacion con conjuntos reservados: el particionado estricto train/validation/test y la advertencia de no optimizar contra el test publicado sirven como plantilla para disenos experimentales en proyectos de IA aplicada.

## Benchmarks y rendimiento

| Variante | MAE en test reservado | Peor error absoluto por componente |
|---|---:|---:|
| Red neuronal seleccionada (mlp-32-16-seed17) | 0,006131327 | 0,837697423 |
| Neuronal + proyeccion al simplex + regla de expiracion | 0,002879733 | 0,749907660 |
| Ensemble de salidas de nueve redes | 0,009127069 | 0,357089498 |

Los errores se expresan como fracciones de poblacion sintetica, promediadas sobre cuatro componentes de estado. La model card subraya que un error medio pequeno no implica predicciones individuales fiables: el hibrido restringido mantiene un peor error por componente cercano a 0,75. No se establece ninguna ventaja de velocidad o precision frente al motor deterministico exacto, que sigue siendo la referencia autoritativa en este dominio.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo tiene 980 parametros y se ejecuta en CPU.
- GPU recomendadas: ninguna; el entrenamiento se ejecuto en un job de CPU de Hugging Face.
- Cabe en cualquier equipo consumer, incluidos portatiles sin GPU.
- Opciones de despliegue: script `predict.py` con la biblioteca estandar de Python; entrenamiento con `train_world.py` sobre Python 3.12, numpy 2.2.6, scipy 1.15.3 y scikit-learn 1.7.2. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MEOK process-world v0 (este modelo) | 980 | no aplica | MAE test 0,0061; peor componente 0,84 | MIT | Hugging Face, pesos JSON |
| Ridge (variante comparada en el mismo estudio) | no disponible | no aplica | incluida en las 14 variantes; valores no publicados en la informacion disponible | MIT (mismo estudio) | mismo repositorio |
| Extra-trees (variante comparada en el mismo estudio) | no disponible | no aplica | incluida en las 14 variantes; valores no publicados en la informacion disponible | MIT (mismo estudio) | mismo repositorio |
| Persistencia (linea base) | 0 | no aplica | incluida en las 14 variantes; valores no publicados en la informacion disponible | MIT (mismo estudio) | mismo repositorio |

No se identifican en la informacion disponible modelos externos comparables de la misma categoria (regresores de mundo sintetico para procesos de compra).

## Limitaciones y advertencias

- El propio autor advierte de que el modelo no esta cualificado para decidir acciones y de que el motor deterministico exacto sigue siendo la autoridad en este dominio.
- El peor error por componente en test es de aproximadamente 0,75 (hibrido) y 0,84 (red seleccionada), por lo que las predicciones individuales pueden ser muy inexactas pese al MAE medio bajo.
- Usa proporciones completas del perfil del simulador (observacion privilegiada); no se ha probado la generalizacion a observaciones parciales, dominios fisicos ni dominios de cliente.
- Es un modelo experimental de investigacion, no un modelo de chat ni un modelo de mundo fisico; no contiene pesos de NVIDIA Cosmos.
- Los permisos del fixture sintetico son controles logicos de simulacion, no aprobaciones humanas autenticadas; no se reclama ninguna puntuacion canonica GSPC, credencial de seguridad, resultado de cliente ni resultado fisico fotonico o cuantico.
- La inferencia no realiza llamadas de red, ejecucion de herramientas, pagos, entrenamiento ni escritura en GSPC.
- Cualquier optimizacion futura contra el conjunto de test publicado exige un nuevo conjunto de evaluacion no tocado.
- Licencia MIT: permite uso comercial, pero el estado experimental y las advertencias anteriores desaconsejan su uso en produccion sin validacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/csoai/meok-process-world-v1
- Dataset de transiciones: https://huggingface.co/datasets/csoai/meok-process-world-transitions-v0
- Fuente canonica del laboratorio: https://github.com/CSOAI-ORG/councilof-ai/tree/1571ac990bb954f37a8e21d7677c11d33172d73b/harness/meok-process-lab
- Motor de origen: https://github.com/CSOAI-ORG/councilof-ai (commit 4070aa6d3140ba10226677840f4873fbedd2467e)
- Job de entrenamiento en Hugging Face: csoai/6af27aba9737d9a9e08ea042
