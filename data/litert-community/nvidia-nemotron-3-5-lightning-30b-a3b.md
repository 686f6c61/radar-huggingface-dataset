# litert-community/NVIDIA-Nemotron-3.5-Lightning-30B-A3B

## Resumen

NVIDIA Nemotron 3.5 Lightning 30B-A3B es un modelo de razonamiento y chat de proposito general desarrollado por NVIDIA, publicado en su variante BF16 en Hugging Face y convertido aqui por la comunidad litert-community a LiteRT-LM, el runtime de Google para modelos de lenguaje orientado a inferencia local. La ficha corresponde a los artefactos cuantizados en formato .litertlm listos para ejecutarse en CPU y GPU con la libreria litert-lm, no al modelo original en safetensors.

El nombre refleja una arquitectura de mezcla de expertos (MoE) con 30 mil millones de parametros totales y aproximadamente 3 mil millones activos por token, lo que permite ejecucion en equipos con memoria limitada a cambio de un coste computacional reducido frente a un denso equivalente. La variante distribuida en este repositorio esta cuantizada a int4 mixto con una ventana de contexto fijada en 4.096 tokens y soporte declarado de modo thinking conmutable.

Su relevancia reside en que permite ejecutar sobre hardware de sobremesa y portatiles (incluido GPU de Apple con memoria unificada) un modelo de razonamiento de 30B con licencia permisiva (OpenMDW 1.1), algo hasta ahora reservado a servidores. El repositorio suma 1.931 descargas y fue actualizado el 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), segun el patron de nombres del modelo base; detalles finos no disponibles en la informacion proporcionada |
| Parametros totales | 30B (30.000 millones) |
| Parametros activos | 3B (3.000 millones), segun el sufijo A3B |
| Longitud de contexto | 4.096 tokens (variante ekv4096); contexto del modelo base no disponible |
| Tipos de cuantizacion | Int4 mixto (mixed_int4) empaquetado en los artefactos .litertlm |
| Idiomas soportados | Ingles, espanol, frances, aleman, italiano, japones (segun metadatos de la model card del autor) |
| Licencia | OpenMDW 1.1 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | .litertlm (dos variantes de 20,6 GB cada una) |
| Libreria / runtime | litert-lm 0.21.0 o superior (manifest_schema 0.1.6) |
| Modalidades | Solo texto (vision y audio declarados como false) |

## Arquitectura y entrenamiento

La model card de esta ficha tecnica es una conversion: no documenta el entrenamiento del modelo original, sino el proceso de empaquetado a LiteRT-LM. El modelo base es nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, una arquitectura de mezcla de expertos con 30B totales y 3B activos que NVIDIA presenta como modelo de razonamiento y chat de proposito general. No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del corpus, fases de RLHF o DPO, ni innovaciones de atencion.

La conversion produce dos grafos ejecutables derivados del mismo conjunto de pesos cuantizados en int4 mixto. La primera variante (`nemotron35_lightning_30b_a3b_mixed_int4_ekv4096.litertlm`) funciona en CPU y GPU; la segunda (`..._mac_gpu.litertlm`) reorganiza el computo en un grafo con menos pasos por token para GPU de Apple. El runtime expone control de thinking mediante un conmutador booleano y el pensamiento se emite por un canal separado del texto de respuesta. El repositorio incluye dos ficheros independientes de 20,6 GB (total del repo: 41,3 GB); solo es necesario descargar uno.

## Capacidades

- Generacion de texto conversacional multi-turno hasta 4.096 tokens de contexto total de conversacion.
- Razonamiento por pasos con "etiquetas think" activables y desactivables en cada sesion; cuando se activa, el modelo emite primero su cadena de pensamiento en un canal propio y despues la respuesta.
- Decodificacion greedy configurable (top_k = 1 por defecto en la sesion), con muestreo aleatorio disponible.
- Capacidades multilingues heredadas del modelo base (ingles, espanol, frances, aleman, italiano y japones), aunque la model card no reporta evaluaciones por idioma.
- Ejecucion en CPU Linux x86-64, CPU y GPU de macOS y (segun la libreria) otras plataformas con soporte LiteRT-LM.
- No mencionada en la model card: function calling, soporte de agentes o multi-step reasoning, ejecucion de codigo o herramientas.

## Casos de uso

- Asistente de sobremesa local sin conexion: con 4.096 tokens de contexto y un runtime que cabe en ~22-23 GB de memoria (segun las pruebas del autor en Apple M4/M5 Max), permite consultas y dialogos en maquinas sin GPU dedicada de datacenter ni acceso a la nube.
- Generacion de texto con razonamiento verificable: activando thinking, el modelo emite su cadena de pensamiento en un canal aparte, lo que facilita auditar por que ha llegado a una respuesta en tareas de analisis o clasificacion.
- Herramienta pedagogica de matematicas y razonamiento para pruebas controladas: el autor reporta 100 pruebas sobre las preguntas de GSM8K ejecutadas en GPU de Apple M5 Max, lo que apunta a un uso comodo para evaluar planes de estudio o ejercicios de refuerzo en local.
- Demos y aplicaciones de escritorio en macOS con Metal: la variante Mac GPU acelera la generacion 1,29x y el procesamiento de prompt 1,12x respecto al fichero generico en un M5 Max, reduciendo la latencia percibida en interfaces conversacionales.
- Chat multilingue para equipos europeos: los metadatos declaran seis idiomas (incluyendo espanol, frances, aleman e italiano), lo que permite responder consultas transversales sin traducir a ingles.
- Prototipado rapido de agentes y evaluaciones offline: al ser un artefacto unico (.litertlm) con API Python minima, se integra en notebooks y pipelines de evaluacion locales sin infraestructura de GPU de servidor.
- Servidor con CPU en Linux: la variante generica puede ejecutarse en CPU de un nodo x86-64 sin acelerador, lo que sirve para batchs de baja concurrencia o comprobaciones de regresion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos en la informacion disponible. La model card solo reporta pruebas propias limitadas:

| Metrica | Valor | Contexto |
|---|---|---|
| Tokens generados por segundo | 84,1 tok/s | Archivo generico, Apple M5 Max (64 GB), prompt 1.024 tokens, respuesta 256 tokens, contexto 2.048, decodificacion greedy |
| Pico de memoria | 23,0 GB | Misma prueba |
| Uso de memoria | 22 GB | Apple M4 Max (128 GB) |
| Aceleracion del archivo Mac GPU | 1,29x generacion y 1,12x lectura de prompt | M5 Max, contexto 4.096, LiteRT-LM 0.21.0 |
| Preguntas GSM8K probadas | 100 | Sin puntuacion agregada publicada |
| Prompt mas largo respondido | 3.639 tokens | Respuesta correcta segun el autor |

No se recomienda comparar estas cifras con benchmarks estandar (MMLU, HumanEval) porque no se han publicado puntuaciones del modelo base en esta ficha.

## Requisitos de hardware

- VRAM/RAM recomendada para ejecucion: entre 22 y 23 GB segun las pruebas del autor en Apple M4 Max (128 GB) y M5 Max (64 GB). No se ofrecen cifras para Linux ni para GPUs dedicadas.
- Plataformas validadas: Apple M5 Max (GPU, macOS 27.3.1, Python 3.13, LiteRT-LM 0.21.0) y Apple M4 Max (GPU, macOS 27.0, Python 3.14.6). En Linux x86-64 solo se comprobo el arranque con CPU; no se hicieron pruebas de velocidad.
- GPUs no validadas: la model card indica explicitamente que un Mac sin M5 Max, GPUs bajo Linux u otras maquinas no fueron probadas; se recomienda medir ambos archivos antes de elegir en hardware distinto.
- Telefonos: no probados.
- Despliegue recomendado: LiteRT-LM 0.21.0+ con `python run.py`, `hf download` para obtener el artefacto y `litert_lm` como libreria. Se recomienda desactivar la cache de GPU (`cache_dir=":nocache"`) por riesgo de respuestas incorrectas al reutilizar programas compilados.
- Backends declarados: CPU y GPU; GPU es el backend por defecto.
- Contexto por sesion: max_num_tokens = 4.096; una cadena de pensamiento larga puede agotarlo y detener la respuesta con finish_reason "max_tokens".
- Latencia y throughput: 84,1 tok/s en M5 Max (64 GB) en la prueba descrita; no hay cifras para CPU.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento de modelos alternativos comparables, y el propio repositorio no cita benchmarks frente a terceros. Por ello:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NVIDIA Nemotron 3.5 Lightning 30B-A3B (LiteRT-LM) | 30B totales / 3B activos | 4.096 tokens en esta conversion | OpenMDW 1.1 | Repo litert-community en Hugging Face |
| NVIDIA Nemotron 3.5 Lightning 30B-A3B BF16 | 30B totales / 3B activos | No disponible | OpenMDW 1.1 | Repo `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16` |
| Alternativas de 30B MoE (no indicadas en la ficha) | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La ventana de contexto es de 4.096 tokens por conversacion, muy inferior a la de muchas alternativas actuales; con modo thinking activado el propio pensamiento puede consumirla.
- El modelo es solo texto: vision y audio estan explicitamente desactivados en la configuracion LiteRT-LM.
- No se documenta soporte de function calling, agentes ni uso de herramientas; puede comprometer integraciones que dependan de ello.
- La validacion se limita a dos Mac Apple Silicon y arranque en CPU Linux; no hay evidencia publicada de inferencia correcta en otras GPUs (AMD, NVIDIA).
- La cache de GPU de LiteRT-LM debe permanecer desactivada; el autor avisa de posibles respuestas incorrectas al reutilizar programas compilados entre sesiones.
- El archivo para GPU de Mac no debe usarse en CPU; conviene seleccionar el artefacto segun la plataforma.
- La licencia OpenMDW 1.1 no es la OpenRAIL habitual de NVIDIA; conviene revisar sus terminos antes de uso comercial o redistribucion.
- No hay evaluaciones publicadas por idioma ni benchmarks estandar; las cifras de velocidad proceden de una unica prueba del autor del repositorio.
- El riesgo de alucinacion no esta cuantificado en la informacion disponible; no se han publicado tasas de error.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/NVIDIA-Nemotron-3.5-Lightning-30B-A3B
- Modelo base (BF16): https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- LiteRT-LM (repositorio de Google): https://github.com/google-ai-edge/LiteRT-LM
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- No se han encontrado articulos, papers o demos adicionales en la informacion proporcionada.
