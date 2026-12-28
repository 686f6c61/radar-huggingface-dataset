# Avifenesh/Qwen4-35B-A3B-Dflash2-agentic

## Resumen

Qwen4-35B-A3B-Dflash2-agentic es un modelo borrador (drafter) de decodificacion especulativa para Qwen4-35B-A3B, desarrollado por el usuario Avifenesh y publicado en Hugging Face el 20 de diciembre de 2026. Se trata de un ajuste fino (finetune) sobre RadixArk/Qwen4-35B-A3B-Dflash2 (revision 162f0a5), manteniendo la misma arquitectura, configuracion y estructura de ficheros del modelo base: 5 capas en un unico fichero safetensors en BF16.

El modelo resuelve el problema de la latencia en inferencia autoregresiva: actua como drafter en un esquema de decodificacion especulativa, proponiendo bloques de tokens que el modelo objetivo (Qwen4-35B-A3B) verifica. Al ser ajustado sobre datos regenerados por el propio modelo objetivo e incluir turnos de codificacion agentica con contextos de 12K a 64K tokens, incrementa la longitud media de aceptacion respecto al drafter base (3,203 frente a 3,191 en el ultimo paso de entrenamiento sobre held-out).

Su relevancia radica en que forma parte de una receta publicada para servir Qwen4-35B-A3B en una unica RTX 4090 en el runtime memra, con mediciones reportadas de hasta 400 tok/s en decodificacion en tareas de matematicas frente a 142 tok/s sin drafter. La ficha debe leerse con cautela: el propio autor publico una correccion el 27 de diciembre de 2026 indicando que las mediciones de los dos drafter se tomaron con un codigo de muestreo defectuoso, si bien verifico en una RTX 5090 Laptop GPU que el rendimiento de este drafter no cambiaba tras el arreglo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 5 capas (drafter para decodificacion especulativa, no MoE) |
| Parametros totales | 395.158.784 (segun metadatos del Hub) |
| Parametros activos | no disponible (no aplica: el drafter no es de tipo MoE) |
| Longitud de contexto | No es una propiedad del drafter; se evalua con el objetivo Qwen4-35B-A3B, con contextos de entrenamiento de 12K a 64K tokens y pruebas a 262.144 tokens |
| Tipos de cuantizacion | Unico peso BF16 safetensors en el repo; cuantizacion del drafter no disponible |
| Idiomas soportados | no disponible (los idiomas se heredan del modelo objetivo, no declarados en la ficha) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (un solo fichero BF16, tamano del repo 1,6 GB) |

## Arquitectura y entrenamiento

El drafter mantiene la arquitectura y configuracion del base RadixArk/Qwen4-35B-A3B-Dflash2: 5 capas y un unico fichero BF16. Su funcion es proponer secuencias de tokens que el modelo objetivo Qwen4-35B-A3B verifica en decodificacion especulativa. El ajuste fino se realizo con la herramienta Myron (`dflash2 train`).

El entrenamiento utilizo como profesor al propio Qwen4-35B-A3B: cada fila de entrenamiento fue regenerada por el modelo objetivo con el esquema de muestreo de su model card, en modos con etiquetas think y sin etiquetas think, en turnos unicos y multiturno. El conjunto de datos consta de aproximadamente 13.900 filas de dominios mixtos (chat, prosa, codigo, matematicas y ciencia) y turnos de codificacion agentica con contextos de entre 12K y 64K tokens. El objetivo de entrenamiento se centro en la aceptacion: el selector se entrena optimizando la suma de min(p, q) sobre los 16 candidatos top-16 unarios, dejando la cabeza unaria fuera de la funcion de perdida. El autor indica que entrenar con objetivos de entropia cruzada reducia la perdida en held-out pero tambien la tasa de aceptacion, por lo que se descartaron. El calendario fue de 1.750 pasos a tasa de aprendizaje pico de 1e-5, seguidos de 1.500 pasos a 5e-6.

Una innovacion practica es que el drafter ajustado propone bloques mas largos que el base, por lo que necesita un umbral de confianza superior en servido (cutoff 0,6 en lugar de 0,3 en el caso base).

## Capacidades

- Decodificacion especulativa: propone bloques de tokens que el objetivo Qwen4-35B-A3B verifica, acelerando la inferencia autoregresiva.
- Cobertura de dominios del entrenamiento: chat, prosa, codigo, matematicas y ciencia.
- Turnos de codificacion agentica: entrenado con turnos de agentes de codigo en contextos de 12K a 64K tokens.
- Modos de razonamiento: entrenado con muestreo del objetivo tanto con etiquetas think como sin ellas, en modo unico y multiturno.
- Integracion especifica en el runtime memra, con variables de entorno para cargar el drafter y fijar el cutoff (MEMRA_Q4E_DFLASH2 y MEMRA_Q4E_D2_CUTOFF).
- No dispone de capacidades propias de generacion autonoma, tool calling, vision, audio ni agentes: esas capacidades residen en el modelo objetivo.

## Casos de uso

- Aceleracion de inferencia en produccion sobre GPU de consumo: usar este drafter junto a Qwen4-35B-A3B-EXL3-24GB en una RTX 4090 con 8-bit KV cache y contexto de 262.144 tokens, consiguiendo segun el autor hasta 400 tok/s en matematicas frente a 142 tok/s sin drafter.
- Aplicaciones de matematica y razonamiento interactivo de baja latencia: los dominios de matematicas y ciencia muestran las mayores ganancias de aceptacion, adecuadas para entornos interactivos con muchos tokens generados.
- Asistentes de codigo en tiempo real: los turnos de codificacion agentica con contextos de 12K a 64K tokens hacen al drafter afinado para autocompletado y generacion de codigo en IDE con longitudes de contexto grandes.
- Servido de agentes de codigo de multiples pasos: los turnos multiturno con contexto largo permiten mantener cadenas de razonamiento y llamadas a herramientas heredadas del objetivo, con menor coste por token generado.
- Medicion y calibracion de motores de inferencia: el drafter puede usarse como referencia en evaluaciones de esquemas especulativos y seleccion de cutoff (0,6 frente a 0,3) mediante el parametro MEMRA_Q4E_D2_CUTOFF.
- Reproduccion de la receta 4090: la receta memra qwen4-4090 es el escenario principal documentado, con build que fija las dos variables de entorno necesarias.
- Investigacion sobre objetivos de entrenamiento para drafter: el trabajo documenta que optimizar aceptacion frente a entropia cruzada produce diferencias en held-out y tasas de aceptacion (3,203 frente a 3,191 de longitud media aceptada frente al base, en receipt.json).

## Benchmarks y rendimiento

El autor reporta velocidad de decodificacion (tok/s, rango sobre tres semillas, 12 prompts por dominio, temperatura 1,0, top_p 0,95, top_k 20) en memra sobre una RTX 4090 con objetivo Avifenesh/Qwen4-35B-A3B-EXL3-24GB, contexto de 262.144 tokens y KV cache de 8 bits:

| Dominio | Sin drafter | Drafter base, cutoff 0,3 | Este drafter, cutoff 0,6 |
|---|---|---|---|
| Matematicas | 142 | 390 a 399 | 395 a 400 |
| Codigo | 142 | 282 a 291 | 277 a 291 |
| Chat | 142 | 242 a 244 | 241 a 247 |
| Prosa | 142 | 230 a 235 | 229 a 235 |

Correccion del 27 de diciembre de 2026: el autor indica que las dos columnas con drafter se midieron el 21 de diciembre de 2026 con codigo de muestreo de memra `bef446ae26` que tenia un defecto (cortaba el borrador en los tokens ya dibujados sin informar a la verificacion), lo que sesgaba la salida muestreada hacia tokens probables para el drafter. La salida greedy y la columna sin drafter no se ven afectadas. Tras la correccion en memra `96c6e0042e`, se midio en una RTX 5090 Laptop GPU con contexto de 24K, 24 prompts y tres semillas: este drafter a cutoff 0,6 decodifico a 140,6 tok/s antes y despues (intervalo del cambio del -1,6% al +1,6%); el drafter base a 0,3 paso de 142,8 a 141,4 tok/s. El autor no ha medido el codigo corregido en una RTX 4090, por lo que la tabla conserva las cifras antiguas.

Longitud media aceptada en held-out del ultimo paso (receipt.json): 3,203 frente a 3,191 del drafter base.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM del drafter: el repo ocupa 1,6 GB en BF16 (395.158.784 parametros); el consumo real junto al objetivo no esta desglosado en la informacion disponible.
- Objetivo documentado: Avifenesh/Qwen4-35B-A3B-EXL3-24GB, cuantizado para 24 GB de VRAM, con KV cache de 8 bits y contexto de 262.144 tokens.
- GPU recomendadas: RTX 4090 (escenario de la receta oficial) y RTX 5090 Laptop GPU (donde el autor hizo la medicion del codigo corregido, 24K de contexto). No hay datos para A100, H100 ni otras GPU.
- Cabe en GPU de consumo: si, al menos en RTX 4090 con el objetivo EXL3-24GB segun la receta memra.
- Opciones de despliegue: runtime memra (con MEMRA_Q4E_DFLASH2 y MEMRA_Q4E_D2_CUTOFF=0.6); no hay informacion de soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: entre 230 y 400 tok/s en decodificacion segun dominio en RTX 4090 con drafter (cifras tomadas antes de la correccion del codigo de muestreo), frente a 142 tok/s sin drafter; 140,6 tok/s en RTX 5090 Laptop GPU con contexto de 24K. La latencia por peticion no esta reportada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Avifenesh/Qwen4-35B-A3B-Dflash2-agentic) | 395.158.784 (drafter) | Depende del objetivo; entrenado 12K-64K | tok/s en 4090 con objetivo EXL3-24GB; aceptacion 3,203 | Apache-2.0 | Hugging Face, 154 descargas |
| RadixArk/Qwen4-35B-A3B-Dflash2 (base) | No disponible | Depende del objetivo | 390 a 399 tok/s en matematicas en 4090 (cutoff 0,3); aceptacion 3,191 | Apache-2.0 (heredada) | Hugging Face |
| Qwen/Qwen4-35B-A3B (objetivo) | 35B totales / 3B activos, segun el nombre del repo | No disponible en la informacion | No disponible | No disponible en la informacion | Hugging Face |
| Avifenesh/Qwen4-35B-A3B-EXL3-24GB (objetivo cuantizado) | No disponible | 262.144 tokens en la receta | 142 tok/s sin drafter en 4090 | No disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Es un drafter, no un modelo de proposito general: no genera respuestas por si mismo de forma fiable ni sustituye al objetivo; debe servirse junto a Qwen4-35B-A3B.
- Las cifras de la tabla comparativa principal se tomaron con un codigo de muestreo con un defecto reconocido por el autor; solo las mediciones posteriores en RTX 5090 Laptop GPU estan confirmadas con el codigo corregido, y no hay medicion corregida en RTX 4090.
- La ficha no declara idiomas soportados; la cobertura linguistica depende del modelo objetivo.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; el ajuste se hizo sobre un dataset de 13.900 filas regeneradas por el objetivo, sin analisis de sesgos publicado.
- El cutoff de confianza debe ajustarse (0,6 en el caso afinado); un valor incorrecto degrada la aceptacion o la velocidad.
- Compatibilidad limitada: el modelo esta empaquetado y probado para el runtime memra; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Licencia Apache-2.0, por lo que permite uso comercial; debe verificarse la licencia del objetivo Qwen4-35B-A3B y de su version EXL3 antes de desplegar en produccion, ya que no figura en la informacion proporcionada.
- Con solo 154 descargas y 0 likes, la validacion comunitaria es muy escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-Dflash2-agentic
- Modelo base (drafter): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Objetivo cuantizado EXL3: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-EXL3-24GB
- Receta memra para RTX 4090: https://github.com/avifenesh/memra/tree/main/tools/recipes/qwen4-4090
- Herramienta Myron: https://github.com/avifenesh/myron
- Ejecuciones y derivacion de la correccion del 26 de diciembre de 2026: https://github.com/avifenesh/memra/tree/main/research/qwen4-exact-cut-20261226
