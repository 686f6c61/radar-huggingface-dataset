# elephant-kokkiri/kecco-midm2-mini-v1-gguf

## Resumen

Kecco Midm-2.0-Mini v1 (GGUF) es una version cuantizada en formato GGUF del modelo kecco-midm2-mini-v1, un ajuste fino orientado a la correccion de errores gramaticales en coreano (GEC) sobre el modelo base K-intelligence/Midm-2.0-Mini-Instruct de KT Corporation. Con 2.305.517.312 parametros (aproximadamente 2,31 mil millones), esta pensado para inferencia offline tanto en CPU como en GPU mediante llama.cpp, LM Studio y la aplicacion de escritorio Kecco.

El modelo resuelve un problema concreto: corregir con ediciones minimas oraciones en coreano escritas por aprendices de coreano como segunda lengua (L2), atendiendo a gramatica, particulas, terminaciones verbales y adjetivales, conjugacion, ortografia, espaciado y eleccion de palabras. La salida debe preservar el significado original y el nivel de habla (해요/합쇼/해), y devolver el texto sin cambios si ya es coreano aceptable.

Su relevancia actual radica en la distribucion de pesos cuantizados listos para produccion local: se ofrecen dos variantes (Q4_K_M de 1,33 GB y Q8_0 de 2,34 GB) con metricas reportadas sobre el benchmark KoLLA v2, lo que permite ejecutar el modelo en equipos de 8 a 16 GB de RAM. El repo tiene licencia MIT y el modelo base tambien es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base K-intelligence/Midm-2.0-Mini-Instruct; transformer no confirmado en la informacion disponible) |
| Parametros totales | 2.305.517.312 (~2,31B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de llama-server usa -c 1024) |
| Tipos de cuantizacion | Q4_K_M, Q8_0 (referencia bf16 del modelo base) |
| Idiomas soportados | coreano (ko) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna en la informacion disponible. El modelo es un ajuste fino sobre K-intelligence/Midm-2.0-Mini-Instruct (KT Corporation, licencia MIT), de aproximadamente 2,31 mil millones de parametros, especializado en correccion gramatical de coreano como L2. La model card define un prompt de sistema especifico que instruye al modelo a realizar ediciones minimas, preservar el nivel de habla y devolver el texto sin cambios cuando ya es correcto.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas como RLHF o DPO. La innovacion practica destacable es la publicacion de pesos GGUF calibrados y evaluados, con instrucciones de ejecucion para llama-server que requieren desactivar la insercion automatica de tokens BOS/EOS mediante `--override-kv`, dado que el prompt incluye explicitamente `<|begin_of_text|>`.

## Capacidades

- Generacion de texto conversacional en coreano.
- Correccion de errores gramaticales (GEC) en coreano para aprendices L2.
- Correccion de particulas, terminaciones verbales y adjetivales, conjugacion, ortografia, espaciado y eleccion de palabras con ediciones minimas.
- Preservacion del nivel de habla (해요/합쇼/해) y del significado original.
- Capacidad de devolver la entrada sin cambios si ya es coreano aceptable.
- Compatibilidad con llama.cpp, LM Studio y la aplicacion Kecco.
- Inferencia offline en CPU y GPU.
- No se menciona soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Correccion de redaccion de estudiantes de coreano como L2: el modelo recibe una oracion con errores y devuelve una version corregida con ediciones minimas, preservando el nivel de habla, lo que lo hace adecuado para plataformas de aprendizaje de idiomas.
- Asistente integrado en aplicaciones de escritorio: mediante llama.cpp o la aplicacion Kecco, el modelo puede corregir texto en local sin conexion a internet, util en entornos con privacidad de datos.
- Revision de textos en herramientas de escritura: integrado como paso de posprocesado en editores, corrige particulas y espaciado en coreano antes de publicar.
- Procesamiento por lotes en CPU: con `-np 4` en llama-server y Q4_K_M se reportan 277 ms por oracion en CPU, adecuado para corregir grandes volumenes de oraciones sin GPU.
- Evaluacion de sistemas GEC: al incluir metricas KoLLA v2 y tasas de falsos positivos en entradas sin error, puede usarse como referencia o componente en pipelines de evaluacion de correccion gramatical.
- Filtrado de ruido en datasets coreanos: el modelo puede normalizar y corregir oraciones de aprendices antes de usarlas para entrenar otros modelos.
- Aplicaciones educativas en movilidad: los pesos Q4_K_M de 1,33 GB caben en portatiles de 8 a 16 GB, permitiendo correccion en tiempo real en entornos sin GPU.

## Benchmarks y rendimiento

| Metricas | Valor |
|---|---|
| KoLLA v2 Core F0.5 (Q4_K_M) | 0.5956 (99,2% del bf16) |
| KoLLA v2 Core F0.5 (Q8_0) | ~0.600 |
| KoLLA v2 Core F0.5 (bf16, referencia) | 0.6005 |
| No-Error FPR (Q4_K_M) | 12,85% |
| No-Error FPR (Q8_0) | ~12,1% |
| No-Error FPR (bf16, referencia) | 12,05% |
| Rendimiento Q4_K_M en CPU | 277 ms/oracion con `-np 4` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria estimada: Q4_K_M ocupa 1,33 GB de pesos; Q8_0 ocupa 2,34 GB.
- Equipos recomendados: portatiles o escritorios con 8 a 16 GB de RAM para Q4_K_M; 16 GB o mas para Q8_0.
- GPU: no se especifican GPU concretas; el modelo esta pensado para CPU y GPU via llama.cpp.
- Compatibilidad con GPU de consumo: los pesos Q4_K_M y Q8_0 caben en tarjetas con 4 GB o mas de VRAM, aunque no se aportan mediciones de VRAM de ejecucion.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio y la aplicacion Kecco.
- Latencia: 277 ms por oracion en CPU con Q4_K_M y `-np 4`.
- Configuracion de servidor de referencia: `-c 1024 -t 8 -np 1`, desactivando BOS/EOS automaticos con `--override-kv`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GEC coreano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kecco-midm2-mini-v1-gguf (Q4_K_M) | ~2,31B | no disponible | KoLLA v2 Core F0.5: 0.5956 | MIT | Hugging Face (GGUF) |
| kecco-midm2-mini-v1 (bf16) | ~2,31B | no disponible | KoLLA v2 Core F0.5: 0.6005 | MIT | Hugging Face (safetensors) |
| Midm-2.0-Mini-Instruct | no disponible | no disponible | no disponible | MIT | Hugging Face |

No se dispone de datos sobre otros modelos GEC de coreano en la informacion proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo y su base.

## Limitaciones y advertencias

- Solo soporta coreano (ko); no esta pensado para otros idiomas.
- La tasa de falsos positivos en entradas sin error es del 12,85% en Q4_K_M y ~12,1% en Q8_0, lo que implica que aproximadamente una de cada ocho oraciones correctas podria ser modificada.
- El modelo esta especializado en GEC; su uso como modelo generativo general no se ha validado en la informacion disponible.
- No se detalla la longitud de contexto; el ejemplo de ejecucion usa 1024 tokens, lo que puede limitar entradas largas.
- La cuantizacion Q4_K_M pierde aproximadamente un 0,8% en KoLLA v2 Core F0.5 respecto al bf16; para mayor fidelidad se recomienda Q8_0.
- Requiere desactivar manualmente la insercion de BOS/EOS en llama.cpp, ya que el prompt incluye `<|begin_of_text|>` de forma explicita.
- No se han publicado detalles de sesgos del modelo ni evaluaciones adicionales.
- La licencia MIT permite uso comercial, pero el repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que su validacion en produccion es limitada.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/elephant-kokkiri/kecco-midm2-mini-v1-gguf
- Modelo original: https://huggingface.co/elephant-kokkiri/kecco-midm2-mini-v1
- Modelo base: K-intelligence/Midm-2.0-Mini-Instruct
