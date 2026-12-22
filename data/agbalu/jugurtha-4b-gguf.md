# agbalu/Jugurtha-4B-GGUF

## Resumen

Jugurtha-4B-GGUF es la distribucion cuantizada en formato GGUF de Jugurtha-4B, un modelo de lenguaje causal de 4.326.350.848 parametros (aproximadamente 4,3 mil millones) desarrollado por el usuario agbalu y presentado como el primer modelo fundacional con ajuste de instrucciones para kabyle (taqbaylit, codigo `kab`, escritura latina) con razonamiento nativo en cadena de pensamiento. El modelo base es agbalu/Jugurtha-4B y esta pensado para ejecutarse en hardware de consumo, dispositivos edge, LM Studio y Ollama.

La relevancia del proyecto es doble: por un lado cubre una lengua con muy poca representacion en modelos abiertos (bereber/amazigh en variante kabyle), y por otro ofrece un modo de razonamiento conmutable (etiquetas think) que permite alternar entre respuestas directas y cadenas de pensamiento internas en taqbaylit. El repositorio GGUF incluye tres cuantizaciones (Q4_K_M, Q5_K_M y Q8_0) con tamanos de 2,6 GB, 3,0 GB y 4,3 GB respectivamente. La licencia es la AƔBALU Community Model License 1.0, gratuita solo para uso personal, educativo, de investigacion y comunitario no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (causal-lm); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 4.326.350.848 (aproximadamente 4,3 mil millones) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (2,6 GB), Q5_K_M (3,0 GB), Q8_0 (4,3 GB) |
| Idiomas soportados | Kabyle (kab, taqbaylit), ingles (en), frances (fr) |
| Licencia | AƔBALU Community Model License 1.0 (licencia "other"; uso comercial sujeto a acuerdo de pago) |
| Formato de pesos | GGUF (repositorio de 21,1 GB en total) |

## Arquitectura y entrenamiento

El modelo es un transformer causal de aproximadamente 4,3 mil millones de parametros orientado a generacion de texto conversacional. La model card no detalla el numero de capas, dimensiones, mecanismo de atencion ni la composicion del dataset de entrenamiento; toda esa informacion remite al repositorio del modelo base agbalu/Jugurtha-4B.

La innovacion destacada por el autor es el soporte nativo de razonamiento en cadena de pensamiento en taqbaylit, activable o desactivable mediante etiquetas think (en Ollama con `--think=true`/`--think=false` y `/set think` o `/set nothink`; en LM Studio con un interruptor de razonamiento). El prompt de chat usa la plantilla estilo ChatML con marcadores `<|im_start|>` y `<|im_end|>`. No se especifica en la informacion disponible si hubo RLHF, DPO u otras fases de alineacion, ni el volumen de tokens de entrenamiento.

## Capacidades

- Generacion de texto conversacional multi-turno en kabyle, ingles y frances.
- Razonamiento en cadena de pensamiento (modo thinking) conmutable en tiempo de ejecucion; el razonamiento interno se produce en taqbaylit.
- Resolucion de problemas aritmeticos y de logica sencillos (la model card muestra como ejemplo "Acḥal i d 25 x 4?").
- Ajuste de instrucciones (instruction-tuned) con formato de chat ChatML.
- Compatibilidad con endpoints y con las interfaces de Ollama y LM Studio.
- No se mencionan soporte de tool calling, function calling, agentes, vision, audio ni otras modalidades en la informacion disponible.

## Casos de uso

- Asistentes en kabyle para comunidades hablantes: el modelo permite conversaciones en taqbaylit con respuestas directas o con razonamiento explicito, util para educacion y divulgacion en una lengua con escaso soporte en IA.
- Traduccion y mediacion linguistica kabyle-ingles-frances: al cubrir los tres idiomas, puede emplearse para reescribir, resumir o adaptar contenidos entre ellos, siempre con revision humana por el riesgo de alucinacion.
- Investigacion en NLP de lenguas minorizadas: sirve como linea base cuantizada y reproducible para evaluar tecnicas de ajuste de instrucciones y razonamiento en bereber/amazigh.
- Despliegue local en portatiles de 8 GB o mas: con la cuantizacion Q4_K_M (2,6 GB) puede ejecutarse en Ollama o LM Studio para prototipos personales y educativos sin GPU dedicada.
- Tutoria educativa de matematicas basicas: el modo thinking en taqbaylit permite mostrar el paso a paso de operaciones sencillas, adecuado para materiales didacticos comunitarios.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece Q4_K_M, Q5_K_M y Q8_0 para medir el impacto de la cuantizacion en calidad de razonamiento (el autor afirma que Q8_0 iguala la precision BF16 en benchmarks).
- Generacion de contenido divulgativo en kabyle: borradores de articulos o publicaciones para medios comunitarios, con edicion posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card afirma que la cuantizacion Q8_0 presenta "identica precision en benchmarks que BF16" y menciona velocidades de 40-70 tok/s en Apple Silicon y CUDA con GPU Offload al maximo, pero no incluye cifras de MMLU, HumanEval, GSM8K ni de evaluaciones multilingues.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB con Q4_K_M (2,6 GB de pesos), 3,5-4,5 GB con Q5_K_M (3,0 GB) y 5-6 GB con Q8_0 (4,3 GB), segun el contexto y el offload.
- El autor indica que Q4_K_M cabe en portatiles de 8 GB o mas; Q5_K_M se recomienda para sistemas de 16 GB o mas en razonamiento complejo.
- GPU recomendadas: no se especifican modelos concretos; el autor menciona Apple Silicon y CUDA con GPU Offload al maximo.
- Cabe en GPU de consumo: si, con Q4_K_M y Q5_K_M en tarjetas de 8 GB o mas (por ejemplo, gama RTX 4060/4070 en adelante), aunque no hay datos verificados en la informacion proporcionada.
- Opciones de despliegue: Ollama (ejecucion directa desde Hugging Face con `hf.co/agbalu/Jugurtha-4B-GGUF`), LM Studio, llama.cpp (`llama-cli` con `-ngl 99`).
- Latencia y throughput: 40-70 tok/s en Apple Silicon y CUDA segun el autor; sin datos adicionales de latencia.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones oficiales con otros modelos en la informacion proporcionada. Como referencia estructural, se puede senalar que Jugurtha-4B compite en la categoria de modelos de ~4B cuantizados en GGUF para ejecucion local, pero cualquier comparacion de rendimiento con alternativas como Qwen, Llama o Gemma de tamano similar no esta respaldada por datos disponibles.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Jugurtha-4B-GGUF | ~4,3B | No disponible | AƔBALU Community Model License 1.0 (no comercial sin acuerdo) | Kabyle + en + fr, razonamiento conmutable |
| Alternativas ~4B GGUF (Qwen, Llama, Gemma) | ~3-4B | No disponible en esta ficha | Variables | Multilingues generales; sin soporte kabyle destacado |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al ser un modelo entrenado en parte con datos de una lengua minorizada, la cobertura y calidad pueden ser desiguales segun el dominio.
- Riesgo de alucinacion: como todo modelo causal de ~4B, puede generar contenido incorrecto, especialmente en kabyle, donde los datos de entrenamiento son escasos.
- Limitaciones de idioma: solo kab, en y fr; el rendimiento fuera de estos idiomas no esta garantizado.
- Longitud de contexto: no disponible; no debe asumirse una ventana amplia.
- Restricciones de licencia: la AƔBALU Community Model License 1.0 solo permite uso personal, educativo, de investigacion y comunitario no comercial; el uso empresarial, servicios de pago, trabajo para clientes y salidas monetizadas requieren un acuerdo comercial de pago (contacto: abderahmane.ainouche.ai@gmail.com). Los terminos del modelo base tambien aplican.
- Caveat de produccion: el modelo esta orientado a hardware de consumo; no hay datos publicados de benchmarks, contexto ni estabilidad en cargas de produccion.
- El repositorio GGUF ocupa 21,1 GB en total, aunque cada fichero cuantizado es mucho menor.

## Enlaces

- Repositorio GGUF: https://huggingface.co/agbalu/Jugurtha-4B-GGUF
- Modelo base: https://huggingface.co/agbalu/Jugurtha-4B
- Licencia: https://huggingface.co/agbalu/Jugurtha-4B-GGUF/blob/main/LICENSE-MODEL
- Contacto comercial: abderahmane.ainouche.ai@gmail.com
