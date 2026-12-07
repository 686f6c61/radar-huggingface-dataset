# kstoyanov99/PortfolioFinQwen-27B-NVFP4

## Resumen

PortfolioFinQwen-27B-NVFP4 es un ajuste fino supervisado del modelo Qwen3.8-27B (familia de arquitectura `qwen3_5`) orientado a razonamiento financiero, mecanica de opciones y gestion de carteras con trazabilidad de evidencia. Lo desarrolla el usuario independiente kstoyanov99 y se publica como checkpoint experimental de investigacion bajo licencia Apache 2.0. El modelo parte del checkpoint base de Qwen y se adapta con ejemplos supervisados de decisiones financieras y correcciones mecanicas, sin RLHF declarado.

La relevancia practica esta en su empaquetado: se distribuye en dos variantes, un export completo en BF16 (unos 54,7 GB) y este export cuantizado NVFP4 (unos 19,8 GB) generado con NVIDIA ModelOpt 0.47.0 con grupo de cuantizacion de tamano 16. El modelo conserva 27.356.728.560 parametros logicos (aproximadamente 27,36B) en ambos formatos; el NVFP4 solo reduce el almacenamiento, no el numero de parametros. El pipeline declarado es `image-text-to-text` y conserva el procesador y los componentes de vision heredados, aunque la adaptacion y las evaluaciones publicadas se centran en texto.

El modelo no ejecuta operaciones, no proporciona datos de mercado en vivo ni establece capacidad de margen con brokers. Su proposito es servir como nucleo de razonamiento dentro de un flujo de investigacion de inversion, acompanado de un runtime multiagente separado que aporta herramientas, perspectivas independientes y registros de evidencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, familia `qwen3_5` (base Qwen3.8-27B) |
| Parametros totales | 27.356.728.560 (aproximadamente 27,36B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 (ModelOpt 0.47.0, group size 16); export BF16 completo disponible por separado |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (NVFP4 con configuracion ModelOpt en `config.json` y `hf_quant_config.json`); BF16 en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia `qwen3_5`, la misma identificacion de arquitectura que emplea la release base Qwen3.8. El ajuste se realizo mediante aprendizaje supervisado sobre ejemplos de decisiones financieras y correcciones mecanicas, segun declara el autor; no se documenta en la informacion disponible el volumen de tokens de entrenamiento, la composicion exacta del dataset, ni el uso de RLHF o DPO. El checkpoint resultante se exporto primero a BF16 completo y despues a NVFP4 mediante NVIDIA ModelOpt 0.47.0 con grupo de cuantizacion de tamano 16, manteniendo algunas capas a mayor precision segun las exclusiones registradas en la configuracion.

La innovacion tecnica destacable no esta en la arquitectura sino en el formato de despliegue: NVFP4 empaqueta dos valores de peso de 4 bits por byte, lo que reduce el footprint de almacenamiento a unos 19,8 GB frente a los 54,7 GB del BF16. Las escalas de cuantizacion son metadatos adicionales, no parametros aprendidos. El modelo conserva el procesador y los componentes de vision heredados del base, pero el autor no reclama ninguna capacidad multimodal nueva. La plantilla de chat incluida acepta `reasoning_effort` con valores `"low"`, `"medium"` y `"xhigh"` (por defecto), rechaza `"high"` y permite `enable_thinking=False` para modo sin razonamiento; se trata de controles por instruccion, no de presupuestos fijos de tokens de pensamiento.

## Capacidades

- Generacion de texto y razonamiento financiero: interpretacion de posiciones firmadas, conciliacion de flujos de caja y exposiciones, y razonamiento sobre estructuras de opciones conectadas.
- Razonamiento con modo thinking: la plantilla admite `reasoning_effort` en tres niveles y un modo sin razonamiento; los resultados publicados con thinking habilitado no son transferibles al modo sin thinking.
- Mecanica de opciones: el ajuste se entreno especificamente sobre mecanica de opciones y correcciones de calculo.
- Conciencia de evidencia: el modelo esta disenado para identificar cuando una suposicion o una fuente ausente cambia una decision.
- Soporte de tool calling / function calling: no documentado en la informacion disponible para este checkpoint; el runtime multiagente que lo acompana anade herramientas de forma externa.
- Soporte de agentes y razonamiento multi-paso: el modelo actua como nucleo de razonamiento dentro de un runtime multiagente separado que gestiona perspectivas y registros de evidencia.
- Capacidades multilingues: limitadas al ingles segun la metadata del repositorio.
- Capacidades especiales: vision heredada del base sin nueva capacidad reclamada; sin audio documentado.

## Casos de uso

- Investigacion de carteras con opciones: el modelo interpreta posiciones firmadas y concilia flujos de caja y exposiciones, lo que permite construir informes de exposicion neta a partir de datos estructurados de cartera.
- Revision de mecanica de opciones: dado un conjunto de posiciones conectadas, el modelo razona sobre estructuras y detecta errores mecanicos en los calculos, util como capa de validacion antes de enviar ordenes a un sistema externo.
- Analisis de documentos financieros: con el pipeline `image-text-to-text` heredado y el modo thinking, puede procesar preguntas sobre informes y tablas financieras, como muestran las evaluaciones sobre FinQA y TAT-QA.
- Deteccion de supuestos fragiles: el modelo esta entrenado para senalar cuando una suposicion o una fuente ausente cambia una decision, lo que lo hace util en flujos de revision de tesis de inversion.
- Nucleo de un sistema multiagente de gestion de carteras: integrado en el runtime del autor, aporta el razonamiento central mientras herramientas externas gestionan datos y perspectivas independientes.
- Despliegue en hardware NVIDIA con formato NVFP4: el export de 19,8 GB permite servir el modelo en SGLang sobre GPUs compatibles con NVFP4, reduciendo requisitos de memoria frente al BF16.
- Evaluacion de riesgos de aprobacion: la metrica de aprobaciones inseguras bajo el rubric del autor bajo de 9 a 4 en el conjunto de desarrollo, lo que sugiere uso como filtro de decisiones arriesgadas en revisiones internas.

## Benchmarks y rendimiento

Evaluacion de desarrollo sobre mecanica de carteras (160 peticiones congeladas, 11 clusters, mismo prompt y decodificacion en NVFP4):

| Metrica | Qwen3.8-27B NVFP4 original | PortfolioFinQwen-27B NVFP4 |
|---|---:|---:|
| Credito parcial semantico | 76,99% | 81,31% |
| Passes estrictos | 88 / 160 | 96 / 160 |
| Decisiones correctas | 137 / 160 | 147 / 160 |
| Campos numericos correctos | 414 / 560 | 438 / 560 |
| Aprobaciones inseguras bajo el rubric | 9 | 4 |

Evaluacion publica de preguntas financieras (250 FinQA y 250 TAT-QA, misma seleccion y scorers):

| Metrica | Qwen3.8-27B NVFP4 original | PortfolioFinQwen-27B NVFP4 |
|---|---:|---:|
| FinQA correctas | 141 / 250 (56,4%) | 132 / 250 (52,8%) |
| FinQA incorrectas / sin puntuar | 51 / 58 | 58 / 60 |
| TAT-QA respuestas exactas | 190 / 250 (76,0%) | 193 / 250 (77,2%) |
| TAT-QA F1 | 0,85644 | 0,85236 |
| TAT-QA incorrectas / sin puntuar | 58 / 2 | 53 / 4 |

En una suite de decision separada, el export NVFP4 obtuvo 45/45 passes estrictos en nivel basico y 44/45 en nivel dificil con thinking habilitado. Un protocolo de estres heredado con thinking deshabilitado solo alcanzo 2/30 passes estrictos (43,33% de credito parcial), por lo que los resultados con thinking no deben extrapolarse al modo sin razonamiento. Los resultados de FinQA usan puntuacion de respuesta final adaptada, no precision oficial de ejecucion de programas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 19,8 GB para el export NVFP4; aproximadamente 54,7 GB para el export BF16 completo.
- GPU recomendadas: NVIDIA DGX Spark es el entorno medido por el autor con SGLang 0.5.22, PyTorch 2.14.1+cu130 y Transformers 5.19.0; se requiere hardware NVIDIA compatible con NVFP4 para este export.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el footprint de 19,8 GB es compatible en capacidad con GPUs de consumo de 24 GB, pero no se documenta compatibilidad de runtime NVFP4 en esas tarjetas.
- Opciones de despliegue: SGLang (entorno medido); el autor advierte que no cualquier combinacion de wheels soporta este formato. No se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles; el autor indica explicitamente que las condiciones de hardware y runtime difieren entre ejecuciones y que no es un benchmark controlado de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PortfolioFinQwen-27B NVFP4 | 27,36B | No disponible | Finanzas, opciones, carteras | Apache 2.0 | Hugging Face (56 descargas) |
| Qwen3.8-27B (base) | 27,36B (mismo checkpoint base) | No disponible | Proposito general | Apache 2.0 | Hugging Face |
| Alternativas financieras de mismo tamano | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparacion directa disponible es contra el modelo base Qwen3.8-27B en NVFP4, que supera en la evaluacion de desarrollo de carteras pero rinde mejor en FinQA y en F1 de TAT-QA. No se dispone de datos de otros ajustes financieros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental de investigacion: no ejecuta operaciones, no proporciona datos de mercado en vivo ni establece capacidad de margen con brokers.
- Las evaluaciones de desarrollo usan 160 peticiones relacionadas agrupadas en 11 clusters, no 160 carteras reales independientes; los mecanismos de fallo de esta familia de tareas informaron la adaptacion, por lo que no constituyen un benchmark de generalizacion intacto.
- Resultados publicos mixtos: FinQA baja de 56,4% a 52,8% y el F1 de TAT-QA baja ligeramente (0,85644 a 0,85236), mientras que las respuestas exactas de TAT-QA mejoran (76,0% a 77,2%).
- El protocolo de estres con thinking deshabilitado solo logro 2/30 passes estrictos; el modo sin razonamiento requiere validacion separada antes de usarse en produccion.
- La puntuacion de FinQA es una adaptacion de respuesta final, no precision oficial de ejecucion de programas; los casos sin puntuar permanecen en los denominadores.
- Solo idioma ingles; no se documenta soporte multilingue.
- No se documenta la longitud de contexto soportada, lo que limita la planificacion de despliegues con documentos largos.
- La cuantizacion NVFP4 deja algunos modulos a mayor precision y exige un runtime compatible; combinaciones arbitrarias de versiones no estan garantizadas.
- Riesgo de alucinacion y sesgos: no documentados especificamente en la informacion disponible, pero aplicables a cualquier modelo de lenguaje en dominio financiero.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre decisiones de inversion; el modelo no sustituye asesoramiento financiero profesional.
- El repositorio no incluye datasets de entrenamiento, trazas de agentes, estados de optimizador ni credenciales.

## Enlaces

- Modelo NVFP4 en Hugging Face: https://huggingface.co/kstoyanov99/PortfolioFinQwen-27B-NVFP4
- Export BF16: https://huggingface.co/kstoyanov99/PortfolioFinQwen-27B-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Runtime multiagente de gestion de carteras: https://github.com/krisitown/multiagent-portfolio-management
