# baihufox/senti-ime-0.8B-GGUF

## Resumen

senti-ime-0.8B-GGUF es un modelo de generacion de texto en chino tradicional (variante de Taiwan) obtenido mediante un ajuste fino con LoRA sobre Qwen/Qwen3.5-0.8B y posterior fusion y conversion a formato GGUF. Lo desarrolla el usuario baihufox y esta pensado como experimento de continuacion de texto para motores de entrada (IME), es decir, para autocompletar frases mientras el usuario escribe. El modelo tiene 752.393.024 parametros (aproximadamente 0,8 mil millones) y se distribuye unicamente en cuantizacion Q8_0, con un peso de unos 775 MB.

La relevancia de esta ficha es acotada: no se trata de un modelo generalista ni de un lanzamiento de laboratorio, sino de un artefacto de investigacion personal con un corpus de entrenamiento de apenas 1,1 millones de tokens y una evaluacion limitada a perplejidad sobre conjuntos de validacion pequenos. Resulta util como ejemplo de pipeline completo (LoRA, fusion, GGUF) y como banco de pruebas para tareas de continuacion de texto en chino tradicional, pero no esta validado para uso en produccion.

La arquitectura subyacente es la de Qwen3.5-0.8B, que el autor identifica como tipo `qwen35` en el archivo GGUF e incluye una torre de vision que permanece congelada durante el ajuste. La longitud de contexto no se especifica en la informacion disponible; el entrenamiento se realizo con una longitud maxima de 512 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5 (tipo `qwen35` en GGUF), con torre de vision congelada |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con maximo de 512 tokens) |
| Tipos de cuantizacion | Q8_0 (unica publicada) |
| Idiomas soportados | chino (zh), con enfasis en chino tradicional de Taiwan |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`senti-ime-0.8B-Q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B y aplica un ajuste LoRA restringido a las capas lineales del modelo de lenguaje, manteniendo congelada la torre de vision. Los hiperparametros declarados son r=32, alpha=64, dropout=0,05, learning rate 2e-4 con schedule cosine y 50 pasos de warmup, batch efectivo de 16 (4 x acumulacion de gradiente 4), longitud maxima de 512 tokens y precision bf16. El entrenamiento completo se ejecuto en una sola RTX A5000 en aproximadamente 8,5 minutos, con dos epocas, de las cuales se selecciono el checkpoint de la primera.

El corpus de entrenamiento no es publico y consta de dos componentes: 4.576 documentos generados por un modelo local de 27B, convertidos de simplificado a tradicional con OpenCC (perfil s2twp), sin emojis, con normalizacion de "臺" a "台" y deduplicacion; y 264 documentos escritos manualmente por Claude (unos 56.500 tokens), de los cuales 26 se reservaron para validacion y 238 se repitieron tres veces durante el entrenamiento. El total asciende a aproximadamente 1,1 millones de tokens, un volumen muy reducido que explica tanto la rapidez del ajuste como sus limitaciones de generalizacion.

## Capacidades

- Generacion y continuacion de texto en chino tradicional con grafia y usos propios de Taiwan.
- Continuacion de frases cortas a partir de un prefijo, orientada a autocompletado en teclados e IME.
- Generacion conversacional basica, heredada del modelo base.
- Capacidades potenciales de vision por la torre del modelo base, aunque el autor no las valida ni las menciona como funcionales en esta version.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al chino; no se documenta soporte de otros idiomas.
- Modo de razonamiento explicito (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Autocompletado en teclados e IME: el modelo recibe el texto ya escrito por el usuario y genera una continuacion de hasta 80 tokens, que es exactamente el escenario para el que fue entrenado y evaluado.
- Sugerencia de frases en aplicaciones de mensajeria: integrado en un cliente de chat, puede proponer terminaciones de una linea con estilo de chino tradicional taiwanes, reduciendo pulsaciones en movil.
- Prototipado de funciones de escritura asistida: sirve como banco de pruebas de bajo coste (775 MB, cabe en cualquier maquina) para validar interfaces de continuacion antes de invertir en modelos mayores.
- Investigacion sobre ajuste LoRA y conversion a GGUF: el repositorio documenta hiperparametros, tiempos, hardware y curvas de perplejidad, por lo que es util como referencia reproducible de un pipeline completo.
- Filtrado y normalizacion de texto en chino tradicional: aunque no es su funcion principal, el ajuste con OpenCC s2twp y la normalizacion de variantes lo hacen razonablemente alineado con la convencion de Taiwan para tareas de reescritura breve.
- Educacion y demos de modelos pequenos: con 0,8B parametros y Q8_0, se puede ejecutar en un portatil con llama.cpp para demostrar generacion de texto en local sin GPU dedicada.
- Pruebas de regresion de herramientas GGUF: util para verificar que un runtime concreto carga y ejecuta correctamente un modelo de arquitectura `qwen35` cuantizado.

## Benchmarks y rendimiento

El autor solo publica perplejidad de validacion, no benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

| Modelo | Perplejidad validacion generada (228 docs) | Perplejidad validacion manual (26 docs) |
|---|---|---|
| Base sin ajustar | 18,19 | 23,97 |
| Epoca 1 (seleccionada) | 8,18 | 14,78 |
| Epoca 2 | 8,06 | 19,39 |

La mejora en la validacion generada es sustancial (de 18,19 a 8,18), pero la validacion manual cuenta solo con 26 documentos y el autor advierte que las cifras oscilan y son solo orientativas. La epoca 2 empeora en la validacion manual, lo que se interpreta como sobreajuste. En la comparacion cualitativa de continuaciones (greedy, 80 tokens, 5 casos) el autor reporta que el modelo base producia bucles de repeticion, caracteres simplificados y respuestas estilo atencion al cliente, mientras que el ajustado genera frases mas fluidas y con grafia de Taiwan. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1 GB para el archivo Q8_0 de 775 MB, mas overhead de contexto y runtime; en la practica, menos de 2 GB.
- GPU recomendadas: cualquier GPU con 2 GB o mas de memoria; el autor entreno en una RTX A5000, pero la inferencia no requiere ese hardware.
- Cabe en GPU de consumo: si, en practicamente todas las GPU dedicadas modernas (RTX 3060, RTX 4060, RTX 4090, etc.) y tambien en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama y cualquier runtime compatible con GGUF y arquitectura `qwen35`. vLLM y TGI no se documentan para este artefacto.
- Latencia y throughput: no disponibles. El autor no realizo pruebas de carga con el runtime de llama.cpp, solo verificacion estructural del archivo GGUF.
- Nota importante: el autor advierte que el modelo no se ha cargado realmente en llama.cpp, por lo que la ejecucion efectiva no esta garantizada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| senti-ime-0.8B-GGUF | 752 M | no disponible | zh (tradicional) | Apache-2.0 | GGUF Q8_0 | Ajuste LoRA para IME, corpus de 1,1 M tokens |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | multilingue | Apache-2.0 | safetensors y derivados | Modelo generalista del que deriva; sin especializar en IME |
| Modelos de continuacion para IME en chino tradicional | no disponible | no disponible | zh | no disponible | no disponible | No se dispone de comparativas publicadas en la informacion proporcionada |

No se dispone de datos de benchmarks comparables con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El 95 % del corpus de entrenamiento es generado por un modelo de 27B y solo un 5 % es texto escrito manualmente, por lo que el estilo queda sesgado hacia el generador y la personalizacion es limitada.
- Con 0,8B parametros, las continuaciones largas pueden entrar en bucles de repeticion o desviarse del tema; el autor no garantiza correccion factual.
- La evaluacion se apoya en conjuntos de validacion muy pequenos (228 y 26 documentos) y en 5 continuaciones cualitativas con decodificacion greedy, insuficientes para conclusiones solidas.
- El modelo no se ha probado cargandolo en el runtime de llama.cpp; solo se valido la estructura del archivo GGUF. Puede fallar al ejecutarse.
- Durante la conversion a Q8_0, numpy emitio una advertencia de cast; se comprobo que los tensores contienen valores finitos, pero no se comparo numericamente la salida antes y despues de cuantizar.
- El soporte linguistico se limita al chino tradicional de Taiwan; no hay evidencia de buen rendimiento en chino simplificado ni en otros idiomas.
- La licencia Apache-2.0 permite uso comercial, pero al derivar del modelo base Qwen conviene revisar los terminos de dicho modelo base antes de desplegarlo en produccion.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento, por lo que no debe asumirse que las hereda de forma fiable.
- Riesgo de alucinacion y de sesgos: no evaluado por el autor; al ser un modelo pequeno y con corpus sintetico, no hay garantias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/baihufox/senti-ime-0.8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Archivo de pesos: `senti-ime-0.8B-Q8_0.gguf` (dentro del repositorio)
- Suma de verificacion SHA-256: `cb016791c4acec0d9f29aac76bb3bea08668d421004d77cdf5c8c02e90af5cf8`
- Ejemplos de continuacion: `continuations.json` (dentro del repositorio)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
