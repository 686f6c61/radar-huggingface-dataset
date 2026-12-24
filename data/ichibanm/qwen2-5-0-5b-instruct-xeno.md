# ichibanm/Qwen2.5-0.5B-Instruct-XENO

## Resumen

Qwen2.5-0.5B-Instruct-XENO es una publicacion de pesos del modelo Qwen2.5-0.5B-Instruct de Qwen (Alibaba) en la que los tensores BF16 originales se han almacenado con el codec de compresion sin perdida XENO, en un contenedor de formato XNT1 con extension `.safetensors.xnt`. Lo publica el usuario `ichibanm` en Hugging Face y no es un modelo nuevo ni un afinado adicional: la arquitectura, el tokenizador y la configuracion son los del modelo base, y la unica diferencia es el formato de almacenamiento de los pesos.

El punto relevante es que la compresion es bit a bit reversible: el autor indica explicitamente que no es una cuantizacion, que cada tensor BF16 se recupera de forma identica y que el hash SHA-256 de los bytes originales de cada tensor queda registrado en la cabecera del contenedor y se comprueba en la carga. La reduccion medida en este repositorio es de 0,99 GB a 0,66 GB, es decir, un 66,66 % del tamano original, con un repositorio total de 0,7 GB.

Su interes practico ahora es acotado pero concreto: sirve como prueba de concepto de almacenamiento y distribucion de pesos sin degradar la numerica, y como caso de uso del contenedor XNT1. No mejora las capacidades del modelo base, que sigue siendo un transformer decoder-only de 0,5 mil millones de parametros de la familia Qwen2.5-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-0.5B-Instruct); pesos almacenados en contenedor XNT1 con codec XENO |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible; el repositorio no contiene pesos cuantizados sino BF16 comprimidos sin perdida |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.safetensors.xnt` (contenedor XNT1: cabecera `XNT1` + longitud u32 little-endian + cabecera JSON + blobs concatenados) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5 mil millones de parametros en precision BF16. Esta publicacion no modifica la arquitectura ni el entrenamiento: el autor no aporta datos sobre tokens de entrenamiento, composicion del dataset, RLHF, DPO ni ninguna otra etapa, por lo que esa informacion debe consultarse en la model card del modelo base.

La innovacion tecnica de esta version es exclusivamente el formato de contenedor. El fichero sigue la estructura `b"XNT1" | u32 header_len (LE) | JSON header | concatenated blobs`. La cabecera JSON describe cada tensor con su `name`, `dtype`, `shape`, `method` (`bf16` para tensores comprimidos con XENO y `raw` para los almacenados tal cual), longitudes, `offset` en bytes y el `sha256` de los bytes originales del tensor. La carga se hace mediante `iter_xnt_tensors(..., verify=True)`, que comprueba la integridad frente a ese hash, y existe ademas `load_xnt_into_model(model, shard_dir=...)` para inyectar los tensores directamente en un modelo instanciado. El modelo base, el tokenizador y la configuracion siguen siendo los de Qwen.

## Capacidades

- Generacion de texto autoregresiva en el pipeline `text-generation`, con las capacidades heredadas del modelo base Qwen2.5-0.5B-Instruct.
- Round-trip bit-identico de los pesos BF16: cada tensor recuperado coincide byte a byte con el original, verificado por SHA-256 en la carga.
- Carga selectiva de tensores individuales mediante `iter_xnt_tensors`, util para inspeccion o carga parcial en memoria.
- Integracion con la libreria `transformers` tras reconstruir el fichero con `safetensors.torch.save_file`.
- No hay informacion disponible sobre tool calling, function calling, capacidades de agente, modo de razonamiento extendido, vision, audio ni soporte multilingue especifico en la informacion proporcionada.

## Casos de uso

- Distribucion de pesos con huella criptografica: publicar el `.safetensors.xnt` junto con el hash SHA-256 por tensor en la cabecera permite verificar en el cliente que el modelo descargado no ha sido alterado, algo relevante en despliegues de terceros y en entornos regulados.
- Prueba de concepto de compresion sin perdida en pipelines MLOps: reduce el artefacto de 0,99 GB a 0,66 GB manteniendo la numerica exacta, por lo que es adecuado para validar cuellos de botella de almacenamiento y ancho de banda sin introducir el sesgo de una cuantizacion.
- Evaluacion del codec XENO y del formato XNT1: sirve como shard de referencia para desarrolladores que quieran implementar lectores del contenedor (`iter_xnt_tensors` es generico sobre cualquier shard XNT1) o medir tasas de descompresion.
- Reproducibilidad de experimentos: al ser el round-trip bit-exacto, un resultado obtenido con el modelo base puede reproducirse con este artefacto sin deriva numerica, algo que no garantizan las cuantizaciones a 4 u 8 bits.
- Inferencia en entornos con disco o ancho de banda limitado: el modelo de 0,5 mil millones de parametros cabe en GPU de consumo una vez reconstruido, y el shard comprimido reduce el coste de transferencia previo a la carga.
- Almacen de checkpoints y versionado de modelo: catastro de modelos en un registro interno donde el mismo checkpoint debe conservarse durante meses y el coste de almacenamiento por copia importa, con la ventaja de no perder precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento facilitado por el autor es de almacenamiento: el shard `model.safetensors.xnt` ocupa 0,66 GB frente a los 0,99 GB del `model.safetensors` del modelo base, es decir, una ratio del 66,66 %. No se informa de velocidad de compresion, de descompresion, de latencia de carga ni de throughput de inferencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Un modelo de 0,5 mil millones de parametros en BF16 ocupa aproximadamente 1 GB en pesos, a lo que hay que sumar el estado de la cache KV y el overhead del runtime; el dato exacto no lo aporta la ficha.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: `transformers` con `safetensors` tras reconstruir el fichero, y carga directa con `load_xnt_into_model` del repositorio `bahira/xeno`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Requisito de software: el repositorio `bahira/xeno` (`xnt.py`) es imprescindible para leer el contenedor; sin el, el `.safetensors.xnt` no se puede abrir con `transformers` de forma directa.
- Coste de carga adicional: la verificacion SHA-256 con `verify=True` anade compute por tensor durante la carga, cuyo impacto no se cuantifica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato de pesos | Licencia | Notas |
|---|---|---|---|---|---|
| ichibanm/Qwen2.5-0.5B-Instruct-XENO | 0,5 mil millones | no disponible | XNT1 (`.safetensors.xnt`) | apache-2.0 | Pesos BF16 comprimidos sin perdida, 66,66 % del tamano original |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5 mil millones | no disponible | safetensors | apache-2.0 | Modelo base original, 0,99 GB en BF16, carga directa con `transformers` |
| Alternativas de 0,5 mil millones en abierto | no disponible | no disponible | no disponible | no disponible | No se ha encontrado informacion en la busqueda web proporcionada |

La comparacion relevante es contra el modelo base: mismas capacidades y misma licencia, con la diferencia de que el formato XENO reduce el tamano un 33,34 % a cambio de requerir una dependencia externa y un paso de descompresion previo a la inferencia.

## Limitaciones y advertencias

- No es un modelo nuevo ni un afinado: cualquier limitacion, sesgo o riesgo de alucinacion de Qwen2.5-0.5B-Instruct se aplica integramente, y un modelo de 0,5 mil millones de parametros tiene una tasa de error en razonamiento, matematicas y codigo alta en terminos absolutos.
- No es interoperable de serie con `transformers`: sin el codec `bahira/xeno` instalado, el fichero `.safetensors.xnt` no se puede cargar con el flujo habitual de Hugging Face.
- Dependencia de un repositorio externo pequeno y con mantenimiento no verificado; conviene fijar un commit concreto para reproducibilidad.
- El contenedor anade una fase de descompresion y verificacion en cada carga que incrementa el tiempo de arranque, sin datos publicados de su coste.
- La verificacion de integridad solo es efectiva si se invoca la carga con `verify=True`; una carga sin verificacion pierde la garantia de round-trip bit-exacto.
- La model card no documenta los idiomas soportados, la longitud de contexto ni los resultados de evaluacion, por lo que no se puede asumir el rendimiento del modelo base sin consultar su ficha original.
- Sin datos de adopcion: el repositorio registra 0 descargas y 0 likes en la informacion disponible, y la fecha de creacion es del 19 de diciembre de 2026, por lo que no existe evidencia comunidad de uso en produccion.
- La licencia apache-2.0 cubre el modelo base; la atribucion del codec XENO corresponde a `bahira/xeno`, que el autor enlaza a una pagina de donaciones sin especificar una licencia propia en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/ichibanm/Qwen2.5-0.5B-Instruct-XENO
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Codec y utilidades XENO: https://github.com/bahira/xeno
- Apoyo al autor del codec: https://ko-fi.com/bahira
