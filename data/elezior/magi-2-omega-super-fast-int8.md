# ELEZIOR/MAGI-2-Omega-Super-Fast-INT8

## Resumen

MAGI-2 Omega Super Fast INT8 es una modificacion no oficial del modelo de generacion de video y audio MAGI-2 de sand-ai, publicada por ELEZIOR. Se trata de una distribucion de inferencia que aplica un esquema de destilacion por pasos (8 pasos a baja resolucion y 4 pasos a resolucion completa) sobre los pesos INT8 del modelo base de 482B, reduciendo el coste de generacion a 4 pasos progresivos a tamano completo sin reentrenar el modelo original. El pipeline es text-to-video e image-to-video con audio sincronizado.

El modelo resuelve el problema practico de ejecutar un modelo audiovisual de gran escala en un cluster de cuatro DGX Spark cableadas en anillo, con un consumo de hasta 76 GB de VRAM por nodo y alrededor de 147 GB de disco libre por unidad. Segun el autor, genera un clip de 5 segundos a 540p y 25 fps en unos 7 minutos, y un clip de 15 segundos a 896x512 en unos 19 minutos sobre cuatro DGX Spark.

Es relevante ahora porque demuestra inferencia distribuida de un modelo audiovisual de 482B en hardware de consumo/prosumer DGX Spark, en un repositorio recien publicado (29 de diciembre de 2026) que no almacena los 486 GB de pesos sino un programa que los descarga desde sus paginas originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base MAGI-2 de difusion audiovisual; detalles no indicados) |
| Parametros totales | 482B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (generacion por pasos; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | INT8 (capas 0, 1, 38 y 39 en BF16) |
| Idiomas soportados | no disponible |
| Licencia | MAGI Model Community License Agreement (uso no comercial) |
| Formato de pesos | safetensors (descargados via `get_files.py` desde los repos originales; el repo no contiene pesos) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base mas alla de que es un modelo audiovisual de 482B parametros con pipeline text-to-video e image-to-video, generado con un lector de texto (Qwen3.5-27B) y decodificadores (MAGI-2 TurboVAED, EAR VAE y Wan2.2 VAE). El repo de ELEZIOR no incluye pesos: `get_files.py` descarga los pesos INT8 de `mesmertech/MAGI-2-INT8-ConvRot`, las capas 0, 1, 38 y 39 en BF16 de `sand-ai/MAGI-2`, y el lector de texto y decodificadores, todo fijado a las versiones probadas.

La innovacion tecnica de esta variante es el esquema de generacion de cuatro pasos a tamano completo con una etapa de boceto previa: primero se ejecutan 8 pasos rapidos a 540p (60 % de ancho y alto) para fijar movimiento, composicion y audio; despues el resultado se convierte en imagenes reales, se amplia y se reinyecta (no se amplian directamente los numeros internos del modelo); finalmente se aplican 4 pasos a tamano completo con los pasos concentrados cerca del final, donde se genera el detalle, tomando la luz y el color gruesos del clip pequeno. En peliculas largas cada momento se atiende a 2,5 segundos alrededor de si mismo. Todo con pesos INT8 y capas de borde BF16 heredados de Omega V1. No hay reentrenamiento: el modelo base permanece sin cambios.

## Capacidades

- Generacion de video a partir de texto (text-to-video) con audio sincronizado.
- Generacion de video a partir de una imagen inicial (image-to-video) con descripcion textual adicional.
- Generacion con audio: el modelo produce sonido directo, no solo pistas ni subtitulos.
- Generacion en modos de 10 y 16 pasos (`--mode fast`, `--mode quality`) heredados de Omega V1.
- Duraciones de hasta 15 segundos (probado) a 25 fps maximum.
- Relaciones de aspecto configurables (probado 16:9 y 9:16; 1:1 no probado).
- Inferencia distribuida en cluster de 4 DGX Spark en anillo.
- Ejecucion integralmente local: el programa no envia los textos del usuario a ningun servicio.
- Capacidad de ceder recursos a otros trabajos via `busy_ports` y `busy_programs` en `ring.json`.
- No se indica soporte de tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- **Prototipado rapido de ideas audiovisuales**: con el modo Super Fast (8+4 pasos) se obtiene un clip de 5 segundos en unos 7 minutos, adecuado para validar guiones, encuadres y atmosferas antes de invertir en calidad final.
- **Generacion de clips largos de hasta 15 segundos**: el ahorro del esquema se amplifica con la duracion (un paso a tamano completo cuesta 148 s a 15 s), por lo que resulta adecuado para piezas de redes sociales de 15 segundos con audio integrado.
- **Animacion de una imagen fija**: el modo `--image` permite convertir una fotografia o ilustracion en un clip de imagen a video de 5 segundos a 512x896 en unos 7 minutos, util para demos de producto o controlladores de storyboard.
- **Generacion de audio y video conjunta**: el modelo produce video con sonido sincronizado, aplicable a bocetos de campanas publicitarias, trailers o introductorios sin pipeline de audio separado.
- **Inferencia completamente local y privada**: al no enviar texto ni imagenes a servicios externos, es apto para entornos con requisitos de confidencialidad en investigacion y produccion creativa interna.
- **Investigacion sobre destilacion y muestreo de pocos pasos**: el repositorio expone un esquema reproducible (boceto a baja resolucion + refinado de 4 pasos) con codigo fuente, util para experimentos de reduccion de pasos en modelos de difusion audiovisual.
- **Integracion en flujos de trabajo con cola de trabajos**: la gestion de `busy_ports` y `busy_programs` permite compartir el cluster con servidores ComfyUI y encolar trabajos en un entorno de estudio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Se dispone de una tabla de tiempos del autor, que se reproduce a continuacion como referencia de rendimiento (no es un benchmark de calidad):

| Modo | Pasos | Video de 5 s, 540p, 25 fps |
|---|---|---|
| MAGI-2 Omega Super Fast (esta pagina) | 8 pequenos + 4 | unos 7 min |
| MAGI-2 Omega V1 Fast | 10 | unos 10 min |
| MAGI-2 Omega V1 Quality | 16 | unos 15 min |

Los tiempos incluyen la carga del modelo y la lectura del texto (aproximadamente un minuto). Segun el autor, a 15 segundos un paso a tamano completo tarda 148 s.

## Requisitos de hardware

- Cuatro DGX Spark conectadas en anillo (1 - 2 - 3 - 4 - 1), con 4 cables y sin switch.
- Unos 147 GB de disco libre por Spark y 60 GB adicionales en el primer nodo.
- Cerca de toda la memoria de cada Spark durante la ejecucion: hasta 76 GB en el lado de GPU en las pruebas del autor. Se recomienda cerrar otros modelos antes de lanzar el proceso.
- Python 3.12 en cada Spark y `build-essential`, `python3-dev` y `python3-venv` (los kernels se compilan una vez con Triton y requieren compilador de C y `Python.h`).
- Acceso SSH sin contrasena desde el primer Spark a los otros tres.
- No es viable en GPU consumer individual (RTX 4090 y similares): el modelo exige un cluster de 4 nodos de 76 GB de VRAM por nodo.
- Opciones de despliegue: el repositorio aporta `omega.py` (inferencia), `get_files.py` (descarga de pesos), `omega.py --setup` y `omega.py --check`; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia/throughput conocidos: 5 s a 540p y 25 fps en unos 7 minutos; 15 s a 896x512 en unos 19 minutos; 148 s por paso a tamano completo en clips de 15 s.

## Comparativa con modelos similares

| Modelo | Parametros | Pasos | Licencia | Requisitos | Notas |
|---|---|---|---|---|---|
| MAGI-2 Omega Super Fast INT8 | 482B (base) | 8+4 | MAGI Model Community License (no comercial) | 4x DGX Spark | Modificacion no oficial, repo de 0 GB sin pesos |
| MAGI-2 Omega V1 Fast | 482B (base) | 10 | MAGI Model Community License | 4x DGX Spark | Unos 10 min para 5 s a 540p |
| MAGI-2 Omega V1 Quality | 482B (base) | 16 | MAGI Model Community License | 4x DGX Spark | Unos 15 min para 5 s a 540p; Mayor detalle fino |
| MAGI-2 (base, sand-ai) | 482B | no disponible | MAGI Model Community License | no disponible en la informacion | Fuente oficial de las capas BF16 |

No se dispone de comparacion con modelos de otros proveedores en la informacion proporcionada.

## Limitaciones y advertencias

- **Uso no comercial**: el modelo se publica bajo la MAGI Model Community License Agreement y la ficha indica explicitamente "Non-commercial use only".
- **Modificacion no oficial**: Omega es una alteracion no oficial basada en MAGI, no fabricada ni aprobada por los creadores de MAGI-2.
- **Menor detalle**: segun el autor, Super Fast es "un poco mas suave" en el detalle fino que V1 Fast o V1 Quality, que recomienda cuando el detalle es critico.
- **Lista corta de configuraciones probadas**: solo se probaron 5 s 9:16 desde texto, 5 s 9:16 desde imagen y texto, y 15 s 16:9 desde texto, todas a 540p y 25 fps. No probados: 1:1, mas de 15 segundos, 720p, 12,5 fps desde este paquete, imagenes y videos de referencia.
- **Dependencia de un setup concreto**: probado en un solo conjunto de 4 Sparks; otros setups pueden requerir otros nombres en `port_cards` (ver `app/ring_map.py`).
- **Consumo de memoria critico**: hasta 76 GB de VRAM por Spark; los procesos deben detenerse para ceder recursos.
- **Dependencia de descargas externas**: el repo no contiene pesos (0 GB); requiere descargar unos 486 GB desde paginas de terceros fijadas a versiones concretas.
- **Idiomas y sesgos**: no disponibles en la informacion proporcionada.
- **Riesgo de alucinacion**: no se documenta; aplica el riesgo habitual de modelos generativos con texto condicionante.
- **Captions largas**: MAGI-2 se entreno con captions largas y estructuradas; las descripciones breves funcionan pero las completas dan mejor resultado, por lo que usar solo frases cortas puede degradar la salida.
- **Sin soporte declarado de contextos de conversacion**: no es un modelo de lenguaje conversacional; su uso es generacion de video.

## Enlaces

- Repositorio del modelo: https://huggingface.co/ELEZIOR/MAGI-2-Omega-Super-Fast-INT8
- Modelo base: https://huggingface.co/sand-ai/MAGI-2
- Pesos INT8: https://huggingface.co/mesmertech/MAGI-2-INT8-ConvRot
- Omega V1 (mismo esquema de pesos): https://huggingface.co/ELEZIOR/MAGI-2-Omega-V1-INT8
- Ejemplo de video: https://huggingface.co/ELEZIOR/MAGI-2-Omega-Super-Fast-INT8/resolve/main/examples/whale.mp4
- Ejemplo de video: https://huggingface.co/ELEZIOR/MAGI-2-Omega-Super-Fast-INT8/resolve/main/examples/watchmaker.mp4
