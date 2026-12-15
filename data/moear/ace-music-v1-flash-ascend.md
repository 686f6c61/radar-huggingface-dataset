# Moear/ACE-Music-V1-Flash-Ascend

## Resumen

ACE-Music-V1-Flash-Ascend es un paquete de inferencia completo en BF16 para el modelo de generacion de musica a partir de texto ACE-Music-V1-Flash, adaptado por el usuario Moear para ejecutarse tanto en aceleradores Ascend 910C como en GPU NVIDIA CUDA. No se trata de un modelo nuevo: los pesos del modelo de lenguaje principal, la capa recurrente, el DiT y el decodificador de audio son byte a byte identicos a la version fijada del repositorio original ACE-Music/ACE-Music-V1-Flash. Las optimizaciones se aplican en tiempo de ejecucion, sin reentrenamiento, cuantizacion ni conversion de pesos.

El pipeline combina un modelo de lenguaje de aproximadamente 3,9 GB en safetensors (que planifica la cancion, genera la partitura y los tokens musicales), una capa recurrente de 8,4 MB, un DiT de unos 5,9 GB que transforma los tokens musicales en latentes y un decodificador de 724 MB que produce audio estereo a 48 kHz. El repositorio ocupa 10,6 GB e incluye 20 archivos verificados por SHA-256, junto con un servidor API y una interfaz web (ACE-Music-API) que permiten desplegar el modelo en local.

Su relevancia actual radica en que demuestra que un modelo de generacion musical de este tamano puede ejecutarse sobre hardware Ascend con aceleraciones especificas (graph replay, resolucion triangular en FP32) que reducen los tiempos de generacion hasta 2,4 veces respecto a la implementacion estandar, ademas de ofrecer una ruta CUDA equivalente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje con capa recurrente (loop) + DiT (diffusion transformer) + decodificador de audio |
| Parametros totales | No disponible (pesos: LM ~3,9 GB, loop 8,4 MB, DiT ~5,9 GB, decoder 724 MB en BF16) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el paquete es BF16; la model card menciona variantes de cuantizacion opcionales que no forman parte de esta combinacion) |
| Idiomas soportados | No disponible (el ejemplo incluido usa letras en chino) |
| Licencia | ace-music-v1-flash-community-license (con Anexo A) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un pipeline de generacion texto-a-musica en varias etapas. Primero, un modelo de lenguaje (almacenado en `lm/model.safetensors`, 3,9 GB) planifica la cancion, produce la partitura y genera tokens musicales; una capa recurrente adicional (`lm/loop/weights.safetensors`, 8,4 MB) se encarga del procesamiento iterativo. A continuacion, un DiT (`dit/weights.safetensors`, 5,9 GB) convierte los tokens musicales en latentes mediante difusion, y finalmente un decodificador (`decoder/weights.safetensors`, 724 MB) sintetiza audio estereo a 48 kHz.

El paquete Ascend/CUDA no introduce cambios en los pesos ni reentrenamiento: las optimizaciones son de runtime. En Ascend 910C se aplica graph replay sobre las capas de atencion lineal de un solo token (modo `graph`, activado por defecto) y, en el modo `fast` opcional, se combinan dos terminos del lado derecho del DiT con una resolucion triangular en FP32 por bloques, lo que elimina las llamadas a `MatrixTriangularSolve` en la AI CPU. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si se empleo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de musica a partir de texto (text-to-music): produce canciones completas con letra, melodia y arreglo.
- Generacion de partituras en formato ABC junto al audio.
- Planificacion de estructura musical y tokens musicales mediante el modelo de lenguaje.
- Sintesis de audio estereo a 48 kHz mediante el decodificador.
- Control mediante parametros de creacion (letra y descripcion, como en el ejemplo `river36.json`).
- Ejecucion en dos backends: Ascend 910C (CANN) y GPU NVIDIA CUDA.
- API HTTP local con endpoints `/v1/generate`, `/docs` y `/openapi.json`, y WebUI integrada.
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- Generacion de canciones personalizadas: el modelo recibe letra y una descripcion de estilo y produce una pieza estereo de 48 kHz; el ejemplo incluido genera 36 segundos en 22-44 segundos segun hardware.
- Produccion musical asistida: compositores pueden generar borradores con partitura ABC y audio para iterar sobre arreglos antes de grabar.
- Creacion de bandas sonoras para videojuegos o contenido audiovisual: la API permite lanzar trabajos por HTTP (`POST /v1/generate`) e integrarlos en pipelines de produccion.
- Prototipado de jingles y sintonias: la generacion de clips de 8-12 segundos en menos de 25 segundos permite explorar variaciones rapidamente.
- Investigacion en generacion musical: el repositorio incluye benchmarks, manifiestos de pesos y scripts de reproduccion que facilitan experimentos comparativos entre Ascend y CUDA.
- Despliegue en infraestructura Ascend: organizaciones con aceleradores Huawei pueden servir el modelo con el contenedor `ghcr.io/moeary/ace-music-api:ascend` y el modo `fast` para reducir latencia.
- Servicio local de generacion musical: el WebUI y la API con token de acceso permiten montar un estudio de generacion en una maquina con una sola GPU o chip Ascend.

## Benchmarks y rendimiento

La model card incluye tiempos de generacion medidos (no benchmarks academicos como MMLU o HumanEval, que no aplican a este modelo):

| Hardware | Modo | Jazz 8 s | Electronica 12 s | Jazz control |
|---|---|---|---|---|
| Ascend 910C | standard | 26,60 s | 38,03 s | 1,00x |
| Ascend 910C | graph (por defecto) | 16,54 s | 23,61 s | 1,61x |
| Ascend 910C | fast (opcional) | 11,06 s | 15,22 s | 2,40x |
| RTX 6000D | standard | 16,36 s | 22,25 s | 1,00x |
| RTX 6000D | graph (por defecto) | 6,14 s | 9,21 s | 2,67x |

Para una cancion de 36 segundos con letra en chino, el Ascend 910C en modo `fast` tardo 43,67 s en completarla (primer PCM a los 37,86 s) y la RTX 6000D en modo `graph` tardo 22,15 s (primer PCM a los 19,56 s). El modo `fast` altera el orden de redondeo; la relacion senal-ruido de la forma de onda respecto al modo estandar es de aproximadamente 29,35 dB en jazz y 23,1 dB en electronica.

## Requisitos de hardware

- VRAM/espacio de memoria: el paquete de pesos BF16 ocupa 10,6 GB en disco; se requiere al menos esa cantidad de memoria del dispositivo para cargar la combinacion completa.
- GPU recomendadas: NVIDIA RTX 6000D (medida en la model card); por volumen de memoria, se necesita una GPU con al menos 12-16 GB. No se documentan pruebas en RTX 4090, A100 ni H100.
- Aceleradores alternativos: Ascend 910C con CANN y drivers locales; se requiere un chip libre.
- Cabe en GPU de consumo: no disponible (no hay datos de ejecucion en GPUs de consumo).
- Opciones de despliegue: contenedores `ghcr.io/moeary/ace-music-api:ascend` y `:cuda`, servidor propio ACE-Music-API con Pixi, y descarga de pesos via HF CLI.
- Latencia y throughput: ver tabla de benchmarks; en RTX 6000D modo `graph`, 6,14 s para 8 s de jazz y 9,21 s para 12 s de electronica; en Ascend 910C modo `fast`, 11,06 s y 15,22 s respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACE-Music-V1-Flash-Ascend | No disponible (pesos ~10,6 GB BF16) | No disponible | 6,14-43,67 s por pieza segun hardware y modo | ace-music-v1-flash-community-license | Hugging Face + GitHub |
| ACE-Music-V1-Flash (original) | No disponible | No disponible | Base de referencia; el paquete Ascend reporta hasta 2,67x de aceleracion | Licencia comunitaria del original | Hugging Face |
| Otros modelos text-to-music | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: la ace-music-v1-flash-community-license incluye un Anexo A con condiciones de autorizacion, redistribucion, atribucion, umbrales comerciales y restricciones para servicios alojados; es obligatorio leer y aceptar la licencia antes de descargar o usar.
- El paquete no es un modelo nuevo: cualquier limitacion del modelo base ACE-Music-V1-Flash aplica igualmente.
- El modo `fast` en Ascend modifica el orden de redondeo y produce diferencias en la forma de onda (SNR ~23-29 dB respecto al modo estandar); la model card advierte que esta metrica no mide calidad subjetiva.
- Los benchmarks se basan en muestras limitadas (dos piezas de jazz y una de electronica) y en una sola unidad de cada hardware; no son extrapolables a otras configuraciones.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto.
- Los ejemplos incluidos usan letras en chino; no se documenta el rendimiento con letras en castellano.
- La generacion es estocastica: dos ejecuciones con los mismos parametros producen melodias y ritmos distintos, como se indica en la model card.
- El despliegue en Ascend requiere preparar CANN, drivers y un chip libre; el proceso de instalacion con Pixi y la verificacion SHA-256 son pasos obligatorios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Moear/ACE-Music-V1-Flash-Ascend
- Modelo original: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Version fijada del modelo original: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash/tree/5d871e92f030e22ff9f2f8b1c61c78ffc7de6549
- Codigo del servidor y WebUI: https://github.com/Moeary/ACE-Music-API
- Documentacion de despliegue: https://github.com/Moeary/ACE-Music-API/blob/main/docs/deploy.md
- Documentacion de la API: https://github.com/Moeary/ACE-Music-API/blob/main/docs/api.md
- Release con paquete de escucha offline: https://github.com/Moeary/ACE-Music-API/releases/tag/v0.1.0
- Informe de operadores: https://github.com/Moeary/ACE-Music-API/blob/main/benchmarks/anomaly_report_ace_dit.md
- Licencia: https://huggingface.co/Moear/ACE-Music-V1-Flash-Ascend/blob/main/LICENSE
- Atribucion: https://huggingface.co/Moear/ACE-Music-V1-Flash-Ascend/blob/main/NOTICE
- Manifiesto de pesos: https://huggingface.co/Moear/ACE-Music-V1-Flash-Ascend/blob/main/assets.json
- Sumas SHA-256: https://huggingface.co/Moear/ACE-Music-V1-Flash-Ascend/blob/main/WEIGHTS.sha256
- Ejemplo de parametros: https://huggingface.co/Moear/ACE-Music-V1-Flash-Ascend/blob/main/examples/river36.json
- README en ingles: https://huggingface.co/Moear/ACE-Music-V1-Flash-Ascend/blob/main/README.en.md
- Sitio del proyecto: https://acemusic.ai
