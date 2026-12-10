# Kai9987kai/SONAPSE-SUPERMIX-POLYMORPH

## Resumen

SONAPSE-SUPERMIX-POLYMORPH v0.1.0 es un paquete de investigacion publicado por el usuario Kai9987kai que contiene 27 checkpoints entrenados en CPU, junto con los "recibos" de reproducibilidad de sus experimentos. No es un modelo de lenguaje generativo al uso, sino una coleccion de tres arquitecturas pequenas (una MLP de navegacion y dos lectores de registro recurrentes) orientadas a tareas de navegacion procedimental y recuperacion de informacion en un registro sintetico multilingue. El repositorio de Hugging Face no contiene pesos en el sentido habitual: el tamano declarado es de 0.0 GB y las instrucciones remiten al repositorio de codigo fuente para cargar los state dictionaries de PyTorch.

El objetivo del trabajo es metodologico: comparar distintas estrategias de mezcla de datos de entrenamiento (fija, uniforme y adaptativa) y distintas variantes de atencion (recurrente de referencia, atencion sin restricciones y atencion enmascarada por consulta) sobre tareas sinteticas controladas. Los resultados reportados por el autor muestran mejoras claras al pasar de mezcla fija a uniforme en navegacion (48,3% a 70,8%) y de atencion sin restricciones a atencion exacta por consulta en QA de registro (89,2% a 99,0% a 128 y 256 tokens).

Es relevante ahora unicamente como material de investigacion reproducible: el autor es explicito en que el modelo clasifica respuestas en un registro sintetico, no dispone de interfaz de generacion libre y los pesos de navegacion y de texto se entrenaron de forma independiente. No debe confundirse con un LLM ni emplearse en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP de navegacion; lector de registro recurrente; lector de registro condicionado por consulta (atencion enmascarada) |
| Parametros totales | 26.194 (suma de los tres componentes: 1.511 + 13.157 + 11.526) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 256 tokens en el estudio de QA de registro (evaluado a 128 y 256) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el autor describe el registro como "synthetic multilingual", sin detallar idiomas) |
| Licencia | MIT |
| Formato de pesos | state dictionaries de PyTorch (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El paquete agrupa tres componentes independientes. El primero es una MLP de navegacion de 1.511 parametros, con 9 checkpoints publicados. El segundo es un lector de registro recurrente de 13.157 parametros, con 12 checkpoints. El tercero es un lector de registro condicionado por consulta de 11.526 parametros, con 6 checkpoints, que incorpora atencion enmascarada por la posicion exacta de la consulta. Todos los entrenamientos se realizaron en CPU.

El experimento principal compara mezclas de datos fijas, uniformes y adaptativas sobre tres semillas para navegacion y lectura de registro. El experimento de seguimiento compara el lector recurrente de referencia, la atencion sin restricciones y la atencion enmascarada por consulta, tambien sobre tres semillas. Existe ademas un "recibo" de reparacion de navegacion que usa los pesos adaptativos congelados junto con enmascaramiento de acciones y un historial externo de 12 acciones. Los checkpoints del piloto incluyen estado de optimizador y de sampler; los del estudio de lectura contienen solo pesos. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO.

## Capacidades

- Navegacion procedimental en un entorno sintetico: la MLP predice acciones dado un estado, con soporte de enmascaramiento de acciones e historial externo de 12 entradas.
- Recuperacion de respuestas en un registro sintetico multilingue: los lectores clasifican la respuesta correcta entre entradas del registro.
- Atencion enmascarada por consulta: variante que restringe la atencion a la posicion exacta de la consulta, con mejora medida en precision.
- Reproducibilidad verificable: los recibos permiten validar los experimentos con los comandos del CLI del proyecto.
- No dispone de generacion de texto libre, tool calling, razonamiento multi-paso general, vision ni audio.
- No se documentan capacidades multilingues reales mas alla de la descripcion del registro sintetico.

## Casos de uso

- Investigacion sobre mezclas de datos: el paquete permite reproducir la comparacion entre mezclas fijas, uniformes y adaptativas sobre tres semillas, util para estudiar curriculos de entrenamiento en entornos controlados.
- Estudio de mecanismos de atencion: los checkpoints permiten replicar la comparacion entre atencion recurrente, sin restricciones y enmascarada por consulta, aislando el efecto del enmascaramiento en tareas de recuperacion.
- Docencia de aprendizaje por refuerzo y navegacion: la MLP de 1.511 parametros y los recibos asociados sirven como ejemplo minimo y verificable de un agente de navegacion con enmascaramiento de acciones.
- Verificacion de reproducibilidad: los comandos `polymorph.cli verify` y `polymorph.reader_study --verify` permiten auditar que los resultados publicados se obtienen a partir de los checkpoints distribuidos.
- Prototipado de lectores de registro: el lector condicionado por consulta (11.526 parametros) puede servir como referencia para experimentos de recuperacion exacta en registros estructurados pequenos.
- Analisis de limitaciones metodologicas: los resultados negativos reportados (el curriculum adaptativo no alcanzo su objetivo de 10 puntos y la linea base reactiva supero a las politicas entrenadas en el piloto original) son utiles como caso de estudio de diseno experimental.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (evaluacion held-out):

| Comparacion | Metrica | Resultado |
|---|---|---|
| Navegacion procedimental, mezcla fija a uniforme | Precision / tasa de exito | 48,3% a 70,8% |
| Navegacion procedimental, uniforme a adaptativa | Precision / tasa de exito | 70,8% a 71,2% |
| Navegacion fresca, mascara de accion a mascara con historial | Tasa de exito | 75,9% a 85,2% |
| QA de registro, atencion sin restricciones a atencion exacta por consulta (128 y 256 tokens) | Precision | 89,2% a 99,0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, lo que es coherente con la naturaleza sintetica de las tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos (26.194 parametros en total); el cuello de botella es el entorno de ejecucion de PyTorch, no el modelo.
- GPU recomendadas: no necesaria; el autor entreno y evaluo en CPU.
- Cabe en cualquier GPU consumer e incluso en CPU sin aceleracion.
- Opciones de despliegue: los loaders propios del proyecto (`python -m polymorph.cli`, `polymorph.reader_study`, `polymorph.navigation_repair`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada modelos comparables de la misma categoria (investigacion sintetica de navegacion y recuperacion en registro con mezclas de datos), y las diferencias de escala con LLM convencionales hacen la comparacion directa carente de sentido.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no existe interfaz de generacion libre; solo clasifica respuestas en un registro sintetico.
- El estudio del lector asume una posicion de consulta conocida y simbolos clave repetidos, lo que limita la generalizacion a escenarios reales.
- Los pesos de navegacion y de texto se entrenaron de forma independiente; no hay un modelo unificado.
- El curriculum adaptativo no alcanzo su objetivo de mejora de 10 puntos, y la linea base reactiva supero a las politicas entrenadas en el piloto original.
- El repositorio de Hugging Face no contiene pesos en un formato estandar (0.0 GB); es necesario clonar el repositorio de codigo fuente en la revision `99e3531` para obtener los archivos reales.
- Licencia MIT: permite uso comercial, pero al tratarse de material de investigacion sintetica no se recomienda su uso en produccion.
- Riesgo de alucinacion: no aplica en el sentido habitual, pero las predicciones del clasificador pueden ser incorrectas fuera de la distribucion sintetica de entrenamiento.
- No se documentan sesgos, idiomas concretos ni limitaciones de contexto mas alla de los 256 tokens evaluados.

## Enlaces

- Hugging Face: https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-POLYMORPH
- Repositorio de codigo fuente: https://github.com/kai9987kai/SONAPSE-SUPERMIX-POLYMORPH
- Revision publicada: https://github.com/kai9987kai/SONAPSE-SUPERMIX-POLYMORPH/tree/99e3531ca53726c4655db819b1de827fcc0a0c3a
