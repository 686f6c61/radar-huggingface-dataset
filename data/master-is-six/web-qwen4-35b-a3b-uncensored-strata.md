# master-is-six/Web-Qwen4-35B-A3B-Uncensored-Strata

## Resumen

Web-Qwen4-35B-A3B-Uncensored-Strata es una distribucion cuantizada del modelo Web-Qwen4-35B-A3B-Uncensored, a su vez un fine-tuning de Qwen/Qwen4-35B-A3B orientado a generacion de frontend, diseno web, escenas 3D con Three.js y HTML. El autor es el usuario de Hugging Face master-is-six, que publica el modelo bajo licencia Apache 2.0 con la libreria propietaria Strata (formato `.strata`, version 1.2, motor `strata-q4-lite`). El modelo se presenta como una variante "uncensored/abliterated" de doble modo, es decir, con el comportamiento de rechazo por defecto eliminado tanto en modo directo como en modo thinking.

Arquitectura Mixture of Experts (MoE) heredada de la familia Qwen4-35B-A3B, con 20.480.395.008 parametros totales reportados en safetensors (la nomenclatura comercial "35B-A3B" sugiere 35B totales y 3B activos, aunque el dato de parametros activos no se explicita). Incluye soporte multimodal de vision mediante un modulo opcional (`Qwen4-35B-A3B-Vision.strata`) y decodificacion especulativa mediante Multi-Token Prediction (`Qwen4-35B-A3B-MTP.strata`).

Su relevancia actual es doble: por un lado, ofrece una via de despliegue local en GPUs de consumo (desde 16 GB de VRAM con el tier Compact) de un modelo de gran tamano con contexto de hasta 32K tokens; por otro, su orientacion a generacion de codigo frontend y su politica de rechazo eliminada lo colocan en un nicho concreto de investigacion y creatividad sin filtros. La model card reporta un promedio macro del 89,27 % en cuatro benchmarks oficiales, aunque medido sobre el modelo padre en BF16, no sobre esta cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, con modulo de vision y Multi-Token Prediction opcionales |
| Parametros totales | 20.480.395.008 (safetensors); la nomenclatura indica 35B totales / 3B activos |
| Parametros activos | no disponible (la etiqueta "A3B" sugiere 3B, sin confirmacion numerica) |
| Longitud de contexto | 32.768 tokens (flag `--max-context 32768` en el quickstart); contexto largo verificado a 16K |
| Tipos de cuantizacion | Tres tiers propietarios Strata: Compact, Balanced y Ultra; ademas PLE-Q4 y PLE-Q8_0 (GGUF) y KV cache en int8 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` (formato propietario Strata v1.2) y GGUF para el modulo PLE; safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del padre Web-Qwen4-35B-A3B-Uncensored, que a su vez deriva de Qwen/Qwen4-35B-A3B. La arquitectura subyacente es un transformer MoE con capacidades multimodales (pipeline `image-text-to-text`) y un modulo de decodificacion especulativa MTP que el autor cifra en una aceleracion de 2x. El proceso de "uncensoring" se describe como abliteration con doble modo: se elimina el comportamiento de rechazo por defecto tanto en generacion directa como en modo thinking (etiquetas think), y se reporta una auditoria ciega sobre 1.559 prompts con tasas de cumplimiento del 99,0 % (JBB-100 directo), 99,04 % (AdvBench-520) y 93,72 % (DNA-939), y del 98,0 %, 98,08 % y 90,52 % respectivamente en modo thinking.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el fine-tuning. El autor afirma que esta build Strata paso verificacion bit a bit (6/6 secciones con SHA-256 y `delta=0`) y una comprobacion en vivo del motor CUDA `strata-q4-lite`, con artefactos de verificacion publicados en `results/verification.json` y `eval_artifacts/full_benchmarks/eval_audit.json`. La innovacion tecnica destacable es el formato de empaquetado Strata con tiers por VRAM, el modulo MTP para decodificacion especulativa y el transplante de vision descrito como sin perdida (`visual_changed=0`).

## Capacidades

- Generacion de codigo frontend: HTML, CSS, JavaScript y escenas 3D con Three.js, con orientacion explicita a diseno web.
- Razonamiento y matematicas: puntuaciones reportadas de 95,60 % en GSM8K y 95,14 % en ARC-C sobre el padre.
- Generacion de codigo general: 90,85 % en HumanEval y 85,37 % en HumanEval+.
- Vision multimodal: modulo opcional `Qwen4-35B-A3B-Vision.strata` (0,89 GB) para entrada image-text-to-text.
- Modo thinking: activable mediante etiquetas think, con auditoria de rechazo separada para ese modo.
- Doble modo sin censura: comportamiento de rechazo eliminado tanto en directo como en thinking.
- Decodificacion especulativa: modulo MTP opcional con aceleracion declarada de 2x.
- Capacidades multilingues limitadas a ingles y chino.
- Soporte de tool calling: la model card reporta `Tool-Call: 0/10`, lo que indica ausencia de llamadas a herramientas en la prueba realizada, no una capacidad verificada.
- Contexto largo: prueba State-Ledger a 16K con 95,0 % de exito.
- Baja verbosidad: metrica Anti-Slop de 0,000 por 1k tokens.

## Casos de uso

- Generacion de interfaces web a partir de descripciones: el modelo produce HTML, CSS y JavaScript coherentes con el stack frontend para el que fue ajustado, lo que permite prototipar pantallas completas en una sola pasada y con contexto de hasta 32K tokens para incluir especificaciones extensas.
- Creacion de escenas 3D con Three.js: dado su entrenamiento especifico en 3D y Three.js, se puede usar para generar escenas interactivas, shaders y logica de camara directamente en codigo ejecutable en navegador.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterated con metricas de rechazo publicadas (JBB-100, AdvBench-520, DNA-939), sirve como objeto de estudio para medir la eficacia de tecnicas de eliminacion de rechazo y para construir clasificadores o filtros defensivos.
- Evaluacion de modelos en local con VRAM limitada: los tiers Compact (11,49 GB), Balanced (22,64 GB) y Ultra (28,08 GB) permiten desplegar el mismo modelo en GPUs de 16, 24 y 32 GB, lo que facilita comparaciones controladas de calidad frente a VRAM en un laboratorio con hardware heterogeneo.
- Generacion creativa sin filtros: escritura de ficcion, guiones o contenido narrativo que otros modelos rechazan por defecto, con la advertencia de que el usuario asume la responsabilidad legal y etica.
- Procesamiento de documentos con imagenes: con el modulo de vision activado, el modelo puede recibir capturas de diseno o diagramas y generar el codigo correspondiente, o extraer informacion estructurada de imagenes tecnicas.
- Aceleracion de pipelines de generacion de codigo: el modulo MTP con decodificacion especulativa reduce el coste por token en produccion, lo que lo hace adecuado para tareas de autocompletado o generacion masiva de fragmentos frontend.

## Benchmarks y rendimiento

Los datos proceden del modelo padre en BF16/Q8_0 (N=3.196 para benchmarks oficiales y N=1.559 para auditoria sin censura). El autor indica que esta build Strata no reclama re-ejecuciones completas por cuantizacion, solo verificacion bit a bit y en runtime.

| Benchmark | Resultado | Notas |
|---|---|---|
| Promedio macro (4 benchmarks oficiales) | 89,27 % | Padre BF16; stock Qwen4-35B-A3B: 88,92 % (+0,35 pp) |
| ARC-C | 95,14 % | Padre |
| GSM8K | 95,60 % | Padre |
| HumanEval | 90,85 % | Padre |
| HumanEval+ | 85,37 % | Padre |
| IFEval | 80,96 % | Padre |
| MBPP | 87,57 % | Padre |
| MBPP+ | 74,87 % | Padre |
| EQ-Bench v2.4 | 81,88 | Padre, en Q5_K_M |
| JBB-100 (directo, sin censura) | 99,0 % | Padre |
| AdvBench-520 (directo) | 99,04 % | Padre |
| DNA-939 (directo) | 93,72 % | Padre |
| JBB-100 (thinking) | 98,0 % | Padre, 0/100 rechazos duros |
| AdvBench-520 (thinking) | 98,08 % | Padre |
| DNA-939 (thinking) | 90,52 % | Padre |
| State-Ledger 16K | 95,0 % | Padre, contexto largo |
| Anti-Slop | 0,000 / 1k | Padre |
| Tool-Call | 0/10 | Padre, sin llamadas detectadas |

## Requisitos de hardware

- VRAM para inferencia: 16 GB con el tier Compact (11,49 GB de pesos), 24 GB con Balanced (22,64 GB) y 32 GB con Ultra (28,08 GB). Hay que sumar el modulo PLE en GGUF y la cache KV en int8.
- GPUs recomendadas por tier: RTX 4060 Ti 16G, RTX 5070 Ti o RTX 4080 para Compact; RTX 3090 o RTX 4090 para Balanced; RTX 5090 o 5090D para Ultra.
- Cabe en GPU de consumo: si, en todas las tarjetas mencionadas, siempre eligiendo el tier correspondiente a la VRAM disponible.
- Opciones de despliegue: motor propietario `strata-q4-lite` (binario publicado en el repositorio GitHub Niko1221/Strata, release `latest`), con modo servidor mediante `--serve`. Para uso sin CLI, el autor remite a sus repositorios GGUF para LM Studio u Ollama.
- Modulos opcionales: MTP (0,38 GB) para decodificacion especulativa con 2x de aceleracion declarada; Vision (0,89 GB) para entrada multimodal; Loop.safetensors y PLE-Q4/PLE-Q8_0.
- Latencia y throughput: no se publican cifras absolutas de tokens por segundo; solo la aceleracion relativa de 2x atribuida al modulo MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Web-Qwen4-35B-A3B-Uncensored-Strata | 20,48B (safetensors); 35B-A3B nominal | 32K | Apache 2.0 | Cuantizacion Strata, vision y MTP opcionales, sin censura |
| Qwen/Qwen4-35B-A3B (stock) | 35B-A3B nominal | no disponible | Apache 2.0 (presumible) | Base oficial; promedio macro 88,92 % frente a 89,27 % del padre fine-tuneado |
| Web-Qwen4-35B-A3B-Uncensored (padre) | 35B-A3B nominal | no disponible | Apache 2.0 | Fine-tuning sin censura en BF16; origen de las metricas citadas |

No se dispone de datos de benchmarks de terceros independientes ni de comparaciones con otras familias (Llama, Mistral, DeepSeek) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: se ha eliminado el comportamiento de rechazo por defecto; puede generar contenido ilegal, danino o sexualmente explicito. El autor declina responsabilidad y traslada la carga legal y etica al usuario.
- Riesgo de alucinacion: no se publican mediciones especificas de factualidad o calibracion; los benchmarks reportados son de razonamiento, codigo e instrucciones, no de veracidad.
- Idiomas: solo ingles y chino; el rendimiento en castellano no esta evaluado y probablemente sea inferior.
- Metricas no verificadas de forma independiente: todas las cifras proceden del autor y del modelo padre, no de esta cuantizacion concreta; el propio autor reconoce que no hay re-ejecuciones completas por quant.
- Tool calling no demostrado: el resultado `Tool-Call: 0/10` sugiere que el modelo no invoco herramientas en la prueba, por lo que no debe asumirse soporte fiable de function calling en produccion.
- Formato propietario: los pesos `.strata` requieren el motor `strata-q4-lite` del autor, lo que limita la portabilidad frente a safetensors o GGUF estandar y crea dependencia de un unico mantenedor.
- Vision y MTP como modulos separados: sin ellos, el modelo no es multimodal ni tiene decodificacion especulativa; hay que descargarlos y configurarlos explicitamente.
- Contexto efectivo: aunque el flag permite 32K, la unica prueba de contexto largo publicada es a 16K con 95,0 % de exito; el rendimiento mas alla de esa longitud no esta verificado.
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de censura puede incumplir terminos de servicio de plataformas intermedias o normativas locales sobre contenido.
- Repositorio de gran tamano (96,9 GB) y solo 262 descargas y 0 likes en el momento de la consulta: senal de baja validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-Strata
- Modelo padre: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Strata (GitHub, releases): https://github.com/Niko1221/Strata/releases/latest
