# ELEZIOR/MAGI-2-Omega-Super-Fast-INT8

## Resumen

MAGI-2 Omega Super Fast INT8 es una modificación no oficial del modelo audiovisual MAGI-2 (482.000 millones de parámetros) desarrollada por ELEZIOR, orientada a la generación de vídeo con sonido en tiempo reducido mediante una estrategia de pocos pasos (few-step). El programa aplica un esquema en dos fases: 8 pasos rápidos sobre una versión reducida del vídeo (60 % de ancho y alto) para fijar movimiento, composición y audio, seguido de 4 pasos a resolución completa para refinar el detalle. No requiere reentrenamiento: los pesos son los mismos que en Omega V1, con capas INT8 y capas de borde (0, 1, 38 y 39) en BF16.

El modelo está pensado para ejecutarse en un clúster de 4 DGX Spark conectados en anillo, con aproximadamente 147 GB de disco libre por nodo y hasta 76 GB de memoria de GPU por nodo. El repositorio no contiene los 486 GB de pesos, sino el programa y un script `get_files.py` que descarga los archivos originales desde sus páginas de origen. La licencia es la MAGI Model Community License, de uso no comercial, y el proyecto no cuenta con la aprobación de los creadores de MAGI-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión audiovisual (texto-a-vídeo e imagen-a-vídeo) con pipeline few-step en dos fases; arquitectura interna de MAGI-2 no detallada |
| Parametros totales | 482.000 millones (482B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 en pesos principales; BF16 en capas 0, 1, 38 y 39 |
| Idiomas soportados | no disponible |
| Licencia | MAGI Model Community License (uso no comercial) |
| Formato de pesos | no disponible (los pesos se descargan desde repositorios externos; el repo contiene programa, no pesos) |

## Arquitectura y entrenamiento

El modelo es una modificación de inferencia sobre MAGI-2, un modelo de generación de vídeo con audio de 482B de parámetros. No hay reentrenamiento: el modelo base es idéntico y los cambios se limitan al procedimiento de muestreo y a la distribución de pesos. La estrategia "Super Fast" consiste en una primera fase de 8 pasos sobre un vídeo a 60 % de resolución (donde se fijan movimiento, historia, composición y sonido), una conversión del vídeo reducido a imágenes reales con ampliación y relectura, y una segunda fase de 4 pasos a resolución completa con pasos concentrados cerca del final, tomando luz y color del vídeo reducido. El recuento real es de 8 pasos pequeños más 4 pasos completos.

Los pesos provienen de tres fuentes: los pesos INT8 de `mesmertech/MAGI-2-INT8-ConvRot` (no convertidos por ELEZIOR), las capas 0, 1, 38 y 39 en BF16 de `sand-ai/MAGI-2`, y los componentes de texto y decodificación: Qwen3.5-27B como lector de texto, más los VAE MAGI-2 TurboVAED, EAR VAE y Wan2.2 VAE. MAGI-2 fue entrenado con captions largos y estructurados, por lo que las descripciones extensas funcionan mejor que las frases cortas.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con audio sincronizado.
- Generación de vídeo a partir de una primera imagen (image-to-video), incluyendo la posibilidad de usar una imagen generada por IA.
- Generación de audio integrada en el mismo proceso de vídeo.
- Control de duración (por ejemplo, 5 s o 15 s), relación de aspecto (por ejemplo, 9:16 o 16:9) y tasa de fotogramas (por ejemplo, 25 fps o 12.5 fps).
- Modos alternativos de muestreo: `fast` (10 pasos) y `quality` (16 pasos), correspondientes a Omega V1.
- Integración con ComfyUI mediante el nodo `ComfyUI-MAGI2-Omega` y la plantilla `MAGI-2_Omega_4-Sparks_Super-Fast`.
- Inferencia distribuida en 4 DGX Spark en anillo, con gestión de puertos y programas ocupados en `ring.json`.
- Procesamiento local: el programa no envía el texto del usuario a ningún servicio externo.
- Soporte de captions estructurados mejorados mediante `--caption` y el archivo de ejemplo `sample_enhanced_t2v.json`.

## Casos de uso

- Exploración rápida de ideas creativas: generar clips de 5 segundos a 540p y 25 fps en unos 7 minutos con el modo Super Fast, útil para iterar sobre conceptos antes de producir una versión final con los modos `fast` o `quality`.
- Producción de clips largos con audio: en vídeos de 15 segundos el coste por paso a resolución completa es de 148 s, por lo que la reducción de pasos supone un ahorro significativo frente a los 16 pasos de Omega V1 Quality (unos 14 minutos para 5 s).
- Vídeo vertical para redes sociales: generación en formato 9:16 con audio integrado, probado con captions de 5 segundos mediante el pipeline de dos fases.
- Animación a partir de una imagen fija: usar `--image first.png` para animar una fotografía o una imagen generada por IA, con salida de 5 segundos a 512x896 y 25 fps en unos 7 minutos.
- Prototipado en investigación audiovisual: evaluar la calidad de generación conjunta de vídeo y audio en un entorno local sin depender de APIs externas, dado que el programa no envía texto a terceros.
- Integración en flujos ComfyUI: lanzar la generación desde la interfaz de ComfyUI en el primer Spark con la plantilla incluida, obteniendo el vídeo con sonido como salida estándar de vídeo de ComfyUI.
- Planificación de recursos en clústeres DGX Spark: el script `get_files.py --plan` permite estimar el espacio en disco antes de descargar, y `ring.json` con `busy_ports` o `busy_programs` permite ceder los nodos a otras cargas como servidores ComfyUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor sí publica tiempos de inferencia comparativos en 5 s de vídeo a 540p y 25 fps:

| Modo | Pasos | Tiempo (5 s, 540p, 25 fps) |
|---|---|---|
| MAGI-2 Omega Super Fast (este modelo) | 8 pequeños + 4 completos | unos 7 min |
| MAGI-2 Omega V1 Fast | 10 | unos 9 min |
| MAGI-2 Omega V1 Quality | 16 | unos 14 min |

Los tiempos incluyen la carga del modelo (unos 60 s) y la lectura del texto. En un vídeo de 15 segundos a 896x512 y 25 fps con sonido, el resultado se obtuvo en unos 19 minutos en cuatro DGX Spark.

## Requisitos de hardware

- 4 unidades DGX Spark conectadas en anillo 1-2-3-4-1 con 4 cables y sin switch.
- Unos 147 GB de disco libre por Spark, más 60 GB adicionales en el primer nodo.
- Hasta 76 GB de memoria de GPU por Spark en ejecución; el autor recomienda cerrar otros modelos antes de lanzar la inferencia.
- Python 3.12 en cada Spark, más `build-essential`, `python3-dev` y `python3-venv` para compilar los kernels Triton una sola vez.
- Acceso SSH sin contraseña desde el primer Spark hacia los otros tres.
- No cabe en GPU de consumo: el requisito de memoria y el número de nodos lo sitúan en el ámbito de clústeres DGX Spark.
- Despliegue mediante el programa `omega.py` y `get_files.py` del propio repositorio, o mediante el nodo de ComfyUI `ComfyUI-MAGI2-Omega`.
- No se especifican opciones de despliegue con vLLM, llama.cpp, Ollama ni TGI, ni datos de latencia o throughput más allá de los tiempos totales indicados.

## Comparativa con modelos similares

| Modelo | Parametros | Pasos / contexto | Tiempo (5 s, 540p, 25 fps) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAGI-2 Omega Super Fast INT8 | 482B | 8 pequeños + 4 completos | unos 7 min | MAGI Model Community License (no comercial) | Repo con programa y descarga de pesos externa |
| MAGI-2 Omega V1 Fast | 482B | 10 | unos 9 min | MAGI Model Community License | Repo `ELEZIOR/MAGI-2-Omega-V1-INT8` |
| MAGI-2 Omega V1 Quality | 482B | 16 | unos 14 min | MAGI Model Community License | Repo `ELEZIOR/MAGI-2-Omega-V1-INT8` |
| MAGI-2 (base) | 482B | no disponible | no disponible | no disponible | Repo `sand-ai/MAGI-2` |

## Limitaciones y advertencias

- Es una modificación no oficial: no está hecha ni aprobada por los creadores de MAGI-2.
- Licencia de uso no comercial (MAGI Model Community License); cualquier uso comercial queda restringido.
- El autor indica que el modo Super Fast produce un detalle algo más suave que los modos Fast y Quality; recomienda estos últimos cuando importa el detalle fino.
- Los 4 pasos a resolución completa, aplicados directamente desde ruido, producen dobles contornos y movimiento borroso; la calidad depende del esquema en dos fases.
- El modelo consume casi toda la memoria de cada Spark (hasta 76 GB en GPU); con otras cargas activas puede fallar si no se liberan recursos.
- Requiere una configuración de hardware muy específica (4 DGX Spark en anillo, SSH sin contraseña, compilación de kernels Triton), lo que limita su portabilidad.
- Los idiomas soportados no están declarados en la información disponible.
- Los pesos se descargan desde repositorios de terceros; las versiones están fijadas a las probadas por el autor, pero un fallo de red requiere reanudar la descarga.
- MAGI-2 está entrenado con captions largos y estructurados; las descripciones breves dan peores resultados que un caption completo.
- El tamaño del repositorio es de 0,0 GB porque contiene el programa y no los pesos; no debe interpretarse como un modelo ligero.
- No se han publicado benchmarks de calidad objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ELEZIOR/MAGI-2-Omega-Super-Fast-INT8
- Modelo base MAGI-2: https://huggingface.co/sand-ai/MAGI-2
- Pesos INT8 de terceros: https://huggingface.co/mesmertech/MAGI-2-INT8-ConvRot
- Omega V1 INT8: https://huggingface.co/ELEZIOR/MAGI-2-Omega-V1-INT8
- Nodo de ComfyUI: https://huggingface.co/ELEZIOR/ComfyUI-MAGI2-Omega
- Vídeo de ejemplo (whale): https://huggingface.co/ELEZIOR/MAGI-2-Omega-Super-Fast-INT8/resolve/main/examples/whale.mp4
- Vídeo de ejemplo (watchmaker): https://huggingface.co/ELEZIOR/MAGI-2-Omega-Super-Fast-INT8/resolve/main/examples/watchmaker.mp4
- Licencia: LICENSE en el repositorio del modelo
