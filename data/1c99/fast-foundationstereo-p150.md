# 1c99/fast-foundationstereo-p150

## Resumen

fast-foundationstereo-p150 es un paquete de despliegue del checkpoint comercial C-Fast-FoundationStereo de NVIDIA (14,6 M de parametros), empaquetado por el usuario 1c99 para ejecutarse sobre aceleradores Tenstorrent p150. El modelo original resuelve estereo matching en tiempo real en modo zero-shot: recibe un par de imagenes RGB rectificadas y devuelve el mapa de disparidad de la vista izquierda, y opcionalmente profundidad si se proporcionan la distancia focal y la linea base de la camara.

La relevancia de este paquete no esta en el modelo en si (cuyos pesos son identicos a los de `nvidia/c-fast-foundationstereo`), sino en que demuestra la portabilidad del modelo a hardware no NVIDIA mediante el stack `tt-model-manager` de Tenstorrent, con dos perfiles de servicio (`fast` y `accurate`) que ajustan la precision numerica de las operaciones. El repositorio ocupa 3,2 GB e incluye el servidor HTTP propio del modelo, scripts cliente y un par estereo sintetico de ejemplo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red estereo con extractor EdgeNeXt-small, cost volume por correlacion y concatenacion group-wise a cuarto de resolucion (48 niveles de disparidad), filtrado de coste con convoluciones 3D, atencion de features y un transformer de una capa sobre el eje de disparidad, 8 iteraciones de refinamiento ConvGRU selectivo y upsampling convexo aprendido |
| Parametros totales | 14,6 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de 480 x 640 con disparidad maxima de 192 pixeles) |
| Tipos de cuantizacion | pesos en bf16; precision de computo configurable por perfil (HiFi2 o HiFi4 con acumulacion fp32 en Tenstorrent p150) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | NVIDIA Open Model Agreement |
| Formato de pesos | no disponible (paquete de contenedor Tenstorrent; los pesos se descargan del repo `nvidia/c-fast-foundationstereo`) |

## Arquitectura y entrenamiento

El modelo sigue el diseno de Fast-FoundationStereo: un extractor de features EdgeNeXt-small destilado de FoundationStereo alimenta un cost volume group-wise de correlacion y concatenacion a un cuarto de resolucion con 48 niveles de disparidad. El coste se filtra con convoluciones 3D dotadas de atencion de features y una capa de transformer sobre el eje de disparidad, seguido de ocho iteraciones de refinamiento con ConvGRU selectivo y un upsampling convexo aprendido. La entrada es un par RGB rectificado de 480 x 640 (los pares mayores se recortan por el centro y los menores se rellenan por los bordes, sin reescalado) con una disparidad maxima de 192 pixeles.

Los detalles de entrenamiento (numero de tokens o pares, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada; la model card remite a la del modelo original `nvidia/c-fast-foundationstereo` y al paper arXiv:2512.11130. La innovacion destacable del paquete es la implementacion en Tenstorrent p150 con dos perfiles de servicio: `accurate` (por defecto) ejecuta todas las convoluciones y matmuls en HiFi4 con acumulacion fp32, mientras que `fast` baja backbone y filtrado de coste a HiFi2 manteniendo el refinamiento en la configuracion precisa.

## Capacidades

- Estimacion densa de disparidad estereo a partir de un par de imagenes RGB rectificadas (PNG o JPEG del mismo tamano).
- Calculo de profundidad cuando se proporcionan `fx` (distancia focal en pixeles) y `baseline` (linea base de la camara), con estadisticas de profundidad (mediana, minimo y maximo) sobre pixeles con disparidad positiva.
- Salida de imagen de disparidad en PNG de 16 bits en escala 64, junto con estadisticas (min, max, media, mediana) y tiempos por etapa.
- Funcionamiento zero-shot sobre pares estereo no vistos, segun el paper del modelo base.
- Servidor HTTP propio en el puerto 20000 con endpoints `POST /predict`, `GET /health` y `GET /info`; `GET /v1/models` es un stub y no existe API de chat compatible con OpenAI.
- Soporte de perfiles de precision (`fast` y `accurate`) seleccionables con `--profile`.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingues ni modo thinking.

## Casos de uso

- Percepcion robótica: el modelo genera mapas de disparidad densos a 480 x 640 a partir del par estereo de una camara montada en un robot, lo que permite estimar distancias a obstaculos cercanos en investigacion de navegacion.
- Endoscopia estereo quirurgica (investigacion): con un par rectificado de un endoscopio estereo y los parametros `fx` y `baseline` del instrumento, el servidor devuelve profundidad por pixel util para reconstruccion 3D de tejidos en entornos de laboratorio.
- Evaluacion de hardware alternativo: el paquete sirve para medir el rendimiento de inferencia de un modelo de vision en Tenstorrent p150 frente a GPU NVIDIA, comparando los perfiles `fast` y `accurate` mediante los campos `timing_ms` de la respuesta.
- Prototipado de pipelines de vision estereo: el cliente `code/tt_ffs/server/client.py` (solo biblioteca estandar) permite integrar la estimacion de disparidad en scripts de investigacion que procesan pares de imagenes y guardan PNG de 16 bits con `--out`.
- Validacion de calibracion de camaras: al comparar la disparidad estimada con la esperada en un par sintetico como el incluido en el repo, se puede comprobar que la rectificacion y los parametros `fx`/`baseline` son coherentes antes de desplegar un sistema.
- Docencia y experimentacion en vision por computador: el par sintetico incluido y la API JSON sencilla facilitan demostraciones de estereo matching sin necesidad de GPU NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper arXiv:2512.11130 y a la model card de `nvidia/c-fast-foundationstereo` para los datos de evaluacion del modelo original.

## Requisitos de hardware

- Hardware obligatorio: acelerador Tenstorrent p150 (mesh P150). El paquete no esta pensado para GPU NVIDIA ni CPU.
- VRAM: no aplica; el modelo se ejecuta sobre la memoria del p150. El repositorio ocupa 3,2 GB e incluye contenedor Docker; los pesos se descargan aparte del repo `nvidia/c-fast-foundationstereo` (commit `c71bfc0e017e140d41453d7da632cd5dd6208171`).
- No cabe en GPU de consumo: requiere el stack `tt-cli` o `tt-model` y hardware Tenstorrent.
- Despliegue: `tt serve 1c99/fast-foundationstereo-p150` o `tt-model serve 1c99/fast-foundationstereo-p150`; requiere Docker y el CLI de Tenstorrent (`uv tool install tenstorrent`).
- La primera ejecucion compila kernels para el dispositivo, lo que tarda varios minutos; el servidor esta listo cuando registra `Application startup complete`.
- Latencia y throughput: no disponibles como cifras publicadas; la respuesta del endpoint incluye `timing_ms` con desglose de decode, lock_wait, preprocess, model, total y request_total.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Hardware | Disponibilidad |
|---|---|---|---|---|---|
| fast-foundationstereo-p150 (este) | 14,6 M | 480 x 640, disparidad max. 192 px | NVIDIA Open Model Agreement | Tenstorrent p150 | Hugging Face, via tt-cli |
| nvidia/c-fast-foundationstereo | 14,6 M | 480 x 640, disparidad max. 192 px | NVIDIA Open Model Agreement | GPU NVIDIA | Hugging Face |
| Fast-FoundationStereo (checkpoint no comercial) | no disponible | no disponible | no disponible | no disponible | referenciado en arXiv:2512.11130 |

El paquete de 1c99 no modifica los pesos del modelo base; la diferencia respecto a `nvidia/c-fast-foundationstereo` es exclusivamente el backend de ejecucion (Tenstorrent p150 frente a GPU NVIDIA) y el servidor HTTP empaquetado.

## Limitaciones y advertencias

- Uso previsto restringido: la model card indica explicitamente que no debe usarse para conduccion, navegacion ni ninguna decision relevante para la seguridad.
- Requiere pares estereo rectificados (puntos correspondientes en la misma fila); una rectificacion incorrecta degrada la disparidad sin aviso.
- Entrada fija de 480 x 640: los pares mayores se recortan por el centro y los menores se rellenan, sin reescalado, por lo que se pierde informacion fuera de la ventana.
- Disparidad maxima de 192 pixeles: objetos mas cercanos que ese limite quedan fuera de rango.
- Licencia NVIDIA Open Model Agreement: es necesario revisar sus terminos antes de cualquier uso comercial; el paquete se publica con `license: other`.
- El servidor expone una API propia, no compatible con OpenAI; los campos desconocidos devuelven 422.
- Dependencia fuerte de hardware y software Tenstorrent (Docker, tt-cli, compilacion de kernels en el primer arranque), lo que complica el despliegue en entornos sin p150.
- No hay datos publicados de sesgos, alucinacion (no aplica a un modelo de vision) ni evaluacion multilingue en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1c99/fast-foundationstereo-p150
- Modelo base: https://huggingface.co/nvidia/c-fast-foundationstereo
- Paper: https://arxiv.org/abs/2512.11130
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
- Herramienta de empaquetado: https://github.com/tenstorrent/tt-model-manager
- Prerrequisitos del CLI de Tenstorrent: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
