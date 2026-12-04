# calebrob6/nerf-earth

## Resumen

NeRF-Earth es una familia de codificadores de localización geográfica (location encoders) desarrollada por calebrob6. No es un modelo de lenguaje: cada modelo es un campo neuronal (neural field) que proyecta un par latitud/longitud en un vector de embedding de longitud unitaria, pensado para servir como extractor de características en modelos geoespaciales posteriores (por ejemplo, una sonda lineal o k-NN). La arquitectura combina una rejilla hash multirresolución aprendida sobre la esfera con un MLP de tipo SIREN; las coordenadas son la única entrada.

El repositorio incluye tres variantes: `n10` (1.023 dimensiones, 4,5 GB de pesos, entrenada con etiquetas de Overture Maps y destilación desde codificadores de Overture y Wikipedia), `smooth_global_seed65` (256 dimensiones, 6 MB, con señal contrastiva de Wikipedia más destilación de GeoCLIP) y `hashgrid_depth4_seed54` (256 dimensiones, 7 MB, solo con señal contrastiva de Wikipedia). La señal de Wikipedia procede de unos 12,7 millones de artículos georreferenciados en 320 idiomas, alineados de forma contrastiva con sus embeddings de texto de Cohere `embed-multilingual-v3`.

Es relevante ahora porque ofrece una representación densa y aprendida de la geografía mundial lista para usar como característica en tareas de regresión geoespacial, sin necesidad de ingeniería manual de features. El modelo se publica bajo licencia MIT y en formato safetensors para PyTorch.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Rejilla hash multirresolución sobre la esfera + MLP SIREN (campo neuronal implícito) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: un par latitud/longitud) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (modelo geoespacial, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors (config.json + model.safetensors), librería PyTorch |
| Dimensión de embedding | 1.023 (`n10`), 256 (`smooth_global_seed65` y `hashgrid_depth4_seed54`) |
| Tamaño de pesos | 4,5 GB (`n10`), 6 MB (`smooth_global_seed65`), 7 MB (`hashgrid_depth4_seed54`) |
| Entrada | latitud, longitud en grados (WGS84), en ese orden |
| Salida | vector float32 de longitud unitaria por coordenada |

## Arquitectura y entrenamiento

Cada modelo es un campo neuronal implícito que mapea coordenadas geográficas a embeddings. La arquitectura consiste en una rejilla hash multirresolución aprendida sobre la superficie de la esfera, seguida de un MLP de tipo SIREN (activaciones sinusoidales), que produce un vector de longitud unitaria. Las coordenadas latitud/longitud son la única entrada; no hay texto, imagen ni otro tipo de señal en la inferencia.

En cuanto a entrenamiento, `n10` se entrena con etiquetas de Overture Maps y destilación desde codificadores de Overture y Wikipedia. `smooth_global_seed65` usa señal contrastiva de Wikipedia (unos 12,7 millones de artículos georreferenciados en 320 idiomas alineados con embeddings de Cohere `embed-multilingual-v3`) más destilación desde el codificador de localización GeoCLIP como profesor. `hashgrid_depth4_seed54` se entrena únicamente con la señal contrastiva de Wikipedia. No se detalla en la información disponible el número de tokens, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables a este tipo de modelo).

## Capacidades

- Extracción de características geoespaciales: convierte latitud/longitud en embeddings densos de longitud unitaria para usar como features en modelos posteriores.
- Integración con sondas lineales y k-NN para tareas de regresión geográfica (el propio autor evalúa con una sonda ridge).
- Representación multirresolución de la geografía gracias a la rejilla hash sobre la esfera.
- Señal semántica derivada de contenido georreferenciado multilingüe (320 idiomas en la fuente de Wikipedia).
- Tres variantes con distinto equilibrio entre dimensión, tamaño de pesos y calidad (R²).
- No soporta tool calling, function calling, agentes, visión, audio ni generación de texto; no es un modelo de lenguaje.

## Casos de uso

- Enriquecimiento de features en modelos de precios inmobiliarios: usar el embedding de la coordenada de una vivienda como entrada adicional en un modelo de regresión de precios, aprovechando la representación aprendida de la geografía.
- Predicción de variables ambientales: incorporar el embedding de localización en modelos que estiman temperatura, precipitación o cobertura vegetal a partir de coordenadas.
- Análisis de datos de movilidad: codificar posiciones GPS de trayectorias para alimentar modelos de clasificación o clustering de patrones de desplazamiento.
- Sondas de evaluación geoespacial: emplear los embeddings como base para sondas lineales o k-NN en benchmarks de regresión geográfica, tal como se hace en CoordBench.
- Segmentación y agregación territorial: agrupar embeddings de puntos para detectar regiones con características geográficas similares sin definirlas manualmente.
- Sistemas de recomendación basados en ubicación: usar la similitud entre embeddings de coordenadas para recomendar lugares o servicios cercanos semánticamente.
- Investigación en representaciones neuronales de la geografía: comparar variantes (n10 frente a las de 256 dimensiones) para estudiar el compromiso entre tamaño y calidad de la representación.

## Benchmarks y rendimiento

Resultados de CoordBench (R² macro sobre 35 benchmarks de regresión, sonda ridge; particiones aleatoria y espacial de bloques de 10°). El autor advierte que estos benchmarks se usaron durante el desarrollo y que las capas de Overture usadas para entrenar `n10` solapan con algunos objetivos del benchmark, por lo que deben tratarse como resultados de desarrollo.

| Modelo | Dim | Pesos | Señal de entrenamiento | CoordBench R² (aleatoria / espacial) |
|---|---:|---:|---|---|
| `n10` | 1.023 | 4,5 GB | Etiquetas de Overture Maps + destilación | 0,733 / 0,568 |
| `smooth_global_seed65` | 256 | 6 MB | Wikipedia contrastiva + destilación de GeoCLIP | 0,564 / 0,219 |
| `hashgrid_depth4_seed54` | 256 | 7 MB | Wikipedia contrastiva | 0,544 / 0,214 |

## Requisitos de hardware

- `n10` necesita aproximadamente 4,5 GB de memoria (CPU o GPU) solo para los pesos.
- `smooth_global_seed65` (6 MB) y `hashgrid_depth4_seed54` (7 MB) caben holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: para `n10`, una GPU con al menos 6-8 GB de VRAM (RTX 3060 o superior, A100, H100); para las variantes de 256 dimensiones, cualquier GPU moderna o CPU es suficiente.
- Despliegue: la carga se hace con PyTorch y safetensors mediante la función `load` del módulo `nerf_earth.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Dimensión | Pesos | CoordBench R² (aleatoria / espacial) | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| NeRF-Earth `n10` | 1.023 | 4,5 GB | 0,733 / 0,568 | MIT | Hugging Face |
| NeRF-Earth `smooth_global_seed65` | 256 | 6 MB | 0,564 / 0,219 | MIT | Hugging Face |
| NeRF-Earth `hashgrid_depth4_seed54` | 256 | 7 MB | 0,544 / 0,214 | MIT | Hugging Face |
| GeoCLIP (codificador profesor) | no disponible | no disponible | no disponible | no disponible | GitHub |

No se dispone de datos de benchmarks de GeoCLIP ni de otros codificadores de localización comparables en la información proporcionada para establecer una comparación cuantitativa completa.

## Limitaciones y advertencias

- Los resultados de CoordBench son resultados de desarrollo: los benchmarks se usaron durante el desarrollo y las capas de Overture empleadas para entrenar `n10` solapan con algunos objetivos, por lo que el rendimiento real en producción puede ser inferior.
- La caída de R² en la partición espacial (0,568 frente a 0,733 en `n10`; 0,219 frente a 0,564 en `smooth_global_seed65`) indica menor capacidad de generalización a regiones geográficas no vistas.
- El modelo solo acepta latitud/longitud; no procesa texto, imágenes ni otras modalidades.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- Riesgo de sesgo geográfico: la cobertura y densidad de la señal de Wikipedia y de Overture Maps no es uniforme en todo el mundo, lo que puede producir representaciones de calidad desigual por región.
- Los mapas PCA muestran que los colores no son comparables entre modelos; las representaciones de distintas variantes no son intercambiables.
- Licencia MIT: permite uso comercial, pero conviene revisar las atribuciones de las fuentes de datos (Wikipedia CC BY-SA y Overture Maps) si se redistribuyen derivados.
- No se documentan tipos de cuantización ni requisitos de latencia/throughput para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/calebrob6/nerf-earth
- Suite de evaluación NeuralFTW: https://github.com/taylor-geospatial/neuralftw
- Codificador GeoCLIP: https://github.com/VicenteVivan/geo-clip
- Documentación de Overture Maps: https://docs.overturemaps.org/attribution/
- Mapa PCA de `n10`: https://huggingface.co/calebrob6/nerf-earth/resolve/main/n10/pca3_5km.png
- Mapa PCA de `smooth_global_seed65`: https://huggingface.co/calebrob6/nerf-earth/resolve/main/smooth_global_seed65/pca3_5km.png
- Mapa PCA de `hashgrid_depth4_seed54`: https://huggingface.co/calebrob6/nerf-earth/resolve/main/hashgrid_depth4_seed54/pca3_5km.png
