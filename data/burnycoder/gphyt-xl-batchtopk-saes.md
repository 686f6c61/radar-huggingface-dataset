# BurnyCoder/gphyt-xl-batchtopk-saes

## Resumen

GPhyT-XL BatchTopK SAEs es un conjunto de tres autoencoders dispersos (sparse autoencoders, SAE) entrenados sobre las activaciones del modelo de fundacion fisica `gphyt-XL` (795,8 M de parametros), desarrollado por Libor "Burny" Burian (Hypercurious Lab). No es un modelo generativo, sino una herramienta de interpretabilidad mecanicista: descompone las activaciones internas del modelo fisico en caracteristicas dispersas y monitorizables, lo que permite analizar que representaciones aprende el transformer al procesar trayectorias de fluidodinamica y otros sistemas fisicos.

Los SAE se entrenaron sobre las activaciones post-GELU de las capas MLP de tres capas transformer concretas (temprana `L6`, intermedia `L16` y tardia `L27`), con una expansion 4x (de 5.120 a 20.480 caracteristicas) y una dispersion de k=32 atomos activos por token. Los datos de entrenamiento proceden de The Well, un conjunto de trayectorias multi-fisica de Polymathic AI.

La relevancia de esta publicacion reside en que aplica tecnicas de interpretabilidad (BatchTopK SAE, Bussmann, Leask y Nanda, 2024) a un dominio cientifico como la fisica computacional, donde la trazabilidad de las representaciones es especialmente valiosa. El resultado es una coleccion de checkpoints con metricas de reconstruccion (FVU) y de sustituibilidad fisica verificadas sobre conjuntos de test separados, con un tamano de repositorio de 1,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse autoencoder (SAE) BatchTopK sobre activaciones post-GELU de capas MLP de un transformer |
| Parametros totales | No disponible (el modelo base `gphyt-XL` tiene 795,8 M de parametros) |
| Parametros activos | No aplica (no es MoE); 32 atomos activos por token en el SAE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de dominio fisico, no linguistico) |
| Licencia | MIT |
| Formato de pesos | `.pt` (checkpoints PyTorch: `sae_XL_L6_exp4_k32_s0.pt`, `sae_XL_L16_exp4_k32_s0.pt`, `sae_XL_L27_exp4_k32_s0.pt`) |

Parametros adicionales del SAE:

| Parametro | Valor |
|---|---|
| Dimension de entrada (`d_in`) | 5.120 |
| Dimension del SAE (`d_sae`) | 20.480 (expansion 4x) |
| Dispersion (`k`) | 32 |
| Capas cubiertas | L6, L16, L27 |
| Modelo base | `flwi/Physics-Foundation-Model` (`gphyt-XL`) |
| Dataset de entrenamiento | The Well (Polymathic AI) |
| Tamano del repositorio | 1,3 GB |

## Arquitectura y entrenamiento

Cada SAE es un autoencoder disperso con arquitectura BatchTopK, una variante que aplica una seleccion top-k a nivel de lote en lugar de por muestra individual, lo que estabiliza el entrenamiento y mejora la utilizacion de caracteristicas. La expansion es 4x (5.120 a 20.480 dimensiones latentes) con k=32 atomos activos por token, lo que fuerza representaciones altamente dispersas y por tanto mas interpretables. Los SAE se entrenaron sobre las activaciones post-GELU de las capas MLP de `gphyt-XL` en tres profundidades distintas, lo que permite comparar como evolucionan las representaciones a lo largo del transformer.

El entrenamiento se realizo sobre trayectorias multi-fisica del dataset The Well, con tres semillas por capa y evaluacion sobre splits de test separados. Las metricas reportadas incluyen FVU (Fraction of Variance Unexplained), numero de atomos activos, similitud coseno maxima respecto a caracteristicas nativas, porcentaje de "near-copy" y NMSE de sustitucion fisica. La innovacion destacable es la metrica de "Live Physics Replacement NMSE", que mide si reemplazar las activaciones nativas por la reconstruccion del SAE degrada la prediccion fisica del modelo; valores cercanos a 1,0 indican que el SAE preserva la funcionalidad fisica del modelo base.

## Capacidades

- Descomposicion de activaciones internas de `gphyt-XL` en 20.480 caracteristicas dispersas por capa.
- Analisis de representaciones en tres profundidades (L6, L16, L27) para estudiar la jerarquia de caracteristicas.
- Reconstruccion fiel de activaciones: FVU de 0,1338 (L6), 0,0994 (L16) y 0,0642 (L27).
- Preservacion de la funcionalidad fisica: NMSE de sustitucion de 1,0008x (L6), 0,9962x (L16) y 1,0129x (L27).
- Ausencia de "near-copy" (0,00 % en las tres capas), lo que indica que las caracteristicas aprendidas no son meras copias de las nativas.
- Soporte para estudios de interpretabilidad mecanicista en dominios cientificos (fluidodinamica y multi-fisica).
- No soporta generacion de texto, codigo, vision, tool calling ni agentes: es una herramienta de analisis, no un modelo generativo.

## Casos de uso

- Analisis de representaciones en modelos fisicos: cargar los checkpoints y proyectar activaciones de `gphyt-XL` sobre el diccionario de 20.480 caracteristicas para identificar que conceptos fisicos (vorticidad, presion, velocidad) codifica cada atomo.
- Auditoria de modelos cientificos: usar la metrica de sustitucion fisica (NMSE ~1,0) para verificar que las explicaciones basadas en SAE no degradan la prediccion del modelo base antes de publicar hallazgos.
- Estudio de jerarquia de caracteristicas: comparar los atomos activos en L6, L16 y L27 para determinar en que profundidad emerge cada fenomeno fisico y como se transforma entre capas.
- Investigacion en interpretabilidad mecanicista: replicar el pipeline BatchTopK sobre otros modelos de fundacion cientifica (clima, materiales, biologia) usando este repositorio como referencia metodologica.
- Docencia y divulgacion: emplear el Neuron Atlas interactivo para visualizar que caracteristicas fisicas aprende un transformer y como se distribuyen por capa.
- Desarrollo de tecnicas de monitorizacion: integrar los SAE en pipelines de evaluacion continua para detectar deriva de representaciones cuando `gphyt-XL` se reentrena o se ajusta con nuevos datos fisicos.

## Benchmarks y rendimiento

Metricas reportadas por el autor (media de 3 semillas ± desviacion tipica, splits de test separados):

| Capa | Checkpoint | Val FVU | Atomos activos / 20.480 | Max coseno medio a nativo | Near-copy (>0,80) | NMSE sustitucion fisica |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| L6 | `sae_XL_L6_exp4_k32_s0.pt` | 0,1338 ± 0,0011 | 2.733 | 0,0681 | 0,00 % | 1,0008x |
| L16 | `sae_XL_L16_exp4_k32_s0.pt` | 0,0994 ± 0,0002 | 2.765 | 0,0668 | 0,00 % | 0,9962x |
| L27 | `sae_XL_L27_exp4_k32_s0.pt` | 0,0642 ± 0,0027 | 1.228 | 0,0587 | 0,00 % | 1,0129x |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no se trata de un modelo linguistico.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio completo ocupa 1,3 GB; cada checkpoint individual es del orden de cientos de MB (no se detalla el desglose por fichero). Cabe holgadamente en cualquier GPU consumer con 8 GB o mas.
- GPU recomendadas: cualquier GPU con soporte CUDA (RTX 3060 en adelante) es suficiente para cargar los SAE; para procesar lotes grandes de activaciones de `gphyt-XL` se recomienda RTX 4090, A100 o H100.
- Cabe en GPU consumer: si, en modelos como RTX 3060, RTX 4060, RTX 4070 o superiores.
- Opciones de despliegue: los checkpoints son ficheros `.pt` de PyTorch; se cargan con `torch.load`. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros SAE entrenados sobre modelos de fundacion fisica con los que comparar directamente. Como referencia metodologica, el articulo de BatchTopK SAE (Bussmann, Leask y Nanda, 2024, arXiv:2412.06410) describe la tecnica base, pero no se aportan resultados comparables sobre el mismo modelo o dominio.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, codigo ni predicciones fisicas por si mismo; solo descompone activaciones de `gphyt-XL`.
- Dependencia estricta del modelo base: los SAE solo son validos para `flwi/Physics-Foundation-Model` en las capas L6, L16 y L27; no se pueden aplicar a otras arquitecturas o pesos.
- Cobertura limitada a tres capas: no se cubren todas las capas del transformer, por lo que el analisis de la jerarquia de representaciones es parcial.
- FVU no nulo: entre el 6,4 % y el 13,4 % de la varianza de las activaciones no se explica por el SAE, lo que implica perdida de informacion en la reconstruccion.
- Sesgos del dataset: el entrenamiento se limita a The Well (trayectorias multi-fisica), por lo que las caracteristicas aprendidas pueden no generalizar a otros regimenes fisicos o dominios cientificos.
- Riesgo de interpretacion erronea: la baja similitud coseno con caracteristicas nativas (0,0587-0,0681) y la ausencia de near-copy indican que los atomos no son interpretables de forma trivial; requieren validacion adicional.
- Licencia MIT: permite uso comercial y modificacion, pero el modelo base `gphyt-XL` puede tener sus propias condiciones que deben verificarse por separado.
- Sin datos de benchmarks estandar ni de rendimiento en produccion; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que refleja una validacion externa limitada.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/gphyt-xl-batchtopk-saes
- Modelo base: https://huggingface.co/flwi/Physics-Foundation-Model
- Codigo y estudio completo: https://github.com/BurnyCoder/general-physics-transformer-neuron-interpretability
- Neuron Atlas interactivo: https://burnycoder.github.io/general-physics-transformer-neuron-interpretability/
- Coleccion de investigacion: https://huggingface.co/collections/BurnyCoder/gphyt-neuron-interpretability-6b130297d026de0a1238f04c
- Paper BatchTopK SAE: https://arxiv.org/abs/2412.06410
- Paper gphyt-XL: https://arxiv.org/abs/2509.13805
- Dataset The Well: https://huggingface.co/polymathic-ai
