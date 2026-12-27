# hafeedtech/pca-digits

## Resumen

`hafeedtech/pca-digits` no es un modelo de lenguaje ni una red neuronal: es un artefacto safetensors con los parámetros ajustados de un análisis de componentes principales (PCA, ACP en francés) sobre dígitos manuscritos de 8x8 píxeles del dataset Optical Recognition of Handwritten Digits de scikit-learn. Lo publica el autor hafeedtech como material complementario de un artículo de su blog (hafeed.tech) y de un Space interactivo donde se elige cuántos componentes conservar y se reconstruye la imagen.

El repositorio contiene tres tensores numéricos (`mean`, `components` y `explained_variance`) que suman 4.224 parámetros: la media de las imágenes (64), los 64 autovectores ordenados de mayor a menor varianza (64x64) y la varianza explicada por cada eje (64). La proyección reduce los 64 píxeles a `k` números y permite reconstruir la imagen original aproximada con `mean + scores @ axes`.

Es relevante únicamente como ejemplo didáctico reproducible de reducción de dimensionalidad: no genera texto, no tiene pesos neuronales, no soporta inferencia generativa y su licencia AGPL-3.0 impone obligaciones copyleft si se reutiliza en código distribuido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PCA (analisis de componentes principales), no neuronal |
| Parametros totales | 4.224 valores numericos en 3 tensores (mean 64, components 64x64, explained_variance 64) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre vectores de 64 píxeles) |
| Tipos de cuantizacion | no disponible (tensores en coma flotante dentro de safetensors) |
| Idiomas soportados | no disponible (sin capacidades linguisticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (compatible con `safetensors.numpy.load_file`) |

## Arquitectura y entrenamiento

Es un ajuste estándar de PCA: los ejes son los autovectores de la matriz de covarianza de las primeras 1.437 imágenes del dataset de scikit-learn (`load_digits`, imágenes de 8x8 píxeles con valores de 0 a 16). Los píxeles comparten una única unidad, por lo que se centran (se resta la media) pero no se estandarizan. El signo de cada eje es arbitrario; el autor fija la convención de que el mayor valor de cada eje sea positivo.

No hay entrenamiento por gradiente, ni tokens de entrenamiento, ni ajuste por RLHF/DPO, ni innovaciones como decodificación especulativa o atención lineal. Los tensores exportados permiten reproducir exactamente la proyección y la reconstrucción con NumPy y `safetensors`, sin dependencias de scikit-learn en inferencia.

## Capacidades

- Proyección lineal de imágenes de 8x8 píxeles (64 dimensiones) a un número arbitrario `k` de componentes.
- Reconstrucción aproximada de la imagen original a partir de los `k` componentes (`mean + scores @ axes`).
- Cálculo de la varianza explicada acumulada mediante el tensor `explained_variance`.
- Sin capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.
- No incluye el clasificador de vecinos más cercanos que el autor usa en sus mediciones de "digits read": ese clasificador no está en el repositorio.

## Casos de uso

- Docencia de reducción de dimensionalidad: el artefacto permite mostrar en clase o en un notebook cómo se pasa de 64 píxeles a `k` componentes y cómo se reconstruye la imagen, con la varianza explicada asociada a cada valor de `k`.
- Compresión de características para clasificación ligera: proyectar dígitos de 8x8 a 10-16 componentes reduce el coste de un clasificador posterior (por ejemplo, k-NN) manteniendo entre el 72,7 % y el 83,5 % de la varianza.
- Validación reproducible de pipelines de preprocesado: sirve como referencia numérica fija (`mean`, `components`) para comprobar que una implementación propia de PCA coincide con la del artículo.
- Experimentos de visualización en 2D: con los dos primeros componentes se obtiene una proyección que conserva el 29,3 % de la varianza y permite inspeccionar la separación entre clases de dígitos.
- Demostración interactiva en el navegador: el Space del autor permite variar `k` y observar la reconstrucción, útil para contenidos divulgativos o material de formación.
- Pruebas de integración de la librería `safetensors`: al ser un repositorio minúsculo (menos de 0,01 GB), sirve para validar cargas y rutas de descarga con `huggingface_hub` en entornos de CI sin coste de ancho de banda.

## Benchmarks y rendimiento

El autor publica mediciones sobre 360 imágenes no vistas en el ajuste. "Digits read" es el porcentaje de imágenes clasificadas correctamente por una votación de sus tres vecinos más cercanos usando solo los componentes conservados; el clasificador no está incluido en el repositorio.

| Numeros conservados | Varianza conservada | Digits read |
|---|---|---|
| 2 | 29,3 % | 57,8 % |
| 5 | 53,2 % | 90,3 % |
| 10 | 72,7 % | 93,6 % |
| 16 | 83,5 % | 95,3 % |
| 32 | 96,3 % | 96,4 % |
| 64 | 100,0 % | 96,7 % |

## Requisitos de hardware

- VRAM: practicamente nula; los tres tensores suman 4.224 valores, del orden de decenas de kilobytes en coma flotante.
- GPU: no requiere GPU. Funciona en CPU, incluso en un móvil o en un entorno de navegador mediante el Space.
- Cabe en cualquier GPU consumer y en cualquier CPU, incluidos intérpretes de Python en contenedores de 64 MB.
- Despliegue: `huggingface_hub` + `safetensors.numpy` + NumPy en Python; el Space del autor ofrece una demo web. No aplica vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos generativos.
- Latencia y throughput: no publicados; la carga de safetensors es de milisegundos y la operación de proyección/reconstrucción es una multiplicación de matrices de tamaño 64x64.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hafeedtech/pca-digits | PCA sobre 8x8 | 4.224 valores | n/a | AGPL-3.0 | Hub, Space, código en GitHub |
| PCA de scikit-learn (`sklearn.datasets.load_digits` + `PCA`) | Implementación de referencia | n/a (se ajusta) | n/a | BSD | Librería Python |
| Autoencoder sobre `digits` | Red neuronal | no disponible | n/a | no disponible | Repositorios de tutoriales dispersos |

No hay comparativa adicional en la información proporcionada: se trata de un artefacto didáctico puntual, no de una familia de modelos. Frente a la implementación de scikit-learn, la ventaja es tener los tensores fijos y verificables sin dependencias; frente a un autoencoder, PCA es lineal, no aprende representaciones no lineales y su ajuste es determinista.

## Limitaciones y advertencias

- Es un modelo docente: no genera texto, no razona, no clasifica por sí solo y no tiene utilidad fuera de imágenes de 8x8 píxeles similares a las del dataset.
- Sensibilidad al preprocesado: cualquier imagen redimensionada o escalada de forma distinta a `load_digits` produce reconstrucciones sin significado.
- Tres píxeles no varían nunca en las imágenes de entrenamiento, por lo que los tres últimos ejes tienen varianza nula y no aportan información.
- La licencia AGPL-3.0 obliga a liberar el código derivado si se distribuye o se ofrece como servicio en red; para uso comercial propietario requiere revisión legal.
- Los "digits read" reportados (hasta 96,7 %) dependen de un clasificador de vecinos más cercanos no incluido en el repositorio, por lo que no son directamente reproducibles con el artefacto solo.
- Sesgos: los heredados del dataset Optical Recognition of Handwritten Digits (Alpaydin y Kaynak, 1998, CC BY 4.0), sin análisis de sesgo publicado.

## Enlaces

- Hugging Face: https://huggingface.co/hafeedtech/pca-digits
- Space de demostración: https://huggingface.co/spaces/hafeedtech/pca
- Artículo del autor: https://hafeed.tech/writing/principal-component-analysis/
- Código fuente: https://github.com/hafeedtech/hafeed.tech/tree/main/packages/pca
- Dataset: https://doi.org/10.24432/C50P49 (Optical Recognition of Handwritten Digits, UCI Machine Learning Repository, 1998)
