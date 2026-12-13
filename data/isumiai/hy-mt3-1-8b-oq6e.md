# IsumiAI/Hy-MT3-1.8B-oQ6e

## Resumen

Hy-MT3-1.8B-oQ6e es una cuantizacion en precision mixta de 6 bits del modelo de traduccion Hy-MT3-1.8B desarrollado por Tencent, publicada por el usuario IsumiAI. El modelo original es un transformer denso de 1.791 millones de parametros especializado en traduccion automatica multilingue, y esta version ha sido convertida al formato MLX para su ejecucion nativa en Apple Silicon. La relevancia de esta ficha radica en que ofrece el modelo de traduccion de Tencent en un tamano manejable (1,5 GB de pesos) que cabe en la memoria unificada de un Mac moderno.

La conversion emplea el preset oQ6e (enhanced oQ6) de oMLX 0.8.6rc1, con un tamano de grupo por defecto de 64 y calibracion de activaciones sobre 128 muestras de 512 tokens. El archivo de pesos resultante ocupa 1.500.076.136 bytes, un 58,1 % menos que el archivo BF16 original de 3.582.202.056 bytes. La tokenizacion, la plantilla de chat, los ajustes de generacion y la licencia se heredan del lanzamiento original de Tencent.

El modelo cubre mas de 100 idiomas, incluyendo chino, ingles, espanol, japones, coreano, arabe, hindi y una larga cola de lenguas de bajos recursos como cebuano, waray, yiddis o gaélico escoces. Esta licenciado bajo Apache 2.0 y esta pensado para tareas de traduccion directa con instrucciones en lenguaje natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (hunyuan_v1_dense) |
| Parametros totales | 1.791.080.448 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ6e (6 bits, precision mixta, grupo 64) |
| Idiomas soportados | mas de 100 (zh, en, es, ja, ko, ar, hi, de, fr, pt, ru, y otros) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso identificado en la configuracion como `hunyuan_v1_dense`, con 1.791 millones de parametros. Esta version es una cuantizacion del checkpoint original de Tencent en BF16, convertida mediante oMLX 0.8.6rc1 en un equipo M5 Ultra. La conversion aplica precision mixta por capa (los ajustes concretos estan en `config.json`) y calibracion de activaciones con 128 muestras de 512 tokens, cuyo informe de cobertura se registra en `oq_imatrix_report.json`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo original utilizo RLHF o DPO. La model card de esta conversion no detalla el proceso de entrenamiento del modelo base, solo el procedimiento de cuantizacion. La innovacion tecnica principal de esta ficha es la propia cuantizacion oQ6e, que reduce el peso un 58,1 % manteniendo una alta fidelidad respecto al original BF16: en 24 frases cortas en chino, ingles y japones, 18 de 24 salidas fueron identicas al BF16 y la puntuacion chrF frente al original fue de 95,7.

## Capacidades

- Traduccion automatica multilingue entre mas de 100 idiomas, con instrucciones en lenguaje natural para indicar el idioma destino.
- Traduccion bidireccional: la model card muestra ejemplos de chino a ingles y de ingles a chino.
- Salida directa de la traduccion sin explicaciones adicionales cuando se le indica en el prompt.
- Soporte de plantilla de chat para estructurar la peticion con roles de usuario.
- Ejecucion nativa en Apple Silicon mediante MLX-LM.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Traduccion de documentacion tecnica: el modelo puede traducir parrafos y frases entre pares de idiomas como ingles-espanol o chino-ingles, integrándose en pipelines de localizacion que procesan archivos Markdown o texto plano.
- Localizacion de interfaces de aplicaciones: con mas de 100 idiomas soportados, permite generar cadenas de texto traducidas para menus, botones y mensajes de error en un unico modelo.
- Traduccion en tiempo real en aplicaciones de escritorio para macOS: al ejecutarse con MLX en Apple Silicon y ocupar 1,5 GB, puede correr en local dentro de una app sin depender de la nube.
- Atencion al cliente multilingue: traduccion de mensajes entrantes de usuarios en idiomas de bajos recursos (cebuano, waray, yiddis) a un idioma puente para su procesamiento posterior.
- Procesamiento de corpus multilingues para investigacion: traduccion por lotes de conjuntos de datos en lenguas como arabe, hindi o tailandes para tareas de analisis comparativo.
- Prototipado rapido de sistemas de traduccion en entornos con memoria unificada limitada: el tamano reducido del archivo de pesos permite desplegar el modelo en un Mac con 8-16 GB de RAM sin GPU dedicada.
- Traduccion de correspondencia y correos: el modelo acepta instrucciones directas ("traduce al chino") y devuelve solo el texto traducido, lo que simplifica su integracion en clientes de correo.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BLEU, etc.) para el modelo original ni para esta cuantizacion. La unica evaluacion disponible mide la fidelidad de la cuantizacion respecto al BF16 original, no la calidad de traduccion:

| Modelo | Identicas al BF16 | chrF vs BF16 | Tamano del archivo de pesos |
|---|---|---|---|
| BF16 original | 24 / 24 | 100,0 | 3,58 GB |
| oQ6e (este modelo) | 18 / 24 | 95,7 | 1,50 GB |
| oQ4e | 8 / 24 | 82,8 | 1,07 GB |

Estos numeros miden la cercania al BF16 en 24 frases cortas en chino, ingles y japones con decodificacion greedy, no la calidad absoluta de la traduccion.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 1,5 GB para los pesos en oQ6e, mas la memoria para el contexto y el runtime de MLX; en la practica, entre 2 y 3 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4, M5) con al menos 8 GB de memoria unificada; la conversion se genero en un M5 Ultra.
- Cabe en GPU de consumo: si, en cualquier Mac con chip Apple Silicon y 8 GB o mas de memoria unificada. No esta pensado para GPU NVIDIA, ya que el formato es MLX.
- Opciones de despliegue: MLX-LM (probado con 0.32.3.dev8) y el ecosistema MLX de Apple. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Hy-MT3-1.8B-oQ6e (este) | 1,79 B | no disponible | Apache 2.0 | MLX, safetensors | Cuantizacion 6 bits, 1,5 GB |
| Hy-MT3-1.8B (BF16 original) | 1,79 B | no disponible | Apache 2.0 | safetensors | 3,58 GB, referencia de fidelidad |
| Hy-MT3-1.8B-oQ4e | 1,79 B | no disponible | Apache 2.0 | MLX, safetensors | Cuantizacion 4 bits, 1,07 GB, chrF 82,8 vs BF16 |

No se dispone de datos de otros modelos de traduccion comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion publicada solo mide fidelidad respecto al BF16 en 24 frases; no hay datos de calidad de traduccion (BLEU, COMET, chrF frente a referencias humanas).
- La cuantizacion introduce divergencias: 6 de 24 frases no fueron identicas al BF16 original, por lo que puede haber variaciones en la salida.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente utilizable en GPU NVIDIA ni en servidores x86 convencionales.
- No se documenta la longitud de contexto del modelo, lo que dificulta planificar su uso con documentos largos.
- Riesgo de alucinacion y de traducciones incorrectas en idiomas de bajos recursos, aunque no se cuantifica en la informacion disponible.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los terminos del modelo base de Tencent.
- El modelo no incluye capacidades de agente, tool calling ni vision; su uso esta acotado a traduccion.

## Enlaces

- Hugging Face: https://huggingface.co/IsumiAI/Hy-MT3-1.8B-oQ6e
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Checkpoint original en la revision de conversion: https://huggingface.co/tencent/Hy-MT3-1.8B/tree/3e6f986e50bc409f31168973183bf653b236174d
- Cuantizacion oQ4e: https://huggingface.co/IsumiAI/Hy-MT3-1.8B-oQ4e
