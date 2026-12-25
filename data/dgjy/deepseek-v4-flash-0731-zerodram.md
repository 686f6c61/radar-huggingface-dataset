# dgjy/DeepSeek-V4-Flash-0731-ZeroDRAM

## Resumen

DeepSeek-V4-Flash-0731-ZeroDRAM es una recompresion del modelo MoE deepseek-ai/DeepSeek-V4-Flash-0731 que reduce el peso en disco de 167 GB a 114 GB y permite ejecutar los 284 000 millones de parametros completos con solo 24 GB de memoria, sin GPU dedicada. Lo publica el usuario dgjy dentro del ecosistema ZeroDRAM (repositorio de github.com/andreaaaaaaaaa11111/ZeroDRAM) y la ficha se publica el 24 de diciembre de 2026.

El mecanismo es un offload de expertos a unidad de estado solido: solo 258 de los 11 008 expertos del MoE se cargan por token, de modo que el 3 % del modelo se mantiene en memoria y el resto se lee desde disco. La consecuencia practica es que la velocidad depende delalmacenamiento y del limite de memoria asignado, no de la potencia grafica, lo que cambia el perfil de coste frente a un despliegue convencional.

Es relevante porque demuestra que un modelo MoE de clase frontier con 284B de parametros puede caber en un portatil o en un servidor sin acelerador, con el coste de latencia inherente al acceso a disco y la limitacion de que el formato de pesos solo es compatible con este runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) sobre transformer; 11 008 expertos, 258 activos por token |
| Parametros totales | 284 000 millones (284B) |
| Parametros activos | no disponible en valor absoluto (3 % del modelo por token; la model card solo indica el numero de expertos activos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible como cuantizaciones estandar; el modelo se distribuye como un unico archivo .zdram de 114 GB generado con el compresor de ZeroDRAM |
| Idiomas soportados | ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | .zdram (formato propietario de ZeroDRAM, version 3.0 o superior); no compatible con safetensors, GGUF ni Transformers |

## Arquitectura y entrenamiento

El modelo original es un transformer con arquitectura de mezcla de expertos. La ficha indica que hay 11 008 expertos y que cada token activa 258 de ellos, aproximadamente el 3 % del total, lo que mantiene el coste computacional por token muy por debajo del que implicaria un modelo denso de 284B. El resto de componentes (atencion y capas compartidas) se mantiene en memoria de forma permanente, con una necesidad base de 3,3 GB frente a los 24 GB recomendados para cachear expertos.

El proceso de este archivo concreto consiste en redondeo de los pesos originales y un ajuste posterior realizado por el compresor de ZeroDRAM, descrito en el directorio `large` del repositorio. La model card indica que el resultado se aleja numericamente del original: una divergencia de 0,064 en probabilidades predichas y 83,1 % de acierto en 498 preguntas de MMLU sin modo de razonamiento, frente a 84,9 % del modelo original. La divergencia es menor en chat, codigo, matematicas y razonamiento (0,012 a 0,017) y mayor en idiomas distintos del ingles y conocimiento enciclopedico (0,18). No hay datos en la ficha sobre el dataset de entrenamiento original, el numero de tokens ni sobre procesos como RLHF o DPO.

## Capacidades

- Generacion de texto conversacional, con modo chat disponible en la aplicacion de escritorio para Mac, en terminal y en una pagina web local con interfaz compatible con la API de OpenAI.
- Razonamiento opcional mediante etiquetas think, activado con el flag `--think` o con un boton en la pagina de chat.
- Generacion de codigo y matemeticas, con divergencia baja respecto al original en estas categorias (0,012 a 0,017).
- Capacidad multilingue limitada a ingles y chino.
- Servidor local tipo OpenAI (`serve deepseek-v4-flash --open`) para integrar el modelo en otras aplicaciones.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada, mas alla del modo de razonamiento bajo demanda.
- Vision y audio: no disponibles.

## Casos de uso

- Asistente de chat local en portatil: con un limite de memoria de 24 GB el modelo funciona sin GPU y genera respuestas en torno a 0,75 segundos por token en una maquina de pruebas; sirve para desarrollo individual sin suscripcion a API.
- Evaluacion de modelos frontier en entornos sin acelerador: permite probar un modelo MoE de 284B en un servidor con RAM abundante y SSD rapido, por ejemplo para comparar respuestas antes de desplegar la version original.
- Generacion de codigo asistida en el portatil: el modelo conserva una divergencia baja frente al original en codigo y matematicas, por lo que su uso asistencial en el IDE sobre ficheros individuales es razonable cuando no se necesita latencia alta.
- Razonamiento con el modo think activado: util para depurar problemas en los que interesa revisar la traza de razonamiento, con la advertencia de que la velocidad cae al no tener todos los expertos en memoria.
- Experimentacion en investigacion sobre compresion y offload de modelos MoE: el archivo es un objeto de estudio directo para medir el efecto del redondeo y del ajuste del compresor sobre la calidad.
- Servicio interno de bajo trafico con interfaz OpenAI: `serve` expone una API compatible con clientes OpenAI, adecuada para herramientas internas con volumen reducido que toleren segundos por token.

## Benchmarks y rendimiento

La model card incluye resultados comparativos con el modelo original, medidos sobre textos no usados en el proceso de compresion.

| Metrica | Original (167 GB) | Esta ficha (114 GB) |
|---|---|---|
| Divergencia frente al original | 0 | 0,064 |
| Acierto en MMLU (498 preguntas, sin razonamiento) | 84,9 % | 83,1 % |
| Divergencia en chat, codigo, matematicas y razonamiento | no disponible en detalle | 0,012 a 0,017 |
| Divergencia en idiomas distintos del ingles y conocimiento enciclopedico | no disponible en detalle | 0,18 |

Rendimiento de inferencia medido en una maquina virtual con Intel Xeon, con prompts y tokens individuales mezclados:

| Limite de memoria | Segundos por token |
|---|---|
| 24 GB | 0,75 |
| 100 GB | 0,23 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- Memoria: minimo obligatorio de 3,3 GB para los componentes compartidos, mas los expertos que se mantengan en cache; la model card recomienda 24 GB para uso practico.
- GPU: no se requiere ninguna; el modelo esta disenado para ejecutarse sin tarjeta grafica. No hay datos de rendimiento con GPU.
- Almacenamiento: el archivo de 114 GB debe residir en un SSD rapido interno a la maquina; cada experto ausente de memoria implica una lectura de 10 MB, y la model card advierte de varios segundos por token si la memoria es escasa.
- Hardware ya medido: maquina virtual con Intel Xeon, 0,75 s/token con 24 GB y 0,23 s/token con 100 GB. El rendimiento en Apple Silicon y con menos de 24 GB no ha sido medido.
- Plataformas: aplicacion de escritorio para Mac con descarga integrada; terminal en Mac y Linux mediante `build.sh` y el script `zerodram`.
- Despliegue servidor: modo `serve` con interfaz compatible con OpenAI. No compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dozy (esta ficha) | 284B totales, 258 expertos activos por token | no disponible | MMLU 83,1 %; 0,75 s/token con 24 GB | MIT | Solo con ZeroDRAM 3.0+ |
| deepseek-ai/DeepSeek-V4-Flash-0731 (original) | 284B | no disponible | MMLU 84,9 % | MIT | Pesos originales, 167 GB, ejecutables con runtimes habituales |
| dgjy/Qwen3-30B-A3B-Instruct-2507-ZeroDRAM | 30B | no disponible | no disponible | no disponible | Solo con ZeroDRAM; recomendado por la ficha para respuestas rapidas |

La ficha indica que el original ocupa 167 GB y que esta version reduce a 114 GB con una perdida de 0,064 de divergencia y 1,8 puntos de exactitud en MMLU. Para entornos con poca memoria, la misma ficha recomienda el modelo de 30B de la misma coleccion frente a este de 284B, por latencia.

## Limitaciones y advertencias

- Los pesos no son los originales: han pasado por redondeo y reajuste con el compresor de ZeroDRAM, por lo que las respuestas difieren del modelo de DeepSeek. La divergencia alcanza 0,18 en conocimiento enciclopedico y en idiomas distintos del ingles.
- Solo funciona con ZeroDRAM 3.0 o superior. No es compatible con llama.cpp, Transformers ni otros runtimes, lo que ata el modelo a un proyecto mantenido por un único autor.
- La compresion no esta revisada ni avalada por DeepSeek; esta nota lo hace constar explicitamente.
- La latencia en escenarios de poca memoria es alta, con varios segundos por token cuando el archivo no cabe en cache, y el rendimiento en Apple Silicon o con menos de 24 GB no se ha medido.
- El soporte de idiomas se restringe a ingles y chino; no hay datos de rendimiento en castellano.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.
- La licencia MIT se corresponde con la del modelo original; no se detallan restricciones adicionales en la ficha.
- El SHA-256 del archivo (`1bc80f5fd0492c5201f528b19c51c129c66f63e767b4fbc195a08f79705a5321`) debe verificarse tras la descarga por el tamano y momento de la publicacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dgjy/DeepSeek-V4-Flash-0731-ZeroDRAM
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731
- Repositorio ZeroDRAM: https://github.com/andreaaaaaaaaa11111/ZeroDRAM
- Compresor de ZeroDRAM: https://github.com/andreaaaaaaaaa11111/ZeroDRAM/tree/main/large
- Resultados de evaluacion: https://github.com/andreaaaaaaaaa11111/ZeroDRAM/blob/main/docs/results.md#deepseek-v4-flash
- Descarga de la aplicacion para Mac: https://github.com/andreaaaaaaaaa11111/ZeroDRAM/releases/latest/download/ZeroDRAM-mac.zip
- Modelo recomendado para poca memoria: https://huggingface.co/dgjy/Qwen3-30B-A3B-Instruct-2507-ZeroDRAM
