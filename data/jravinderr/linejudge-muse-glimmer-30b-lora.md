# jravinderr/linejudge-muse-glimmer-30b-lora

## Resumen

Line Judge Muse Glimmer 30B LoRA es un adaptador LoRA de tipo image-text-to-text desarrollado por el usuario jravinderr para la competicion White Circle Halo. Se entrena sobre el modelo multimodal Muse Glimmer 30B de Meta (licencia Apache 2.0) y su tarea es concreta: emitir juicios de linea calibrados ("IN", "OUT" o "REVIEW") a partir de imagenes sinteticas de un unico fotograma en las que una pelota bota en una pista de tenis. La salida es un objeto JSON con los campos `call`, `margin_cm` y `reason`.

El adaptador se entreno mediante SFT (supervised fine-tuning) sobre 3.000 muestras sinteticas deterministas de botes en pista, generadas por el propio autor, sin material real de video. El repositorio ocupa 0,8 GB, lo que es coherente con un adaptador LoRA sobre un modelo base de 30.000 millones de parametros: solo se distribuyen los pesos del adaptador, no el modelo completo. La relevancia actual es acotada: se trata de una pieza de investigacion dentro de una competicion, con un caso de uso muy especifico y sin validacion sobre datos reales.

La evaluacion publicada por el autor es una unica ejecucion en una B200 sobre 300 fotogramas retenidos y 300 fotogramas de un split de cambio (shift), con semilla 42 y decodificacion greedy. El adaptador obtuvo una recompensa combinada del verificador de +0,8340 frente a +0,0974 del modelo base en las mismas condiciones, lo que indica una mejora clara en la tarea, aunque persisten errores: siete pelotas OUT fueron clasificadas como IN en el split de cambio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre un transformer multimodal (image-text-to-text); arquitectura interna del modelo base no disponible |
| Parametros totales | No disponible para el adaptador; modelo base de 30B (30.000 millones) segun su nombre |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA aplicado sobre el modelo base Muse Glimmer 30B de Meta, en la revision `1297fd7dfeac4598948a5d15886968435c81c2b7`. Segun la model card, el entrenamiento ajusto la "torre de lenguaje" (language tower) del modelo multimodal, es decir, la parte encargada de generar la respuesta textual a partir de las representaciones visuales. No se especifican rangos, modulos objetivo ni hiperparametros del LoRA.

El dataset de entrenamiento consiste en 3.000 muestras sinteticas deterministas de botes en pista de un unico fotograma, generadas por codigo del propio autor. No se empleo material real de video ni imagenes de partidos reales. El objetivo de entrenamiento es SFT supervisado: el modelo aprende a producir un JSON con la decision (`IN`, `OUT` o `REVIEW`), un margen en centimetros y una justificacion de una frase. El codigo de generacion de datos, el verificador y el comando de evaluacion estan en `projects/linejudge/` del repositorio de la competicion. No se documentan tecnicas adicionales como RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Juicio de linea sobre imagenes sinteticas de un unico fotograma: clasifica el bote como `IN`, `OUT` o `REVIEW`.
- Estimacion de margen en centimetros (`margin_cm`) respecto a la linea.
- Generacion de una justificacion breve (`reason`) de una sola frase por decision.
- Salida estructurada en JSON con un esquema fijo de tres campos.
- Entrada multimodal imagen-texto (pipeline image-text-to-text heredado del modelo base).
- Capacidades generales del modelo base (generacion de texto, razonamiento, codigo, etc.): no documentadas en esta model card; deben consultarse en la card de Muse Glimmer 30B.
- Soporte de tool calling, agentes, modo thinking o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en arbitraje asistido por vision: el adaptador sirve como banco de pruebas para estudiar como un modelo multimodal calibra decisiones de linea a partir de fotogramas sinteticos, con un verificador que penaliza errores de forma asimetrica.
- Generacion de datasets etiquetados de prueba: al devolver JSON con `call` y `margin_cm`, puede usarse para etiquetar lotes de imagenes sinteticas de botes y comparar contra la verdad de referencia generada por codigo.
- Evaluacion de robustez ante cambios de dominio: el split de "shift" documentado permite medir la degradacion del modelo cuando las condiciones visuales se alejan de las de entrenamiento, un caso de estudio util en investigacion de vision deportiva.
- Prototipado de pipelines de arbitraje automatico: el formato JSON de salida se integra facilmente en un pipeline que separe decisiones claras (`IN`/`OUT`) de las que requieren revision humana (`REVIEW`).
- Docencia y demos de fine-tuning LoRA multimodal: el repositorio incluye datos, codigo de generacion, verificador y comando de evaluacion, lo que lo convierte en un ejemplo reproducible de SFT sobre un modelo de 30B.
- Estudio de calibracion y sesgos de decision: la metrica de recompensa del verificador permite analizar la tendencia del modelo a clasificar como `IN` pelotas que son `OUT`, un patron documentado en el split de cambio.

## Benchmarks y rendimiento

Evaluacion publicada por el autor: una unica ejecucion en una GPU B200, 300 fotogramas retenidos y 300 fotogramas del split de cambio, semilla 42, decodificacion greedy. La recompensa del verificador combina +1 por decision correcta o `REVIEW` apropiado, +0,2 por `REVIEW` en un fotograma claro, -2 por decision incorrecta y -1 por JSON invalido.

| Modelo | Recompensa combinada del verificador |
|---|---|
| Line Judge Muse Glimmer 30B LoRA | +0,8340 |
| Muse Glimmer 30B (base) | +0,0974 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El adaptador ocupa 0,8 GB, pero requiere cargar el modelo base de 30B, cuyo consumo depende de la cuantizacion y no se documenta.
- GPU recomendadas: la unica referencia es una evaluacion realizada en una NVIDIA B200. No se indican otras GPU validadas.
- Cabe en GPU de consumo: no disponible. Un modelo base de 30B en precision completa no cabe en GPU de consumo tipicas; en cuantizaciones de 4 bits podria ser viable en tarjetas con 24 GB o mas, pero esto no esta confirmado por el autor.
- Opciones de despliegue: no disponible. No se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser un adaptador LoRA sobre un modelo multimodal, el despliegue requeriria el framework del modelo base.
- Latencia y throughput: no disponibles. Solo se documenta una evaluacion con decodificacion greedy sobre 600 fotogramas, sin tiempos.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la misma categoria (adaptadores LoRA para juicio de linea en tenis sobre imagenes sinteticas). La comparacion mas directa disponible es con el propio modelo base:

| Modelo | Parametros | Contexto | Recompensa del verificador | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Line Judge Muse Glimmer 30B LoRA | Adaptador sobre base de 30B | No disponible | +0,8340 | Apache 2.0 | Hugging Face |
| Muse Glimmer 30B (base) | 30B | No disponible | +0,0974 | Apache 2.0 | Hugging Face (meta-models) |

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos: no ha sido validado sobre video real ni sobre decisiones arbitrales reales, tal como advierte el propio autor.
- Error persistente en el split de cambio: siete pelotas OUT fueron clasificadas como IN, lo que indica un sesgo hacia la clase IN en condiciones fuera de distribucion.
- Evaluacion limitada: una unica ejecucion, una sola GPU (B200), semilla 42 y decodificacion greedy; no hay intervalos de confianza ni repeticiones.
- Riesgo de alucinacion: el modelo puede emitir JSON invalido (penalizado con -1 por el verificador) o margenes en centimetros no fiables.
- Ambito de uso restringido: pensado para investigacion en llamadas de linea calibradas; no debe usarse para arbitraje real.
- Idiomas soportados no documentados; la salida esperada es JSON en ingles (`IN`, `OUT`, `REVIEW`, `reason`).
- Licencia Apache 2.0 permite uso comercial del adaptador, pero el uso comercial en arbitraje requeriria validacion adicional no realizada por el autor.
- Capacidades, contexto y limitaciones generales dependen del modelo base Muse Glimmer 30B; deben consultarse en su propia model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jravinderr/linejudge-muse-glimmer-30b-lora
- Modelo base Muse Glimmer 30B: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Repositorio de la competicion (codigo en `projects/linejudge/`): no disponible como enlace directo en la informacion proporcionada.
