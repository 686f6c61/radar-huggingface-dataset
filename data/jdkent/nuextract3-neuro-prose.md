# jdkent/nuextract3-neuro-prose

## Resumen

NuExtract3-neuro-prose (identificador actual en Hugging Face: `neurostuff/paragraph-peak-picker-nuextract3`, antes `jdkent/nuextract3-neuro-prose`) es un ajuste fino del modelo `numind/NuExtract3` orientado a la extraccion de coordenadas cerebrales a partir de la prosa de articulos de neuroimagen. Concretamente, lee pasajes como "activation in the left amygdala (x = -22, y = -4, z = -18), Z = 4.1" y los convierte en analisis estructurados: que coordenadas pertenecen a que contraste, con su estadistico, tamano de cluster y espacio estereotactico. Lo desarrolla el autor jdkent dentro del ecosistema NeuroStuff (proyecto ns-pond), y su hermano para tablas de resultados es `neurostuff/table-peak-plucker-nuextract3`.

El modelo hereda la arquitectura del NuExtract3 base, que combina capas de atencion con mezcladores de atencion lineal tipo Mamba (hibrida), y cuenta con 4.539.265.536 parametros totales segun los pesos en safetensors. Se distribuye como pesos fusionados (merged weights), no como adaptador LoRA, porque el entrenamiento tambien ajusto tensores de las capas Mamba que un LoRA convencional no puede tocar.

Es relevante porque automatiza una tarea de extraccion de informacion muy especializada y propensa a errores en la literatura de neuroimagen, con un formato de salida JSON validable mediante esquema y un rendimiento medido sobre conjuntos de evaluacion propios (gold, NMB y sintetico dificil). La licencia es apache-2.0, igual que la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida transformer con mezcladores de atencion lineal (estilo Mamba) y atencion, segun el modelo base NuExtract3 (familia qwen3_5) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones GGUF/AWQ) |
| Idiomas soportados | no disponible (el entrenamiento se centra en prosa cientifica en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (pesos fusionados, no adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo parte de `numind/NuExtract3` (revision `c99dc8f5641b866aa0192b6ea78f84bf9f3535f1`), un modelo de extraccion de informacion estructurada con modo de plantilla nativo. La arquitectura es hibrida: combina capas de atencion con mezcladores de atencion lineal (tipo Mamba), lo que explica que el ajuste fino haya requerido entrenar directamente tensores de esas capas ademas de aplicar LoRA. El ajuste se realizo con LoRA de rangos 16 (mezcladores de atencion lineal), 32 (atencion) y 12 (MLPs), junto con los tensores entrenados directamente, learning rate 1e-4, batch global 33, sobre 3 GPU A100. El plan era de 2 epocas (924 pasos); los pesos publicados corresponden al paso 700, elegido como el mejor del rango 300-924 sobre los conjuntos de test.

Los datos de entrenamiento son 15.259 pasajes (sha256 `c6b680f0…`), de los cuales el 44 % son reales. Los pasajes reales son borradores de modelo auditados contra las reglas de anotacion por Claude Sonnet, con verificacion de que cada coordenada, valor y tamano de cluster citado aparece impreso en el pasaje. Incluyen 3.500 pasajes minados para casos dificiles: resultados nulos, tests post hoc, semillas (seeds), conjunciones, correlaciones con signo, covariables y unidades. El dataset no se publica porque los pasajes proceden de articulos cientificos. Las reglas de anotacion de la version v3 incluyen: toda coordenada cerebral es un punto (semillas, centros de ROI, objetivos de estimulacion, picos de otros estudios), las coordenadas de cosas no cerebrales (tamanos de voxel, rejillas de docking) quedan fuera, el centro de una semilla es su propio analisis nombrado `Seed: <nombre>`, los analisis con resultado nulo explicito se conservan sin puntos, una coordenada reportada para varios resultados se lista bajo cada uno, y los estadisticos solo se anotan cuando se reportan para ese pico, con tamanos de cluster solo en voxeles o mm³.

## Capacidades

- Extraccion de informacion estructurada: convierte prosa cientifica con coordenadas cerebrales en analisis JSON con coordenadas, estadisticos, tamanos de cluster y espacio.
- Salida validable mediante esquema JSON (`template.json`) usando decodificacion restringida (structured outputs de vLLM).
- Manejo de contexto alrededor del pasaje: instrucciones para usar el texto previo y posterior para nombrar los analisis, listando solo las coordenadas del pasaje.
- Casos dificiles cubiertos por entrenamiento: resultados nulos nombrados, tests post hoc, semillas, conjunciones, correlaciones con signo, covariables y unidades.
- Modalidad image-text-to-text segun el pipeline declarado, heredada del modelo base; no se documenta uso de vision en esta ficha.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; el modelo se usa como extractor de un solo paso dentro del pipeline ns-pond.
- Capacidades multilingues: no disponibles; el entrenamiento se basa en prosa cientifica en ingles.
- Modo thinking: no documentado.

## Casos de uso

- Extraccion de coordenadas en pipelines de neuroimagen: dentro de ns-pond, la etapa `prose` lee cada pasaje que imprime coordenadas y produce analisis estructurados que luego se fusionan con los de las tablas en la etapa `resolve`. Es su uso principal y para el que fue entrenado.
- Construccion de bases de datos de meta-analisis: agregar coordenadas de picos de activacion de cientos de articulos en un formato comun (coordenadas xyz, estadistico, tamano de cluster, espacio) para alimentar meta-analisis de neuroimagen.
- Curacion asistida de literatura: revisar automaticamente si un articulo reporta resultados nulos explicitos ("the reverse contrast showed no significant clusters") y conservarlos como analisis sin puntos, algo que los extractores genericos suelen descartar.
- Normalizacion de resultados heterogeneos: unificar como se listan tests F y sus post hoc, semillas y centros de ROI, aplicando las reglas de anotacion v3 de forma consistente entre articulos.
- Integracion en pipelines de ingestion documental: servir el modelo con vLLM bajo un nombre versionado (`nu-prose-v3`) y llamarlo con `PROSE_PROMPT_VERSION` fijado, lo que permite reproducibilidad y despliegue por versiones.
- Extraccion con contexto limitado a un pasaje: enviar solo el pasaje mas el contexto inmediato anterior y posterior, reduciendo coste y ruido frente a procesar el articulo completo.
- Generacion de JSON validado en produccion: usar la decodificacion restringida por `template.json` como esquema JSON para garantizar salidas parseables antes de insertarlas en una base de datos.

## Benchmarks y rendimiento

Resultados del autor, decodificacion greedy, restringida por esquema, cada modelo con su propia instruccion. Los puntos coinciden en xyz redondeado; un analisis coincide cuando comparte al menos la mitad de sus puntos.

| Modelo | Gold (78 pasajes): puntos / analisis | NMB (111): puntos / analisis | Nulos nombrados conservados (de 39) | Analisis `Seed:` (de 15) | Sintetico dificil (200): puntos / analisis |
|---|---|---|---|---|---|
| v2 (nu-prose-norole) | 98,7 % / 88,8 % | 98,2 % / 89,9 % | 0 | 0 | 96,1 % / 94,2 % |
| v3 (este modelo) | 100 % / 91,4 % | 97,7 % / 92,3 % | 32 | 14 | 100 % / 100 % |

La precision es del 97-100 % en ambos modelos. Las claves de referencia de gold y NMB se reauditaron bajo las reglas v3 (con Claude Opus), por lo que v2 no puede puntuar en resultados nulos ni en nombres `Seed:` en esos conjuntos. En el conjunto sintetico dificil, v2 obtiene el 69 % de los puntos de tests F y post hoc frente al 100 % de v3.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 9,1 GB en safetensors; en precision bf16/fp16 se necesitan aproximadamente 9-10 GB solo para pesos, mas memoria para cache KV y overhead, por lo que en la practica conviene reservar 12-16 GB.
- GPU recomendadas: el autor entreno sobre 3 A100; para inferencia, una A100 o H100 ofrece margen amplio, pero el tamano permite GPUs de gama alta de consumo.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas (por ejemplo RTX 4090, RTX 4080, o GPUs de 24 GB como la RTX 3090), siempre que se use bf16/fp16; no se documentan cuantizaciones oficiales para bajar de ese umbral.
- Opciones de despliegue: vLLM es el recomendado por el autor, con structured outputs para restringir la salida al esquema JSON y servido bajo un nombre versionado (`nu-prose-v3`). No se documentan despliegues con llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (v3) | 4.539.265.536 | no disponible | Extraccion de coordenadas en prosa de neuroimagen | apache-2.0 | Hugging Face, pesos fusionados |
| numind/NuExtract3 (base) | no disponible en la informacion | no disponible | Extraccion de informacion estructurada generica | no disponible en la informacion | Hugging Face |
| neurostuff/table-peak-plucker-nuextract3 | no disponible en la informacion | no disponible | Extraccion de coordenadas desde tablas de resultados | no disponible en la informacion | Hugging Face |
| v2 (nu-prose-norole) | no disponible en la informacion | no disponible | Version anterior del mismo ajuste | no disponible en la informacion | Referenciado en la model card |

## Limitaciones y advertencias

- Las claves de referencia de los conjuntos de evaluacion son auditorias de modelo (Claude), verificadas para que cada valor aparezca impreso en el pasaje, no etiquetas manuales.
- v3 a veces anade un analisis nulo que la clave de referencia no incluye; los casos revisados por el autor eran reales, pero indica cierta tendencia a sobreanotar resultados nulos.
- Se pierde uno de los 15 analisis `Seed:` del conjunto gold.
- El dataset de entrenamiento no se publica porque los pasajes proceden de articulos cientificos, lo que limita la reproducibilidad del ajuste.
- Los pesos son fusionados: cargar solo un adaptador LoRA produciria un resultado silenciosamente incorrecto, ya que el entrenamiento modifico tensores de capas Mamba.
- La model card no documenta sesgos, comportamiento multilingue ni riesgos de alucinacion fuera del dominio; al ser un extractor restringido por esquema, el riesgo principal es anotar coordenadas o analisis no presentes en el pasaje.
- Licencia apache-2.0, igual que el modelo base, sin restricciones comerciales adicionales conocidas; el uso del contenido de los articulos procesados queda sujeto a los derechos de sus editores.
- No se documentan cuantizaciones oficiales ni soporte de tool calling, agentes o vision en esta ficha; el pipeline declarado es image-text-to-text, pero su uso real es texto a texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jdkent/nuextract3-neuro-prose (redirige a `neurostuff/paragraph-peak-picker-nuextract3`)
- Modelo base: https://huggingface.co/numind/NuExtract3
- Modelo hermano para tablas: https://huggingface.co/neurostuff/table-peak-plucker-nuextract3
- Repositorio ns-pond: https://github.com/neurostuff/ns-pond-ingestion-workflow
