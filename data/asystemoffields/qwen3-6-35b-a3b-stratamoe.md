# Asystemoffields/Qwen3.6-35B-A3B-StrataMoE

## Resumen

Qwen3.6-35B-A3B-StrataMoE es un repositorio de cuantizacion y reempaquetado del modelo Qwen3.6-35B-A3B de Alibaba Qwen, publicado por el usuario Asystemoffields. No se trata de un modelo entrenado desde cero, sino de una redistribucion en formato GGUF con un contenedor propietario denominado StrataMoE v3, disenado para ejecutar un modelo MoE de 34,66B parametros totales y 3B activos en equipos con solo 8 GB de RAM y sin GPU dedicada.

El modelo base emplea una arquitectura MoE con 40 capas y 256 expertos por capa (top-8), con una ventana de contexto de 262K tokens y capacidades de texto en ingles y chino. El reparto incluye un fichero `.spine.gguf` con los tensores no expertos y cabecera GGUF completa, y un fichero `.v2.stmoe` con los expertos enrutados preempaquetados en bitplanes alineados a 4 KiB. El peso total del repositorio es de 21,17 GB.

Su relevancia radica en la propuesta de ejecucion local de un MoE de gran tamano en hardware de consumo muy limitado, con una reconstruccion declarada como 100% sin perdidas del Q4_K_M original, y una tasa de aciertos de cache que reduce el trafico de lectura desde NVMe a 71,2 MiB por token. La licencia del modelo base es Apache-2.0, mientras que el runtime StrataMoE se distribuye bajo MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas hibridas attention/recurrent, 40 capas MoE y 256 expertos top-8 por capa |
| Parametros totales | 34,66B |
| Parametros activos | 3B |
| Longitud de contexto | 262K tokens (ejecucion de ejemplo con `--ctx 8192`) |
| Tipos de cuantizacion | Q4_K_M para el spine; expertos preempaquetados en bitplanes MSB-Q4_K (100 tensores) y MSB-Q6_K (20 tensores), modos adaptive, bitaudit y exact |
| Idiomas soportados | Ingles y chino |
| Licencia | Apache-2.0 (pesos); MIT (contenedor y runtime StrataMoE) |
| Formato de pesos | GGUF v3 (`.spine.gguf`) + contenedor propietario `.v2.stmoe` |

Datos adicionales relevantes: el spine ocupa 1,549 GiB (613 tensores no expertos) y el fichero de expertos 18,164 GiB. Los modos de bitplane declaran medias de 3,14b (adaptive), 3,11b (bitaudit) y 4,00b (exact).

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B presenta una arquitectura MoE con 34,66B de parametros totales y 3B activos, distribuida en 40 capas con 256 expertos por capa y un enrutamiento top-8, complementada con capas hibridas de atencion recurrente y atencion estandar, ademas de expertos compartidos, normas y routers. La ventana de contexto es de 262K tokens. Los detalles sobre dataset de entrenamiento, numero de tokens, composicion y tecnicas de ajuste (RLHF, DPO) no se recogen en la model card.

El trabajo de Asystemoffields se centra en el reempaquetado, no en el entrenamiento. Los 613 tensores no expertos permanecen en RAM mediante `CPU_REPACK`, mientras que los 10.240 expertos enrutados se almacenan en bitplanes sin duplicacion, con un `BitplaneCache` que fija en memoria un 16,2% de los expertos. El runtime utiliza `io_uring` con `READV` para la carga bajo demanda y declara una reconstruccion sin perdidas y bit-exacta de Q4_K y Q6_K. La cuantizacion se organiza en tres planos MSB por tensor con tasas de 2,5 / 3,5 / 4,5 bpw para Q4_K y 2,56 / 4,56 / 6,56 bpw para Q6_K.

## Capacidades

- Generacion de texto multimodal en el plano textual (no se declara soporte de vision ni audio).
- Razonamiento y generacion de codigo y matematicas segun las capacidades del modelo base, no detalladas en la model card.
- Conversacion multi-turno con ventana de hasta 262K tokens.
- Capacidades multilingues limitadas a ingles y chino.
- Modos de ejecucion diferenciados por presupuesto de memoria: `adaptive`, `bitaudit` y `exact`, orientados a equilibrar velocidad y fidelidad numerica.
- Servidor compatible con API de OpenAI y interfaz web integrada en `stratamoe serve` (HTTP en 127.0.0.1:8080).
- No se documenta soporte explicito de tool calling ni de agentes; no disponible.

## Casos de uso

- Inferencia local en portatiles de 8 GB de RAM sin GPU dedicada: el formato StrataMoE permite cargar un MoE de 34,66B con un spine residente de 1,55 GiB y trafico NVMe de 71,2 MiB por token, manteniendo mas de 2,9 GiB libres para el sistema operativo.
- Asistente de escritorio offline en entornos con conectividad restringida: el modelo se sirve con `stratamoe serve` y una API compatible con OpenAI, por lo que herramientas y clientes existentes pueden apuntar a `http://127.0.0.1:8080` sin cambios de codigo.
- Generacion de texto en lote sobre corpus en ingles o chino: el modelo cubre ambos idiomas y ofrece una ventana de contexto amplia para resumir documentos largos o mantener conversaciones extendidas.
- Investigacion sobre cuantizacion y compresion sin perdidas de MoE: los modos `adaptive`, `bitaudit` y `exact` permiten comparar tasas de bits efectivas (3,11b, 3,14b y 4,00b) frente al Q4_K_M original con reconstruccion verificable.
- Pruebas de rendimiento I/O-bound sobre almacenamiento NVMe: la traza de latencia por token (69,6 ms spine, 31,7 ms computo AVX2, 34,5 ms espera NVMe) sirve como referencia para optimizar cargas de modelos MoE escalonados.
- Prototipado de asistentes de chat que requieren contexto extenso en un portatil economicamente asequible, gracias a los 262K tokens de ventana del modelo base y a la posibilidad de reducir el contexto en ejecucion con `--ctx`.

## Benchmarks y rendimiento

Los unicos datos publicados son mediciones propias del autor sobre un Dell Inspiron 14 7435 2-in-1 (AMD Ryzen 5 7530U, 8 GiB LPDDR4X, NVMe KIOXIA BG5 Gen3 x4, sin GPU, `-t 6 -ctk q8_0 -ctv q8_0 --reserve 900`) con `llama-bench` (`pp128` y `tg64`, `r=2`):

| Modo | Prefill `pp128` | Decode `tg64` | Bits medios | Acierto base | Lectura NVMe por token | RAM libre |
|---|---:|---:|---:|---:|---:|---:|
| adaptive | 16,73 ± 0,80 t/s | 7,45 ± 0,09 t/s | 3,14b | 81,5% | 71,2 MiB | 2.909 MiB |
| bitaudit | 16,69 ± 0,79 t/s | 7,39 ± 0,07 t/s | 3,11b | 81,2% | 72,6 MiB | 2.915 MiB |
| exact | 16,25 ± 1,20 t/s | 5,48 ± 0,12 t/s | 4,00b | 76,0% | 159,0 MiB | 2.911 MiB |

Desglose de latencia en modo adaptive (`135,8 ms/token`): 69,6 ms para el spine residente, 31,7 ms de computo AVX2 de expertos enrutados y 34,5 ms de espera de E/S NVMe. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el escenario de referencia, que utiliza CPU y RAM del sistema con un minimo practico de 8 GB de RAM (7,03 GiB disponibles en el equipo medido).
- GPU recomendadas: no se documentan; el runtime StrataMoE esta orientado a CPU x86_64 con AVX2.
- Cabe en GPU de consumo: no disponible; no se han publicado pruebas con CUDA.
- Opciones de despliegue: StrataMoE (`stratamoe pull`, `stratamoe serve`, `stratamoe run`) sobre un `llama.cpp` parcheado. El spine no es cargable por un `llama.cpp` estandar sin `CPU_STRATAMOE`.
- Latencia y throughput estimados: 16,73 tok/s de prefill y 5,48-7,45 tok/s de generacion en el equipo de referencia con 8 GB de RAM, sin GPU.
- Almacenamiento: se recomienda NVMe, ya que el rendimiento depende del trafico de lectura en linea de expertos (71,2 MiB por token en modo adaptive).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B (base) | 34,66B totales / 3B activos | 262K | No disponible en la informacion consultada | Apache-2.0 | Hugging Face (Qwen/Qwen3.6-35B-A3B) |
| Qwen3.6-35B-A3B-GGUF (lmstudio-community) | 34,66B totales / 3B activos | 262K | No disponible | Apache-2.0 | Hugging Face, formato GGUF estandar |
| Qwen3.6-35B-A3B-StrataMoE (este repo) | 34,66B totales / 3B activos | 262K | 16,73 tok/s prefill, 5,48-7,45 tok/s decode en Ryzen 5 7530U con 8 GB RAM | Apache-2.0 (pesos) / MIT (runtime) | Hugging Face + github.com/asystemoffields/stratamoe |

No se dispone de datos comparativos frente a otros modelos MoE de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos, riesgos de alucinacion ni evaluaciones de seguridad del modelo base.
- El formato estrangula la portabilidad: el `.spine.gguf` no puede cargarse con `llama.cpp` estandar, lo que obliga a compilar el `llama.cpp` parcheado de StrataMoE (requiere Linux x86_64 con AVX2).
- El rendimiento declarado (5,48-7,45 tok/s) procede de una unica configuracion medida por el autor (Ryzen 5 7530U, NVMe Gen3, 8 GB LPDDR4X) y puede variar segun CPU, memoria y almacenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha; no existe validacion externa de los resultados publicados.
- Los modos `adaptive` y `bitaudit` no son bit-exactos al 100% frente al Q4_K_M original; solo el modo `exact` garantiza esa reconstruccion y reduce el rendimiento.
- La licencia Apache-2.0 permite uso comercial de los pesos, pero el runtime StrataMoE (MIT) tambien aplica clausulas de atribucion; hay que conservar ambos avisos.
- Los idiomas soportados se limitan a ingles y chino; no se declara cobertura en castellano.
- La documentacion no indica soporte de tool calling, agentes, vision ni audio, por lo que no deben asumirse esas capacidades sin validacion previa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Asystemoffields/Qwen3.6-35B-A3B-StrataMoE
- Runtime y codigo fuente: https://github.com/asystemoffields/stratamoe
- Pesos GGUF de origen: https://huggingface.co/lmstudio-community/Qwen3.6-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
