# anoane/DeepSeek-V4.1-Flash-1214-fitq-k3-3.0bpw

## Resumen

Repositorio de cuantizacion del modelo DeepSeek-V4.1-Flash-1214 (revision `8108c1f4`), publicado por el usuario anoane el 15 de diciembre de 2026. No contiene un modelo completo, sino unicamente los expertos enrutados de las 40 capas MoE del modelo base, reencodados en codigos FITQ 1.0 a 3.0 bits por peso (t3 tanto en gate/up como en down) mediante el encoder incluido en la herramienta Anemone del propio autor. El resto de tensores del modelo no se reencodea: los expertos enrutados de las capas MTP conservan el formato MXFP4 original de DeepSeek y todos los tensores no-expertos son los oficiales.

El repositorio incluye ademas el mapa de servicio (`fitq.exl3map` con su descriptor) y una receta de instalacion (`anemone-tp4-fitq-k3-1214-v0.0.14-beta.zip`) que construye Anemone v0.0.14-beta, descarga los pesos originales en formato `.anemone` y levanta un servicio systemd con endpoint compatible con OpenAI. Su relevancia es experimental y de nicho: permite servir un modelo MoE de gran tamano con expertos comprimidos a 3.0 bpw sobre cuatro GPU CMP 170HX, un reparto TP4 declarado explicitamente como I+D, opt-in y con perdida.

El repo ocupa 205.2 GB y no registra descargas ni likes en el momento de la consulta. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas MoE con expertos enrutados; capas MTP con expertos MXFP4) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (segun la configuracion de cliente incluida en la receta) |
| Tipos de cuantizacion | FITQ 1.0, t3 (gate/up y down) a 3.0 bits por peso en los expertos enrutados; MXFP4 en los expertos de las capas MTP; tensores no-expertos sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (40 ficheros de capa, indice, `quantization_config.json`) mas `fitq.exl3map` y descriptor; pesos base en formato `.anemone` |
| Tamano del repositorio | 205.2 GB |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 (revision 8108c1f4) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de DeepSeek con 40 capas de expertos enrutados y capas MTP (multi-token prediction) que mantienen sus expertos en MXFP4. Este repositorio no entrena nada: reencodea los expertos enrutados de esas 40 capas a codigos FITQ 1.0 con cuantizacion t3 uniforme (3.0 bits por peso) en las proyecciones gate/up y down. El encoder es el incluido en el arbol de Anemone, la herramienta de servicio del autor.

La innovacion tecnica destacable es el esquema de servicio: el mapa `fitq.exl3map` se sirve sobre los pesos originales en formato `.anemone` con un reparto tensor-parallel de cuatro vias sobre GPU (`--placement=tp4_fitq`), pensado para cuatro tarjetas CMP 170HX. El autor describe este reparto como I+D, opt-in y con perdida, y aclara que el servido TP4_FITQ es solo texto (no sirve imagenes; para vision hay que usar el formato PP5). Existe un mapa hibrido alternativo (`anoane/DeepSeek-V4.1-Flash-1214-fitq-hybrid-3.0bpw`) con anchos mixtos de la version v3 y seis capas dejadas en su formato original. No hay datos en la informacion disponible sobre volumen de tokens de entrenamiento, composicion del dataset ni metodos de alineacion del modelo base.

## Capacidades

- Generacion de texto mediante endpoint compatible con OpenAI en `http://127.0.0.1:8321/v1`, con alias de modelo `DeepSeek-V4.1-Flash-1214`.
- Contexto declarado de 1.048.576 tokens en las configuraciones de cliente incluidas (pi.dev y DeepSeek harness).
- Servicio con concurrencia configurable (`--concurrency=balanced`) y ajuste de esfuerzo de razonamiento (`--reasoning_effort`).
- Autenticacion por API key en fichero (un usuario por linea, modo 600) con utilidad `anemone keygen`; el endpoint `/health` no requiere clave.
- Autotune en dos etapas (carga de modelo y lecturas de filas de Engram) con perfiles de almacenamiento mediante `--qualify`.
- Solo texto en el reparto TP4_FITQ: no hay soporte de vision.
- No hay informacion disponible sobre tool calling, uso de agentes, capacidades multilingues ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Servicio local de generacion de texto en un nodo de cuatro CMP 170HX: la receta `40_install.sh` instala una unidad systemd que arranca al boot y expone un endpoint compatible con OpenAI en loopback, con lo que cualquier cliente compatible (pi.dev, dsh) puede consumir el modelo sin adaptar integraciones.
- Experimentacion con contexto extremo: la configuracion de cliente incluida trabaja con 1.048.576 tokens, util para probar tareas de resumen o recuperacion sobre documentos muy largos en un entorno de investigacion controlado.
- Evaluacion de esquemas de cuantizacion MoE a 3.0 bpw: el repositorio acompana el mapa y la receta, lo que permite reproducir y medir el impacto de FITQ t3 frente a los expertos MXFP4 originales.
- Comparativa de repartos tensor-parallel en I+D: el reparto TP4_FITQ sobre cuatro tarjetas sm_80 (con `--card_order` en A100 y otras) frente al formato PP5 (que si sirve vision) permite medir compensaciones de memoria, perdida de calidad y capacidades.
- Despliegue air-gapped o en nodos sin conectividad: todos los ficheros (pesos `.anemone` en tres partes, tokenizer, mapa FITQ y receta) se descargan una vez y los scripts son idempotentes, lo que facilita la instalacion reproducible fuera de linea.
- Prototipado de un endpoint de chat con autenticacion multi-usuario: el fichero de claves con modo 600 y `anemone keygen` cubren un acceso compartido basico sin infraestructura adicional.
- Analisis de rendimiento de almacenamiento: las etapas de autotune reubican la carga del modelo y las lecturas de tablas de n-gramos (195.32 GiB de tablas Engram que no caben en RAM) mediante ficheros de prompt reales, utiles para perfilar I/O antes de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una seccion de calidad con una fila golden medida, pero el texto proporcionado queda truncado ("Anemone v0.0.14-beta captured this map a...") y no incluye cifras.

## Requisitos de hardware

- El reparto TP4_FITQ toma exactamente cuatro tarjetas CMP 170HX por defecto; en otras tarjetas sm_80 (A100 y similares) es necesario pasar `--card_order` con las cuatro GPU en orden PCI (lo imprime `scripts/00_check_host.sh`).
- Los pesos manera original pueden almacenarse en un unico directorio de datos (`DATA=/opt/anemone/data_1214`) que contiene `original.anemone`, `tokenizer.bin` y la carpeta del mapa; el repo del mapa ocupa 205.2 GB.
- Las tablas de n-gramos de Engram suman 195.32 GiB; si la RAM del host no las aloja completas (`engram step io` de arranque por debajo del 100 % en RAM) hay que ejecutar la etapa de autotune de Engram.
- No esta disponible la VRAM exacta por tarjeta ni el tamano de los pesos `.anemone`; el autor indica que no se debe inferir tamano de pesos ni VRAM a partir del recuento de parametros sin verificar.
- Opciones de despliegue: Anemone v0.0.14-beta como servidor standalone o como unidad systemd `anemone-tp4-fitq-1214`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles (el arranque muestra tiempos de carga y sesiones concurrentes en `journalctl -u anemone-tp4-fitq-1214 -b`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (anoane/DeepSeek-V4.1-Flash-1214-fitq-k3-3.0bpw) | no disponible | 1.048.576 tokens | FITQ 1.0 t3 (3.0 bpw) en expertos MoE | MIT | HF, 205.2 GB, 0 descargas |
| anoane/DeepSeek-V4.1-Flash-1214-fitq-hybrid-3.0bpw | no disponible | no disponible | Mapa hibrido 3.0 bpw con anchos mixtos v3 y seis capas originales | no disponible | HF (repo del mismo autor) |
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | MXFP4 original en expertos MTP | no disponible | `deepseek-ai/DeepSeek-V4.1-Flash-1214`, revision 8108c1f4 |
| anoane/DeepSeek-V4.1-Flash-1214-anemone-pp5 | no disponible | no disponible | Pesos originales en formato `.anemone` (tres partes) | no disponible | HF (repo del mismo autor); soporta vision |

No hay datos de rendimiento comparado entre estas variantes en la informacion disponible.

## Limitaciones y advertencias

- El repositorio no contiene un modelo autonomo: solo los expertos enrutados de 40 capas. Sin el paquete `original.anemone` y `tokenizer.bin` del repo PP5, el mapa no se puede servir.
- El reparto TP4_FITQ es I+D, opt-in y con perdida segun el autor; la calidad resultante no esta cuantificada en la informacion disponible.
- El servido TP4_FITQ es solo texto: no atiende imagenes (hay que usar PP5 para vision).
- Las claves demo incluidas en la receta (`demo-pi`, `demo-dsh`, `demo-alice`, `demo-bob`) son publicas para cualquiera que tenga el zip; el propio autor indica que hay que reemplazarlas antes de exponer el endpoint fuera de loopback.
- El fichero de claves debe tener modo 600; el script `40_install.sh` lo gestiona, pero las modificaciones manuales pueden romper esa garantia.
- Riesgo de alucinacion y sesgos: no hay informacion disponible especifica de esta cuantizacion; aplican las limitaciones del modelo base, no documentadas aqui.
- Compatibilidad de hardware restringida: cuatro CMP 170HX por defecto, o sm_80 con `--card_order`; no hay soporte documentado en otras arquitecturas ni con backends distintos de Anemone.
- La receta es una version beta (v0.0.14-beta) publicada con un minimo de dias de antiguedad (repositorio creado el 2026-12-15), sin descargas registradas; no hay evidencia de validacion independiente.
- Los idiomas soportados no estan documentados en el repo.

## Enlaces

- Repositorio HF: https://huggingface.co/anoane/DeepSeek-V4.1-Flash-1214-fitq-k3-3.0bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214 (revision https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/8108c1f477ea07125394e8be834696f6f9b13cfe)
- Mapa hibrido alternativo: https://huggingface.co/anoane/DeepSeek-V4.1-Flash-1214-fitq-hybrid-3.0bpw
- Paquete `.anemone` y tokenizer (PP5): https://huggingface.co/anoane/DeepSeek-V4.1-Flash-1214-anemone-pp5
- Herramienta Anemone: https://github.com/anoane/anemone
