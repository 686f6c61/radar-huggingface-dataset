# Alxk28/phishguard-models

## Resumen

PhishGuard models es una coleccion de clasificadores de URLs de phishing publicada por Alxk28 bajo licencia MIT. No se trata de un modelo de lenguaje, sino de un conjunto de artefactos de machine learning clasico y deep learning ligero orientados a una tarea concreta de ciberseguridad: decidir si una URL es legitima o maliciosa. El repositorio incluye cuatro modelos entrenados (dos Random Forest y dos CNN a nivel de caracter) junto con metadatos y configuraciones, y esta pensado para cargarse mediante el paquete `phishguard` del mismo autor, ya que la extraccion de caracteristicas debe coincidir exactamente con la usada en entrenamiento.

El interes del proyecto reside en su enfoque de robustez adversarial. Ademas de los modelos base, se publican versiones "hardened" reentrenadas con URLs de phishing reescritas de forma adversarial, lo que eleva la deteccion global en el conjunto de test adversarial del 63,0% al 92,5%. El ensemble promedia las probabilidades del Random Forest y de la CNN con umbral 0,5.

El tamano del repositorio es de 0,3 GB, y los modelos se entrenaron el 3 de diciembre de 2026 en Google Colab con una GPU T4 para la CNN. No hay informacion sobre el pipeline de Hugging Face ni sobre idiomas soportados, y el modelo no es un generador de texto: sus capacidades se limitan a la clasificacion binaria de URLs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest (scikit-learn 1.7.2) sobre 31 caracteristicas lexicas de URL y CNN a nivel de caracter (PyTorch) sobre la URL cruda |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: cadena de URL; no disponible la longitud maxima) |
| Tipos de cuantizacion | no aplica (joblib para RF, `.pt` para CNN; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (la entrada son URLs, no texto natural) |
| Licencia | MIT |
| Formato de pesos | `.joblib` (Random Forest) y `.pt` con `.json` de configuracion (CNN) |

## Arquitectura y entrenamiento

El sistema combina dos aproximaciones complementarias. Por un lado, un Random Forest de scikit-learn 1.7.2 entrenado sobre 31 caracteristicas lexicas extraidas de la URL. Por otro, una CNN a nivel de caracter que procesa la URL cruda como secuencia, lo que le permite aprender patrones de superficie sin ingenieria manual de caracteristicas. En inferencia, la aplicacion promedia las probabilidades de ambos modelos con un umbral de 0,5, dando lugar al ensemble.

Los datos de entrenamiento combinan el PhiUSIIL Phishing URL Dataset de UCI (CC BY 4.0), 300.000 URLs muestreadas de `ealvaradob/phishing-dataset` (enlaces profundos legitimos reales) y URLs legitimas de los dominios oficiales de 42 marcas. El split es de 378.056 URLs de entrenamiento, 54.009 de validacion y 108.018 de test, mas 136.293 URLs de entrenamiento adversarial y 38.842 de test adversarial. Las versiones hardened se reentrenaron con URLs de phishing reescritas de forma adversarial. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un clasificador supervisado.

## Capacidades

- Clasificacion binaria de URLs en legitima o phishing, con probabilidad de salida.
- Deteccion robusta frente a ataques de reescritura: homoglyphs, typosquatting, combosquatting, subdominios con marca, ofuscacion de palabras clave y mezclas.
- Verificacion de suplantacion de marca limitada a 42 marcas cubiertas explicitamente.
- Extraccion de 31 caracteristicas lexicas de URL mediante el paquete `phishguard`.
- Ensemble RF + CNN con umbral configurable (0,5 por defecto).
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- No procesa contenido de pagina, DNS, WHOIS ni certificados.

## Casos de uso

- Filtrado de URLs en pasarelas de correo: el ensemble clasifica enlaces entrantes antes de la entrega, con una tasa de falsos positivos del 1,6-1,7% en test limpio, adecuada para una primera capa de triaje.
- Pre-filtro en navegadores o proxies corporativos: la CNN a nivel de caracter procesa la URL cruda sin necesidad de resolver DNS, lo que permite decidir antes de la conexion y con baja latencia.
- Enriquecimiento de alertas SOC: asignar una probabilidad de phishing a cada URL de un incidente ayuda a priorizar analisis manual, usando el umbral 0,5 como criterio configurable.
- Deteccion de campanas de typosquatting: la version hardened detecta el 93,8% de los ataques typosquat frente al 35,9% del baseline, lo que la hace util para monitorizar dominios parecidos a marcas protegidas.
- Analisis de enlaces en aplicaciones de mensajeria: clasificacion en tiempo real de URLs compartidas, con el modelo Random Forest como opcion de menor coste computacional.
- Investigacion en robustez adversarial: el par baseline/hardened y los conjuntos de test adversarial permiten reproducir experimentos sobre ataques de reescritura de URLs.
- Modulo de formacion y concienciacion: integrar el detector en simuladores de phishing para etiquetar enlaces de campanas de entrenamiento.

## Benchmarks y rendimiento

Resultados en test limpio (108.018 URLs):

| Modelo | Accuracy | Precision | Recall | ROC-AUC | FPR |
|---|---|---|---|---|---|
| rf_baseline | 94,1% | 94,1% | 92,5% | 0,986 | 4,7% |
| cnn_baseline | 97,8% | 97,8% | 97,2% | 0,997 | 1,7% |
| ensemble_baseline | 97,9% | 98,0% | 97,3% | 0,997 | 1,6% |
| rf_hardened | 93,6% | 93,8% | 91,8% | 0,984 | 4,9% |
| cnn_hardened | 97,6% | 97,7% | 96,8% | 0,996 | 1,8% |
| ensemble_hardened | 97,7% | 97,9% | 96,9% | 0,996 | 1,7% |

Resultados en test adversarial (porcentaje de URLs de phishing atacadas aun detectadas, ensemble):

| Ataque | Baseline | Hardened |
|---|---|---|
| benign_mimicry | 55,3% | 64,4% |
| combosquat | 70,7% | 100,0% |
| homoglyph | 69,2% | 100,0% |
| homoglyph_brand | 33,2% | 100,0% |
| https_upgrade | 63,0% | 71,3% |
| keyword_obfuscation | 95,7% | 95,2% |
| mixed | 64,1% | 99,1% |
| path_shortening | 76,2% | 84,9% |
| subdomain_brand | 99,6% | 100,0% |
| typosquat | 35,9% | 93,8% |
| overall | 63,0% | 92,5% |

## Requisitos de hardware

- VRAM: no aplica en sentido estricto; el Random Forest se ejecuta en CPU y la CNN es de tamano reducido (repo de 0,3 GB en total). La inferencia de la CNN puede hacerse en CPU o en GPU de gama baja.
- GPU recomendadas: no se especifican; el entrenamiento de la CNN se realizo en una T4 de Google Colab, lo que sugiere que cualquier GPU consumer moderna es suficiente para reentrenar o inferir.
- Cabe en GPU consumer: si, cualquier GPU con soporte PyTorch; tambien en CPU.
- Opciones de despliegue: carga mediante `phishguard.inference.Detector`; el RF via joblib y la CNN via PyTorch. No se documentan integraciones con vLLM, TGI, llama.cpp ni Ollama (no aplican a este tipo de modelos).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de otros clasificadores de phishing comparables en la informacion proporcionada, por lo que la comparativa con alternativas de la misma categoria no esta disponible. Como referencia interna, el propio repositorio permite comparar sus variantes:

| Modelo | Accuracy (test limpio) | Deteccion adversarial global | Licencia | Formato |
|---|---|---|---|---|
| ensemble_hardened | 97,7% | 92,5% | MIT | joblib + .pt |
| ensemble_baseline | 97,9% | 63,0% | MIT | joblib + .pt |
| cnn_hardened | 97,6% | no desglosado | MIT | .pt |
| rf_hardened | 93,6% | no desglosado | MIT | joblib |

## Limitaciones y advertencias

- Los modelos solo ven la cadena de la URL: no tienen contenido de pagina, DNS, WHOIS ni datos de certificado, lo que limita la deteccion de phishing alojado en dominios limpios con rutas cortas.
- La suplantacion de marca solo se verifica para 42 marcas; otras marcas dependen de caracteristicas generales.
- El ataque de benign mimicry sigue siendo dificil: solo se detecta el 64,4% incluso en la version hardened.
- Los datos de entrenamiento reflejan phishing observado hasta 2024-2026; la precision se degradara a medida que cambien las tacticas de los atacantes.
- El modelo no debe usarse como unico control para bloquear o permitir trafico.
- Riesgo de sesgo derivado de la composicion del dataset (marcas y fuentes concretas); no se documenta analisis de sesgo.
- No hay informacion sobre el pipeline de Hugging Face ni sobre idiomas, y el modelo no es un LLM: no genera texto ni soporta instrucciones en lenguaje natural.
- La licencia MIT permite uso comercial, pero no se ofrecen garantias sobre el rendimiento en dominios distintos a los de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Alxk28/phishguard-models
- Repositorio del proyecto PhishGuard: https://github.com/Alok-28/PhishGuard
- Dataset PhiUSIIL Phishing URL Dataset (UCI): https://archive.ics.uci.edu/dataset/967/phiusiil+phishing+url+dataset
- Dataset ealvaradob/phishing-dataset: https://huggingface.co/datasets/ealvaradob/phishing-dataset
