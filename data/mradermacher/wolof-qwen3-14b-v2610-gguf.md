# mradermacher/Wolof-Qwen3-14B-v2610-GGUF

## Resumen

Wolof-Qwen3-14B-v2610-GGUF es la distribucion en formato GGUF del modelo Orange/Wolof-Qwen3-14B-v2610, un ajuste fino de Qwen3-14B orientado a wolof, frances e ingles. Lo publica mradermacher, un conocido cuantizador de la comunidad que distribuye versiones estaticas de modelos abiertos para su uso con llama.cpp y herramientas compatibles. El modelo base lo desarrolla Orange, y el resultado es un modelo conversacional con instrucciones y ajuste DPO, pensado para mejorar el rendimiento en wolof sin perder capacidades en frances e ingles.

El modelo resuelve un problema concreto: la escasez de modelos abiertos con calidad razonable en wolof, una lengua hablada por mas de 10 millones de personas principalmente en Senegal, Gambia y Mauritania. Al partir de Qwen3-14B, hereda una arquitectura transformer densa con 14.768.307.200 parametros y la capacidad multilingue del modelo original, y el ajuste posterior lo especializa en el dominio wolof.

Esta ficha cubre la version cuantizada en GGUF, que es la relevante para despliegue en local con llama.cpp, Ollama o servidores compatibles. La licencia cc-by-nc-sa-4.0 restringe el uso comercial, un punto critico a tener en cuenta antes de adoptarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-14B) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | wolof (wo), frances (fr), ingles (en) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-14B, un transformer denso de 14.768.307.200 parametros. Sobre esa base, Orange aplico un proceso de ajuste fino con instrucciones y DPO (Direct Preference Optimization), y el resultado se describe como un merge, es decir, una combinacion de pesos o de variantes entrenadas. La model card del cuantizador no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni los hiperparametros del ajuste, por lo que esos datos no estan disponibles.

La innovacion principal del modelo no es arquitectonica sino linguistica: traslada las capacidades de razonamiento, conversacion y multilingues de Qwen3-14B al wolof mediante ajuste supervisado y preferencias. El cuantizador mantiene las etiquetas think del modelo original (modo de razonamiento explicito de la familia Qwen3), aunque la model card no documenta su comportamiento especifico tras el ajuste. Las cuantizaciones son estaticas, sin imatrix ponderada, segun indica el propio autor.

## Capacidades

- Generacion de texto conversacional multi-turno en wolof, frances e ingles.
- Razonamiento y respuesta a instrucciones gracias al ajuste SFT y DPO sobre Qwen3-14B.
- Capacidades multilingues heredadas del modelo base, con foco declarado en wolof.
- Preservacion de las etiquetas think del modelo original para razonamiento explicito (comportamiento no verificado en la model card).
- No se documenta soporte explicito de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni de razonamiento multi-paso mas alla del modo think heredado.
- No se documenta vision ni audio; es un modelo puramente de texto.

## Casos de uso

- Atencion al ciudadano en wolof: el modelo puede gestionar conversaciones multi-turno en wolof para servicios publicos o ONG en Senegal y Gambia, aprovechando el ajuste especifico sobre esa lengua y el contexto del modelo base.
- Traduccion asistida frances-wolof: util para traducir documentacion administrativa o sanitaria entre frances y wolof, con el ingles como idioma puente, en entornos con recursos limitados.
- Educacion y alfabetizacion digital: generacion de material didactico y respuestas a preguntas frecuentes en wolof para plataformas educativas de bajo ancho de banda, desplegando el GGUF en local.
- Investigacion linguistica: generacion de texto y analisis de fenomenos del wolof en corpus controlados, con la ventaja de poder ejecutarse en hardware de consumo.
- Asistentes conversacionales offline: despliegue con llama.cpp u Ollama en equipos sin GPU dedicada usando cuantizaciones Q4_K_S o Q4_K_M (8,7-9,1 GB), adecuado para zonas con conectividad limitada.
- Prototipado de chatbots multilingues: evaluacion rapida de la calidad en wolof, frances e ingles antes de invertir en un ajuste propio o en infraestructura mayor.
- Preservacion cultural y traduccion de contenidos: adaptacion de textos literarios o tradicionales al wolof con supervision humana, dado el riesgo de alucinacion en lenguas de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~5,9 GB; Q3_K_S ~6,8 GB; Q4_K_S ~8,7 GB; Q4_K_M ~9,1 GB; Q5_K_M ~10,6 GB; Q6_K ~12,2 GB; Q8_0 ~15,8 GB (tamanos de fichero, la VRAM real requiere margen adicional para el contexto KV).
- GPU recomendadas: RTX 4090 (24 GB) para Q6_K y Q8_0 con contexto amplio; RTX 3090 o RTX 4080 para Q5_K_M; A100 40/80 GB o H100 para despliegues concurrentes con vLLM o TGI (aunque estos sirven mejor el modelo base en safetensors).
- Cabe en GPU de consumo: si, desde 8 GB para Q4_K_S con contexto moderado; 12-16 GB permiten Q5_K_M o Q6_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; para el modelo base en safetensors, vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas foco | Licencia | Formato |
|---|---|---|---|---|---|
| Wolof-Qwen3-14B-v2610 (este) | 14,8 B | no disponible | wo, fr, en | cc-by-nc-sa-4.0 | GGUF, safetensors |
| Qwen3-14B (base) | 14,8 B | no disponible | multilingue amplio | Apache 2.0 (segun modelo original) | safetensors, GGUF |
| Modelos especializados en lenguas africanas de 7-13 B | variable | no disponible | variable | variable | variable |

La comparativa directa con alternativas especificas en wolof no esta disponible en la informacion proporcionada. Frente a Qwen3-14B, este modelo sacrifica cobertura multilingue general a cambio de especializacion en wolof, y anade la restriccion no comercial de la licencia.

## Limitaciones y advertencias

- Licencia cc-by-nc-sa-4.0: prohibido el uso comercial y obligacion de compartir bajo la misma licencia las obras derivadas.
- Riesgo de alucinacion elevado en wolof por la escasez de datos de entrenamiento de calidad en esa lengua; requiere verificacion humana en dominios sensibles.
- La model card no documenta la longitud de contexto efectiva ni el comportamiento del modo think tras el ajuste.
- Solo se declaran tres idiomas (wo, fr, en); el rendimiento fuera de ellos no esta garantizado.
- Las cuantizaciones son estaticas, sin imatrix ponderada, por lo que la calidad en Q2_K y Q3 puede degradarse notablemente.
- No hay evidencia publicada de soporte de tool calling ni de uso agentico; no asumir esas capacidades en produccion.
- Sesgos: no documentados, pero heredados del corpus de Qwen3 y del dataset de ajuste, con posible infrarrepresentacion de variantes dialectales del wolof.
- El repo ocupa 102 GB por incluir todas las cuantizaciones; descargar solo el fichero necesario.

## Enlaces

- Modelo GGUF: https://huggingface.co/mradermacher/Wolof-Qwen3-14B-v2610-GGUF
- Modelo base: https://huggingface.co/Orange/Wolof-Qwen3-14B-v2610
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Wolof-Qwen3-14B-v2610-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
