# g023/Ternary-Muse-Glimmer-1.5-30B-PTQ1_0

## Resumen
Ternary-Muse-Glimmer-1.5-30B-PTQ1_0 es una cuantizacion ternaria en formato GGUF del modelo original Muse-Glimmer-1.5-30B, publicada por el usuario g023 el 20 de diciembre de 2026. El modelo completo tiene 36.360.860.160 parametros y el repositorio ocupa 12,8 GB, lo que permite ejecutar un modelo de 36.000 millones de parametros en una GPU de consumo de 12 GB de VRAM. Emplea cuantizacion ternaria (esquema PTQ1_0) junto con un motor de inferencia propio que almacena sus parametros de decodificacion en el propio archivo GGUF bajo el prefijo `mg.sampler.*`.

La relevancia tecnica del artefacto no esta tanto en los pesos como en el motor v3 que acompanan: incorpora decodificacion con atencion en tensor cores, un mecanismo de anti-repeticion DRY activado por defecto y un presupuesto de razonamiento, con mediciones publicadas sobre la tasa de bucles degenerados, la precision en GSM8K, la fidelidad respecto al modelo bf16 original y el rendimiento en contexto largo de hasta 163.840 tokens. Es, por tanto, un ejemplo atipico de ficha de cuantizacion: el autor publica los datos negativos y las tecnicas que no funcionaron.

El modelo esta orientado a conversacion y decodificacion de texto autoregresiva, bajo licencia Apache 2.0 y formato compatible con endpoints. La model card no documenta idiomas soportados, datos de entrenamiento ni arquitectura interna del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo (no se detalla la arquitectura interna del modelo base en la informacion disponible) |
| Parametros totales | 36.360.860.160 |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | Hasta 163.840 tokens medidos en el motor v3; por defecto 32.000 tokens |
| Tipos de cuantizacion | Ternaria PTQ1_0 (pesos ternarios) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (motor propio con metadatos `mg.sampler.*`) |

Metadatos adicionales del repositorio: 1.138 descargas, 0 likes, tamano del repo 12,8 GB, pipeline no disponible, etiquetas `gguf`, `endpoints_compatible`, `region:us`, `conversational`.

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni la composicion del dataset del modelo original Muse-Glimmer-1.5-30B, ni si hubo RLHF, DPO u otra fase de alineamiento. Lo que si documenta es el proceso de cuantizacion: los pesos del modelo bf16 original se han convertido a ternario mediante un esquema PTQ1_0, y el autor indica que se trata de su tercer intento.

El trabajo tecnico descrito se centra en el motor de decodificacion v3 mas que en el entrenamiento. Respecto a la version v2 cambian los valores por defecto de muestreo (temperatura 1,1 frente a 0,6; top-k 64 frente a 40; top-p 0,95; min-p 0) y se activa anti-repeticion DRY con multiplicador 0,8, base 1,75 y longitud permitida 2. Se anaden tambien atencion de prefill ejecutada en tensor cores y un presupuesto de razonamiento que corta cadenas circulares y las convierte en respuesta final. Segun el autor, los logits del motor v3 son bit-identicos a los de v2 en 200 posiciones medidas, de modo que las mejoras provienen del muestreo y del presupuesto de razonamiento, no de cambios en los pesos.

Se documentan dos experimentos descartados: una correccion de deriva en el flujo residual mediante correcciones de bajo rango en forma cerrada, que mejoro cada capa por separado en datos retenidos pero empeoro la salida global (KL 0,344 a 0,387; top-1 82,7 % a 81,8 %), y la edicion de neuronas de repeticion en la FFN, que no redujo los bucles (24/96 antes, 27/96 silenciando las 2 principales, 24/96 silenciando las 16). El autor atribuye los bucles al propio modelo bf16 original, que predice el token de bucle el 91 % de las veces dentro de los bucles de la version ternaria, y concluye que deben corregirse en decodificacion.

## Capacidades
- Generacion de texto conversacional multi-turno con ventana de contexto que alcanza 163.840 tokens en el motor publicado.
- Razonamiento en modo "effort low" y "effort high", con presupuesto de razonamiento configurable.
- Aritmetica basica de problemas verbales (GSM8K) con precision modesta: 36/64 en effort low y 37/64 en effort high con presupuesto de razonamiento.
- Decodificacion determinista con `--temp 0`, recomendada solo con DRY activado.
- Ajuste de parametros de muestreo embebidos en el GGUF, lo que permite reproducir los valores por defecto del autor sin configuracion externa.
- Soporte de contexto largo verificado con la prueba de aguja en el pajar hasta 160.193 tokens.
- No hay informacion sobre soporte de tool calling, function calling, agentes, vision, audio u otras capacidades especiales.
- La model card menciona "effort mix" en los prompts de evaluacion, lo que sugiere control de esfuerzo de razonamiento, pero no se detalla la interfaz.
- Capacidades multilingues: no disponibles.

## Casos de uso
- Despliegue local en GPU de consumo: con 10,42 GB de VRAM a contexto de 32.000 tokens y 12,17-12,45 GB a contexto maximo, el modelo cabe integro en una RTX 3060 de 12 GB. Sirve para prototipar asistentes conversacionales en estaciones de trabajo sin GPU de datacenter.
- Procesamiento de documentos extensos: el modelo mantiene coherencia con agujas colocadas a distintas profundidades en prompts de 30.193, 100.193 y 160.193 tokens. Es util para resumen o recuperacion sobre contratos, informes tecnicos o bases de documentacion largas, aceptando que un prompt de 160k tarda unos 601 segundos en prefill.
- Asistencia conversacional con presupuesto de razonamiento acotado: en effort high con presupuesto activado, las tasas de finalizacion suben de 82/96 a 94/96 (96 respondidas) en las mediciones del autor. Es adecuado para entornos donde interesa una respuesta siempre, aunque provenga de un razonamiento truncado.
- Evaluacion de tecnicas de decodificacion sobre pesos ternarios: el artefacto incluye comparativas controladas de temperatura, top-k, DRY y greedy sobre 96 prompts retenidos, con significacion estadistica calculada. Util como referencia reproducible para investigadores que comparan esquemas de cuantizacion agresiva.
- Generacion de borradores en pipelines de baja latencia: a 29,3 tok/s en profundidad de unos 1.000 tokens y 22,8 tok/s a 100.000, el throughput es compatible con flujos interactivos donde la calidad se valida aguas abajo. La propia model card recomienda tratar las salidas como borradores.
- Despliegue en infraestructura con servidores compatibles con endpoints: la etiqueta `endpoints_compatible` indica que el GGUF puede servirse en runtimes de inferencia estandar compatibles con Hugging Face. No se especifican los runtimes exactos.
- Comparacion de fidelidad frente al modelo bf16: las metricas KL 0,344 y top-1 de 82,7 % sobre secuencias genericas, y KL 0,257 con top-1 de 83,6 % sobre trazas de chat, permiten decidir si la perdida de precision respecto al original es aceptable para una tarea concreta.

## Benchmarks y rendimiento

Calidad frente al original bf16 (mismos pesos que v2):

| Metrica | Valor |
|---|---|
| Generico (16 secuencias retenidas de wiki, codigo y chat; 32.752 tokens): KL / top-1 / perplejidad (bf16 = 5,04) | 0,344 / 82,7 % / 6,39 |
| Trazas de chat (20.470 tokens): KL / top-1 | 0,257 / 83,6 % |
| Logits del motor v3 frente a v2 (200 posiciones) | identicos bit a bit |

Bucles degenerados y finalizacion (96 prompts retenidos de chat, maximo 2.048 tokens nuevos; bucle = menos de la mitad de 8-gramas distintos en los ultimos 256 tokens):

| Decodificacion | Bucles / 96 | Finalizados / 96 |
|---|---|---|
| seed 11, valores v2 (T 0,6, k 40) | 13 | 80 |
| seed 11, T 1,1 y k 64 sin DRY | 2 | 88 |
| seed 11, valores v3 por defecto | 0 | 89 |
| seed 13, valores v2 | 12 | 82 |
| seed 13, valores v3 por defecto | 0 | 86 |
| seed 13, valores v3 con presupuesto de razonamiento | 0 | 94 (96 respondidas) |
| seed 11, greedy sin DRY | 24 | no disponible |
| seed 11, greedy con DRY | 2 | 90 |

Significacion declarada: bucles de 13 a 0 (p = 0,00016) y de 12 a 0 (p = 0,00034), y 25/192 frente a 0/192 en ambos seeds (p = 2,6e-8). Finalizacion en seed 13: 82 frente a 94 con presupuesto de razonamiento (p = 0,003).

GSM8K (64 problemas de test, seed 7, ultimo numero de la respuesta):

| Configuracion | Correctos |
|---|---|
| Effort low, valores v2 | 36/64 |
| Effort low, valores v3 | 36/64 |
| Effort low, greedy | 34/64 |
| Effort high, v3 sin presupuesto de razonamiento | 33/64 (9 alcanzaron el tope) |
| Effort high, v3 con presupuesto de razonamiento | 37/64 (1 alcanzo el tope) |

Rendimiento medido en una RTX 3060 de 12 GB:

| Metrica | Valor |
|---|---|
| Carga | 1,8 s con cache de paginas |
| VRAM | 10,42 GB a 32k de contexto; 12,17 / 12,45 GB a 163.840 tokens con `-c max` |
| Prefill | 620 tok/s (prompt de 512), 616 tok/s (1.024), 487 tok/s (30k), 334 tok/s (100k), 266 tok/s (160k) |
| Decodificacion, 1 secuencia | 29,3 tok/s a profundidad ~1k, 22,8 tok/s a 100k, 20,2 tok/s a 160k |

Aguja en el pajar (frase de acceso oculto en wikitext-2, respuesta greedy en effort low, motor a contexto maximo): recuperacion 3/3 a 30.193 tokens en profundidades 0,1 / 0,5 / 0,9 con 296 tok/s de prefill (102 s) y 26,7 tok/s de decodificacion; recuperacion correcta a 30.193 tokens en profundidad 0,5 con 478 tok/s de prefill (63 s); 2/2 a 100.193 tokens en profundidades 0,25 y 0,75 con 334 tok/s (300 s) y 22,8 tok/s; 1/1 a 160.193 tokens en profundidad 0,5 con 266 tok/s (601 s) y 20,2 tok/s. El autor aclara que se trata de una ejecucion por fila y que la prueba demuestra funcionamiento extremo a extremo del contexto, no una tasa de recuperacion.

La atencion de prefill en tensor cores multiplica por 1,64 el rendimiento a 30k (297 a 487 tok/s) frente al motor v2, con salida identica en tokens greedy y KL de 1,6e-4. Las filas de 100k y 160k se midieron con la primera version del kernel y son ligeras subestimaciones.

## Requisitos de hardware
- VRAM para inferencia: 10,42 GB con contexto de 32.000 tokens; 12,17 a 12,45 GB para el contexto maximo de 163.840 tokens.
- GPU recomendadas: el unico dato empirico publicado corresponde a una NVIDIA RTX 3060 de 12 GB. No se han publicado mediciones en A100, H100, RTX 4090 ni otros modelos.
- GPU de consumo: si cabe en GPUs consumer de 12 GB o mas, segun la medicion en RTX 3060. Con 8 GB de VRAM no hay datos que confirmen que quepa.
- Opciones de despliegue: motor propio del autor distribuido con el GGUF, con parametros de muestreo embebidos bajo `mg.sampler.*`, soporte de `-c max` y `--temp 0`, y etiqueta `endpoints_compatible`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, por lo que la compatibilidad con esos runtimes no esta confirmada.
- Latencia y throughput estimados: 29,3 tok/s de decodificacion a profundidad ~1k, 22,8 a 100k y 20,2 a 160k con una secuencia; prefill de 620 tok/s a 512 tokens y 266 tok/s a 160k. Un prompt de 160k consume unos 601 segundos solo en prefill.

## Comparativa con modelos similares

| Aspecto | Ternary-Muse-Glimmer-1.5-30B-PTQ1_0 (ternario) | Original bf16 Muse-Glimmer-1.5-30B | v2 del motor (mismos pesos) |
|---|---|---|---|
| Parametros | 36.360.860.160 | no disponible en la ficha | 36.360.860.160 |
| Contexto | 163.840 tokens medidos | no disponible | 163.840 tokens |
| Calidad (perplejidad generica) | 6,39 | 5,04 | 6,39 |
| Bucles en 96 prompts (seed 11) | 0 | no disponible | 13 |
| GSM8K effort low | 36/64 | no disponible | 36/64 |
| Licencia | Apache 2.0 | no disponible | Apache 2.0 |
| Repo | 12,8 GB en GGUF | no disponible | no disponible |

No hay en la informacion proporcionada otros modelos cuantizados comparables (por ejemplo, otras cuantizaciones 1-bit o ternarias de modelos de ~30B), por lo que la comparativa se limita al original bf16 y a la version v2 del motor.

## Limitaciones y advertencias
- Perdida de fidelidad frente al original bf16: perplejidad de 6,39 frente a 5,04 en secuencias genericas y top-1 de 82,7 %, con KL de 0,344. El autor recomienda tratar las salidas como borradores.
- Riesgo alto de alucinacion en hechos y precision numerica: la degradacion medida respecto al original es sustancial y no se han publicado evaluaciones factuales independientes.
- Bucles degenerados: es el problema principal. Con los valores v2 del motor se midieron 13/96 y 12/96 prompts con bucle. Pueden heredarse del modelo original (que predice el token de bucle el 91 % de las veces dentro de los bucles ternarios) y se agravan con la cuantizacion.
- Modo greedy: `--temp 0` es determinista pero produce 24/96 bucles sin DRY y 2/96 con DRY. Si se usa, DRY debe permanecer activado.
- Razonamiento circular en effort alto: el modelo puede razonar en circulo ("Wait ... actually ...") sin repetir texto literal. El presupuesto de razonamiento convierte esos casos en respuestas, pero esas respuestas provienen de razonamiento cortado; en GSM8K con effort alto, 9 de 19 respuestas forzadas fueron correctas frente a 28 de 45 no forzadas. Conviene aumentar `-n` en problemas dificiles.
- Coste del contexto largo: el prefill es limitado por atencion; un prompt de 160k tarda minutos (601 s medidos) y a 100k el prefill es de 300 s.
- Cobertura multilingue desconocida: la model card no declara idiomas, por lo que no hay garantia de calidad fuera de los idiomas de entrenamiento.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales declaradas, pero no se especifican terminos del modelo original mas alla del enlace a su ficha.
- Evaluaciones con muestras pequenas: las metricas de bucles y GSM8K usan 96 prompts y 64 problemas; la prueba de aguja en el pajar es una ejecucion por fila. La significacion estadistica se aporta solo para bucles, finalizacion y algunas comparaciones de GSM8K.
- Pipeline no disponible: el campo de pipeline del Hub esta vacio y el modelo se describe solo como conversacional, sin tarea estandar asignada.
- Compatibilidad de runtimes no confirmada: no hay datos de funcionamiento en vLLM, llama.cpp, Ollama ni TGI.
- La model card no describe sesgos conocidos, restricciones de seguridad ni filtros de contenido.

## Enlaces
- Pagina del modelo en Hugging Face: https://huggingface.co/g023/Ternary-Muse-Glimmer-1.5-30B-PTQ1_0
- Modelo original citado por el autor: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
