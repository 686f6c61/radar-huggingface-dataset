# JiaJinrang/MonoUNI

## Resumen

MonoUNI es un modelo de deteccion 3D monocular de objetos orientado a infraestructura de trafico, desarrollado en el marco del proyecto Traffic-X y presentado en NeurIPS 2023. Detecta coches, vehiculos grandes, peatones y ciclistas a partir de una unica imagen RGB, utilizando para ello la calibracion de camara y parametros del plano del suelo. El checkpoint publicado por JiaJinrang es un reentrenamiento del modelo original sobre el benchmark Rope3D (split de validacion homologa) que sustituye a la descarga original, que no estaba disponible.

El modelo emplea una backbone DLA-34 con entradas de 960 x 512 pixeles y se distribuye como pesos PyTorch (`.pth`) junto con su fichero `config.yaml`. El repositorio ocupa aproximadamente 0,1 GB, lo que refleja un modelo de tamano moderado pensado para despliegue en entornos de vision por computador en servidor. Su relevancia actual radica en que cubre una carencia practica: la evaluacion reproducible de deteccion 3D monocular sobre Rope3D con pesos verificables por SHA-256.

No es un modelo de lenguaje ni un modelo multimodal generativo: es un detector de objetos 3D especializado, por lo que las secciones de esta ficha se adaptan a esa naturaleza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector 3D monocular basado en backbone DLA-34 (red convolucional) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 960 x 512) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante PyTorch) |
| Idiomas soportados | no aplica (vision por computador) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pth`), con `config.yaml` y `SHA256SUMS` |

## Arquitectura y entrenamiento

MonoUNI es un detector de objetos 3D monocular que combina una backbone convolucional DLA-34 con cabezas de prediccion de cajas 3D. La inferencia requiere, ademas de la imagen, la calibracion intrinseca y extrinseca de la camara y los parametros del plano del suelo, lo que permite proyectar y refinar las predicciones en el espacio 3D. El modelo esta especializado en escenas de trafico vistas desde infraestructura (camaras fijas), no desde vehiculo.

El entrenamiento del checkpoint publicado uso la configuracion publica de MonoUNI (`lib/config.yaml`), entradas de 960 x 512, optimizador Adam y cuatro GPU A100 con ocho imagenes por GPU, sobre PyTorch 2.1 y CUDA 11.8. Se trata de un reentrenamiento hasta la epoca 150. El fichero de pesos contiene las claves `epoch`, `model_state` y `optimizer_state=None`, es decir, se omiten los tensores del optimizador. La implementacion original inicializa la backbone con pesos ImageNet; para evaluar con este checkpoint completo puede ser necesario fijar `pretrained=False` en el constructor de la backbone si el servidor DLA original no esta disponible.

## Capacidades

- Deteccion de objetos 3D monoculares en una unica imagen RGB: coches, vehiculos grandes, peatones y ciclistas.
- Prediccion de cajas 3D (posicion, dimensiones y orientacion) apoyada en calibracion de camara y plano del suelo.
- Evaluacion con el evaluador AP3D R40 y calculo de RopeScore mediante el codigo de similitud del repositorio.
- Filtrado por ROI y umbral de confianza configurable (0,2 en la evaluacion publicada) con IoU 0,50.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente perceptivo.
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- Monitorizacion de trafico en infraestructura viaria: el modelo procesa imagenes de camaras fijas con calibracion conocida y estima la posicion 3D de coches y vehiculos grandes, adecuado para conteo y seguimiento en carreteras y tuneles.
- Analisis de ocupacion y flujo en intersecciones: al detectar peatones, ciclistas y vehiculos con cajas 3D, permite estimar densidad y direccion de movimiento por carril.
- Sistemas de alerta temprana en vias: la deteccion de vehiculos grandes y peatones en 3D facilita la generacion de avisos cuando un objeto invade una zona de riesgo definida en el plano del suelo.
- Investigacion academica en deteccion 3D monocular: el checkpoint permite reproducir resultados sobre Rope3D con verificacion SHA-256, util como linea base en experimentos de vision 3D.
- Auditoria de modelos de percepcion: al ser un reentrenamiento con evaluacion detallada por clase y dificultad, sirve para validar pipelines de evaluacion AP3D R40 y RopeScore.
- Integracion en sistemas de peaje o control de acceso: la clasificacion entre coche y vehiculo grande con cajas 3D puede alimentar la logica de tarificacion o de acceso por tipo de vehiculo.
- Prototipado de gemelos digitales de trafico: las cajas 3D por fotograma se pueden volcar a un entorno 3D para reconstruir la escena vial y simular escenarios.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de validacion homologo de Rope3D (13.503 imagenes), con filtrado por ROI, umbral de confianza 0,2 e IoU 0,50. Se muestra la columna Moderate del evaluador AP3D R40:

| Clase | AP3D R40 | RopeScore |
|---|---:|---:|
| Car | 93,02 | 93,07 |
| Big Vehicle | 76,68 | 79,46 |

El fichero `scores.json` del repositorio incluye las tres columnas de dificultad. No se han publicado resultados de benchmarks para peatones ni ciclistas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con backbone DLA-34 y entradas de 960 x 512, el modelo es ligero y cabe holgadamente en GPU de consumo, aunque no se proporciona una cifra exacta.
- GPU recomendadas para entrenamiento: el autor uso cuatro A100 con ocho imagenes por GPU.
- GPU para inferencia: cualquier GPU con soporte CUDA 11.8 y PyTorch 2.1; el modelo deberia caber en GPU de consumo tipo RTX 3060 o superiores, si bien no se confirma en la informacion disponible.
- Opciones de despliegue: el repositorio oficial Traffic-X/MonoUNI con `eval.sh` y el cargador PyTorch propio; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia de categoria, MonoUNI compite con otros detectores 3D monoculares evaluados sobre Rope3D, pero no se dispone de cifras de esos modelos en esta ficha para establecer una comparativa numerica fiable.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MonoUNI (este checkpoint) | no disponible | no aplica | AP3D R40 Car 93,02 / Big Vehicle 76,68 | no disponible | Hugging Face + GitHub |
| Alternativas de deteccion 3D monocular | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de desplegarlo en produccion.
- El checkpoint es un reentrenamiento del autor JiaJinrang, no los pesos oficiales del paper; los resultados pueden diferir de los publicados originalmente.
- El modelo depende de la calibracion de camara y de los parametros del plano del suelo; sin ellos la inferencia 3D no es valida.
- Entrenado y evaluado sobre Rope3D (escenas de trafico desde infraestructura); el rendimiento fuera de ese dominio no esta caracterizado.
- La evaluacion publicada cubre solo las clases Car y Big Vehicle; no hay cifras para peatones ni ciclistas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en el sentido de modelos generativos, pero si existe riesgo de falsos positivos y de cajas 3D mal calibradas en condiciones de oclusion o iluminacion adversa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- La evaluacion requiere ajustar `pretrained=False` en la backbone si el servidor DLA original esta caido; sin ese ajuste la carga puede fallar.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/JiaJinrang/MonoUNI
- Checkpoint: https://huggingface.co/JiaJinrang/MonoUNI/resolve/main/monouni_rope3d_retrained_epoch_150.pth
- Configuracion: https://huggingface.co/JiaJinrang/MonoUNI/resolve/main/config.yaml
- Dataset Rope3D en Hugging Face: https://huggingface.co/datasets/JiaJinrang/MonoUNI
- Repositorio de codigo: https://github.com/Traffic-X/MonoUNI
- Configuracion publica de MonoUNI: https://github.com/Traffic-X/MonoUNI/blob/6f8c859ab2a916709c4d8c25a8514c6998d42241/lib/config.yaml
- Script de descarga: https://github.com/Traffic-X/MonoUNI/blob/main/download_weights.sh
- Paper NeurIPS 2023: https://openreview.net/forum?id=v2oGdhbKxi
