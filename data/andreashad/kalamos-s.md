# andreashad/kalamos-s

## Resumen

KALAMOS S es un modelo de segmentación de imagen especializado en la detección de tinta sobre superficies planas de los papiros carbonizados de Herculano. Lo desarrolla AndreasHad04 y se publica en Hugging Face con licencia MIT. El modelo resuelve un problema concreto del Vesuvius Challenge: dada una malla (superficie) en formato tifxyz y un escaneo zarr de 8 a 10 µm, produce un mapa de tinta que permite localizar los trazos de escritura en los papiros.

Técnicamente es un conjunto de dos redes pequeñas de arquitecturas distintas que se leen de forma conjunta. Los pesos se obtienen promediando los modelos base argus-v3-ik-clean (de l1t-w1n) y Rectina m6 (de evilaliv3) con redes entrenadas por el autor a partir de ellos. El repositorio ocupa 0,4 GB y el modelo se distribuye en formato ONNX y safetensors.

Su relevancia actual radica en que se integra en un flujo de trabajo reproducible (paquete Python `kalamos`), funciona en tarjeta CUDA, en Mac y en CPU, y alcanza unos 263 cm² por minuto en una RTX PRO 6000. Además, se ha evaluado de forma externa en el benchmark OneSheet Bench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de dos redes de segmentacion de imagen de distinta construccion, leidas de forma conjunta (detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision/segmentacion, no textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision; el README indica que detecta trazos, no que lea texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (`kalamos_s_a.safetensors`, `kalamos_s_b.safetensors`) y ONNX; el repo incluye tags `onnx` |

## Arquitectura y entrenamiento

KALAMOS S combina dos redes pequeñas de arquitecturas diferentes. Según la model card, `kalamos_s_a.safetensors` es el promedio de argus-v3-ik-clean (l1t-w1n) y de una red entrenada por el autor a partir de ese modelo; `kalamos_s_b.safetensors` es el equivalente usando Rectina m6 (evilaliv3). Ambas se leen juntas para generar el mapa de tinta. No se detallan en la información disponible el número de parámetros, las capas concretas ni el esquema de atención o convolución de cada red.

Los datos de entrenamiento proceden de escaneos y etiquetas del Vesuvius Challenge y EduceLab (licencia CC BY-NC 4.0). El listado de qué aprendió y de dónde está en `training.json` del repositorio de GitHub. La evaluación propia se hizo sobre 105 páginas de siete rollos, con un área bajo la curva ROC de 0,832 ± 0,016 en tres rollos no vistos y 0,875 ± 0,008 en rollos conocidos. No se menciona uso de RLHF, DPO ni técnicas de decodificación especulativa en la información proporcionada.

## Capacidades

- Segmentación de imagen: genera un mapa de tinta a partir de un escaneo de papiro de 8 a 10 µm y una malla de superficie en formato tifxyz.
- Detección de trazos: resalta los trazos de escritura sobre superficies planas.
- Ejecución multiplataforma: funciona en GPU CUDA, en Mac y en procesador convencional.
- Inferencia a varias profundidades con `--depth -4,-2,0,2,4` para cubrir incertidumbre en la posición de la malla.
- Lectura de direcciones remotas: acepta direcciones (URL) para la malla y el escaneo zarr, sin descarga previa.
- Integración en flujo de trabajo automatizado mediante el paquete `kalamos` y su CLI `kalamos SURFACE SCAN OUT.tif --net S`.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso, modalidades de audio ni multilingüismo en el sentido de modelos de lenguaje.

## Casos de uso

- Segmentación de papiros en el Vesuvius Challenge: el modelo toma una malla de superficie y un escaneo zarr a 8–10 µm y devuelve un mapa de tinta que permite localizar los trazos en rollos carbonizados como PHerc. 1447.
- Evaluación en pipeline de investigación: se integra en cuadernos y scripts con `pip install git+https://github.com/AndreasHad04/kalamos` y se ejecuta por línea de comandos con el flag `--net S`, lo que facilita repetir experimentos sobre distintos rollos.
- Comparativa de lectores de tinta: el modelo puede usarse como referencia frente a otros lectores en el OneSheet Bench, donde al recuperar el 80% de la tinta marca un 15,9% de papiro en blanco como tinta.
- Búsqueda de regiones con escritura: al procesar superficies planas de forma rápida (263 cm²/min en RTX PRO 6000), sirve para cribar grandes extensiones y seleccionar zonas candidatas antes de aplicar modelos más lentos como KALAMOS L.
- Análisis de incertidumbre en la reconstrucción: la opción `--depth -4,-2,0,2,4` permite comprobar si la malla está bien apoyada en la hoja y detectar falsos positivos por desalineación.
- Despliegue en hardware modesto: al funcionar en CPU y en Mac, permite revisar mapas de tinta en portátiles o estaciones sin GPU CUDA durante la anotación o la validación manual.
- Autenticación por inspección cruzada: el README avisa de que conviene comparar el mapa con el escaneo original; el modelo puede usarse como ayuda para anotadores humanos en la revisión de etiquetas.

## Benchmarks y rendimiento

| Prueba | Conjunto | Metrica | Valor |
|---|---|---|---|
| Evaluacion externa (OneSheet Bench, lazyyboyyy) | OneSheet Bench | Fraccion de papiro en blanco marcada como tinta al recuperar el 80% de la tinta | 15,9% |
| Evaluacion propia | 105 paginas de 7 rollos, 3 rollos no vistos | Area bajo la curva ROC | 0,832 ± 0,016 |
| Evaluacion propia | 105 paginas de 7 rollos, rollos conocidos | Area bajo la curva ROC | 0,875 ± 0,008 |

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0,4 GB, lo que sugiere una huella reducida, pero no se publica la VRAM exacta de inferencia.
- GPU recomendadas: el README menciona una RTX PRO 6000 con un rendimiento de 263 cm² por minuto; no se citan otras GPU concretas.
- Cabida en GPU de consumo: sí, según la model card funciona en tarjeta CUDA, en Mac y en CPU, además de en GPU profesional.
- Opciones de despliegue: paquete Python `kalamos` (instalable con `pip`), interfaz de línea de comandos y pesos en safetensors y ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: 263 cm² por minuto en una RTX PRO 6000. No se publican cifras para CPU ni Mac.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano del repo | Entrada / salida | Licencia | Notas |
|---|---|---|---|---|---|
| KALAMOS S | Segmentacion de imagen (conjunto de dos redes) | 0,4 GB | Malla tifxyz + zarr 8–10 µm / mapa de tinta | MIT | 263 cm²/min en RTX PRO 6000; AUC 0,832 en rollos no vistos |
| KALAMOS L | Segmentacion de imagen | no disponible | Malla tifxyz + escaneo | no disponible | Mas lento y marca menos papiro en blanco, segun el README |
| argus-v3-ik-clean (l1t-w1n) | Modelo base de segmentacion | no disponible | no disponible | no disponible | Uno de los modelos promediados en KALAMOS S |
| Rectina m6 (evilaliv3/rectina) | Modelo base de segmentacion | no disponible | no disponible | no disponible | Usado como base para `kalamos_s_b.safetensors` |
| Otros lectores del OneSheet Bench | Segmentacion de imagen | no disponible | no disponible | no disponible | Sus cifras figuran en la pagina del benchmark; no se detallan aqui |

## Limitaciones y advertencias

- El modelo detecta trazos, no lee texto; conviene revisar el escaneo original antes de dar por buena una letra.
- No existe una rejilla reservada del tercio superior de un rollo de premio en S, es decir, no está especializado en esa zona.
- Riesgo de falsos positivos: en la evaluación externa, al recuperar el 80% de la tinta marca un 15,9% de papiro en blanco como tinta.
- La malla debe apoyarse correctamente en la hoja; si hay dudas, hay que probar varias profundidades con `--depth -4,-2,0,2,4`.
- Los datos de entrenamiento (Vesuvius Challenge y EduceLab) tienen licencia CC BY-NC 4.0, por lo que pese a la licencia MIT del modelo conviene revisar las condiciones de uso comercial de esos datos en un despliegue productivo.
- Sesgos conocidos: no se detallan en la información disponible; el modelo se ha evaluado solo sobre papiros de Herculano y no hay datos sobre su comportamiento fuera de ese dominio.
- Idiomas y contexto: no aplica como modelo de lenguaje; no hay información sobre el rango de escaneos (resolución, profundidad, calidad) fuera de los 8–10 µm citados.
- El rendimiento se ha medido en una RTX PRO 6000; no hay cifras de latencia o throughput para CPU o Mac.

## Enlaces

- Hugging Face: https://huggingface.co/andreashad/kalamos-s
- Modelo relacionado (KALAMOS L): https://huggingface.co/andreashad/kalamos-l
- Modelo base argus-v3-ik-clean: https://huggingface.co/l1t-w1n/argus-v3-ik-clean
- Modelo base Rectina: https://huggingface.co/evilaliv3/rectina
- Repositorio en GitHub: https://github.com/AndreasHad04/kalamos
- Releases de pesos: https://github.com/AndreasHad04/kalamos/releases/latest
- Listado de datos de entrenamiento: https://github.com/AndreasHad04/kalamos/blob/main/training.json
- Demo comparativa en navegador: https://andreashad04.github.io/kalamos/
- OneSheet Bench: https://github.com/praysimanjuntak/onesheet/blob/main/docs/ink.md
