# kammakamma/KammaGalaxy

## Resumen

KammaGalaxy (identificador interno KAMMA-GAL-01) es un modelo de clasificacion de imagenes astronomicas desarrollado por el usuario kammakamma. Su proposito es reconocer la morfologia de galaxias a partir de recortes RGB de 69 x 69 pixeles procedentes de SDSS (bandas g, r e i), incluyendo la deteccion de anillos de Einstein, un fenomeno de lente gravitacional que aparece cuando una galaxia masiva distorsiona la luz de un objeto situado detras.

El modelo es una red convolucional pequena, con aproximadamente 892.000 pesos, que promedia las predicciones sobre cuatro rotaciones de la imagen de entrada. Se entrena sobre 21.785 imagenes de Galaxy10 SDSS, de las que 4.357 se reservan para evaluacion, y anade anillos simulados dibujados sobre galaxias suaves para aprender la clase de lente gravitacional.

Es relevante como ejemplo de modelo ligero y ejecutable en CPU para tareas de clasificacion astronomica, pero con una limitacion critica declarada por el propio autor: la clase de anillos nunca ha visto un anillo real durante el entrenamiento, por lo que su utilidad en deteccion real de lentes gravitacionales no esta validada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional (CNN), prediccion promediada sobre cuatro rotaciones |
| Parametros totales | Aproximadamente 892.000 pesos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada fija de imagen) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (etiquetas y documentacion); la tarea no es textual |
| Licencia | CC BY 4.0 para pesos y textos; MIT para el codigo |
| Formato de pesos | safetensors (cargado via huggingface_hub snapshot_download) |

## Arquitectura y entrenamiento

El modelo es una red convolucional de aproximadamente 892.000 pesos que procesa imagenes RGB de 69 x 69 pixeles correspondientes a las bandas SDSS g, r e i. En inferencia, la prediccion final se obtiene promediando las salidas de la red sobre cuatro rotaciones de la imagen, una tecnica de aumento en test que aporta robustez frente a la orientacion de la galaxia.

El entrenamiento utiliza 21.785 imagenes de Galaxy10 SDSS (Leung y Bovy), con 4.357 ejemplos reservados para prueba. Para la clase de anillos de Einstein se generaron anillos simulados dibujados sobre galaxias suaves, dado que el conjunto base no contiene este fenomeno de forma etiquetada. La model card no detalla hiperparametros, funcion de perdida, numero de epocas ni si se aplico ajuste fino o regularizacion adicional. El autor indica que el desarrollo se realizo con ayuda de IA (Claude).

## Capacidades

- Clasificacion de morfologia galactica en categorias como galaxia suave, disco visto de canto, espiral y disco de frente sin brazos.
- Deteccion de anillos de Einstein simulados, con una tasa declarada del 97 % a un 1 % de falsos positivos y del 95 % a un 0,1 % de falsos positivos.
- Inferencia sobre imagenes RGB de 69 x 69 pixeles en bandas SDSS g, r e i.
- Ejecucion en CPU sin necesidad de GPU, con dependencias numpy, torch, safetensors y huggingface_hub.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un clasificador de imagenes.

## Casos de uso

- Clasificacion automatica de catalogos SDSS: el modelo puede procesar recortes de 69 x 69 pixeles de galaxias y asignar una etiqueta morfologica, adecuado por su bajo coste computacional para filtrar grandes volumenes de imagenes en CPU.
- Preetiquetado para proyectos de ciencia ciudadana: sirve para priorizar imagenes en plataformas tipo Galaxy Zoo, marcando candidatos a espirales o discos y reduciendo el trabajo manual de los voluntarios.
- Deteccion preliminar de candidatos a lente gravitacional en anillos simulados: puede usarse como filtro de primera pasada en pipelines que generen o contengan anillos artificiales, aunque no esta validado con anillos reales.
- Control de calidad de recortes astronomicos: al distinguir morfologias basicas, permite detectar recortes mal centrados o de baja calidad antes de pasarlos a un pipeline de analisis.
- Material docente y demostraciones: su tamano reducido y ejecucion en CPU lo hacen adecuado para talleres de aprendizaje automatico aplicado a astronomia con datos SDSS.
- Integracion en pipelines de investigacion con requisitos de licencia permisiva: la combinacion de pesos CC BY 4.0 y codigo MIT facilita su reutilizacion en proyectos academicos y comerciales con atribucion.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Precision en imagenes retenidas | 91 % |
| Clase mas frecuente como linea base | 63 % |
| Galaxia suave | 96 % |
| Disco visto de canto | 97 % |
| Espiral | 84 % |
| Disco de frente sin brazos | 74 % |
| Anillos simulados (1 % falsos positivos) | 97 % |
| Anillos simulados (0,1 % falsos positivos) | 95 % |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB para pesos en precision estandar; el modelo cabe en cualquier equipo.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (por ejemplo, RTX 4090) aceleraria el procesamiento por lotes, aunque no es necesaria.
- Cabe en GPU consumer y en equipos sin GPU dedicada.
- Opciones de despliegue: el autor proporciona una funcion load() en el modulo kamma_models del repositorio de GitHub, cargando pesos safetensors mediante huggingface_hub. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KammaGalaxy (KAMMA-GAL-01) | Aproximadamente 892.000 | No aplica (imagen 69 x 69) | 91 % en prueba retenida | CC BY 4.0 (pesos), MIT (codigo) | Hugging Face y GitHub |
| Alternativas de clasificacion morfologica galactica | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La clase de anillos de Einstein nunca ha visto un anillo real durante el entrenamiento; 31 imagenes reales obtuvieron puntuaciones superiores a 0,5 y la mayoria eran discos ordinarios, por lo que no debe usarse para deteccion real de lentes gravitacionales sin validacion adicional.
- Solo se ha probado con imagenes preparadas como Galaxy10 SDSS; el rendimiento con otros sondeos o formatos es desconocido.
- La precision en la clase de disco de frente sin brazos es del 74 %, la mas baja del conjunto, lo que indica confusiones probables con otras morfologias.
- Riesgo de alucinacion en sentido figurado: el clasificador puede asignar etiquetas con confianza a imagenes fuera de distribucion; conviene aplicar umbrales de confianza.
- Licencia CC BY 4.0: permite uso comercial con atribucion; el codigo es MIT. Es necesario acreditar a KammaKamma y citar el modelo.
- Modelo pequeno y de un solo autor, sin validacion independiente publicada; la fiabilidad en produccion depende de pruebas propias.
- Sesgos en los datos: Galaxy10 SDSS procede de un unico sondeo y puede sobrerrepresentar ciertos tipos de galaxias o condiciones de observacion.

## Enlaces

- Hugging Face: https://huggingface.co/kammakamma/KammaGalaxy
- GitHub del proyecto: https://github.com/KammaKamma/kamma-models
- Galaxy10 SDSS (Leung y Bovy): https://doi.org/10.5281/zenodo.10844811
- Sloan Digital Sky Survey: https://www.sdss.org/
