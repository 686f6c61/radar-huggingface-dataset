# Kaaado/agrovia-app

## Resumen

Agrovia for Android no es un modelo de lenguaje en sentido estricto, sino un repositorio de Hugging Face que distribuye una aplicacion Android (APK) para la deteccion de enfermedades en hojas de plantas mediante vision por computador ejecutada en el propio telefono, sin conexion a internet. Lo publica el usuario Kaaado bajo el identificador `Kaaado/agrovia-app` y se presenta como una version de prueba con anuncios, orientada a agricultores que necesitan diagnosticar el estado de una planta con la camara del movil.

La relevancia del proyecto radica en su enfoque de inferencia local (on-device) y multilingue (arabe, frances e ingles), pensado para entornos rurales con conectividad limitada. Sin embargo, la ficha disponible no documenta la arquitectura del modelo subyacente, el tamano de parametros, el dataset de entrenamiento ni la licencia, por lo que la evaluacion tecnica queda muy limitada con la informacion publicada.

El repositorio ocupa 0,2 GB y contiene dos APK: una para telefonos de 64 bits y otra para dispositivos mas antiguos de 32 bits, cada una acompanada de su hash SHA-256 para verificacion de integridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe, frances e ingles (segun la model card) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio distribuye APK, no pesos) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo de vision embebido en la aplicacion. La model card solo indica que la app realiza la comprobacion de una hoja con el telefono, sin internet, lo que sugiere un modelo de clasificacion de imagenes ejecutado localmente (probablemente mediante TensorFlow Lite, ONNX Runtime Mobile u otra runtime movil), pero no se especifica cual.

Tampoco hay datos sobre el dataset de entrenamiento, el numero de imagenes, las clases de enfermedades cubiertas, el proceso de anotacion ni si se aplico validacion por parte de expertos agronomicos. La propia model card advierte que "un agronomo no ha revisado todos sus textos todavia", lo que indica que el contenido divulgativo de la app no ha pasado una revision profesional completa.

## Capacidades

- Deteccion de enfermedades en hojas de plantas a partir de una fotografia tomada con el telefono.
- Funcionamiento completamente offline (sin conexion a internet).
- Interfaz multilingue en arabe, frances e ingles.
- Distribucion en dos variantes de APK: 64 bits (telefonos mayoritarios) y 32 bits (dispositivos antiguos).
- Verificacion de integridad mediante hashes SHA-256 publicados.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes.

## Casos de uso

- Diagnostico rapido en campo: un agricultor fotografia una hoja sospechosa y la app devuelve una posible identificacion de la enfermedad, util en parcelas sin cobertura movil.
- Extension agraria en zonas rurales: tecnicos y cooperativas pueden usar la app como primer filtro para priorizar que plantas requieren inspeccion presencial.
- Formacion de pequenos productores: la app sirve como material divulgativo multilingue (arabe, frances, ingles) para reconocer sintomas frecuentes.
- Uso en dispositivos de gama baja: la variante de 32 bits permite desplegar la herramienta en telefonos antiguos habituales en zonas rurales.
- Triaje previo a consulta con agronomo: la app aporta una primera hipotesis que el profesional puede confirmar o descartar.
- Escenarios de conectividad intermitente: al no requerir internet, funciona en invernaderos, almacenes o campos remotos donde la cobertura es nula.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye precision, recall, matriz de confusion ni comparacion con otros sistemas de deteccion de enfermedades en plantas.

## Requisitos de hardware

- Dispositivo Android con soporte para APK de 64 bits (mayoria de telefonos actuales) o de 32 bits (telefonos antiguos).
- No se especifica RAM minima, version minima de Android ni espacio en disco requerido, aunque el repositorio completo ocupa 0,2 GB.
- Inferencia local en CPU/GPU del telefono; no requiere servidor ni GPU dedicada.
- No se documentan opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI) porque no se distribuyen pesos del modelo.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Proyecto | Tipo | Ejecucion | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agrovia for Android | App Android con modelo de vision embebido | On-device, offline | Arabe, frances, ingles | no disponible | APK en Hugging Face |
| PlantVillage (dataset/modelos derivados) | Dataset y modelos de clasificacion de enfermedades | Servidor o movil | Ingles | Variable segun derivado | Publico en repositorios academicos |
| Modelos de vision genericos (p. ej. CLIP, ViT) | Modelos de proposito general | Servidor o movil | Multiples | Variable | Hugging Face |

La comparacion es aproximada porque Agrovia no publica detalles del modelo subyacente. Frente a soluciones basadas en PlantVillage, Agrovia destaca por su enfoque offline y multilingue, pero carece de documentacion tecnica y de metricas publicas que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- La model card advierte explicitamente de que la app "puede equivocarse" y recomienda observar los signos de la planta antes de actuar.
- Los textos de la aplicacion no han sido revisados integramente por un agronomo.
- Es una version de prueba con anuncios, no una version de produccion.
- No se especifica la licencia, por lo que el uso comercial y la redistribucion quedan en un limbo legal.
- No hay informacion sobre sesgos, cobertura de cultivos, enfermedades reconocidas ni calidad del dataset de entrenamiento.
- Riesgo de falsos positivos y falsos negativos en condiciones de iluminacion, fondo o angulo distintos a los del entrenamiento, algo habitual en modelos de vision moviles.
- No se documenta el modelo de vision ni su tamano, lo que impide estimar su huella de memoria o su precision esperada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Kaaado/agrovia-app
- APK 64 bits: https://huggingface.co/Kaaado/agrovia-app/resolve/main/Agrovia-2.4.0.apk?download=true
- APK 32 bits: https://huggingface.co/Kaaado/agrovia-app/resolve/main/Agrovia-2.4.0-older-phones.apk?download=true
- Sitio web del proyecto: https://agrovia-ai.vercel.app
