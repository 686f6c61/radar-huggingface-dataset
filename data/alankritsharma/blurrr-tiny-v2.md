# alankritsharma/blurrr-tiny-v2

## Resumen

blurrr Tiny v2 es un detector local de informacion sensible (PII) desarrollado por alankritsharma. No es un modelo de lenguaje, sino un clasificador basado en gradient boosting (220 arboles histogramados) empaquetado en un unico fichero JSON de 387.196 bytes, acompanado de un detector en JavaScript que devuelve offsets UTF-16 semiabiertos. Su objetivo es identificar y localizar fragmentos sensibles en texto antes de que salgan de un entorno local, sin depender de servicios en la nube.

El modelo se presenta como experimental y esta disenado para ejecutarse completamente en local mediante Node.js. Soporta textos en ingles y aleman, y esta orientado a casos de privacidad y redaccion de datos personales. Su relevancia actual radica en la creciente necesidad de herramientas ligeras, auditables y sin telemetria para preprocesar texto antes de enviarlo a APIs externas o almacenarlo.

La evaluacion publicada por el autor reporta un character F1 del 86,78% sobre 500 documentos de NVIDIA no vistos en entrenamiento, con cobertura completa de 40 de 42 contrasenas y 19 de 28 cookies. En la muestra ScreenLeak de 51 filas, el character F1 baja al 69,32%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting con arboles histogramados (220 arboles) |
| Parametros totales | No disponible (modelo basado en arboles, no en pesos neuronales) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Ingles (en), aleman (de) |
| Licencia | No disponible |
| Formato de pesos | JSON (fichero blurrr-tiny-v2.json, 387.196 bytes) mas modulo JavaScript tiny-v2.mjs |

## Arquitectura y entrenamiento

El modelo es un conjunto de 220 arboles de gradient boosting con histogramas, serializado en JSON. No emplea una arquitectura transformer ni redes neuronales profundas, sino un ensamblado de arboles de decision que clasifica caracteres o fragmentos de texto como sensibles o no sensibles. La inferencia se realiza mediante un detector en JavaScript que consume el JSON y devuelve offsets UTF-16 semiabiertos sobre el texto de entrada.

El autor indica que el repositorio versionado en GitHub contiene scripts de entrenamiento reproducibles, datos sinteticos, figuras detalladas y atribucion de los conjuntos de evaluacion publicos. No se especifica en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a este tipo de modelo). Tampoco se detalla el algoritmo exacto de boosting ni hiperparametros como profundidad de arbol, tasa de aprendizaje o numero de bins.

## Capacidades

- Deteccion de informacion sensible (PII) en texto, con devolucion de offsets UTF-16 semiabiertos.
- Deteccion especifica de contrasenas y cookies, segun los resultados reportados (40/42 contrasenas y 19/28 cookies con cobertura completa).
- Ejecucion completamente local en Node.js, sin dependencias de servicios externos.
- Soporte de textos en ingles y aleman.
- Fichero de modelo unico y ligero (387.196 bytes), facil de auditar y distribuir.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso, vision ni audio, al no ser un modelo generativo.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Redaccion de PII antes de enviar texto a APIs externas: el detector identifica correos, contrasenas y cookies en local y permite sustituirlos por marcadores antes de que el texto salga del entorno, gracias a los offsets UTF-16 que devuelve.
- Preprocesamiento en pipelines de registro (logging): integrado en un servicio Node.js, puede anonimizar campos sensibles en logs antes de escribirlos a disco o enviarlos a un sistema de observabilidad.
- Cumplimiento de privacidad en aplicaciones web: el modulo JavaScript puede ejecutarse en el navegador o en el servidor para detectar datos personales en formularios o mensajes antes de su almacenamiento.
- Filtrado de datos sinteticos para demostraciones: el autor recomienda usar datos sinteticos en demostraciones; el modelo sirve para verificar que esos datos no contienen PII residual.
- Auditoria de conjuntos de datos: sobre corpus en ingles y aleman, el detector puede marcar fragmentos sensibles para revision manual antes de publicar un dataset.
- Prototipado de herramientas de privacidad en entornos con recursos limitados: al ocupar menos de 400 KB y ejecutarse en JavaScript, es adecuado para entornos sin GPU y para despliegues embebidos.
- Evaluacion comparativa de detectores: el character F1 reportado (86,78% en documentos NVIDIA, 69,32% en ScreenLeak) permite usarlo como linea base en experimentos de deteccion de PII.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Metrica | Resultado |
|---|---|---|
| 500 documentos NVIDIA (held-out) | Character F1 | 86,78% |
| 500 documentos NVIDIA (held-out) | Cobertura completa de contrasenas | 40/42 |
| 500 documentos NVIDIA (held-out) | Cobertura completa de cookies | 19/28 |
| Muestra ScreenLeak (51 filas) | Character F1 | 69,32% |

No se han publicado resultados de benchmarks adicionales en la informacion disponible. El autor advierte que el modelo puede omitir valores sensibles completos o parciales y que estas metricas evaluan solo texto.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo no requiere GPU y se ejecuta en CPU mediante JavaScript (Node.js).
- GPU recomendadas: no aplica; cualquier CPU es suficiente.
- Cabe en cualquier consumer GPU y en entornos sin GPU, dado el tamano del fichero (387.196 bytes).
- Opciones de despliegue: Node.js con el modulo tiny-v2.mjs y el fichero blurrr-tiny-v2.json; no se mencionan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de pesos neuronales.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. En la informacion proporcionada no se incluyen modelos comparables de deteccion de PII basados en gradient boosting o en JavaScript con los que establecer una comparativa de parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- El modelo es experimental y puede omitir valores sensibles completos o parciales, segun advierte el autor.
- El character F1 cae al 69,32% en la muestra ScreenLeak, frente al 86,78% en documentos NVIDIA, lo que indica variabilidad segun el dominio.
- La cobertura de cookies es parcial (19/28 con cobertura completa), por lo que no debe usarse como unica barrera de privacidad.
- Las metricas publicadas evaluan solo texto; no hay evidencia sobre otros formatos.
- Solo soporta ingles y aleman; no hay datos sobre otros idiomas.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- No se especifican sesgos conocidos ni tasas de falsos positivos en la informacion disponible.
- El autor recomienda usar datos sinteticos para demostraciones.
- Al no ser un modelo generativo, no ofrece razonamiento, generacion de texto ni soporte de agentes.

## Enlaces

- Hugging Face: https://huggingface.co/alankritsharma/blurrr-tiny-v2
- Repositorio GitHub (benchmark y procedencia): https://github.com/alankritsharma/blurrr/tree/main/v2
