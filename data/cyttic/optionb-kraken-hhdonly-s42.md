# cyttic/optionb-kraken-hhdonly-s42

## Resumen

`optionb-kraken-hhdonly-s42` es un modelo de reconocimiento de lineas de texto manuscrito (HTR, *handwritten text recognition*) entrenado para la herramienta Kraken 7.3 mediante el comando `ketos train` con la red VGSL por defecto. Lo publica el usuario `cyttic` y se ha entrenado desde cero sobre el split «HHD Option-B» (`cyttic/hhd-optionb-split`), con 3.872 lineas de entrenamiento, 949 de desarrollo y 955 de test, estas ultimas disjuntas por escritor y por parrafo.

El modelo resuelve el problema concreto de transcribir lineas manuscritas a texto plano y reporta, en el conjunto de test, un CER de 0,0794 y un WER de 0,3304 (metricas calculadas con `jiwer` sobre texto crudo). Su relevancia es acotada y experimental: el propio autor lo describe como «baseline for review item #12», es decir, una referencia de comparacion dentro de un proceso de revision, no un modelo de proposito general.

El repositorio no ocupa espacio de pesos (0,0 GB) y la model card solo documenta el proceso de entrenamiento y las metricas. No hay informacion sobre arquitectura detallada, idiomas, cuantizaciones ni uso previsto fuera del pipeline de Kraken.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red VGSL por defecto de Kraken 7.3 (`ketos train`); no se detalla la topologia interna |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | no disponible en la model card (formato propio de Kraken/ketos; el repo figura con 0,0 GB) |

## Arquitectura y entrenamiento

El modelo es un reconocedor de lineas para Kraken 7.3 entrenado con `ketos train` usando la red VGSL por defecto, *batch size* 16 y semilla 42 (`kraken_s42`). Se entrena desde cero (sin inicializacion a partir de un modelo preentrenado declarado) sobre el split HHD Option-B: 3.872 lineas de entrenamiento y 949 lineas de desarrollo para *early stopping*, con un 20 % de los escritores del conjunto de entrenamiento reservados para desarrollo (semilla 42). El mejor modelo se evalua una unica vez sobre 955 lineas de test, disjuntas por escritor y por parrafo.

La model card no describe la topologia de la red (numero de capas, canales, si incorpora capas recurrentes o mecanismos de atencion), ni el numero de pasos, epocas, composicion del dataset o cualquier fase de ajuste por refuerzo. Tampoco se documenta ningun tipo de decodificacion especulativa ni optimizacion de inferencia; el resultado reportado es una evaluacion estandar de Kraken sobre texto crudo.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de linea (transcripcion de imagenes de linea a cadena de texto) en el formato de entrada propio de Kraken.
- Evaluacion reportada con CER (0,0794) y WER (0,3304) sobre texto crudo sin normalizar.
- Entrenamiento reproducible: semilla 42, split publico y parametros de `ketos train` indicados en la model card.
- No se documenta soporte de *tool calling*, agentes, razonamiento multi-paso, vision mas alla del propio HTR, audio ni modo de razonamiento.
- No se documenta capacidad multilingue ni lista de idiomas.

## Casos de uso

- Transcripcion de lineas de manuscrito historico dentro de un pipeline de Kraken: el modelo recibe imagenes de lineas segmentadas y devuelve transcripciones; encaja en flujos de digitalizacion de archivos ya montados sobre `kraken`.
- Linea base reproducible para evaluacion interna: al fijar split, semilla y `ketos train` con *batch size* 16, permite comparar experimentos del «review item #12» frente a un punto de referencia con CER y WER conocidos.
- Validacion de cambios en el split de datos: al existir splits de train, dev y test disjuntos por escritor y parrafo, sirve para medir si una modificacion del conjunto de datos mejora la generalizacion a escritores no vistos.
- Pruebas de integracion de `ketos`/`kraken` en CI: un modelo pequeno con metricas fijas y reproducibles permite comprobar que una version de Kraken produce los mismos resultados antes de desplegar modelos mayores.
- Investigacion en HTR con recursos limitados: con 3.872 lineas de entrenamiento y 955 de test, es un punto de partida economico para experimentar con preprocesado, aumento de datos o segmentacion.
- Analisis de errores por escritor o parrafo: al estar el test disjunto por escritor, el modelo se puede usar para estudiar donde falla la transcripcion (CER 0,0794 frente a WER 0,3304 sugiere errores a nivel de palabra relevantes).

## Benchmarks y rendimiento

| Metrica | Conjunto | Valor | Herramienta |
|---|---|---|---|
| CER | Test (955 lineas, disjuntas por escritor y parrafo) | 0,0794 | jiwer, texto crudo |
| WER | Test (955 lineas, disjuntas por escritor y parrafo) | 0,3304 | jiwer, texto crudo |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones con otros modelos en la informacion disponible. Tampoco se reportan metricas de desarrollo ni de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. La model card no indica numero de parametros ni tamano de pesos, y el repositorio figura con 0,0 GB.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la unica documentada implicitamente es Kraken 7.3 (`ketos`), que ejecuta el modelo mediante el motor de reconocimiento de Kraken; no se documenta conversion a GGUF ni soporte en vLLM, TGI, Ollama u otros servidores.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada: la model card no cita alternativas, no hay parametros publicados y no existen resultados de terceros sobre el mismo split HHD Option-B.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optionb-kraken-hhdonly-s42 | no disponible | no disponible | CER 0,0794 / WER 0,3304 (test) | cc-by-nc-sa-4.0 | Hugging Face (0 descargas, 0 likes) |
| Alternativas HTR para Kraken | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial y obligatorio compartir con la misma licencia las obras derivadas; ademas exige atribucion. Cualquier despliegue en producto o servicio queda excluido.
- Alcance reducido: es un modelo de reconocimiento de lineas de un split concreto (HHD Option-B) y 3.872 lineas de entrenamiento; no hay evidencia de generalizacion fuera de ese dominio.
- El WER (0,3304) es aproximadamente cuatro veces el CER (0,0794), lo que indica errores frecuentes a nivel de palabra pese a la baja tasa de error por caracter; debe revisarse en tareas que dependan de exactitud por palabra.
- Riesgo de alucinacion en HTR: los modelos de transcripcion pueden producir texto plausible no presente en la imagen, especialmente en trazos degradados; no hay documentacion sobre mecanismo de confianza o umbral de rechazo.
- Idiomas no declarados: no se puede asumir soporte multilingue.
- Sin informacion de sesgos: no se documenta la composicion demografica de los escritores del dataset.
- Repositorio sin pesos visibles (0,0 GB) y con 0 descargas: la disponibilidad efectiva del modelo para descarga no esta garantizada y no se documenta su formato de pesos.
- Uso previsto experimental: la model card lo describe como linea base para un item de revision, no como modelo listo para produccion.
- No se documentan requisitos de preprocesado de imagen ni la segmentacion de lineas necesaria, que condiciona los resultados en la practica.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-kraken-hhdonly-s42
- Split de datos citado: `cyttic/hhd-optionb-split` (identificador mencionado en la model card; no se proporciona URL directa)
- No se proporcionan otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
