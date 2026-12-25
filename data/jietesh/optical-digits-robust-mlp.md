# jietesh/optical-digits-robust-mlp

## Resumen

`optical-digits-robust-mlp` es un clasificador de dígitos manuscritos (clases 0–9) publicado por el usuario jietesh en Hugging Face, con licencia MIT y orientado a fines educativos. No trabaja sobre imágenes en bruto: recibe un vector de 64 características de ocupación extraído de una imagen binaria de 32×32 normalizada, donde cada componente cuenta los píxeles de primer plano en un bloque de 4×4 (rango 0–16). Es, por tanto, un modelo de clasificación tabular sobre características, no un sistema OCR de producción.

El modelo comparado es un perceptrón multicapa (MLP) de una capa oculta con 64 unidades ReLU, entrenado con Adam junto a una línea base de regresión logística. Se evaluaron variantes entrenadas solo con datos limpios y con datos aumentados mediante traslaciones de una celda, ruido gaussiano aditivo y la combinación de ambos; la variante seleccionada ("robust_mlp") obtiene 97,22 % de exactitud en el conjunto de prueba limpio y 93,92 % ante desplazamientos, frente al 47,13 % del MLP entrenado solo con datos limpios.

La relevancia es didáctica: el repositorio documenta de forma transparente el protocolo de partición, la selección por validación, los pesos exportados (4.810 parámetros, 37.723 bytes) y la inferencia en NumPy puro sin pickle ni llamadas de red. El conjunto de datos subyacente es el Optical Recognition of Handwritten Digits del repositorio UCI (Alpaydin y Kaynak, 1998), con licencia CC BY 4.0, distinta de la licencia MIT del código y los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (perceptron multicapa) de una capa oculta con 64 unidades ReLU; entrada de 64 caracteristicas y salida de 10 clases |
| Parametros totales | 4.810 parametros exportados (37.723 bytes) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (clasificacion de vectores de 64 caracteristicas, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos exportados en NumPy en punto flotante; no se documentan formatos cuantizados) |
| Idiomas soportados | no disponible (modelo de clasificacion de imagenes, sin capacidades linguisticas) |
| Licencia | MIT (codigo y pesos); el conjunto de datos original UCI es CC BY 4.0 y no se incluye en el repositorio |
| Formato de pesos | `model.npz` (NumPy, sin pickle) |

## Arquitectura y entrenamiento

La arquitectura es un perceptron multicapa compacto de una capa oculta con 64 neuronas y activacion ReLU, con 64 entradas (vector de ocupacion de bloques 4×4) y 10 salidas correspondientes a los digitos 0–9. Se compara con una linea base de regresion logistica. Todas las variantes se entrenaron con el optimizador Adam, hiperparametros fijos y 150 iteraciones; las dos variantes MLP alcanzaron el limite fijo de iteraciones y emitieron un aviso de convergencia, por lo que no se afirma convergencia del optimizador.

El entrenamiento parte unicamente del fichero de entrenamiento de UCI, con una particion estratificada fija 80/20 (semilla 42). La particion de validacion es disjunta por muestras pero no por escritor. Se entrenaron tres variantes: MLP limpio, MLP con datos aumentados (traslaciones de una celda con relleno de ceros, ruido gaussiano aditivo con desviacion tipica de 1,8 unidades recortado a [0,16], y ambas combinadas). La seleccion del modelo se realizo exclusivamente sobre la validacion: exactitud media del 96,09 % para el MLP robusto frente al 71,56 % del MLP limpio, evaluando cuatro semillas de corrupcion fijas (11, 23, 37 y 53). La comparacion no se realizo a igual presupuesto computacional, ya que la variante aumentada ve mas ejemplos y pasos de optimizacion.

## Capacidades

- Clasificacion de digitos manuscritos (0–9) a partir de vectores de 64 caracteristicas de ocupacion 8×8.
- Salida de probabilidades por clase (`predict_proba`), con matriz de forma (1, 10) para una muestra.
- Inferencia por lotes mediante ficheros JSON con uno o varios vectores de 64 elementos.
- Robustez simulada a traslaciones de una celda y a ruido gaussiano aditivo en el espacio de caracteristicas.
- Ejecucion en NumPy puro, sin dependencias de pickle ni acceso a red durante la inferencia.
- Sin capacidades de generacion de texto, codigo, vision general, tool calling, agentes ni multilingues.

## Casos de uso

- Docencia de aprendizaje automatico: el repositorio sirve como ejemplo completo de particion estratificada, seleccion en validacion y evaluacion con corrupciones, con codigo de entrenamiento y pruebas unitarias reproducibles.
- Ensenanza de preprocesado de imagenes: permite mostrar por que un clasificador entrenado sobre caracteristicas de ocupacion 8×8 no funciona directamente sobre fotografias en bruto y como se debe normalizar la imagen antes de extraer los 64 valores.
- Estudio de robustez ante distribucion desplazada: los resultados con desplazamiento y ruido permiten ilustrar la brecha entre MLP limpio (47,13 % en shift) y MLP aumentado (93,92 % en shift) dentro de un mismo protocolo.
- Comparacion de lineas base: sirve como referencia tabular minima (regresion logistica frente a MLP) en proyectos educativos de clasificacion multiclase.
- Demostracion de exportacion de pesos a NumPy: ejemplo de empaquetado de pesos en `model.npz` e inferencia minima sin frameworks pesados.
- Pruebas de pipelines de clasificacion de bajo coste: con 4.810 parametros y solo NumPy, puede integrarse en entornos sin GPU para validar el formato de entrada y los flujos de inferencia.

## Benchmarks y rendimiento

Evaluacion sobre el conjunto de prueba original de UCI, disjunto por escritor (1.797 muestras). Valores expresados como exactitud / macro-F1 (%):

| Modelo | Limpio | Shift | Ruido | Shift + ruido |
|---|---:|---:|---:|---:|
| baseline_logistic | 94,66 / 94,67 | 43,09 / 41,97 | 93,84 / 93,86 | 41,28 / 40,25 |
| clean_mlp | 96,16 / 96,17 | 47,13 / 46,38 | 94,39 / 94,39 | 44,28 / 43,22 |
| robust_mlp | 97,22 / 97,22 | 93,92 / 93,91 | 95,97 / 95,97 | 91,42 / 91,42 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: no se requiere GPU; el modelo tiene 4.810 parametros (37.723 bytes) y se ejecuta en CPU con NumPy puro.
- GPU recomendadas: no aplica; cualquier CPU puede ejecutar la inferencia.
- Cabe en GPU consumer y en CPU de bajo consumo sin restricciones practicas, dado el tamano del modelo.
- Opciones de despliegue: script propio `inference.py` con NumPy y el fichero local `model.npz`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se publican mediciones de tiempo de ejecucion.
- Entorno probado: Python 3.12.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (prueba limpia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| robust_mlp (este modelo) | 4.810 | no aplica | 97,22 % exactitud / 97,22 % macro-F1 | MIT (pesos y codigo) | Hugging Face, `model.npz` |
| baseline_logistic (misma evaluacion) | no disponible | no aplica | 94,66 % exactitud / 94,67 % macro-F1 | MIT (repositorio) | Mismo repositorio |
| clean_mlp (misma evaluacion) | no disponible | no aplica | 96,16 % exactitud / 96,17 % macro-F1 | MIT (repositorio) | Mismo repositorio |
| OCR moderno sobre imagen en bruto | no disponible | no aplica | no disponible | no disponible | no disponible en la informacion proporcionada |

No se dispone de otros modelos comparables fuera de las variantes del propio repositorio.

## Limitaciones y advertencias

- Conjunto de datos historico y pequeno: 43 escritores en total (30 en entrenamiento y 13 en prueba) y 10 clases, lo que no representa camaras modernas, estilos de escritura actuales ni todas las poblaciones.
- Entrada restringida: requiere exactamente el formato de 64 caracteristicas de ocupacion 8×8 de UCI; las fotografias en bruto requieren un preprocesado previo correcto.
- Sin calibracion ni deteccion de distribucion fuera del dominio: las probabilidades no deben interpretarse como confianza calibrada. Entradas en blanco no tienen etiqueta de digito significativa.
- Las pruebas de corrupcion son simuladas (traslacion de una celda y ruido gaussiano con desviacion tipica 1,8) y no constituyen un modelo fisico calibrado de distorsion fotografica.
- No usar en reconocimiento de alto riesgo: evaluacion de examenes, identidad o documentos financieros.
- Las dos variantes MLP alcanzaron el limite de 150 iteraciones con aviso de convergencia; no se afirma convergencia del optimizador.
- La comparacion entre MLP limpio y MLP robusto no es equitativa en presupuesto computacional, ya que la variante aumentada procesa mas ejemplos y pasos.
- La particion de validacion no es disjunta por escritor, aunque el conjunto de prueba original de UCI si lo es.
- La model card indica que la inferencia alojada en el Hub no esta soportada; la model card es documentacion, no una garantia de despliegue.
- Licencias diferenciadas: MIT para codigo y pesos, CC BY 4.0 para el conjunto de datos UCI, que no se incluye en el repositorio y se descarga en tiempo de reproduccion con verificacion SHA-256.
- El software y el modelo deben revisarse y probarse de forma independiente antes de cualquier uso derivado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jietesh/optical-digits-robust-mlp
- Conjunto de datos UCI Optical Recognition of Handwritten Digits: https://archive.ics.uci.edu/dataset/80/optical+recognition+of+handwritten+digits
- DOI del conjunto de datos: https://doi.org/10.24432/C50P49
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
