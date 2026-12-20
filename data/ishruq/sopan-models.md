# ishruq/sopan-models

## Resumen

Sopan models es un repositorio publicado por el usuario ishruq que agrupa dos modelos pequenos destilados, disenados para ejecutarse integramente en el navegador mediante ONNX dentro de la aplicacion Sopan, una herramienta gratuita orientada a personas que buscan su primer empleo en Bangladesh. El primer modelo (`jobs/`) estima la probabilidad de que una oferta de empleo sea fraudulenta y clasifica el tipo de trabajo en 13 categorias, en ingles y bengali. El segundo (`speak/`) evalua la pronunciacion de frases leidas en ingles con puntuaciones de 0 a 10 en precision, fluidez, prosodia y global.

Ambos modelos son estudiantes destilados a partir de profesores mas grandes, entrenados con GPUs gratuitas de Kaggle y exportados a ONNX para inferencia en cliente. El modelo de empleo parte de `intfloat/multilingual-e5-small` con vocabulario recortado y se entrena sobre EMSCAD (17.880 anuncios reales, licencia CC0) mas traducciones automaticas al bengali. El evaluador de pronunciacion parte de `ntu-spml/distilhubert` y usa el dataset `speechocean762` (Apache-2.0).

La relevancia actual reside en su enfoque de despliegue en el navegador sin backend, su proposito social concreto (deteccion de estafas laborales y practica de pronunciacion) y su tamano reducido, que permite ejecucion local en dispositivos modestos. El repositorio ocupa 0,5 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivados de `intfloat/multilingual-e5-small` y `ntu-spml/distilhubert`, destilados y exportados a ONNX) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se indica exportacion a ONNX) |
| Idiomas soportados | Ingles (en) y bengali (bn) para el modelo de empleo; el evaluador de pronunciacion evalua ingles leido |
| Licencia | MIT y Apache-2.0 (campo `license: other`, `license_name: mit-and-apache-2.0`; MIT para `jobs/`, Apache-2.0 para `speak/`) |
| Formato de pesos | ONNX (carpeta `onnx/` en cada subcarpeta, con `sopan.json` de configuracion) |

## Arquitectura y entrenamiento

El repositorio contiene dos modelos independientes destilados de profesores de mayor tamano. El modelo de deteccion de estafas laborales (`jobs/`) se construye sobre `intfloat/multilingual-e5-small` con el vocabulario recortado, y se entrena con EMSCAD (17.880 anuncios reales de empleo, licencia CC0) junto con una version traducida automaticamente al bengali. Realiza dos tareas: clasificacion binaria de fraude y clasificacion en 13 clases de tipo de trabajo. El modelo de evaluacion de pronunciacion (`speak/`) se basa en `ntu-spml/distilhubert` y se entrena con el dataset `speechocean762`, que contiene grabaciones de aprendices con L1 mandarin leyendo frases cortas en ingles, con anotaciones expertas de precision, fluidez, prosodia y puntuacion global.

No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada de los datasets, ni si se emplearon tecnicas de RLHF o DPO. La destilacion se realizo sobre GPUs de Kaggle. Cada carpeta incluye un archivo `sopan.json` que define que archivo cargar, los umbrales de decision y los tamanos de entrada, lo que sugiere un diseno pensado para inferencia determinista en el navegador.

## Capacidades

- Clasificacion de ofertas de empleo: probabilidad de que un anuncio sea una estafa.
- Clasificacion del tipo de trabajo en 13 categorias.
- Procesamiento bilingue ingles-bengali en la tarea de deteccion de fraude.
- Evaluacion de pronunciacion de frases leidas en ingles con cuatro metricas: precision, fluidez, prosodia y puntuacion global (escala 0 a 10).
- Ejecucion en el navegador mediante ONNX, sin necesidad de backend.
- Combinacion con reglas escritas en la aplicacion: una peticion de dinero se marca siempre como fraudulenta.
- No se documentan capacidades de generacion de texto, razonamiento general, codigo, matematicas, vision, tool calling ni agentes.

## Casos de uso

- Deteccion de estafas laborales en portales de empleo: el modelo puntua cada anuncio y, combinado con reglas escritas, marca como fraudulentas las ofertas que solicitan dinero. Es adecuado porque se ejecuta en el navegador y no requiere exponer datos del usuario a un servidor.
- Clasificacion automatica de ofertas por tipo de trabajo: las 13 categorias permiten organizar y filtrar anuncios para personas que buscan su primer empleo, reduciendo el esfuerzo manual de cribado.
- Practica de pronunciacion en ingles para aprendices: el evaluador devuelve puntuaciones de precision, fluidez y prosodia sobre frases leidas, ofreciendo una senal de practica inmediata sin conexion.
- Aplicacion educativa sin backend: al ejecutarse como ONNX en el cliente, puede desplegarse en entornos con conectividad limitada o dispositivos modestos, relevante en el contexto de Bangladesh.
- Filtrado previo en plataformas de empleo: el modelo puede actuar como primera capa de triaje para senalar anuncios sospechosos antes de una revision humana.
- Evaluacion formativa de lectura en ingles: el evaluador sirve como senal de practica para estudiantes que preparan entrevistas o pruebas de idioma, siempre como orientacion y no como nota de examen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a un archivo `RESULTS.md` del repositorio, pero sus cifras no se incluyen en los datos proporcionados.

## Requisitos de hardware

- El repositorio ocupa 0,5 GB en total; los modelos son pequenos y estan disenados para ejecutarse en el navegador mediante ONNX.
- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible; el diseno apunta a ejecucion en cliente sin GPU dedicada.
- Compatibilidad con GPU de consumo: no disponible, aunque el despliegue previsto es en navegador.
- Opciones de despliegue: runtime ONNX en el navegador (la aplicacion Sopan); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- El modelo de empleo se entreno con anuncios en ingles de 2012 a 2014; su conjunto de prueba en bengali es una traduccion automatica, lo que puede introducir sesgos de traduccion.
- En la aplicacion siempre se combina con reglas escritas y una peticion de dinero se marca siempre como fraudulenta; el modelo por si solo no debe usarse como unico criterio.
- El evaluador de pronunciacion se entreno con aprendices con L1 mandarin leyendo frases cortas; no se ha validado con ingles con acento bengali, habla libre ni entornos ruidosos.
- El evaluador es una senal de practica, no una nota de examen.
- El evaluador es indulgente con lecturas debiles: una lectura que los expertos puntuan con 4 sobre 10 puede devolver 6; la puntuacion de precision de pronunciacion tiende a estar aproximadamente medio punto por encima de la de los expertos.
- Restricciones de licencia: el campo de licencia es `other` con `mit-and-apache-2.0`; `jobs/` es MIT y `speak/` es Apache-2.0. Conviene revisar `LICENSE.md` antes de uso comercial.
- No se documentan sesgos adicionales ni riesgos de alucinacion, dado que son modelos de clasificacion y regresion, no generativos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ishruq/sopan-models
- Aplicacion Sopan: https://sopan-indol.vercel.app
- Codigo de entrenamiento: https://github.com/ishruq1317/sopan/tree/main/ml
- Dataset de pronunciacion: `mispeech/speechocean762`
- Modelo base del clasificador de empleo: `intfloat/multilingual-e5-small`
- Modelo base del evaluador de pronunciacion: `ntu-spml/distilhubert`
