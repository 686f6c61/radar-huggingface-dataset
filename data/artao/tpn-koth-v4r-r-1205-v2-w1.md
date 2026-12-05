# artao/tpn-koth-v4r-r-1205-v2-w1

## Resumen

`artao/tpn-koth-v4r-r-1205-v2-w1` es una cuantizacion GGUF en formato Q4_K_M del modelo base HuggingFaceTB/SmolLM2-135M-Instruct, publicada por el usuario artao dentro del ecosistema True Performance Network (TPN). Se trata de una entrada participante en el concurso "King of the TPN" (identificador `koth-v4r-r-1205`, version 2), generada a partir del repositorio fuente `artao/c53-1` en el commit `2d467c2`. El modelo resultante conserva la arquitectura del SmolLM2-135M-Instruct original, un transformer decoder-only de 134.515.008 parametros, pero empaquetado como fichero GGUF cuantizado para inferencia eficiente en CPU y GPU de gama baja.

La relevancia de esta ficha es limitada pero concreta: se trata de una variante cuantizada de un modelo pequeno (135M parametros) pensada para entornos con restricciones severas de memoria, con una medicion declarada de 550.912 KB de memoria GPU en inferencia y una fidelidad respecto al original de 95,7 % en retencion de predicciones (KL media 0,0435). No es un modelo nuevo ni un fine-tuning con capacidades adicionales: es una compresion del SmolLM2-135M-Instruct que hereda sus capacidades y limitaciones.

El contexto de publicacion (diciembre de 2026, cero descargas y cero likes en el momento de la consulta) sugiere un artefacto de evaluacion interno del circuito TPN mas que un modelo destinado a adopcion general. Aun asi, resulta util como referencia de como se documenta una cuantizacion con metricas de fidelidad KL y evaluacion con lm-eval, y como ejemplo de despliegue de un modelo conversacional minimo en formato GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M-Instruct) |
| Parametros totales | 134.515.008 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base SmolLM2-135M-Instruct soporta contexto largo, pero la model card no lo declara) |
| Tipos de cuantizacion | Q4_K_M (unico formato publicado en el repo) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (`SmolLM2-135M-Instruct-Q4_K_M.gguf`) |
| Tamano del repo | 0,1 GB |
| Memoria GPU medida | 550.912 KB |
| Modelo base | HuggingFaceTB/SmolLM2-135M-Instruct (commit `12fd25f`) |
| Fuente de la cuantizacion | `artao/c53-1` @ `2d467c23201c0a8bb508e5619c9742e6314d0cc7` |
| Metodo de cuantizacion | Imatrix (tag `imatrix` en Hugging Face) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del SmolLM2-135M-Instruct de Hugging Face, un transformer decoder-only de 135M parametros entrenado por Hugging Face para generacion de texto y uso conversacional. Esta publicacion no introduce cambios arquitectonicos: es una cuantizacion Q4_K_M del checkpoint original, realizada con el metodo de importance matrix (imatrix), que ajusta los factores de cuantizacion por capa segun la sensibilidad de los pesos a las activaciones. El resultado es un fichero GGUF de aproximadamente 0,1 GB que puede ejecutarse con llama.cpp y derivados.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO en esta publicacion concreta; esos detalles pertenecen a la model card del SmolLM2-135M-Instruct original y no se reproducen aqui. La innovacion tecnica destacable de esta ficha es la documentacion de fidelidad: la model card reporta una comparacion token a token contra el modelo base en F16, con KL media de 0,0435, retencion del 95,7 % de las predicciones del original y un incremento de perplejidad del 3,6 %. Ademas, se reporta una puntuacion KL de 0,2375 nats en el percentil 99 sobre el corpus privado del concurso (KL score 0,7886), metrica distinta de la KL media de la seccion de fidelidad.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del SmolLM2-135M-Instruct.
- Razonamiento basico y respuesta a instrucciones de complejidad baja, limitado por el tamano de 135M parametros.
- Generacion de codigo muy simple y completado de fragmentos cortos; no es fiable para tareas de programacion no triviales.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada; el modelo base no lo declara de forma destacada y esta cuantizacion no anade capacidades.
- Soporte de agentes y razonamiento multi-paso: no disponible; el tamano y la ausencia de entrenamiento especifico para agentes lo hacen poco adecuado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles; el modelo es exclusivamente de texto.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere que el artefacto puede servirse a traves de la infraestructura de endpoints de Hugging Face, aunque no se detalla el contrato exacto.

## Casos de uso

- Prototipado rapido de chatbots en local: el modelo cabe en 550 MB de memoria GPU y puede ejecutarse en cualquier portatil con llama.cpp u Ollama, lo que lo hace util para validar pipelines conversacionales antes de escalar a modelos mayores.
- Clasificacion y etiquetado de texto ligero: tareas de categorizacion de frases cortas, deteccion de intencion o extraccion de entidades en entornos con CPU exclusiva y sin GPU dedicada.
- Generacion de respuestas en asistentes embebidos: integracion en dispositivos de borde (Raspberry Pi, routers, electrodomesticos) donde el presupuesto de memoria es de unos pocos cientos de megabytes.
- Filtrado y preprocesado en pipelines de datos: generacion de resumenes de una linea, reescritura de consultas o normalizacion de texto antes de pasarlo a un modelo mayor en una arquitectura en cascada.
- Educacion y demostraciones: ejemplo didactico de cuantizacion GGUF con metricas de fidelidad KL, util para ensenar el impacto de Q4_K_M frente a F16 en un modelo pequeno.
- Pruebas de regresion de infraestructura de inferencia: modelo de referencia para validar el rendimiento de servidores llama.cpp, vLLM o TGI con un artefacto de tamano minimo y comportamiento conocido.
- Evaluacion comparativa dentro del circuito TPN: uso como candidato "King of the TPN" para medir fidelidad y puntuacion KL frente a otras cuantizaciones del mismo modelo base.

## Benchmarks y rendimiento

| Benchmark | Puntuacion | ± stderr | Setting | Fecha |
|---|---:|---:|---|---|
| Fluid Knowledge · Q4_K_M | 1,9 | – | 0-shot | 2026-12-02 |

| Check de fidelidad | Comparado con | Cuantizacion | KL media | Retencion | Perplejidad | Fecha |
|---|---|---|---:|---:|---:|---|
| Comparison | SmolLM2-135M-Instruct @ `12fd25f` | Q4_K_M | 0,0435 | 95,7 % | +3,6 % | 2026-11-17 |

Datos adicionales reportados en la model card: KL de 0,2375 nats en P99 y KL score de 0,7886 sobre el corpus privado del concurso. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 550 MB segun la medicion declarada (550.912 KB) con Q4_K_M; en la practica, un presupuesto de 1 GB cubre el modelo y el contexto.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo esta pensado para ejecucion en CPU y en GPU de gama baja. Funciona en GTX 1050 Ti, GTX 1650, RTX 3050 y superiores; tambien en A100 o H100, aunque el modelo no aprovecha su capacidad.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU discreta e incluso en iGPU con memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, llama-cpp-python, servidores compatibles con GGUF (koboldcpp, text-generation-webui). vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que se recomienda llama.cpp para este artefacto.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; con 135M parametros y Q4_K_M se espera decenas de tokens por segundo en CPU moderna y cientos en GPU, pero no hay medicion publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| `artao/tpn-koth-v4r-r-1205-v2-w1` | 134,5M | No disponible | GGUF Q4_K_M | No disponible | Cuantizacion de SmolLM2-135M-Instruct; KL media 0,0435 |
| HuggingFaceTB/SmolLM2-135M-Instruct | 135M | No disponible en esta ficha | safetensors | Apache 2.0 (segun el modelo base, no confirmado aqui) | Modelo original en F16; referencia de fidelidad |
| Qwen2.5-0.5B-Instruct | 494M | 32.768 tokens | safetensors, GGUF | Apache 2.0 | Alternativa de mayor tamano con mejor rendimiento general |
| Llama 3.2 1B Instruct | 1,24B | 131.072 tokens | safetensors, GGUF | Llama 3.2 Community License | Alternativa mas capaz, requiere mas memoria |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al heredar el modelo base, es probable que arrastre sesgos del corpus de entrenamiento de SmolLM2, pero no se detallan.
- Riesgo de alucinacion: alto en proporcion al tamano del modelo; con 135M parametros la generacion de hechos verificables es poco fiable.
- Limitaciones de contexto e idioma: la longitud de contexto no se declara en esta publicacion y los idiomas soportados no estan disponibles; no se debe asumir cobertura multilingue sin verificar el modelo base.
- Restricciones de licencia: la licencia no esta disponible en la model card de esta publicacion; antes de uso comercial debe consultarse la licencia del modelo base SmolLM2-135M-Instruct y del repositorio fuente `artao/c53-1`.
- Caveat de produccion: la cuantizacion Q4_K_M introduce una desviacion medible (KL media 0,0435, +3,6 % de perplejidad); para tareas sensibles a la fidelidad exacta debe usarse el checkpoint F16 original.
- El modelo tiene cero descargas y cero likes en el momento de la consulta, lo que sugiere ausencia de validacion independiente por parte de la comunidad.
- La fecha de creacion (2026-12-05) y la nomenclatura del concurso indican que es un artefacto de evaluacion, no un modelo con soporte o mantenimiento garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/artao/tpn-koth-v4r-r-1205-v2-w1
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Repositorio fuente de la cuantizacion: https://huggingface.co/artao/c53-1
- TPN Workbench: https://bench.trueperformancenetwork.com
- Modelos TPN Workbench en Hugging Face: https://huggingface.co/models?other=tpn-workbench
