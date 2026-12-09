# Nanbeige/Nanbeige4.3-3B-Dflash2

## Resumen

Nanbeige4.3-3B-Dflash2 es un modelo borrador (draft model) de decodificacion especulativa publicado por Nanbeige, el laboratorio chino responsable de la familia Nanbeige. No es un modelo de chat autonomo: es un acelerador que se acopla al modelo objetivo Nanbeige4.3-3B (3B parametros no de embedding, hasta 512K de contexto) para reducir la latencia de decodificacion sin alterar la distribucion de salida. Emplea la arquitectura DFlash 2, un esquema de difusion por bloques con verificacion sin perdida integrado en SGLang y vLLM.

El modelo borrador tiene 872 millones de parametros en BF16 (1,63 GiB) y una ventana de contexto de hasta 524.288 tokens, alineada con el modelo objetivo. En cada paso de verificacion propone un bloque de 8 tokens (1 token ancla mas 7 tokens borrador), que el modelo objetivo acepta o rechaza en bloque. Su entrenamiento esta orientado prioritariamente a cargas agenticas de horizonte largo: ingenieria de software, interaccion con terminal, uso de herramientas y flujos ofimaticos multi-turno.

Su relevancia practica es directa: permite acelerar el serving de Nanbeige4.3-3B en produccion manteniendo exactamente la misma calidad de salida, con un coste de memoria adicional inferior a 2 GiB. La licencia Apache 2.0 facilita su adopcion comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel (5 capas de atencion completa, convolucion agrupada y selector de candidatos de bajo rango) |
| Parametros totales | 872.445.184 (872M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 524.288 tokens (512K) |
| Tipos de cuantizacion | BF16 (unico formato publicado para el borrador; el modelo objetivo dispone de BF16, FP8, INT8, INT4 y GGUF) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 1,63 GiB) |

## Arquitectura y entrenamiento

El borrador DFlash 2 es un modelo de difusion por bloques que predice varios tokens a la vez en lugar de generar uno por paso. Consta de 5 capas de atencion completa combinadas con una convolucion agrupada y un selector de candidatos de bajo rango. Extrae representaciones de las capas objetivo con identificadores [1, 10, 22, 32, 40] sobre las 44 capas desenrolladas del modelo objetivo, lo que le permite condicionar sus propuestas al estado interno de Nanbeige4.3-3B. El tamano de bloque es 8: un token ancla mas 7 tokens borrador por cada paso de verificacion.

El entrenamiento esta ajustado de forma explicita a cargas agenticas de horizonte largo (SWE, terminal, tool use, ofimatica) sin sacrificar el rendimiento en chat general, matematicas y codigo. La verificacion es sin perdida: el modelo objetivo valida cada bloque y la distribucion de salida final coincide exactamente con la de Nanbeige4.3-3B. No se han publicado en la informacion disponible detalles sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Aceleracion de decodificacion especulativa sin perdida sobre Nanbeige4.3-3B en SGLang y vLLM.
- Propuesta de bloques de 8 tokens con verificacion en bloque por parte del modelo objetivo.
- Optimizado para cargas agenticas multi-turno de contexto largo: SWE, terminal, uso de herramientas y flujos ofimaticos.
- Mantiene la longitud de aceptacion en chat general, matematicas y codigo.
- Soporte de contexto hasta 512K tokens, coherente con el modelo objetivo.
- Idiomas: ingles y chino (heredados del modelo objetivo).
- No genera respuestas finales por si mismo: su salida es siempre verificada por Nanbeige4.3-3B.

## Casos de uso

- Serving de alta concurrencia: desplegar Nanbeige4.3-3B con el borrador DFlash2 en vLLM o SGLang para aumentar el throughput de tokens por segundo en produccion manteniendo la misma calidad de salida.
- Reduccion de latencia en agentes de codigo: en pipelines de ingenieria de software automatizada, el borrador esta afinado para SWE y terminal, por lo que la longitud de aceptacion se mantiene alta en trayectorias largas de edicion y ejecucion.
- Asistentes ofimaticos multi-turno: flujos de cowork y ofimatica con contexto extenso se benefician de la ventana de 512K tokens y del ajuste agentico del borrador.
- Chat de atencion al cliente: conversaciones multi-turno con contexto largo aceleradas sin cambiar el comportamiento del modelo objetivo.
- Razonamiento matematico en produccion: cargas de GSM8K, MATH-500 o AIME mantienen longitudes de aceptacion superiores a 5 tokens, lo que reduce la latencia percibida en asistentes de resolucion de problemas.
- Evaluacion e investigacion en decodificacion especulativa: referencia practica para medir longitudes de aceptacion por dominio y comparar estrategias de borrador en SGLang y vLLM.
- Despliegue en hardware modesto: al anadir solo 1,63 GiB en BF16, el coste de memoria del borrador es asumible junto al modelo objetivo en GPUs de gama alta de consumo.

## Benchmarks y rendimiento

Longitud de aceptacion agrupada (accept length) del borrador DFlash2 sobre Nanbeige4.3-3B. Un valor mas alto implica mas tokens aceptados por paso de verificacion y, por tanto, mayor aceleracion.

| Categoria | Benchmark | Longitud de aceptacion |
|---|---|---|
| Matematicas | GSM8K | 6,15 |
| Matematicas | MATH-500 | 5,76 |
| Matematicas | AIME 2025 | 5,22 |
| Codigo | MBPP | 6,12 |
| Codigo | LiveCodeBench | 5,82 |
| Codigo | HumanEval | 5,51 |
| Chat | MT-Bench | 4,20 |
| Chat | Arena-Hard | 3,73 |
| Chat | Alpaca | 2,96 |
| Global | Overall | 4,49 |
| Agentico | GDPval (Office) | 4,97 |
| Agentico | SWE | no disponible (tabla truncada en la informacion proporcionada) |

No se han publicado en la informacion disponible datos de speedup end-to-end en tokens por segundo ni resultados de benchmarks de calidad del modelo objetivo.

## Requisitos de hardware

- Memoria del borrador: 1,63 GiB en BF16, adicionales a la memoria del modelo objetivo Nanbeige4.3-3B.
- VRAM total estimada: depende del formato del modelo objetivo; en BF16 el conjunto requiere aproximadamente 6-7 GiB mas overhead de KV cache para contexto largo.
- GPU recomendadas: A100, H100 o H200 para serving de produccion con contexto de 512K; RTX 4090 o L40S viables para el modelo objetivo en cuantizacion INT4 o FP8 junto al borrador en BF16.
- Cabe en GPU de consumo: si, con el modelo objetivo cuantizado (INT4 o GGUF) y el borrador en BF16, en GPUs de 24 GiB o superiores.
- Motores de despliegue soportados: SGLang y vLLM (los unicos indicados por el autor para la verificacion sin perdida).
- Latencia y throughput: no disponibles en la informacion proporcionada; la aceleracion depende de la longitud de aceptacion por dominio (entre 2,96 y 6,15 tokens por paso de verificacion en los benchmarks publicados).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Motores |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Dflash2 | 872M (borrador) | 512K | Difusion por bloques, draft especulativo | Apache 2.0 | SGLang, vLLM |
| EAGLE-3 (borradores tipicos) | variable segun modelo base | depende del objetivo | Draft autoregresivo con cabezas | variable | vLLM, SGLang, TGI |
| Medusa | cabezas adicionales sobre el objetivo | depende del objetivo | Multi-cabeza especulativa | variable | vLLM |
| Lookahead decoding | sin modelo extra | depende del objetivo | Decodificacion paralela sin borrador | no aplica | implementaciones de investigacion |

La comparacion cuantitativa de longitud de aceptacion frente a EAGLE-3 o Medusa no esta disponible en la informacion proporcionada. La ventaja estructural de DFlash2 es su enfoque de difusion por bloques con 8 tokens por paso y su ajuste especifico a cargas agenticas.

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona acoplado a Nanbeige4.3-3B; no puede usarse para generar respuestas finales por si mismo.
- Solo soportado en SGLang y vLLM; no hay soporte documentado para llama.cpp, Ollama o TGI.
- Solo se publica en BF16; no hay versiones cuantizadas del borrador, lo que anade 1,63 GiB fijos de VRAM.
- Idiomas limitados a ingles y chino, heredados del modelo objetivo.
- La aceleracion varia mucho por dominio: la longitud de aceptacion cae a 2,96 en Alpaca frente a 6,15 en GSM8K, por lo que el speedup en chat generico es menor.
- Los datos de benchmarks agenticos estan incompletos en la informacion disponible (la tabla de SWE aparece truncada).
- Riesgo de alucinacion y sesgos: los hereda del modelo objetivo Nanbeige4.3-3B; el borrador no los corrige ni los amplifica, ya que la verificacion es sin perdida.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero conviene verificar la licencia y los terminos del modelo objetivo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validacion externa aun muy limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-Dflash2
- Modelo objetivo (BF16): https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Modelo objetivo FP8: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-FP8
- Modelo objetivo INT8: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-INT8
- Modelo objetivo INT4: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-INT4
- Modelo objetivo GGUF: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF
- Blog de DFlash 2: https://inco.ai/blog/dflash2/
- Organizacion en Hugging Face: https://huggingface.co/Nanbeige
- Organizacion en ModelScope: https://modelscope.cn/organization/nanbeige
- GitHub: https://github.com/Nanbeige/
- Twitter/X: https://x.com/nanbeige
- Discord: https://discord.gg/H6pNjbt8Ad
