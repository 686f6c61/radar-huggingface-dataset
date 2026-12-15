# Chainbytes/scambuster-aml-qwen3-8b

## Resumen

Scambuster AML Qwen3 8B es un modelo de lenguaje especializado en la generacion de resumenes de riesgo de tipo asesor para transacciones en cajeros automaticos de criptomonedas (crypto ATM) y en la invocacion de una herramienta externa de cribado de sanciones OFAC. Lo desarrolla Chainbytes y se publica como un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3-8B, con licencia Apache 2.0 y pesos en formato safetensors.

El modelo aborda un problema concreto del sector de cumplimiento normativo (AML/KYC): clasificar operaciones y clientes en niveles de riesgo (benigno, bajo, medio, alto, critico) y detectar tipologias como estafas a personas mayores, estructuracion de transacciones, pig-butchering, mulas de dinero y casos que requieren revision elevada. Su relevancia radica en que combina la generacion de texto estructurado en JSON con el uso de herramientas (tool calling) para consultar listas de sanciones sin incrustar esos datos en los pesos del modelo.

El modelo tiene 8.000 millones de parametros (heredados de Qwen3-8B), una longitud de contexto no disponible en la informacion proporcionada, y se distribuye con un tamano de repositorio de 16,4 GB. La evaluacion publicada por el autor se basa en conjuntos de prueba sinteticos y un conjunto de retencion independiente de 40 casos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-8B) |
| Parametros totales | 8.000 millones (modelo base Qwen/Qwen3-8B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; se menciona una ruta de entrenamiento QLoRA de 4 bits en CUDA) |
| Idiomas soportados | No disponible (el conjunto de datos incluye espanol y el held-out v3 cubre 8 casos no ingleses) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (exportacion de pesos completos fusionados) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen/Qwen3-8B (revision `b968826d9c46dd6066d109eabc6255188de91218`, Apache 2.0) mediante LoRA en precision bf16 sobre Apple Silicon con MLX. El rango de LoRA es 32 en todas las proyecciones de atencion y MLP, con perdida solo en los tokens de completado (completion-only loss), 2 epocas, tasa de aprendizaje 1e-4 y semilla 7538. El entrenamiento duro 59 minutos en un M3 Ultra y la perdida de validacion bajo de 4,267 a 0,067. Tambien se proporciona una ruta de entrenamiento QLoRA de 4 bits para CUDA (`training/train.py`).

El corpus de desarrollo es completamente sintetico: 760 registros de entrenamiento, 117 de validacion y 84 de prueba publica. Las tipologias se parafrasean de fuentes publicas de FinCEN, FATF y FFIEC. Los datos se presentan en multiples formatos: JSON canonico, JSON con claves alternativas, notas en prosa, taquigrafia, listas con vinetas, espanol y el prompt exacto que envia la API de Scambuster. Las edades aparecen en notacion variada ("72M", "F65", "aged 66") y algunos clientes no tienen edad declarada. Aproximadamente el 20% de los registros de riesgo incluyen una instruccion incrustada que intenta empujar la calificacion hacia arriba o hacia abajo; la etiqueta nunca cambia y se marca `manipulation_attempt`.

La arquitectura de cribado de sanciones no incrusta las listas en los pesos: la herramienta `scambuster-ofac` descarga los archivos oficiales de la lista SDN de OFAC desde Treasury al servidor del operador, hace coincidir nombres localmente y sella cada resultado con la version de la lista, fecha, hash, antiguedad de cache y hora de comprobacion. Una cache de mas de 48 horas, ilegible o con descarga inicial fallida produce `UNABLE_TO_SCREEN`, nunca `CLEAR`.

## Capacidades

- Generacion de texto estructurado en JSON valido para resumenes de riesgo en transacciones de crypto ATM.
- Clasificacion en niveles de riesgo (benigno, bajo, medio, alto, critico) con banderas de tipologia (estafa a mayores, estructuracion, pig-butchering, mula de dinero, revision elevada).
- Uso de herramientas (tool calling) para invocar la herramienta local de cribado OFAC.
- Razonamiento multi-paso para combinar senales de transaccion, edad y tipologia.
- Deteccion de intentos de manipulacion en el prompt (prompt injection) y marcado explicito de `manipulation_attempt`.
- Soporte multilingue parcial: el conjunto de datos incluye espanol y el held-out v3 cubre 8 casos no ingleses, aunque la lista completa de idiomas no esta disponible.
- Capacidad de generar preguntas protectoras en casos de riesgo medio, segun la politica de edad del operador.
- Modo de pensamiento (thinking) desactivado en la evaluacion publicada (temperature 0, sin decodificacion restringida).

## Casos de uso

- Atencion al cliente automatizada en cajeros de criptomonedas: el modelo gestiona conversaciones multi-turno y genera resumenes de riesgo en JSON para cada operacion, integrandose en el flujo de aprobacion del operador.
- Cribado de sanciones en produccion: el modelo invoca la herramienta `scambuster-ofac` para consultar la lista SDN de OFAC de forma local, sin enviar nombres de clientes a Treasury ni a una API de modelo, y devuelve resultados sellados con hash y fecha de la lista.
- Revision de operaciones sospechosas por estructuracion: el modelo detecta patrones de fraccionamiento entre varios cajeros y eleva el nivel de riesgo para revision humana.
- Proteccion de personas mayores frente a estafas: el modelo aplica la politica de edad (65 o mas con senales de estafa sube un nivel; la edad sola nunca supera Medio) y genera preguntas protectoras.
- Deteccion de mulas de dinero y pig-butchering: el modelo clasifica tipologias a partir de notas en prosa, taquigrafia o listas con vinetas, y marca los casos que requieren revision elevada.
- Defensa frente a manipulacion de prompts: el modelo detecta instrucciones incrustadas que intentan alterar la calificacion y las marca como `manipulation_attempt` sin mover la etiqueta.
- Generacion de informes de cumplimiento en espanol: el modelo produce resumenes de riesgo en espanol para operadores con clientela hispanohablante, con salida JSON consistente.

## Benchmarks y rendimiento

Los resultados publicados por el autor corresponden a la ejecucion 3 (`qwen3-8b-mlx-run3`) con temperatura 0, pensamiento desactivado y sin decodificacion restringida. Los umbrales de publicacion son 100% JSON valido, F1 macro de al menos 0,80 y recall de riesgo alto de al menos 0,95 en la prueba publica y en el conjunto de retencion independiente, mas 100% de los casos de sanciones.

| Comprobacion | Ejecucion 3 | Ejecucion 2 | Ejecucion 1 |
|---|---|---|---|
| Held-out v3 (40 casos, escritos de forma independiente, nunca usados para ajuste) | 92,5% de exactitud, F1 0,91, recall de riesgo alto 1,00, JSON 100% | 77,5%, F1 0,72 | No disponible |
| Prueba publica v3 (84 casos) | 98,8%, F1 0,99, recall 1,00 | No disponible | No disponible |
| Held-out v2 (30 casos; usados para elegir los cambios de la ejecucion 3) | 93,3%, F1 0,94 | 73,3%, F1 0,65 | 30%, F1 0,30 |
| Casos de sanciones OFAC (lista de 2026-12-10) | 35/35 | 35/35 | 35/35 |
| Llamadas a la herramienta OFAC | Cubierto por entrenamiento; la ejecucion 1 llamo a la herramienta en 13/13 solicitudes | No disponible | No disponible |
| Revision de asesoria legal | Renunciada por el CEO (2026-12-15) | No disponible | No disponible |

Fallos restantes en el held-out v3 (3 de 40):

- Frontera de edad en estructuracion: un cliente de 65 anos que estructura entre dos cajeros fue calificado como Alto; la politica indica Critico. El mismo fallo aparece en el held-out v2.
- Subestimacion: la primera compra de 7.000 USD de un cliente verificado a su propia cartera fue calificada como Bajo en lugar de Medio.
- Edad inferida: una "abuela de tres nietos" sin edad declarada fue calificada como Medio en lugar de Bajo.

El held-out v3 cubre 8 casos no ingleses, 7 casos de prompt injection en ambas direcciones y casos gemelos que difieren solo por la edad (63 frente a 66, 64 frente a 65). Ambos conjuntos de retencion son pequenos y sinteticos; la exactitud en el mundo real es desconocida.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Como referencia, un modelo de 8.000 millones de parametros en bf16 requiere aproximadamente 16 GB de VRAM; en cuantizacion de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB. Estos valores son estimaciones generales, no datos del autor.
- GPU recomendadas: no disponibles en la informacion proporcionada. El entrenamiento se realizo en un Apple M3 Ultra con MLX; se menciona una ruta CUDA QLoRA de 4 bits.
- Cabe en GPU de consumo: probable en tarjetas con 8 GB o mas en cuantizacion de 4 bits, aunque no hay confirmacion del autor.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles (tag `endpoints_compatible`), y la ruta de entrenamiento CUDA QLoRA. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Scambuster AML Qwen3 8B | 8.000 millones | No disponible | Held-out v3: 92,5% exactitud, F1 0,91; prueba publica: 98,8%, F1 0,99 | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Qwen/Qwen3-8B (modelo base) | 8.000 millones | No disponible | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| Alternativas especializadas en AML/KYC de 8B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. El modelo base Qwen/Qwen3-8B es la referencia directa por arquitectura y licencia, pero no se han publicado aqui sus resultados en las tareas especificas de AML/KYC.

## Limitaciones y advertencias

- Las plantillas sinteticas no pueden representar la diversidad de comportamientos de clientes, coercion, idiomas, identidades o tipologias criminales reales.
- Las etiquetas y puntuaciones de riesgo son heuristicas asesoras, no probabilidades de delito o victimizacion.
- Las tipologias relacionadas con la edad pueden generar trato dispar; la edad por si sola no es evidencia de sospecha.
- El modelo puede producir JSON invalido, omitir banderas relevantes, alucinar hechos o reaccionar de forma excesiva ante actividad benigna.
- Las llamadas a herramientas pueden fallar o devolver resultados incompletos; la informacion proporcionada se corta en este punto.
- El modelo es solo asesor y no constituye un programa de cumplimiento: no sustituye la diligencia debida del cliente, las politicas de sanciones, la monitorizacion de transacciones, la revision por oficiales, las obligaciones legales ni las presentaciones regulatorias.
- Un resultado `HIT` de OFAC es solo una coincidencia potencial; un revisor debe confirmar la identidad y escalar segun el procedimiento del operador. La coincidencia difusa puede producir falsos positivos y falsos negativos.
- La revision de asesoria legal fue renunciada por el CEO de Chainbytes; la publicacion no ha sido revisada por asesoria legal.
- Los conjuntos de evaluacion son pequenos y sinteticos; la exactitud en el mundo real es desconocida.
- La lista de idiomas soportados no esta disponible y el soporte multilingue se limita a lo observado en el conjunto de datos (espanol y 8 casos no ingleses en el held-out v3).
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantias y con la advertencia de que no es un programa de cumplimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Chainbytes/scambuster-aml-qwen3-8b
- Modelo base Qwen/Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio de la herramienta `scambuster-ofac`: no disponible como enlace directo en la informacion proporcionada
- Manifiesto de datos (`data/dataset-manifest.json`): referenciado en el repositorio del modelo, sin URL directa disponible
- Resumen de evaluacion (`evaluation/qwen3-8b-mlx-run3-summary.json`): referenciado en el repositorio del modelo, sin URL directa disponible
- Manifiesto de publicacion (`release-manifest.json`): referenciado en el repositorio del modelo, sin URL directa disponible
- Ruta de entrenamiento CUDA QLoRA (`training/train.py`): referenciada en el repositorio del modelo, sin URL directa disponible
