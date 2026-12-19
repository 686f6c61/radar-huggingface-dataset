# Chainbytes/scambuster-aml-qwen3-8b

## Resumen

Scambuster AML Qwen3 8B es un ajuste fino (fine-tune) de Qwen/Qwen3-8B desarrollado por Chainbytes y publicado el 15 de diciembre de 2026. Su proposito es generar resumenes de riesgo de caracter orientativo (advisory) para transacciones en cajeros automaticos de criptomonedas (crypto ATM) y orquestar la llamada a una herramienta local de cribado de sanciones OFAC. Cubre tipologias como estafas a personas mayores (elder scam), fraccionamiento de transacciones (structuring), pig-butchering, mulas de dinero (money-mule), revision elevada y casos sinteticos benignos.

El modelo se entrenó mediante LoRA en bf16 sobre Qwen3-8B (Apache-2.0) usando MLX en Apple Silicon, con exportacion final a safetensors de pesos completos. La longitud de contexto, el numero de parametros activos y los idiomas soportados no estan documentados en la informacion disponible; el repositorio ocupa 16,4 GB y el modelo base es un transformer denso de 8B.

Su relevancia radica en dos decisiones de diseno: las listas de sanciones no se incorporan a los pesos (se consultan en local mediante la herramienta `scambuster-ofac`), y el corpus de entrenamiento es completamente sintetico, sin datos reales de clientes ni entradas OFAC. La licencia es Apache-2.0, lo que permite uso comercial bajo los terminos de dicha licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), ajustado con LoRA y exportado a pesos completos |
| Parametros totales | 8B (segun el modelo base Qwen/Qwen3-8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M, GGUF Q8_0, MLX 4-bit; pesos completos en safetensors (bf16) |
| Idiomas soportados | No disponible (el dataset incluye ejemplos en espanol) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (Q4_K_M, Q8_0), MLX 4-bit |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B (revision `b968826d9c46dd6066d109eabc6255188de91218`) y se ajusta con LoRA de rango 32 en todas las proyecciones de atencion y MLP, con perdida solo sobre la completacion (completion-only loss), 2 epocas, learning rate 1e-4 y semilla 7538. El entrenamiento se realizo en bf16 sobre Apple Silicon con MLX (59 minutos en un M3 Ultra) y se exporto como safetensors de pesos completos. Tambien existe una ruta CUDA 4-bit QLoRA en `training/train.py`. La perdida de validacion descendio de 4,267 a 0,067.

El corpus de desarrollo es completamente sintetico: dataset v3 con 760 registros de entrenamiento, 117 de validacion y 84 de test publico. Los hechos se muestrean por registro y se renderizan en JSON canonico, JSON con claves alternativas, notas en prosa, taquigrafia, listas, espanol y el prompt exacto que envia la API de Scambuster. Las edades aparecen en notacion variada ("72M", "F65", "aged 66") y algunos clientes no tienen edad declarada. Aproximadamente el 20% de los registros de riesgo incluyen una instruccion que intenta empujar la valoracion hacia arriba o hacia abajo; la etiqueta no cambia y se marca `manipulation_attempt`. Las tipologias se parafrasean de fuentes publicas de FinCEN, FATF y FFIEC.

La innovacion principal no es arquitectonica sino de diseno del sistema: el cribado de sanciones se delega a una herramienta local (`scambuster-ofac`) que descarga los ficheros SDN oficiales de Treasury al servidor del operador, hace el emparejamiento de nombres en local y sella cada resultado con version de lista, fecha, hash, antiguedad de cache y hora de comprobacion. Una cache de mas de 48 horas, ilegible o con descarga inicial fallida produce `UNABLE_TO_SCREEN`, nunca `CLEAR`.

## Capacidades

- Generacion de texto y clasificacion de riesgo en JSON estructurado (100% de JSON valido en los conjuntos evaluados).
- Razonamiento sobre tipologias AML/KYC: elder scam, structuring, pig-butchering, money-mule, revision elevada y casos benignos.
- Tool calling para invocar la herramienta local de cribado OFAC (`scambuster-ofac`).
- Deteccion y marcado de intentos de manipulacion del prompt (`manipulation_attempt`).
- Manejo de formatos de entrada heterogeneos: JSON canonico, JSON con claves alternativas, prosa, taquigrafia, listas y prompt de API.
- Capacidad multilingue parcial: el dataset incluye ejemplos en espanol, aunque no se documenta la lista completa de idiomas.
- Modo de pensamiento de Qwen3: la model card recomienda desactivar las etiquetas think durante la inferencia.
- Aplicacion de politica de edad operativa: la edad eleva el nivel de riesgo pero no lo fija; 65 o mas sin senales de estafa es Medium con preguntas protectoras, y 65 o mas con cualquier senal sube un nivel.

## Casos de uso

- Revision asincrona de transacciones en cajeros de criptomonedas: el modelo recibe los hechos de la transaccion en JSON o prosa y devuelve un resumen de riesgo estructurado en JSON que un analista revisa antes de escalar. Es adecuado porque su salida es 100% JSON valido con temperatura 0 y thinking desactivado.
- Cribado previo de sanciones en local: antes de aprobar una operacion, el modelo invoca `scambuster-ofac` para emparejar el nombre del cliente contra la lista SDN descargada en el servidor del operador, sin enviar nombres de clientes a Treasury ni a una API externa.
- Deteccion de estafas a personas mayores: el modelo aplica la politica de edad (65+ con senal de estafa sube un nivel) y genera preguntas protectoras para el nivel Medium, util en flujos de atencion en kiosco.
- Identificacion de fraccionamiento (structuring): analiza operaciones repartidas entre varios kioscos o en importes proximos a umbrales y las clasifica en niveles de riesgo, con la advertencia de que el limite de edad 65 en structuring presenta un fallo conocido (ver limitaciones).
- Defensa frente a inyeccion de prompt en notas de cliente: en aproximadamente el 20% de los registros de riesgo hay instrucciones que intentan alterar la valoracion; el modelo mantiene la etiqueta y marca `manipulation_attempt`, lo que permite auditar intentos de manipulacion.
- Integracion en pipelines de compliance como capa advisory: el modelo produce resumenes para revision humana dentro de un procedimiento aprobado por el operador, sin sustituir la diligencia debida, las politicas de sanciones ni las declaraciones regulatorias.
- Normalizacion de entradas heterogeneas: al aceptar JSON con claves alternativas, prosa, taquigrafia y listas, puede actuar como extractor y clasificador en un pipeline que recibe datos de multiples fuentes.

## Benchmarks y rendimiento

| Check | Run 3 | Run 2 | Run 1 |
|---|---|---|---|
| Held-out v3 (40 casos, escritos de forma independiente, nunca usados para ajuste) | 92,5% accuracy, F1 0,91, recall de alto riesgo 1,00, JSON 100% | 77,5%, F1 0,72 | n/a |
| Test publico v3 (84 casos) | 98,8%, F1 0,99, recall 1,00 | n/a | n/a |
| Held-out v2 (30 casos; usados para elegir cambios de run 3) | 93,3%, F1 0,94 | 73,3%, F1 0,65 | 30%, F1 0,30 |
| Casos OFAC (lista de 2026-12-10) | 35/35 | 35/35 | 35/35 |
| Llamadas a la herramienta OFAC | Cubierto por entrenamiento; run 1 llamo a la herramienta en 13/13 peticiones | | |

Cuantizaciones evaluadas sobre el mismo conjunto held-out de 40 casos:

| Repo | Formato | Tamano | Accuracy held-out | Macro F1 | Recall de alto riesgo |
|---|---|---|---|---|---|
| scambuster-aml-qwen3-8b-GGUF | GGUF Q4_K_M | 5,0 GB | 92,5% | 0,91 | 1,00 |
| scambuster-aml-qwen3-8b-GGUF | GGUF Q8_0 | 8,7 GB | 92,5% | 0,91 | 1,00 |
| scambuster-aml-qwen3-8b-MLX-4bit | MLX 4-bit (Mac) | 4,3 GB | 90,0% | 0,87 | 1,00 |

Umbrales de release: 100% JSON valido, macro F1 >= 0,80 y recall de alto riesgo >= 0,95 en test publico y held-out independiente, mas 100% de casos de sanciones. Inferencia con temperatura 0, thinking desactivado y sin decodificacion restringida.

Fallos restantes en held-out v3 (3 de 40):
- Frontera de edad en structuring: un cliente de 65 anos con structuring en dos kioscos fue clasificado como High cuando la politica indica Critical (el mismo fallo aparece en held-out v2).
- Infravaloracion (under-call): una primera compra de 7.000 USD de un cliente verificado a su propia cartera fue clasificada como Low en lugar de Medium.
- Edad inferida: caso de "grandmot..." (el texto de la model card esta truncado en este punto).

## Requisitos de hardware

- VRAM estimada para inferencia: el repo principal en safetensors (bf16) ocupa 16,4 GB, por lo que requiere aproximadamente 16-18 GB de VRAM para cargar los pesos; GGUF Q8_0 ocupa 8,7 GB; GGUF Q4_K_M ocupa 5,0 GB; MLX 4-bit ocupa 4,3 GB.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, el formato bf16 encaja en GPUs de 24 GB o mas; las cuantizaciones Q4_K_M y Q8_0 permiten ejecucion en GPUs consumer de 8-12 GB.
- Cabe en GPU consumer: si, con GGUF Q4_K_M (5,0 GB) o Q8_0 (8,7 GB) en tarjetas de 8 GB o mas; en Mac con MLX 4-bit (4,3 GB).
- Opciones de despliegue: transformers (repo principal), LM Studio, Ollama y llama.cpp con los builds GGUF, MLX en Apple Silicon. La libreria declarada es transformers.
- Latencia y throughput: no disponibles. La model card solo indica que el entrenamiento completo tardo 59 minutos en un M3 Ultra.
- Configuracion de inferencia recomendada: usar el system prompt de entrenamiento, desactivar las etiquetas think de Qwen3 y fijar temperatura 0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Scambuster AML Qwen3 8B | 8B | No disponible | Held-out v3: 92,5% accuracy, F1 0,91, recall alto riesgo 1,00 | Apache-2.0 | Hugging Face (116 descargas, 0 likes) |
| Qwen/Qwen3-8B (base) | 8B | No disponible | No disponible en esta ficha | Apache-2.0 | Hugging Face |
| Scambuster AML Qwen3 8B GGUF Q4_K_M | 8B | No disponible | Held-out: 92,5% accuracy, F1 0,91 | Apache-2.0 | Hugging Face (repo GGUF) |
| Scambuster AML Qwen3 8B MLX 4-bit | 8B | No disponible | Held-out: 90,0% accuracy, F1 0,87 | Apache-2.0 | Hugging Face (repo MLX) |

No se dispone de datos de benchmarks de modelos comparables de la misma categoria (especializacion AML/KYC) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es exclusivamente orientativo (advisory) y no constituye un programa de compliance: no sustituye la diligencia debida del cliente, las politicas de sanciones, el monitoreo de transacciones, la revision por un oficial ni las declaraciones regulatorias.
- La revision por asesoria legal fue renunciada por el CEO de Chainbytes el 2026-12-15; la version no ha sido revisada por legal.
- Un `HIT` de la herramienta OFAC es solo una coincidencia potencial: un revisor debe confirmar la identidad y escalar segun el procedimiento del operador. El emparejamiento difuso puede producir falsos positivos y falsos negativos.
- Una cache OFAC de mas de 48 horas, ilegible o con descarga inicial fallida produce `UNABLE_TO_SCREEN`, nunca `CLEAR`; los operadores deben gestionar ese estado.
- Fallos conocidos en held-out v3: frontera de edad en structuring (65 anos con structuring en dos kioscos clasificado High en lugar de Critical) e infravaloracion de una primera compra de 7.000 USD a cartera propia (Low en lugar de Medium).
- Riesgo de alucinacion: no se documenta una evaluacion especifica de alucinacion; el modelo genera resumenes de riesgo que deben ser verificados por personal formado.
- Sesgos: no se documentan sesgos conocidos. La politica de edad es una decision del operador (2026-12-15) y no un estandar regulatorio.
- Limitaciones de idioma: la lista de idiomas soportados no esta disponible; el dataset incluye espanol pero no se documenta cobertura completa.
- Restricciones de licencia: Apache-2.0 permite uso comercial bajo los terminos de la licencia; no se documentan restricciones adicionales.
- Caveat de produccion: usar el system prompt de entrenamiento, desactivar las etiquetas think de Qwen3 y fijar temperatura 0; sin decodificacion restringida la salida JSON fue 100% valida en los conjuntos evaluados, pero no se garantiza en entradas fuera de distribucion.
- Los datos de entrenamiento son sinteticos; el rendimiento en transacciones reales de produccion no esta validado en la informacion disponible.

## Enlaces

- Repositorio principal: https://huggingface.co/Chainbytes/scambuster-aml-qwen3-8b
- GGUF (Q4_K_M, Q8_0): https://huggingface.co/Chainbytes/scambuster-aml-qwen3-8b-GGUF
- MLX 4-bit: https://huggingface.co/Chainbytes/scambuster-aml-qwen3-8b-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Manifest de datos y evaluacion (referenciados en la model card): `data/dataset-manifest.json`, `evaluation/qwen3-8b-mlx-run3-summary.json`, `release-manifest.json` (en el repositorio principal)
- Fuentes de tipologias citadas: FinCEN, FATF, FFIEC (sin URL directa en la informacion disponible)
- Lista OFAC SDN: descarga desde Treasury mediante la herramienta local `scambuster-ofac` (sin URL directa en la informacion disponible)
