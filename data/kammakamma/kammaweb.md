# kammakamma/KammaWeb

## Resumen

KammaWeb (identificador `KAMMA-LSS-02`) es un modelo tabular de clasificación orientado a astronomía, desarrollado por el autor kammakamma. Su objetivo es clasificar galaxias del Sloan Digital Sky Survey (SDSS) dentro de la estructura a gran escala del universo, distinguiendo tres tipos de estructuras: supercúmulos, filamentos y vacíos cósmicos (la conocida como "telaraña cósmica").

No se trata de un modelo de lenguaje ni de una red neuronal profunda: es un conjunto (ensemble) de modelos de árboles con gradient boosting, promediados entre varias versiones entrenadas con entradas ruidosas e incompletas. Incluye un archivo de pesos independiente por cada tipo de estructura. El modelo se entrenó sobre 576.493 galaxias del SDSS con catálogos de referencia de supercúmulos, filamentos y vacíos.

Es relevante para investigadores en cosmología y estructura a gran escala que necesiten inferir clasificaciones de estructuras cósmicas a partir de coordenadas de galaxias, con un modelo ligero que se ejecuta en CPU y sin dependencias de deep learning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de árboles con gradient boosting (tabular classification), con un archivo por tipo de estructura |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo tabular, entrada por objeto: posición (n, 3) y peso) |
| Tipos de cuantizacion | no disponible (no aplica a modelos de árboles) |
| Idiomas soportados | en (etiquetado del repo; el modelo no procesa texto) |
| Licencia | CC BY 4.0 para pesos y textos; MIT para el código |
| Formato de pesos | formato propio cargable con `kamma_models.load` desde el repo (sin ficheros pickle) |

## Arquitectura y entrenamiento

El modelo es un ensemble de árboles con gradient boosting entrenado para clasificación tabular. Según la model card, se promedian varios ensembles entrenados de forma distinta, incluidas copias con entradas faltantes y ruidosas. La entrada son las posiciones de galaxias en Mpc/h (distancia de corrimiento al rojo) con forma (n, 3) y un peso 1/completitud en esa distancia (rango 1 a 9 en entrenamiento). La salida es un diccionario con probabilidades para `supercluster`, `filament` y `void`.

El entrenamiento usa 576.493 galaxias del SDSS junto con catálogos publicados: galaxias y filamentos de Tempel et al. (2014), supercúmulos de Liivamägi et al. (2012) y vacíos de Varela et al. (2012), obtenidos vía VizieR. Las métricas reportadas provienen de validación cruzada con todos los pasos de entrenamiento dentro de cada fold; posteriormente el archivo publicado se reentrenó con todos los objetos.

## Capacidades

- Clasificación tabular de galaxias en tres tipos de estructura cósmica: supercúmulos, filamentos y vacíos.
- Entrada basada en posiciones 3D en Mpc/h más un peso de completitud por distancia.
- Manejo de entradas faltantes y ruidosas gracias al entrenamiento con copias corruptas y al promediado de ensembles.
- Ejecución en CPU con dependencias mínimas (numpy, scipy, huggingface_hub).
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni procesamiento de texto: es un modelo estrictamente tabular.

## Casos de uso

- Clasificación de galaxias del SDSS en estructuras a gran escala: dado un catálogo de posiciones 3D en Mpc/h, el modelo asigna probabilidades de pertenencia a supercúmulo, filamento o vacío para cada objeto, sustituyendo o complementando la identificación manual en catálogos existentes.
- Segmentación de la telaraña cósmica en simulaciones cosmológicas: aplicando el modelo sobre las coordenadas de galaxias simuladas se obtiene una etiqueta probabilística por objeto que permite construir mapas de estructuras sin entrenar un modelo propio.
- Estudios de estructura a gran escala con datos de nuevos surveys: al imitar catálogos de referencia, el modelo sirve como estimador rápido de estructuras en regiones con galaxias observadas antes de disponer de catálogos derivados.
- Análisis de completitud y cobertura de surveys: combinando el peso 1/completitud con las probabilidades predichas se pueden identificar zonas donde la densidad es demasiado baja (bordes del survey) donde el modelo pierde fiabilidad.
- Generación de etiquetas para aprendizaje supervisado posterior: las predicciones pueden usarse como pseudoetiquetas para entrenar modelos más específicos o para validar algoritmos de detección de estructuras.
- Integración en pipelines de análisis cosmológico reproducibles: al cargarse desde Hugging Face con `snapshot_download` y ejecutarse en CPU sin pickle, encaja en entornos de análisis con requisitos de reproducibilidad y sin GPU.

## Benchmarks y rendimiento

| Metrica | Supercluster | Filament | Void |
|---|---|---|---|
| AUC por validación cruzada por region | 0.920 | 0.864 | 0.795 |
| AUC en region separada (version estandar) | 0.866 | 0.861 | 0.861 |
| Mejor medida de densidad simple (referencia) | 0.80 | 0.78 | 0.83 |
| Objetos encontrados a limite estricto (1 %) | 22 % | 11 % | 10 % |

Los resultados de validación cruzada se obtuvieron con todos los pasos de entrenamiento dentro de los folds. La fila "region separada" corresponde a una evaluacion sobre una region distinta a la de entrenamiento, comparada con la mejor medida de densidad simple como linea base.

## Requisitos de hardware

- Inferencia en CPU: el modelo está diseñado explícitamente para ejecutarse en CPU, sin necesidad de GPU.
- VRAM: no aplica (modelo de árboles, no requiere memoria de GPU).
- GPU recomendadas: no aplica; cualquier entorno con CPU y Python es suficiente.
- Cabe en consumer GPU: no aplica.
- Opciones de despliegue: carga mediante `huggingface_hub.snapshot_download` y la función `kamma_models.load`; dependencias numpy, scipy y huggingface_hub. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles; la ejecución es sobre conjuntos de galaxias por lotes (entrada (n, 3)).

## Comparativa con modelos similares

No se dispone en la información proporcionada de modelos comparables de la misma categoría (clasificación tabular de estructuras cósmicas con gradient boosting sobre datos SDSS). No disponible.

## Limitaciones y advertencias

- El modelo imita catálogos preexistentes: la concordancia con ellos no demuestra la existencia real de una estructura.
- Definiciones de referencia simplificadas: los supercúmulos se marcaron como esferas de igual volumen y los filamentos como el espacio a menos de 0,5 Mpc/h de su eje; las etiquetas heredan esas aproximaciones.
- Pocos objetos alcanzan umbrales estrictos: al 1 % de límite estricto se encuentran el 22 % (supercúmulos), 11 % (filamentos) y 10 % (vacíos).
- En los bordes del survey las densidades son demasiado bajas y la fiabilidad cae; el peso de completitud ayuda pero no elimina el problema.
- El repo ocupa 0,0 GB y no se listan cuantizaciones ni formatos estándar; la carga depende del código incluido en el propio repo (sin pickle).
- Licencia CC BY 4.0 permite uso comercial con atribución; el código asociado es MIT. Es necesario citar el crédito indicado en la model card.
- Solo se declara el inglés como idioma del repo, aunque el modelo no procesa texto.
- El modelo se creó con ayuda de IA (Claude), según indica la propia model card.

## Enlaces

- Hugging Face: https://huggingface.co/kammakamma/KammaWeb
- GitHub de KammaKamma: https://github.com/KammaKamma/kamma-models
- Sloan Digital Sky Survey: https://www.sdss.org/
- VizieR: https://vizier.cds.unistra.fr/
- Referencias de catálogos: Tempel et al. (2014), Liivamägi et al. (2012), Varela et al. (2012)
