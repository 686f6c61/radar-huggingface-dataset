# loetmacht/Qwen4-35B-A3B-Smaug-Dial-exl3-5.13-basalt

## Resumen

Qwen4-35B-A3B-Smaug-Dial-exl3-5.13-basalt es un empaquetado en formato basalt de un modelo derivado de Qwen4-35B-A3B, el modelo Mixture-of-Experts de Alibaba Qwen. La cadena de derivacion pasa por un ajuste de Abacus.AI (Smaug-Qwen4-35B-A3B-Uncensored-Dial) que modifica el comportamiento de rechazo del modelo base mediante una edicion quirurgica de pesos, seguido de una cuantizacion EXL3 a 5,13 bits por peso realizada por el usuario unidaikon, y finalmente una conversion al formato basalt llevada a cabo por loetmacht.

El interes tecnico del artefacto reside en tres capas: la arquitectura MoE subyacente (35B parametros totales, 3B activos por token, segun la nomenclatura A3B), la tecnica de "dial de rechazo" que incrusta el control de rechazos en 80 tensores de down-projection de expertos dejando el resto de pesos identicos al original, y la cuantizacion EXL3 de 5,13 bpw con calibracion auto-generada. El pack final ocupa 45 GB en un unico fichero.

Es relevante para quienes necesitan desplegar un modelo de gran tamano con comportamiento de rechazo atenuado en hardware de gama profesional, manteniendo una fidelidad casi identica al BF16 editado (perplejidad 8,187 frente a 8,192 en WikiText-2, acuerdo top-1 del 93,1 % y KLD medio de 0,029). La licencia Apache 2.0 heredada facilita su uso comercial, aunque el modelo no cuenta con descargas ni validacion comunitaria en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, base Qwen4-35B-A3B |
| Parametros totales | 35B (segun nomenclatura del modelo base) |
| Parametros activos | 3B por token (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 5,13 bits por peso (bpw) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | basalt (pack unico de 45 GB; backbone 25,17 GB + tabla ngram 20,80 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts con 35B parametros totales y 3B activos por token. Sobre el se aplico el ajuste Smaug-Dial de Abacus.AI, que segun la model card incrusta un "dial de rechazo" en 80 tensores de down-projection de expertos, manteniendo el resto de pesos bit a bit identicos al original. Este enfoque permite modular la tendencia del modelo a rechazar peticiones sin reentrenar la red completa.

La cuantizacion EXL3 (ExLlamaV3 v1.7.0) se realizo a 5,13 bpw con calibracion auto-generada de 384 secuencias de 4096 tokens. Posteriormente, la conversion a formato basalt se hizo con la herramienta `convert.py --exl3` del repositorio jesdga/basalt (licencia MIT), aplicando dos parches locales. El pack resultante incluye una tabla ngram de 20,80 GB, presumiblemente para decodificacion especulativa o asistida por ngramas, lo que explica el rendimiento medido de 201 tok/s en decodificacion.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se detalla la innovacion de atencion o el esquema de enrutamiento de expertos mas alla de la designacion MoE.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B.
- Comportamiento de rechazo modulado mediante el dial Smaug-Dial, orientado a reducir negativas ante peticiones que el modelo base rechazaria.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.
- Decodificacion acelerada mediante tabla ngram incluida en el pack basalt y MTP draft (multi-token prediction) segun la seccion de velocidad.

## Casos de uso

- Despliegue de un MoE de 35B en hardware de gama profesional: el pack basalt de 45 GB y la cuantizacion EXL3 a 5,13 bpw permiten cargar el modelo en GPUs con 48 GB o mas, con un rendimiento medido de 201 tok/s en decodificacion sobre RTX PRO 6000.
- Investigacion sobre alineacion y control de rechazos: el dial incrustado en 80 tensores de down-projection permite estudiar como se modula la negativa del modelo sin alterar el resto de pesos, util para experimentos de interpretabilidad.
- Generacion de contenido creativo sin filtros excesivos: el ajuste "uncensored" reduce los rechazos en tareas de escritura creativa, ficcion o roleplay donde el modelo base podria negarse.
- Evaluacion comparativa de tecnicas de cuantizacion: la model card aporta metricas de fidelidad (perplejidad, top-1, KLD) que permiten comparar EXL3 frente a BF16 en un mismo modelo, util para pipelines de compresion.
- Prototipado de asistentes conversacionales de dominio abierto: la ventana de contexto no esta documentada, pero la arquitectura MoE con 3B activos reduce el coste computacional por token, adecuado para servicios de chat con throughput alto.
- Benchmarking de motores de inferencia: el pack basalt y la tabla ngram permiten medir el rendimiento de la decodificacion especulativa frente a motores como vLLM o llama.cpp en el mismo modelo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perplejidad (WikiText-2) | 8,187 (BF16 editado: 8,192) |
| Acuerdo top-1 de token | 93,1 % |
| KLD medio | 0,029 |
| Velocidad de decodificacion | 201 tok/s (RTX PRO 6000, basalt engine, MTP draft, prompt de 41 tokens, arranque en frio) |

Nota: las metricas de KLD y top-1 se miden contra el BF16 editado (Smaug-Dial), no contra el Qwen4-35B-A3B original; el efecto del dial de rechazo no esta incluido en estas cifras. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el pack basalt ocupa 45 GB en disco (backbone 25,17 GB + tabla ngram 20,80 GB); se requiere al menos esa cantidad de memoria para cargarlo completo.
- GPU recomendadas: RTX PRO 6000 (medida en la model card), A100 80 GB, H100, y en general GPUs con 48 GB o mas.
- Cabe en GPU de consumo: no con el pack completo de 45 GB; las RTX 4090 (24 GB) no pueden alojar el modelo sin offloading o una cuantizacion adicional.
- Opciones de despliegue: motor basalt (formato nativo del pack); no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: 201 tok/s de decodificacion en RTX PRO 6000 con MTP draft y prompt de 41 tokens; no se aportan datos de prefill ni de throughput en lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Smaug-Dial-exl3-5.13-basalt (este) | 35B totales / 3B activos | no disponible | basalt EXL3 5,13 bpw | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |
| abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Dial | 35B totales / 3B activos | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |
| unidaikon/Qwen4-35B-A3B-Uncensored-Dial-exl3-5.13bpw | 35B totales / 3B activos | no disponible | EXL3 5,13 bpw | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes mas alla de las metricas de fidelidad de cuantizacion aportadas por el autor.

## Limitaciones y advertencias

- El ajuste "uncensored" reduce los rechazos del modelo base; esto puede aumentar el riesgo de generar contenido inapropiado, sesgado o danino en produccion sin capas adicionales de moderacion.
- Riesgo de alucinacion inherente al modelo base; no se aportan evaluaciones de factualidad.
- Las metricas de fidelidad (KLD, top-1) se miden contra el BF16 editado, no contra el original, por lo que no cuantifican el efecto del dial de rechazo.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto; estos datos son imprescindibles antes de un despliegue en produccion.
- El formato basalt es poco comun y depende del motor basalt; la portabilidad a otros motores de inferencia no esta confirmada.
- El pack incluye una tabla ngram de 20,80 GB que infla el tamano total; sin ella el backbone es de 25,17 GB, pero se desconoce si el motor funciona sin la tabla.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la cadena de atribucion y las condiciones de los componentes intermedios.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: sin validacion comunitaria ni pruebas independientes.

## Enlaces

- Hugging Face: https://huggingface.co/loetmacht/Qwen4-35B-A3B-Smaug-Dial-exl3-5.13-basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Ajuste Smaug-Dial: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Dial
- Cuantizacion EXL3 intermedia: https://huggingface.co/unidaikon/Qwen4-35B-A3B-Uncensored-Dial-exl3-5.13bpw
- Herramienta de conversion basalt: https://github.com/jesdga/basalt
