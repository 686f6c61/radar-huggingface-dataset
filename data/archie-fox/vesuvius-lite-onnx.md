# archie-fox/vesuvius-lite-onnx

## Resumen

`vesuvius-lite-onnx` es un repositorio de checkpoints ONNX pre-cuantizados en INT8 estático (formato QDQ) para los modelos públicos de detección de tinta del Vesuvius Challenge, orientados a la lectura virtual de papiros carbonizados de Herculano. El autor, `archie-fox`, empaqueta cinco variantes de la arquitectura `Local3DStem2DUNet` (la misma familia que `scrollprize/ink_9um`) exportadas con su herramienta `vesuvius-lite v0.3.0` y calibradas sobre parches CT públicos de `PHerc0814`.

El objetivo del paquete es permitir la inferencia sin PyTorch: los ficheros ONNX se ejecutan directamente con ONNX Runtime en CPU, lo que reduce la dependencia del stack de entrenamiento original. Cada variante ocupa entre 36 y 46 MB, de modo que el repositorio completo pesa unos 0,2 GB.

Su relevancia radica en que convierte modelos de investigación (entrenados para segmentar tinta en volúmenes de tomografía de rayos X) en artefactos portables y ligeros, con métricas de degradación por cuantización documentadas y un manifiesto de checksums. No es un modelo de lenguaje: es una familia de modelos de visión 3D/2.5D especializada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Local3DStem2DUNet` (UNet 2.5D con stem 3D local, familia `scrollprize/ink_9um`) |
| Parametros totales | no disponible (el autor solo publica tamano de fichero: 36,34-46,05 MB por variante) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada por tiles de 256x256) |
| Tipos de cuantizacion | INT8 estatico QDQ; FP32 en las capas excluidas del ambito de cuantizacion |
| Idiomas soportados | no aplica (deteccion de tinta en imagenes CT) |
| Licencia | MIT (upstream y exportaciones) |
| Formato de pesos | ONNX (INT8 QDQ), con `manifest.json` y `SHA256SUMS.txt` |

Variantes incluidas:

| Preset | Fichero | Checkpoint upstream | Tamano | Ambito de cuantizacion |
|---|---|---|---|---|
| `argus-v3` | `argus_v3_int8_qdq.onnx` | `ruiconte/argus-v3` | 36,34 MB | `all` |
| `reader-v3` | `reader_v3_int8_qdq.onnx` | `domenicor046/reader-v3` | 36,34 MB | `all` |
| `reader-v4` | `reader_v4_int8_qdq.onnx` | `domenicor046/reader-v4` | 46,05 MB | `encoder` (decoder en FP32 por guarda automatica) |
| `scribble-pu` | `scribble_pu_int8_qdq.onnx` | `domenicor046/scribble-pu` | 36,34 MB | `all` |
| `ink-9um` | `ink_9um_int8_qdq.onnx` | `scrollprize/ink_9um` (`step-075000.pth`) | 36,34 MB | `all` |

## Arquitectura y entrenamiento

La arquitectura de referencia es `Local3DStem2DUNet`: una UNet 2D cuyo stem procesa vecindad 3D local del volumen de tomografía, de forma que cada prediccion 2D incorpora informacion de las capas adyacentes del rollo. El modelo de origen es `scrollprize/ink_9um`, entrenado por el equipo del Vesuvius Challenge para detectar tinta a resolucion de 9 micrometros. Las variantes `argus-v3`, `reader-v3`, `reader-v4` y `scribble-pu` son checkpoints MIT de terceros de la misma familia, reempaquetados aqui.

El trabajo de este repositorio no es el entrenamiento, sino la exportacion y cuantizacion: `vesuvius-lite v0.3.0` con `--quant-scope auto` produce grafos ONNX con nodos QDQ (QuantizeLinear/DequantizeLinear) en INT8 estatico. La calibracion se realiza sobre parches CT publicos de `PHerc0814`, disjuntos de los parches de evaluacion (`PHerc0841`). En `reader-v4` el ambito automatico excluye el decoder y lo mantiene en FP32, lo que explica su mayor tamano (46,05 MB frente a 36,34 MB).

No se documentan en la informacion disponible el numero de tokens, la composicion del dataset de entrenamiento original ni si hubo etapas de ajuste fino con supervision humana o preferencias; esos detalles corresponden a las model cards de los checkpoints upstream.

## Capacidades

- Deteccion de tinta en volumenes de tomografia de rayos X de papiros carbonizados (segmentacion binaria por tile).
- Procesamiento de tiles de 256x256 con contexto 3D local; el pipeline de ejemplo compone mosaicos de `4x (17, 256, 256)`.
- Ejecucion sin PyTorch mediante ONNX Runtime, con CLI `vesuvius-lite` para inferencia individual y para ensamblado.
- Modo ensemble de cuatro modelos (`argus-v3`, `reader-v3`, `reader-v4`, `scribble-pu`) con mosaico quiral automatico directo/inverso (`--auto-polarity`).
- Postprocesado `--antiflood` para suprimir falsos positivos de tinta.
- Lectura de entrada desde pila CT local (`.npy`) o desde S3 en formato OME-Zarr combinado con superficie `.tifxyz`.
- Herramientas de auditoria y Conv-LoRA incluidas en el repositorio de codigo.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, capacidades de agente ni soporte multilingue.

## Casos de uso

- Lectura virtual de papiros de Herculano: aplicar `ink-9um` o `argus-v3` sobre volumenes CT de rollos carbonizados para obtener mapas de probabilidad de tinta que despues se segmentan y se pasan a OCR. El modelo esta entrenado especificamente sobre este dominio y resolucion (9 um).
- Ensamblado de alta fiabilidad en proyectos de investigacion: ejecutar el ensemble de cuatro modelos con `--auto-polarity` para reducir la varianza entre checkpoints y compensar la ambiguedad de polaridad de la superficie del rollo.
- Despliegue en estaciones de trabajo sin GPU: los grafos INT8 corren en CPU a 140-153 ms por tile con 4 hilos (medido en Apple M5 Pro), lo que permite procesar volumenes en equipos de investigacion sin acelerador dedicado.
- Integracion en pipelines de reconstruccion existentes: el CLI acepta OME-Zarr en S3 y superficies `.tifxyz`, de modo que puede encadenarse con las herramientas del Vesuvius Challenge sin reescribir la capa de datos.
- Validacion y auditoria de checkpoints: el repositorio incluye `manifest.json`, `SHA256SUMS.txt` y herramientas de auditoria en el codigo, utiles para verificar integridad y trazabilidad de los pesos antes de publicar resultados.
- Prototipado rapido de nuevos segmentadores: al estar todo en ONNX, se puede comparar el comportamiento de cinco variantes sobre el mismo subvolumen en minutos, sin instalar CUDA ni PyTorch.
- Servicio de inferencia ligero en contenedor: los ficheros de 36-46 MB permiten empaquetar el modelo en imagenes pequenas y servir predicciones por tile en un microservicio.

## Benchmarks y rendimiento

Metricas publicadas por el autor, verificadas sobre 16 parches reales de `PHerc0841` ensamblados en mosaicos `4x (17, 256, 256)`, con CPU de 4 hilos (Apple M5 Pro):

| Preset | Pearson r (FP32 vs INT8) | ROC-AUC `PHerc0841` (FP32 -> INT8) | Latencia CPU 4T |
|---|---|---|---|
| `argus-v3` | 0,9974 | 0,8062 -> 0,8040 | 145,3 ms/tile |
| `reader-v3` | 0,9949 | 0,8027 -> 0,8019 | 139,7 ms/tile |
| `reader-v4` | 0,9979 | 0,7831 -> 0,7937 | 146,4 ms/tile |
| `scribble-pu` | 0,9907 | 0,7791 -> 0,7828 | 152,8 ms/tile |
| `ink-9um` | 0,9862 | 0,7800 -> 0,7821 | 147,9 ms/tile |

La correlacion de Pearson entre la salida FP32 y la INT8 se mantiene por encima de 0,986 en todos los presets, y la caida de ROC-AUC por cuantizacion es inferior a 0,003 en valor absoluto (en `reader-v4` incluso mejora ligeramente). No se han publicado resultados de benchmarks frente a modelos de otra categoria en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el modo documentado; la inferencia de referencia se ejecuta en CPU. No se publican requisitos de VRAM para ejecucion en GPU.
- GPU recomendadas: no disponible. El autor solo reporta mediciones en CPU (Apple M5 Pro, 4 hilos).
- Cabe en GPU consumer: si, por tamano (36-46 MB por grafo), pero no hay datos de rendimiento en GPU en la informacion disponible.
- Opciones de despliegue: ONNX Runtime (via CLI `vesuvius-lite`), ejecucion directa de los `.onnx` con cualquier runtime compatible con ONNX; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 139,7-152,8 ms por tile de 256x256 en CPU de 4 hilos; el throughput agregado depende del numero de hilos y del hardware, no publicado.
- Almacenamiento: repositorio de 0,2 GB; cada variante entre 36,34 y 46,05 MB.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `vesuvius-lite-onnx` (este repo) | Deteccion de tinta, UNet 2.5D | 36,34-46,05 MB por variante | ONNX INT8 QDQ | MIT | Cinco presets, ejecucion sin PyTorch, metricas de degradacion por cuantizacion |
| `scrollprize/ink_9um` | Deteccion de tinta, UNet 2.5D | no disponible | PyTorch (`.pth`) | MIT | Checkpoint upstream incluido como preset `ink-9um` |
| `ruiconte/argus-v3` | Deteccion de tinta, misma familia | no disponible | PyTorch (`.pth`) | MIT | Checkpoint upstream incluido como preset `argus-v3` |
| `domenicor046/reader-v3`, `reader-v4`, `scribble-pu` | Deteccion de tinta, misma familia | no disponible | PyTorch (`.pth`) | MIT | Checkpoints upstream incluidos como presets |

No se dispone de datos de parametros, contexto ni benchmarks de los checkpoints upstream en la informacion proporcionada, por lo que la comparativa se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Dominio muy restringido: solo detecta tinta en tomografias de papiros carbonizados; no es util para otras tareas de vision ni para texto.
- Las metricas se han medido sobre un unico conjunto de 16 parches de `PHerc0841`; la generalizacion a otros rollos o a otras condiciones de escaneo no esta documentada.
- La cuantizacion INT8 introduce una degradacion pequena pero medible (Pearson r de 0,9862 en `ink-9um`); para resultados de publicacion puede ser preferible validar contra la salida FP32.
- `reader-v4` mantiene el decoder en FP32, por lo que su ganancia de tamano es menor y su comportamiento numerico difiere del resto de presets.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion independiente por terceros.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma porque no aplican a un modelo de segmentacion; el riesgo principal es el de falsos positivos de tinta, mitigado parcialmente con `--antiflood`.
- La licencia MIT de las exportaciones no elimina la obligacion de conservar las atribuciones de los checkpoints upstream (`ruiconte/argus-v3`, `domenicor046/reader-v3`, `domenicor046/reader-v4`, `domenicor046/scribble-pu`, `scrollprize/ink_9um`).
- No se publican requisitos de VRAM, rendimiento en GPU ni pruebas de estres con volumenes grandes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/archie-fox/vesuvius-lite-onnx
- Codigo, CLI, streaming S3, Conv-LoRA y herramientas de auditoria: https://github.com/archie-fox/vesuvius-lite
- Checkpoint upstream `ruiconte/argus-v3`: https://huggingface.co/ruiconte/argus-v3
- Checkpoint upstream `domenicor046/reader-v3`: https://huggingface.co/domenicor046/reader-v3
- Checkpoint upstream `domenicor046/reader-v4`: https://huggingface.co/domenicor046/reader-v4
- Checkpoint upstream `domenicor046/scribble-pu`: https://huggingface.co/domenicor046/scribble-pu
- Checkpoint upstream `scrollprize/ink_9um`: https://huggingface.co/scrollprize/ink_9um
