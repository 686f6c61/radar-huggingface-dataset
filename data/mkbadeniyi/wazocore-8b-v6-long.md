# mkbadeniyi/WazoCore-8B-v6-long

## Resumen

WazoCore-8B-v6-long es un ajuste fino del modelo NCAIR1/N-ATLaS (arquitectura Llama 3 de 8B parametros) desarrollado por Quantile Labs, un laboratorio de investigacion centrado en reducir el coste de ejecucion de IA. El modelo aborda un problema concreto de eficiencia: el vocabulario original de Llama 3, construido mayoritariamente para ingles, fragmenta las palabras en yoruba, hausa e igbo en un numero desproporcionado de tokens (unas 2,9 unidades por palabra en yoruba frente a 1,2 en ingles), lo que encarece y ralentiza la generacion en esos idiomas.

La intervencion tecnica consiste en ampliar el vocabulario en 15.000 tokens nuevos (de 128.256 a 143.256) mediante merges BPE aprendidos sobre Wikipedia y el split de desarrollo de FLORES-200 en las tres lenguas, preservando intactos los identificadores y embeddings de todos los tokens originales. El resultado es una reduccion del numero de tokens por palabra (yoruba 2,87 a 1,91; hausa 2,12 a 1,34; igbo 2,53 a 1,56) y una aceleracion de entre 1,16x y 1,72x segun idioma y hardware.

El modelo esta pensado para generacion y traduccion de texto en yoruba, hausa, igbo e ingles sobre hardware local con llama.cpp o LM Studio. Se distribuye con pesos completos y un GGUF Q4_K_M de 5,0 GB. La model card indica que esta version ha sido sustituida por WazoCore v13, que conserva la eficiencia y restaura el razonamiento matematico al nivel del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama 3 (transformer denso) |
| Parametros totales | 8.153.141.248 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens (heredada del modelo base; la model card recomienda fijar `-c` manualmente) |
| Tipos de cuantizacion | Q4_K_M (GGUF publicado); pesos completos en bf16 |
| Idiomas soportados | Yoruba (yo), hausa (ha), igbo (ig), ingles (en) |
| Licencia | n-atlas-open-source-research-and-innovation-license (licencia propia, uso comercial restringido; consultar terminos) |
| Formato de pesos | safetensors (bf16) y GGUF |
| Vocabulario | 143.256 tokens (128.256 originales + 15.000 nuevos) |
| Modelo base | NCAIR1/N-ATLaS |
| Tamano del repositorio | 21,3 GB |
| Libreria | transformers (carga con transformers 5.x) |

## Arquitectura y entrenamiento

El modelo parte de NCAIR1/N-ATLaS, un transformer denso de tipo Llama 3 con 32 capas. La innovacion principal es la expansion del tokenizador: se mantiene el tokenizer original y se aprenden 15.000 merges BPE adicionales sobre texto de Wikipedia en yoruba, hausa e igbo y el split de desarrollo de FLORES-200, con cuota equitativa por idioma y rechazo de merges que partirian un caracter. Los identificadores de los tokens originales no cambian y el tokenizer realiza round-trip exacto sobre todo el texto de prueba.

La inicializacion de cada token nuevo usa la media de sus piezas originales para la fila de entrada (reescalada a la norma de las piezas) y la media ponderada por longitud para la fila de salida. El entrenamiento duro unos 85 minutos en una A100: 12 millones de tokens para entrenar las filas nuevas y las dos capas inferiores y superiores de las 32 del transformer. Los datos combinan unas 24.000 peticiones de traduccion respondidas por el propio modelo base (con fuentes de Wikipedia), 23.662 pares de frases traducidas profesionalmente de google/smol (CC BY 4.0; yoruba 8.647, hausa 8.653, igbo 6.362) y texto de Wikipedia filtrado por ortografia cuidadosa (15% de los tokens de entrenamiento). Se aplica un termino KL para mantener las predicciones cercanas a las del modelo original, una penalizacion que desincentiva deletrear en piezas palabras que ya tienen token propio, y las filas del vocabulario original no reciben actualizaciones. No se usa texto de FLORES ni de NTREX en entrenamiento. La exportacion a GGUF se hace desde los pesos bf16 y se cuantiza a Q4_K_M.

## Capacidades

- Generacion de texto en yoruba, hausa, igbo e ingles con un tokenizador optimizado para las tres lenguas africanas.
- Traduccion ingles a yoruba/hausa/igbo y viceversa, evaluada con chrF++.
- Tokenizacion eficiente: 1,4 a 1,6 veces menos tokens por palabra en las lenguas objetivo.
- Ejecucion local en CPU y GPU de portatil mediante llama.cpp y LM Studio, sin cambios en el codigo del cliente.
- Compatibilidad con la API de chat completions de llama-server (`/v1/chat/completions`).
- Carga con transformers 5.x para pesos completos.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.
- No se documenta modo de razonamiento explicito (thinking mode); de hecho, la model card advierte de que el razonamiento empeoro respecto al modelo base.

## Casos de uso

- Traduccion local de documentos: traducir texto del ingles a yoruba, hausa o igbo (y viceversa) en un portatil con 8 GB de memoria o mas usando el GGUF Q4_K_M, aprovechando la reduccion de tokens para abaratar cada peticion.
- Generacion de contenido en lenguas africanas: redactar articulos, resumenes o material divulgativo en yoruba, hausa o igbo con mayor velocidad de generacion (hasta 1,72x en CPU de portatil) que el modelo base.
- Sustitucion directa del modelo base en pipelines existentes: al conservar los identificadores de tokens originales y ser un GGUF Llama-3 estandar, se puede intercambiar el fichero en llama.cpp o LM Studio sin tocar el codigo.
- Procesamiento por lotes de corpus multilingues: la reduccion de tokens por palabra (yoruba 2,87 a 1,91) permite procesar mas texto dentro de la misma ventana de contexto y con menor coste computacional.
- Despliegue en entornos con recursos limitados: servir un endpoint compatible con OpenAI mediante `llama-server` en hardware de consumo, util para prototipos y demos de traduccion en comunidades con conectividad limitada.
- Investigacion en tokenizacion de lenguas de bajos recursos: el repositorio de codigo y evidencias (github.com/Quantile-Labs/wazocore) permite reproducir la expansion de vocabulario y el entrenamiento en una sola A100 en unos 85 minutos.
- Aplicaciones de traduccion asistida que toleren fallos: dado que la model card advierte de peticiones fallidas y respuestas en bucle a ciertas tasas, encaja en herramientas con manejo de errores en el cliente mas que en sistemas sin supervision.

## Benchmarks y rendimiento

Los datos publicados comparan WazoCore con el modelo base en tokens por palabra, velocidad y chrF++.

| Metrica (WazoCore frente al base) | Yoruba | Hausa | Igbo |
|---|---|---|---|
| Tokens por palabra | 2,87 → 1,91 | 2,12 → 1,34 | 2,53 → 1,56 |
| Aceleracion en palabras/segundo, CPU de portatil | 1,63x | 1,61x | 1,72x |
| Aceleracion de la peticion completa, CPU de portatil | 1,28x | 1,16x | 1,38x |
| Aceleracion en palabras/segundo, GPU de portatil | 1,66x | 1,49x | 1,54x |
| Aceleracion de la peticion completa, GPU de portatil | 1,42x | 1,36x | 1,56x |
| Cambio en chrF++, precision completa | +2,2 (+1,5, +2,9) | −0,4 (−0,8, +0,1) | +0,2 (−0,4, +0,8) |
| Cambio en chrF++, fichero Q4_K_M publicado | +1,7 (+0,3, +3,1) | −0,3 (−1,1, +0,6) | −0,1 (−1,4, +1,2) |
| Cambio en chrF++, mismos datos sin tokens nuevos | +2,3 (+1,6, +3,1) | no disponible en el extracto | no disponible en el extracto |

El tokenizador en ingles apenas cambia: 0,12% menos tokens sobre 355.000 palabras de prosa inglesa. La tokenizacion de llama.cpp coincide con el tokenizer de referencia en 2.000 textos de prueba. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Pesos completos en bf16: aproximadamente 16,3 GB solo para parametros; se recomienda GPU con 24 GB o mas (RTX 3090/4090, A100 40 GB, H100) o carga en CPU con suficiente RAM.
- GGUF Q4_K_M: 5,0 GB de fichero; cabe en GPU de consumo con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060, RTX 4070) y en portatiles con 8 GB de memoria unificada.
- La model card indica ejecucion offline en un portatil con 8 GB de memoria o mas.
- Despliegue probado en llama.cpp (`llama-server`) y LM Studio; compatible con endpoints estilo OpenAI.
- Importante: pasar siempre `-c` a `llama-server`; sin ello toma los 131.072 tokens de contexto del fichero y reserva memoria para todos.
- Entrenamiento reproducible en una sola A100 en unos 85 minutos (12 millones de tokens).
- Latencia y throughput: la model card reporta aceleraciones relativas al modelo base (1,16x a 1,72x), pero no publica valores absolutos de tokens por segundo ni latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas foco | Licencia | Notas |
|---|---|---|---|---|---|
| WazoCore-8B-v6-long | 8,15B | 131.072 | yo, ha, ig, en | n-atlas-open-source-research-and-innovation-license | Tokenizer ampliado, Q4_K_M de 5,0 GB |
| NCAIR1/N-ATLaS (base) | 8B (aprox.) | 131.072 | multilingue | no disponible en la informacion | Sin expansion de vocabulario; 2,87 tokens/palabra en yoruba |
| WazoCore v13 (quantile-labs/WazoCore-8B) | 8B | no disponible | yo, ha, ig, en | no disponible en la informacion | Sucesor recomendado; restaura razonamiento matematico |
| Modelos Llama 3 8B genericos | 8B | 8.192 a 131.072 segun variante | principalmente ingles | Llama 3 license | Tokenizer ineficiente para lenguas africanas |

La informacion disponible no incluye comparaciones con otros modelos especializados en lenguas africanas de tamano similar, por lo que la comparativa se limita al modelo base y su sucesor.

## Limitaciones y advertencias

- El razonamiento empeoro respecto al modelo base segun la model card; no usar para tareas que dependan de razonamiento matematico o logico complejo.
- El dialogo no fue evaluado; no se recomienda para conversacion sin validacion previa.
- Se producen peticiones fallidas y respuestas en bucle a tasas no nulas; el cliente debe manejar ambos casos.
- El cambio en chrF++ para hausa es ligeramente negativo (−0,4 en precision completa, −0,3 en Q4_K_M), con intervalos que incluyen cero.
- Licencia propia (n-atlas-open-source-research-and-innovation-license) con posibles restricciones de uso comercial; revisar los terminos antes de desplegar en produccion.
- El contexto de 131.072 tokens requiere configuracion manual en llama-server; un uso descuidado agota la memoria.
- Modelo sustituido por WazoCore v13; esta version se mantiene solo por reproducibilidad.
- No se documentan capacidades de tool calling, agentes, vision ni audio.
- Riesgo de sesgos y alucinaciones inherente a los modelos de lenguaje; no se publican evaluaciones de sesgo en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mkbadeniyi/WazoCore-8B-v6-long
- Modelo base NCAIR1/N-ATLaS: https://huggingface.co/NCAIR1/N-ATLaS
- Sucesor WazoCore v13: https://huggingface.co/quantile-labs/WazoCore-8B
- Codigo y evidencias: https://github.com/Quantile-Labs/wazocore
- Quantile Labs: https://quantilelabs.com/
- Dataset google/smol: https://huggingface.co/datasets/google/smol
