# ai4ce/CityPedia-SAE

## Resumen

CityPedia-SAE es un conjunto de tres autoencoders dispersos (sparse autoencoders, SAE) publicados por el grupo ai4ce junto al artículo *CityPedia: Mask-Grounded Concept Acquisition for Urban Visual Analysis* (arXiv:2612.00548). No es un modelo generativo, sino una herramienta de interpretabilidad y extracción de conceptos: cada checkpoint aprende un diccionario disperso de 16.384 átomos sobre los tokens de parche de CLIP ViT-L/14 (bloque 22, resolución 224 px), de modo que es posible descomponer representaciones visuales de escenas urbanas en características interpretables individualmente.

Hay tres checkpoints, uno por dataset de entrenamiento (TSP6K, Cityscapes y BDD100K), todos en la configuración principal del artículo: arquitectura TopK SAE con k = 32 y semilla 0. Cada fichero `.safetensors` ocupa 134 MB y el repositorio suma aproximadamente 0,4 GB. El interés actual está en la interpretabilidad de visión por computador aplicada a dominios urbanos concretos y en la posibilidad de reutilizar los conceptos aprendidos para segmentación, anotación o análisis de escenas de tráfico. La licencia CC BY-NC 4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse autoencoder TopK sobre tokens de parche de CLIP ViT-L/14 (bloque 22, 224 px) |
| Parametros totales | 16.384 átomos `W_enc` (16384 x 1024) + bias, `W_dec` (1024 x 16384) + bias; en float32 |
| Parametros activos | k = 32 átomos activos por token (TopK) |
| Longitud de contexto | No aplica (actúa por token de parche; no modela secuencias) |
| Tipos de cuantizacion | No disponible; pesos publicados en float32 |
| Idiomas soportados | No disponible (modelo visual, independiente de idioma) |
| Licencia | CC BY-NC 4.0 |
| Formato de pesos | `.safetensors` (un fichero por dataset) + configuración `.yaml` y `SHA256SUMS` |

## Arquitectura y entrenamiento

Cada checkpoint es un autoencoder disperso de enmascarado TopK que opera sobre la salida del bloque 22 de CLIP ViT-L/14 a 224 px, normalizada con norma L2 unitaria por token. La codificación es `z = topk(W_enc (x - b_dec) + b_enc)`, de forma que solo se conservan las k = 32 activaciones mayores por token, lo que produce representaciones altamente dispersas sobre un diccionario de 16.384 átomos y una dimensión latente de 1024. Los tensores almacenados son `W_enc.weight`, `W_enc.bias`, `W_dec.weight` y `W_dec.bias`.

Hay tres variantes entrenadas de forma independiente, una sobre TSP6K, otra sobre Cityscapes y otra sobre BDD100K. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de ajuste adicionales. El artículo describe el método CityPedia como adquisición de conceptos guiada por máscaras para análisis visual urbano, y estos SAE son uno de los artefactos liberados para inspeccionar los conceptos descubiertos. El código de referencia se carga con `citypedia.sae.load_sae`, que descarga y verifica el checkpoint antes de instanciar el módulo.

## Capacidades

- Codificación dispersa de tokens visuales de parche procedentes de CLIP ViT-L/14, con dimensión de entrada 1024.
- Extracción de conceptos interpretables mediante los 16.384 átomos del diccionario, con 32 activaciones por token.
- Análisis de escenas urbanas y de conducción en tres dominios: vista urbana general (TSP6K), segmentación de ciudad (Cityscapes) y tráfico con cajas de detección (BDD100K).
- Reconstrucción de representaciones: decodificación a partir de la activación dispersa mediante `W_dec`.
- Integración con pipelines de interpretabilidad y análisis de características, apoyada en el paquete `citypedia`.
- No incluye generación de texto, visión-lenguaje, tool calling ni capacidades agenticas: es un componente de análisis, no un modelo de propósito general.

## Casos de uso

- Interpretabilidad de un backbone de visión: dado un clasificador o un pipeline de segmentación basado en CLIP ViT-L/14, se descompone cada token en 32 átomos activos para auditar qué conceptos activan las predicciones.
- Análisis de escenas de tráfico con BDD100K: el checkpoint específico permite estudiar qué átomos se asocian a vehículos, peatones, señales o carreteras en imágenes de conducción.
- Estudio de segmentación urbana con Cityscapes: los conceptos obtenidos sobre este dominio sirven para revisar coherencia entre regiones etiquetadas y características latentes del modelo.
- Investigación de clasificación de vistas urbanas con TSP6K: los átomos del diccionario actúan como descriptor intermedio interpretable para experimentos de atribución de clases.
- Construcción de features dispersas para modelos aguas abajo: la activación TopK con k = 32 y 1024 entradas puede alimentar clasificadores ligeros o detectores de anomalías en escenas urbanas.
- Detección de sesgos y conceptos espurios: al inspeccionar los átomos activados en subconjuntos de datos se pueden señalar correlaciones no deseadas aprendidas por CLIP ViT-L/14.
- Reproducción de experimentos del artículo: los checkpoints de la configuración principal (semilla 0) permiten replicar las figuras y tablas del trabajo de CityPedia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: cada checkpoint ocupa 134 MB en float32 (pesos completos de encoder y decoder); con activaciones y lotes pequeños la huella es inferior a 1 GB.
- GPU recomendadas: no se especifican; cualquier GPU con al menos 1-2 GB de memoria libre puede ejecutar el SAE. Como el backbone CLIP ViT-L/14 es el componente pesado, se recomienda una GPU con 8 GB o más (RTX 3060/4070, RTX 4090, A100 o H100) si se procesan imágenes en lote.
- GPU de consumo: cabe holgadamente en cualquier GPU de consumo moderna (RTX 20/30/40, RTX 4090), e incluso en iGPU o en CPU si se procesan pocas imágenes.
- Opciones de despliegue: el paquete `citypedia` con `load_sae` es la ruta oficial; el fichero `.safetensors` puede cargarse con `safetensors.torch` y el `.yaml` permite reconstruir el módulo. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un LLM.
- Latencia y throughput: no se proporcionan cifras; dependerán principalmente del backbone CLIP ViT-L/14, no del SAE, cuyo coste por token es una multiplicación dispersa 1024 x 16384 con TopK sobre 32 salidas.

## Comparativa con modelos similares

| Modelo | Tipo | Dimensión de entrada | Átomos | k activos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CityPedia-SAE (TSP6K) | TopK SAE sobre CLIP ViT-L/14 | 1024 | 16.384 | 32 | CC BY-NC 4.0 | Hugging Face |
| CityPedia-SAE (Cityscapes) | TopK SAE sobre CLIP ViT-L/14 | 1024 | 16.384 | 32 | CC BY-NC 4.0 | Hugging Face |
| CityPedia-SAE (BDD100K) | TopK SAE sobre CLIP ViT-L/14 | 1024 | 16.384 | 32 | CC BY-NC 4.0 | Hugging Face |
| Otros SAE sobre CLIP ViT-L/14 | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay en la información proporcionada modelos alternativos comparables con datos verificables; la comparativa se limita a las tres variantes de CityPedia-SAE entre sí.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohibido el uso comercial de los pesos sin permiso adicional del autor.
- Se trata de un SAE, no de un modelo generativo: no responde a prompts ni genera texto; requiere como entrada tokens de CLIP ViT-L/14 bloque 22 a 224 px, normalizados con L2 unitaria.
- Cada checkpoint está entrenado para un único dataset (TSP6K, Cityscapes o BDD100K); su uso fuera de ese dominio puede reducir la interpretabilidad de los átomos.
- Los conceptos activados son proxies estadísticos y pueden arrastrar sesgos presentes en CLIP ViT-L/14 y en los datasets de entrenamiento (escenas de conducción, ciudades etiquetadas).
- La reconstrucción no es exacta: TopK con k = 32 introduce error de aproximación que conviene cuantificar antes de usarlo como sustituto de las características completas.
- No se documentan idiomas ni cobertura geográfica de los datasets; las conclusiones extraídas no son necesariamente extrapolables a otras regiones.
- El repositorio muestra 0 descargas y 1 like: es un artefacto reciente (creado el 2026-12-16) sin validación comunitaria extensa.
- La documentación disponible es breve: no se detallan hiperparámetros de entrenamiento ni protocolos de evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/ai4ce/CityPedia-SAE
- Artículo: https://arxiv.org/abs/2612.00548
- Página del proyecto: https://ai4ce.github.io/CityPedia
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
