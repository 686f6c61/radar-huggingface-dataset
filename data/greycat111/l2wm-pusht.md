# greycat111/L2WM-PushT

## Resumen

L2WM-PushT es un checkpoint de modelo del mundo (world model) entrenado especificamente para la tarea PushT, publicado por el autor greycat111 (Yupu Yao y Lu Cheng, Pennsylvania State University) bajo el proyecto L2WM, titulado "The Geometry of Action-Induced Change in World Models". El modelo predice transiciones de estado visual: dado un estado latente y una accion, genera el siguiente estado visual del entorno PushT.

Tecnicamente, L2WM mantiene un estado latente de 192 dimensiones y lo actualiza mediante un operador de rango 32 dependiente del historial, con cuatro cabezas de prediccion. El predictor utiliza tres estados latentes y cinco controles de entorno por bloque de accion. El checkpoint publicado corresponde al diccionario de estado de PyTorch de la epoca 10.

Es relevante como pieza de investigacion en planificacion visual basada en modelos del mundo: en lugar de entrenar un modelo generativo de proposito general, propone una parametrizacion geometrica y de bajo rango de la dinamica inducida por la accion, lo que reduce el coste computacional del rollout durante la planificacion. No obstante, se trata de un artefacto de investigacion sin pipeline declarado, sin licencia especificada y sin datos publicados de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo del mundo latente con operador de actualizacion dependiente del historial de rango 32 y cuatro cabezas |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el predictor usa tres estados latentes y cinco controles por bloque de accion) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de transiciones visuales, no de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | PyTorch state dictionary (`weights.pt`) mas `config.json` |

## Arquitectura y entrenamiento

L2WM es un modelo del mundo latente orientado a planificacion visual. Mantiene un estado latente de 192 dimensiones y lo actualiza mediante un operador de rango 32 cuya aplicacion depende del historial de estados y acciones. La prediccion se reparte en cuatro cabezas, y cada bloque de accion consume tres estados latentes y cinco controles de entorno. Esta formulacion de bajo rango busca capturar la geometria del cambio inducido por la accion sin recurrir a un transformer generativo de gran tamano.

El checkpoint distribuido corresponde a la epoca 10 del entrenamiento sobre el conjunto de datos PushT. No se dispone de informacion sobre el numero total de tokens o pasos de entrenamiento, la composicion del dataset, ni sobre si se emplearon tecnicas de ajuste por preferencias o refuerzo. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal; la innovacion declarada es la propia parametrizacion de rango bajo del operador de transicion.

## Capacidades

- Prediccion de transiciones de estado visual en el entorno PushT a partir de un estado latente y una accion.
- Mantenimiento de un estado latente de 192 dimensiones con actualizacion dependiente del historial.
- Operador de transicion de rango 32 con cuatro cabezas de prediccion.
- Uso como componente de planificacion visual por rollout (evaluacion mediante `eval.py` del proyecto L2WM).
- No dispone de generacion de texto, razonamiento simbolico, codigo ni matematicas.
- No dispone de soporte de tool calling ni de function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso fuera del bucle de planificacion del propio proyecto.
- No dispone de capacidades multilingues ni de procesamiento de audio.
- No dispone de modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Planificacion visual en PushT: el modelo se integra en el bucle de planificacion del proyecto L2WM para simular rollouts de estados latentes y seleccionar la secuencia de acciones que maximiza el objetivo, aprovechando el bajo coste del operador de rango 32.
- Investigacion en modelos del mundo: sirve como referencia reproducible para estudiar la geometria del cambio inducido por la accion, comparando la parametrizacion de rango bajo frente a predictores de mayor capacidad.
- Evaluacion de metodos de planificacion por muestreo: al predecir transiciones rapidas en un espacio latente de 192 dimensiones, permite evaluar algoritmos de busqueda o muestreo de acciones sobre el entorno PushT.
- Reproduccion de resultados academicos: el checkpoint de la epoca 10 y el comando de evaluacion documentado permiten reproducir las cifras del articulo "The Geometry of Action-Induced Change in World Models".
- Banco de pruebas para aprendizaje de dinamicas: util como linea base en experimentos sobre representaciones latentes de bajo rango en tareas de manipulacion bidimensional.
- Prototipado de control predictivo: puede emplearse para explorar control basado en modelo en entornos de empuje de bloques, siempre que se disponga del dataset PushT y del codigo del proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0.0 GB segun los metadatos de Hugging Face, lo que sugiere un checkpoint pequeno, pero no se especifica el numero de parametros.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; por el tamano aparente del artefacto es plausible que quepa en GPU de consumo, pero no hay datos que lo confirmen.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. El unico procedimiento publicado es la descarga con `hf download` y la ejecucion de `eval.py` desde el proyecto L2WM con el dataset PushT instalado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan establecer una comparacion cuantitativa. El propio autor referencia otros tres checkpoints de la misma coleccion L2WM, pero no se detallan sus caracteristicas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no aplica en el sentido de generacion de lenguaje, pero el modelo puede producir transiciones latentes poco fieles fuera de la distribucion de PushT; no hay evaluacion publicada de ese error.
- Limitaciones de contexto o idioma: el modelo esta especializado exclusivamente en PushT y no procesa texto ni otros idiomas.
- Restricciones de licencia: la licencia no esta especificada, por lo que no se puede asumir uso comercial permitido; conviene contactar con el autor antes de cualquier despliegue productivo.
- Caveat para produccion: es un artefacto de investigacion con 0 descargas y 0 likes, sin pipeline declarado, sin configuracion de cuantizacion y con un unico checkpoint (epoca 10). Requiere el codigo del proyecto L2WM y el dataset PushT para funcionar.
- El nombre del modelo aparece con caracteres corruptos en la model card ("L?WM"), lo que sugiere problemas de codificacion en la documentacion original.

## Enlaces

- Hugging Face: https://huggingface.co/greycat111/L2WM-PushT
- Coleccion de los cuatro checkpoints L2WM: https://huggingface.co/collections/greycat111/l2wm-6b2c0234d4088ad35e103a13
- Codigo del proyecto L2WM: https://github.com/yupuyao/l2wm
