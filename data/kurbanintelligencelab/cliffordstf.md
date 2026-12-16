# kurbanintelligencelab/CliffordSTF

## Resumen

CliffordSTF es un modelo de potencial interatomico entrenable, orientado a la prediccion de energias y fuerzas en sistemas moleculares, desarrollado por KurbanIntelligenceLab. Se presenta como un modelo compacto de campo tensorial "steerable" con prediccion directa de fuerzas, disenado para investigacion en ciencia de materiales y quimica computacional. Su propuesta central es evaluar si un modelo puede predecir la direccion de una fuerza ademas de su magnitud: en el estudio sobre rMD17 citado por los autores, el coseno de fuerza mejoro en 40 de 40 comparaciones emparejadas.

El repositorio de Hugging Face no distribuye pesos preentrenados, sino el codigo y el flujo de entrenamiento (script `train.py`, cuaderno de inicio rapido y protocolos de benchmark enlazados). El modelo se entrena con datos moleculares propios en formato NumPy (posiciones, numeros atomicos, energia y fuerzas). La arquitectura exacta, el numero de parametros y la longitud de contexto no se detallan en la informacion disponible; el proyecto completo, segun la model card, incluye arquitecturas mayores y configuraciones experimentales originales.

Es relevante ahora porque propone una metrica de evaluacion poco habitual en potenciales interatomicos (error de direccion de fuerza, no solo de componente) y porque el codigo es abierto bajo licencia MIT, lo que facilita reproducir y auditar los experimentos. La fecha de creacion del repositorio es diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de campo tensorial steerable compacto (detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (no aplica en el sentido habitual; opera sobre moleculas de tamano fijo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | Checkpoint PyTorch (`run.pt` / `--out`), datos en NumPy `.npz` |

## Arquitectura y entrenamiento

La model card describe un "compact steerable tensor-field model" con prediccion directa de fuerzas. No se especifica el numero de capas, dimensiones ocultas, mecanismo de atencion ni si emplea geometria de Clifford de forma explicita en la implementacion publicada; el titulo del paper asociado ("Geometric Algebra Meets Cartesian Tensors") sugiere el uso de algebra geometrica combinada con tensores cartesianos, pero los detalles tecnicos no estan en la informacion disponible.

El entrenamiento se realiza con el script `train.py` sobre archivos NumPy con posiciones (B x N x 3, en angstrom), numeros atomicos (B x N, enteros de 1 a 99 en el ejemplo), energia total (B, en eV con referencia consistente) y fuerzas (B x N x 3, en eV/angstrom). El split es 80% entrenamiento y 20% validacion, redondeando hacia abajo, y se recomienda reservar un conjunto de test independiente. La funcion objetivo suma el error cuadratico medio de la energia y el error cuadratico medio ponderado de las componentes de fuerza. Se usa el optimizador Adam con tasa de aprendizaje constante y recorte de gradiente a norma unitaria. El estado guardado incluye parametros del modelo, estado del optimizador, huella de datos y estado aleatorio. El proyecto completo, no incluido en el repositorio, contiene los protocolos rMD17 y de catalizadores, arquitecturas mayores y configuraciones experimentales originales.

## Capacidades

- Prediccion de energia total y fuerzas por atomo para moleculas no periodicas de tamano fijo.
- Prediccion directa de la direccion de la fuerza, evaluada mediante coseno de fuerza, ademas del error por componente.
- Entrenamiento y evaluacion reproducibles con checkpoints (`run.pt`), reanudacion de entrenamiento y evaluacion separada.
- Soporte de datos moleculares propios en formato NumPy con orden de atomos consistente por ejemplo.
- Ejecucion en CPU para el flujo sintetico de prueba (10 ejemplos de un enlace en un sistema de tres atomos).
- Extensiones PyG para procesamiento de grafos moleculares, que requieren binarios compatibles o cadena de herramientas C++.
- No es un modelo de lenguaje: no tiene generacion de texto, tool calling, agentes, capacidades multilingues ni vision.

## Casos de uso

- Entrenamiento de potenciales interatomicos para simulacion molecular: el modelo se entrena con energias y fuerzas de referencia (por ejemplo, de calculos DFT) y produce predicciones de energia y fuerza utilizables en dinamica molecular, siempre que se valide el comportamiento fisico en configuraciones no vistas.
- Estudio de direccion de fuerza en moleculas pequenas: el flujo permite comparar error de coseno de fuerza y error por componente en conjuntos propios, util para investigar si la direccion de la fuerza se predice mejor que su magnitud.
- Reproduccion de resultados rMD17: el proyecto enlazado incluye los splits, el preprocesado y los protocolos de benchmark del paper, lo que permite replicar las 40 comparaciones emparejadas del estudio.
- Prototipado rapido en CPU: los diez ejemplos sinteticos permiten verificar la ruta de software (entrenamiento, reanudacion y evaluacion) antes de invertir en datos reales o GPU.
- Integracion en pipelines de investigacion con datos propios: el formato `.npz` y el script `train.py` permiten conectar conjuntos de datos de catalizadores o moleculas a un flujo reproducible con semilla fija y registro de revision de codigo.
- Auditoria y extension del modelo: al ser codigo abierto con licencia MIT, un grupo puede modificar la arquitectura, anadir capas o cambiar la funcion objetivo y comparar contra la linea base publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card solo indica que, en el estudio rMD17 asociado, el coseno de fuerza mejoro en 40 de 40 comparaciones emparejadas, sin cifras concretas de error de energia, fuerza o coseno.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamano del modelo no se especifica).
- GPU recomendadas: no disponible; la model card no indica GPU concretas.
- Cabe en GPU de consumo: no se puede confirmar; el flujo de prueba sintetico esta disenado para ejecutarse en CPU.
- Opciones de despliegue: no hay servidores de inferencia documentados (vLLM, TGI, llama.cpp u Ollama no aplican a este tipo de modelo). El despliegue es mediante PyTorch y el script `train.py`; las extensiones PyG requieren binarios compatibles o compilacion con cadena C++.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros potenciales interatomicos (por ejemplo, modelos basados en grafos o en mensajes neuronales) ni cifras que permitan una tabla comparativa fiable.

## Limitaciones y advertencias

- No se distribuyen pesos preentrenados: el repositorio es codigo de entrenamiento, no un modelo listo para inferencia.
- Los diez ejemplos sinteticos de la model card solo prueban la ruta de software; sus errores no tienen interpretacion cientifica.
- Los datos deben ser moleculas no periodicas de tamano fijo y con orden de atomos consistente por ejemplo; no se documenta soporte para sistemas periodicos.
- El split 80/20 por filas puede filtrar informacion si los ejemplos no estan agrupados de forma independiente; la propia model card advierte de ordenar los grupos antes de exportar y reservar un test separado.
- No hay informacion sobre sesgos, alucinacion en el sentido de modelos de lenguaje (no aplica) ni sobre el dominio de validez fisica fuera de las configuraciones de entrenamiento.
- La licencia MIT permite uso comercial y modificacion, pero se pide citar el paper original y registrar la revision de codigo `1b7dcbdce448` en los experimentos.
- La fecha de creacion del repositorio (diciembre de 2026) y el identificador de arXiv (2606.29584) son los indicados en la informacion disponible; no se ha podido verificar su contenido.
- La instalacion de las extensiones PyG puede fallar si no hay binarios compatibles o cadena de herramientas C++; conviene instalar una build de PyTorch acorde al hardware antes de compilar.

## Enlaces

- Hugging Face: https://huggingface.co/kurbanintelligencelab/CliffordSTF
- Paper: https://arxiv.org/abs/2606.29584
- Repositorio de codigo y protocolos de benchmark: https://github.com/KurbanIntelligenceLab/CliffordSTF/tree/1b7dcbdce4481a4d25976fe491d2bd30bca48c06
- Cuaderno de inicio rapido: ./quickstart.ipynb (incluido en el repositorio de Hugging Face)
- Script de entrenamiento: ./train.py (incluido en el repositorio de Hugging Face)
