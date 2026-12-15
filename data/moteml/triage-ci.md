# moteml/triage-ci

## Resumen

triage-ci 0.2.0 (moteml-xl, preview) es un modelo de clasificacion de texto desarrollado por moteml que clasifica registros de trabajos de CI fallidos de GitHub Actions en una de ocho categorias de fallo, devuelve una puntuacion de confianza y localiza las lineas del log que declaran la causa del error. Se construye sobre answerdotai/ModernBERT-large y se distribuye en formato ONNX cuantizado a 8 bits, con un tamano de repositorio de aproximadamente 0,9 GB, pensado para ejecutarse en CPU sin GPU ni llamadas a la nube.

El modelo resuelve el triaje previo de logs de integracion continua: cuando la confianza supera un umbral elegido sobre logs de validacion, el log se resuelve localmente y solo los casos dudosos se envian a un modelo grande. La version 0.2.0 promedia dos modelos, uno que lee 1.024 tokens de las lineas mas parecidas a errores y otro que lee 3.072, lo que eleva la proporcion de logs resueltos en local del 32,8 % (0.1.0) al 62,6 %. Es relevante porque ofrece una alternativa local, determinista y de bajo coste frente a enviar logs completos a APIs de modelos grandes.

La ficha se publica como preview: el autor indica que se incumplieron dos criterios de la barra de calidad de la release (precision de los logs resueltos y F1 de las lineas de causa).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-large (transformer encoder) como modelo base; inferencia sobre ONNX Runtime |
| Parametros totales | no disponible (el modelo base es ModernBERT-large; no se detalla el conteo exacto de parametros en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens en el primer modelo y 3.072 tokens en el segundo (se promedian ambos) |
| Tipos de cuantizacion | 8 bits (archivos ONNX cuantizados a 8 bits) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (archivos cuantizados a 8 bits, aproximadamente 850 MB) |

## Arquitectura y entrenamiento

El modelo se apoya en answerdotai/ModernBERT-large, un encoder transformer de la familia ModernBERT, y se sirve en formato ONNX cuantizado a 8 bits para inferencia en CPU con numpy, onnxruntime y tokenizers. La version 0.2.0 es un ensemble que promedia las salidas de dos modelos: el modelo 0.1.0, que lee 1.024 tokens seleccionados de las lineas del log mas parecidas a errores, y un segundo modelo que lee 3.072 tokens. El promedio de ambos produce confianzas mas fiables que cualquiera de los dos por separado.

Los datos de entrenamiento no se detallan en la model card. Si se indica que las etiquetas del conjunto de test las generaron dos modelos locales bajo reglas escritas, con revision de Claude en los casos de desacuerdo y en 50 logs aleatorios de acuerdo. La seleccion de los modelos a promediar, el umbral de confianza y la regla de lineas de causa se eligieron sobre 736 logs de entrenamiento reservados. El conjunto de test consta de 198 logs fallidos de GitHub Actions de 40 repositorios publicos (Python, JS/TS, Go, Rust y Docker), ocho repositorios por ecosistema.

## Capacidades

- Clasificacion de logs de CI fallidos en ocho clases: flaky_infra, dependency_conflict, lint_type, test_assertion, compile_build, security_policy, ci_config y timeout_oom.
- Devuelve una puntuacion de confianza por log y una decision de "resuelto" (handled) cuando la confianza supera un umbral calibrado.
- Localizacion de las lineas del log que declaran la causa del fallo (cause_lines).
- Clasificacion basada en el primer error real del log, con reglas definidas para casos como pasos fallidos de Dockerfile.
- Ejecucion local en CPU sin GPU y sin llamadas a la nube.
- Interfaz de linea de comandos (moteml triage ci) y API de Python (moteml.triage_ci).
- Procesamiento por lotes de directorios completos con salida a CSV.
- No dispone de tool calling, agentes, vision, audio ni modo de razonamiento: es un clasificador de texto.

## Casos de uso

- Triaje automatico de fallos en pipelines de GitHub Actions: el modelo clasifica cada job fallido en una de las ocho categorias y localiza las lineas de causa, permitiendo enrutar el fallo al equipo o al runbook correspondiente sin intervencion manual.
- Filtrado previo a modelos grandes: con el umbral de confianza, aproximadamente el 62,6 % de los logs se resuelven en local; solo el resto se envia a un modelo grande, reduciendo coste y exposicion de datos.
- Analisis por lotes de historicos de CI: la CLI procesa todos los archivos .log y .txt de una carpeta y genera un CSV con clase, confianza y lineas de causa, util para auditar la salud de la infraestructura de integracion continua.
- Deteccion de fallos de infraestructura intermitentes: la clase flaky_infra agrupa timeouts de red, errores 5xx o 429 de registries y mirrors, problemas de disco del runner y fallos de autenticacion o rate-limit, lo que permite separar ruido de infraestructura de fallos reales de codigo.
- Monitorizacion de seguridad en CI: la clase security_policy identifica jobs que fallan por escaneres de vulnerabilidades, secretos o licencias, integrable en alertas de cumplimiento.
- Clasificacion de fallos de compilacion y dependencias en repositorios poliglotas: cubre ecosistemas Python, JS/TS, Go, Rust y Docker, con precision especialmente alta en test_assertion (F1 0,95) y lint_type (F1 0,93).
- Integracion en herramientas de desarrollo local: la API de Python permite incorporar el triaje en scripts o pre-commit hooks que analicen logs de CI descargados con la CLI de GitHub.

## Benchmarks y rendimiento

Resultados de la version 0.2.0 sobre 198 logs de test (archivos de 8 bits, promediados por la libreria moteml):

| Criterio de la barra de release | Objetivo | triage-ci 0.2.0 | Estado |
|---|---|---|---|
| Logs resueltos en local | >= 50 % | 62,6 % | pasa |
| Logs resueltos correctos | >= 95 % | 94,4 % (117 de 124) | no cumple |
| Macro F1 (6 clases) | >= 70 % | 82,5 % | pasa |
| Mejora sobre la mejor herramienta gratuita | +10 puntos | +13,5 (TF-IDF + regresion logistica 69,0 %) | pasa |
| Lineas de causa (F1) | >= 70 % | 59,8 % | no cumple |
| Tiempo de CPU por log, 4 hilos | <= 10.000 ms | 5.648 ms | pasa |

Comparativa 0.2.0 frente a 0.1.0 sobre los mismos 198 logs (Mac):

| Metrica | 0.2.0 | 0.1.0 |
|---|---|---|
| Clase correcta | 85,4 % | 83,8 % |
| Macro F1 | 82,5 % | 81,2 % |
| Lineas de causa | 59,8 % | 56,2 % |
| Resueltos en local | 62,6 % (124 logs) | 32,8 % (65 logs) |
| Resueltos correctos | 94,4 % (7 errores) | 96,9 % (2 errores) |
| Tiempo de CPU por log, 4 hilos | 5,6 s | 1,0 s |

Resultados por ecosistema (0.2.0):

| Ecosistema | Logs | Repos | Clase correcta | Lineas de causa |
|---|---|---|---|---|
| docker | 28 | 8 | 85,7 % | 61,6 % |
| go | 41 | 8 | 92,7 % | 73,3 % |
| jsts | 41 | 8 | 85,4 % | 61,2 % |
| python | 44 | 8 | 86,4 % | 46,7 % |
| rust | 44 | 8 | 77,3 % | 57,7 % |

F1 por clase (0.2.0):

| Clase | Logs de test | F1 |
|---|---|---|
| ci_config | 45 | 0,78 |
| compile_build | 16 | 0,86 |
| dependency_conflict | 34 | 0,81 |
| flaky_infra | 12 | 0,62 |
| lint_type | 30 | 0,93 |
| security_policy | 3 | 0,80 |
| test_assertion | 58 | 0,95 |

Comparativa con otras herramientas sobre los mismos logs: reglas sobre el bloque de error (8 clases) obtienen 39,4 % de clase correcta, 40,9 % de macro F1 y 41,1 % de lineas de causa; Drain3 con plantillas y reglas (6 clases) obtiene 25,3 %, 19,7 % y 38,8 % respectivamente; TF-IDF con regresion logistica alcanza 69,0 % de macro F1. Los datos completos y el script de recalculo estan en el dataset moteml/triage-ci-bench.

## Requisitos de hardware

- Inferencia exclusivamente en CPU: no requiere GPU.
- Tamano de los archivos del modelo: aproximadamente 850 MB (repositorio de 0,9 GB), descargados en el primer uso.
- Tiempo de CPU estimado: unos 5,6 s por log con 4 hilos en Mac; unos 5.648 ms en la barra de release; en Linux x86 de 2 nucleos en la nube los resultados de clasificacion fueron similares (84,3 % de clase correcta, 61,1 % resueltos).
- Dependencias de ejecucion: numpy, onnxruntime y tokenizers; la libreria moteml 0.12.1 o posterior ejecuta la version 0.2.0.
- No se proporcionan datos de VRAM ni de GPU recomendadas porque el modelo no usa GPU.
- Las diferencias de redondeo de la aritmetica de 8 bits entre procesadores provocan confianzas ligeramente distintas: en Linux x86 el modelo eligio una clase distinta en 9 de 198 logs y una decision de resuelto distinta en 17.

## Comparativa con modelos similares

| Herramienta | Enfoque | Clase correcta | Macro F1 | Lineas de causa | Resueltos | Licencia / disponibilidad |
|---|---|---|---|---|---|---|
| triage-ci 0.2.0 | ModernBERT-large en ensemble, ONNX 8 bits | 85,4 % | 82,5 % | 59,8 % | 62,6 % | Apache 2.0, Hugging Face |
| Reglas sobre el bloque de error | Heuristicas (8 clases) | 39,4 % | 40,9 % | 41,1 % | n/a | no disponible |
| Drain3 + reglas | Plantillas de log (6 clases) | 25,3 % | 19,7 % | 38,8 % | n/a | no disponible |
| TF-IDF + regresion logistica | Clasificador clasico | no disponible | 69,0 % | no disponible | no disponible | no disponible |

No se dispone de comparativas con otros modelos de clasificacion de logs de CI en la informacion proporcionada.

## Limitaciones y advertencias

- Version preview: el autor declara explicitamente que se incumplieron dos criterios de la barra de release (94,4 % de acierto en logs resueltos frente al 95 % objetivo, y F1 de lineas de causa de 59,8 % frente al 70 % objetivo).
- Solo soporta ingles; los logs en otros idiomas no estan cubiertos.
- El test de evaluacion ya ha puntuado cinco modelos, y el ensemble se probo despues de que el modelo de 3.072 tokens obtuviera peor resultado que 0.1.0 en ese test; el autor advierte de que hace falta un test nuevo antes de la siguiente version, por lo que las cifras pueden estar optimizadas respecto al conjunto de evaluacion.
- Las etiquetas del test las generaron modelos locales con revision de Claude, no anotadores humanos, lo que introduce sesgo del etiquetador.
- La clase flaky_infra tiene el F1 mas bajo (0,62) y security_policy solo cuenta con 3 logs de test, por lo que su F1 (0,80) tiene poca base estadistica.
- El rendimiento varia por ecosistema: Rust obtiene 77,3 % de clase correcta frente al 92,7 % de Go; las lineas de causa en Python caen al 46,7 %.
- La aritmetica de 8 bits produce confianzas distintas segun el procesador, lo que puede cambiar la decision de resuelto en torno al umbral.
- El umbral de confianza y la regla de lineas de causa se calibraron sobre logs de entrenamiento reservados; en produccion con distribuciones de logs distintas puede requerir recalibracion.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base ModernBERT-large tiene su propia licencia que conviene verificar.
- El modelo solo clasifica y localiza lineas; no genera explicaciones ni corrige los fallos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moteml/triage-ci
- Dataset de evaluacion: https://huggingface.co/datasets/moteml/triage-ci-bench
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large
