# Lebelo/fooling-images

## Resumen

Lebelo/fooling-images es un proyecto de investigacion experimental publicado en Hugging Face el 29 de diciembre de 2026 que reproduce el fenomeno de las "imagenes engañosas" (fooling images): imagenes que un clasificador de digitos MNIST clasifica con un 99 % de confianza como un digito, pese a no parecerse visualmente a ninguno. El autor implementa tanto la red neuronal como el algoritmo evolutivo desde cero en NumPy, sin frameworks de deep learning.

El objetivo no es distribuir un modelo entrenado para produccion, sino acompanar un articulo tecnico sobre busqueda evolutiva de entradas adversariales. El repositorio combina tecnicas de MAP-Elites (busqueda de calidad y diversidad en rejillas de comportamiento) y programacion genetica con redes CPPN (Compositional Pattern Producing Networks) para generar dichas imagenes.

Su relevancia es academica y educativa: permite estudiar adversarial examples y robustez de clasificadores en un entorno minimo y sin dependencias pesadas. El tamano del repositorio es de 0.0 GB y no se declara pipeline, licencia ni idiomas, lo que limita su uso directo en aplicaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal clasificadora de digitos MNIST implementada en NumPy, combinada con busqueda evolutiva MAP-Elites y CPPN |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (pesos en directorio `models/`, formato no especificado) |

## Arquitectura y entrenamiento

El proyecto consta de dos componentes: un clasificador de digitos entrenado sobre MNIST, implementado manualmente en NumPy (sin PyTorch ni TensorFlow), y un proceso de busqueda evolutiva que genera imagenes. Los scripts `e1.py` y `e2.py` comparan la evolucion directa de pixeles frente al uso de CPPN, y MAP-Elites frente a busqueda de un solo objetivo.

La evaluacion `e3.py` comprueba si las imagenes generadas engañan tambien a una segunda red neuronal distinta, lo que aporta una medida de transferibilidad de los ataques. El script `classifier.py --seed 1` permite reentrenar el clasificador descargando MNIST. No se detalla en la informacion disponible el numero de parametros, capas ni tamano del conjunto de evolucion.

## Capacidades

- Generacion de imagenes sinteticas que maximizan la confianza de un clasificador MNIST.
- Evaluacion de la transferibilidad de ataques adversariales entre clasificadores (`e3.py`).
- Busqueda de calidad y diversidad mediante MAP-Elites (rejilla de comportamiento).
- Variacion de imagenes mediante CPPN (redes composicionales generadoras de patrones).
- Optimizacion evolutiva mediante programacion genetica sobre pixeles directos.
- Ejecucion autocontenida en NumPy, sin dependencias de frameworks de deep learning.

## Casos de uso

- Investigacion sobre robustez adversarial: usar los scripts para reproducir experimentos de fooling images y medir como un clasificador MNIST asigna alta confianza a entradas irreconocibles.
- Docencia en IA evolutiva: sirve como ejemplo practico de MAP-Elites y programacion genetica implementados sin librerias de optimizacion.
- Estudio de transferibilidad de ataques: ejecutar `e3.py` para comprobar si las imagenes evadidoras obtenidas contra una red transferen a otra.
- Linea base para comparativas: comparar busqueda directa de pixeles frente a CPPN en experimentos controlados con semilla fija.
- Analisis de sensibilidad de clasificadores: estudiar la calibracion de confianza de redes pequeñas sobre entradas fuera de distribucion.
- Prototipado rapido sin GPU: ejecutar los scripts en CPU usando solo NumPy para experimentos exploratorios de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU mediante NumPy, sin GPU dedicada requerida.
- Entorno de ejecucion: `pip install -r requirements.txt`; se requiere descarga de MNIST para reentrenar con `python classifier.py --seed 1`.
- No se especifican GPU recomendadas ni VRAM estimada en la informacion disponible.
- No se documentan opciones de despliegue (vLLM, llama.cpp, Ollama ni TGI), al tratarse de scripts de investigacion y no de un modelo servible.
- No se proporcionan datos de latencia ni throughput.

## Comparativa con modelos similares

| Proyecto | Tipo | Licencia | Parametros | Contexto | Disponibilidad |
|---|---|---|---|---|---|
| Lebelo/fooling-images | Scripts NumPy de IA evolutiva sobre MNIST | No disponible | No disponible | No aplica | Hugging Face (0 descargas, 0 likes) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Proyecto experimental: no es un modelo de lenguaje ni un sistema listo para produccion; su aplicacion se limita a investigacion y docencia.
- Licencia no declarada: no es posible confirmar condiciones de uso comercial o redistribucion.
- Idioma no declarado y documentacion limitada: los scripts y la model card estan en ingles.
- Dependencia de MNIST: los resultados solo son validos para clasificadores entrenados sobre ese conjunto.
- No se reportan metricas cuantitativas de exito, transferibilidad ni parametros del clasificador, lo que dificulta reproducir numericamente los resultados.
- Riesgo de sobreajuste al clasificador concreto: la transferibilidad a terceros modelos debe verificarse manualmente con `e3.py`.

## Enlaces

- Hugging Face: https://huggingface.co/Lebelo/fooling-images
- Articulo tecnico: https://lebelo-portfolio.static.hf.space/projects/genetic-programming/
