# ncorticos/forma-clima-conversa

## Resumen

Forma e clima · conversa (ID `ncorticos/forma-clima-conversa`) es un ajuste fino por LoRA de Qwen2.5-0.5B-Instruct, publicado por el usuario ncorticos, orientado a una tarea muy concreta: clasificar peticiones escritas en portugues y mapearlas a una funcion y un argumento de la aplicacion web "Forma e Clima". El modelo no mantiene conversacion ni realiza calculos: emite una unica salida con el formato `funcion|argumento`.

El caso es relevante por el enfoque: un modelo de 0,5B de parametros cuantizado a 4 bits y distribuido como ONNX para ejecutarse en el navegador con transformers.js. El repositorio ocupa aproximadamente 1,0 GB y el autor indica que la version de 8 bits (`model_quantized.onnx`) falla en el navegador, por lo que la ruta operativa es el dtype q4.

La evaluacion que aporta el autor es de 238 aciertos sobre 274 frases de prueba (87 %), generadas por el mismo modelo de frase con el que se genero el conjunto de entrenamiento, por lo que la cifra puede ser optimista. Se conoce el fallo en algunas faltas de ortografia y en peticiones que contienen dos acciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), exportado a ONNX |
| Parametros totales | 0,5B (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | ONNX 4 bits (dtype q4, ruta recomendada) y fichero `model_quantized.onnx` de 8 bits (falla en navegador segun el autor) |
| Idiomas soportados | portugues (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, distribuido para transformers.js |
| Tamano del repositorio | 1,0 GB |
| Libreria | transformers.js |
| Pipeline | text-generation (uso real: clasificacion de intencion) |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct |

## Arquitectura y entrenamiento

Arquitectura heredada de Qwen2.5-0.5B-Instruct: transformer decoder-only con atencion causal, adaptado mediante LoRA y posteriormente convertido a ONNX y cuantizado a 4 bits para su ejecucion en navegador. El autor no detalla hiperparametros del ajuste (rank de LoRA, epochs, learning rate) ni el numero de tokens de entrenamiento.

El conjunto de entrenamiento se compuso con frases generadas por un modelo de frase y salidas supervisadas en formato estricto `funcion|argumento`, con el objetivo de que el modelo solo copie ese patron y no genere texto adicional. La evaluacion se realizo sobre 274 frases de prueba escritas por el mismo asistente que genero el entrenamiento, con 238 aciertos (87 %). No se documenta ni RLHF ni DPO en la informacion disponible.

## Capacidades

- Clasificacion de intencion en portugues: mapea una peticion a una funcion de la aplicacion "Forma e Clima" con un argumento.
- Salida determinista y restringida: genera exclusivamente el formato `funcion|argumento`.
- Ejecucion en cliente: el peso ONNX permite inferencia en navegador con transformers.js sin backend.
- Multi-turno: no soportado, el modelo "no conversa" segun el autor.
- Razonamiento o calculos: no soportados.
- Tool calling generico: no disponible; la seleccion de funcion esta escrita en el ajuste, no via esquema de herramientas.
- Capacidades multilingues: solo portugues segun la etiqueta de idioma.
- Capacidades especiales: ninguna adicional declarada.

## Casos de uso

- Automatizacion de la barra de busqueda de la aplicacion Forma e Clima: el modelo convierte una frase libre del usuario en `funcion|argumento` que la interfaz ejecuta directamente, gracias a la salida formalizada del ajuste.
- Enrutado de intenciones en asistentes de dominio cerrado: con un catalogo pequeno y bien definido de acciones, un modelo de 0,5B cuantizado ejecutado en el navegador cubre la clasificacion sin enviar la entrada a un servidor.
- Procesamiento local en navegador de bajo consumo: al distribuirse como ONNX de 4 bits con transformers.js, permite privacidad por diseno y funcionamiento offline con un peso del orden de cientos de MB.
- Evaluacion de ajustes LoRA ligeros para tareas de etiquetado: sirve como plantilla reproducible (Qwen2.5 + LoRA + ONNX 4 bits) para proyectos que no pueden costear inferencia en servidor.
- Pruebas de robustez ortografica: el fallo documentado en faltas permite generar casos de prueba y decidir si se anade normalizacion previa o mas datos.
- Prototipado rapido de clasificadores de dominio en portugues: con 274 frases de validacion se obtiene senal suficiente para decidir la viabilidad antes de escalar a un modelo mayor.
- Filtro de seguridad de entrada: detectar peticiones que contienen dos acciones y rechazarlas o desambiguarlas, aprovechando la limitacion conocida del modelo.

## Benchmarks y rendimiento

| Metrica | Resultado | Comentario |
|---|---|---|
| Precision de prueba (autor) | 238/274 (87 %) | Frases de prueba generadas por el mismo asistente que creo el entrenamiento |
| Fallos documentados | Faltas de ortografia, peticiones con dos acciones | Segun model card |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La cifra de 87 % procede del autor y no es directamente comparable con evaluaciones de terceros.

## Requisitos de hardware

- Inferencia en navegador: ONNX 4 bits con dtype q4; el autor advierte que el fichero de 8 bits (`model_quantized.onnx`) falla en navegador, por lo que hay que usar q4.
- VRAM estimada: no disponible de forma explicita; para un modelo de 0,5B en 4 bits el peso es del orden de cientos de MB.
- Cabe en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090 y tarjetas de gama previa sin problema por tamano; tambien en CPU y en WebGPU/WASM en navegador.
- Despliegue: transformers.js (ruta documentada); el mismo ONNX puede servir en otros runtimes ONNX. No se documentan configuraciones con vLLM, llama.cpp, Ollama o TGI para este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ncorticos/forma-clima-conversa | 0,5B | no disponible | Apache 2.0 | Hugging Face, ONNX para transformers.js | Ajuste LoRA de dominio, salida `funcion|argumento` |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | no disponible en esta ficha | Apache 2.0 | Hugging Face | Base generalista, sin la restriccion de salida |
| Clasificadores de intencion basados en encoder (creados a partir de BERT/DeBERTa) | tipicamente 100M-300M | 512 tokens habituales | variable | amplia | Suelen superar a los 0,5B en clasificacion pura, pero no generan formato de salida |

No se dispone de datos comparativos de rendimiento en la informacion proporcionada; las diferencias se limitan a parametros, licencia y formato de distribucion.

## Limitaciones y advertencias

- Riesgo de alucinacion: controlado por la salida restringida, pero el modelo puede devolver una funcion o un argumento inexistente ante entradas fuera de distribucion.
- Entrenado y evaluado con frases generadas artificialmente por el mismo asistente: el 87 % puede sobreestimar el rendimiento con usuarios reales.
- Fallos documentados en faltas de ortografia y en peticiones que combinan dos acciones.
- Solo portugues: cualquier entrada en otro idioma o tejido tecnico no cubierto carece de garantia.
- No conversa ni interpreta: es un clasificador de intencion con formato estricto; no debe usarse como asistente.
- Licencia Apache 2.0: permite uso comercial y modificaciones con atribucion; el modelo base Qwen2.5-0.5B-Instruct tambien esta bajo Apache 2.0, por lo que no hay conflicto en la informacion disponible.
- Cuantizacion de 4 bits: reduce precision; el propio autor indica que la variante de 8 bits falla en navegador, lo que sugiere dependencia del export ONNX.
- El repositorio ocupa ~1,0 GB por contener varias exportaciones; conviene fijar la variante q4 en la aplicacion.
- Metadatos: solo 46 descargas y 0 likes en el momento de la consulta; conviene fijar revision de forma explicita en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ncorticos/forma-clima-conversa
- Aplicacion "Forma e Clima": https://ncorticos.github.io/forma-clima/
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio de transformers.js: https://github.com/huggingface/transformers.js
