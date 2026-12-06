# MrTwinCharge/LFM2.5-1.2B-Instruct-ft-Q4_0-GGUF

## Resumen

LFM2.5-1.2B-Instruct-ft-Q4_0-GGUF es una cuantizacion GGUF en formato Q4_0 puro de un ajuste fino mediante LoRA sobre el modelo LiquidAI/LFM2.5-1.2B-Instruct, desarrollado por el usuario MrTwinCharge como proyecto de clase universitaria orientado a la ejecucion de un LLM en un SoC con FPGA (placa Ultra96-V2). El modelo base pertenece a la familia LFM2.5 de Liquid AI, una arquitectura de tipo transformer hibrido disenada para inferencia eficiente en el edge, con aproximadamente 1.170 millones de parametros.

El ajuste fino se realizo con LoRA fusionado posteriormente en los pesos base y cuantizado con `llama-quantize --pure` a Q4_0. Los datos de entrenamiento combinan las particiones publicas de entrenamiento de HellaSwag y ARC (Easy y Challenge), formateadas como preguntas de opcion multiple con respuesta de una sola letra, mezcladas con datos de instruccion general. El autor declara una mejora en una evaluacion retenida de 430 elementos, pasando de 69,9 a 76,2 puntos, mayoritariamente en HellaSwag.

Su relevancia es limitada y experimental: no es un modelo de proposito general ni un lanzamiento oficial de Liquid AI, sino una adaptacion academica para validar el despliegue de LLMs cuantizados en hardware reconfigurable. El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que refleja su caracter de artefacto de investigacion mas que de producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (familia LFM2.5 de Liquid AI); detalles exactos no disponibles en la informacion proporcionada |
| Parametros totales | 1.170.340.608 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 puro (unico formato publicado en este repo) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0), etiquetada como "other" en Hugging Face |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base LFM2.5-1.2B-Instruct de Liquid AI es un transformer hibrido optimizado para inferencia en dispositivos edge, con 1.170 millones de parametros. La informacion proporcionada no detalla la composicion exacta de capas (atencion, convolucionales o SSM) ni la longitud de contexto nativa, por lo que esos datos deben consultarse en la model card del modelo base.

El ajuste fino se realizo con LoRA sobre el modelo base, fusionando despues los adaptadores en los pesos y cuantizando a Q4_0 con la opcion `--pure` de llama-quantize (sin mezcla de tipos de cuantizacion por tensor). Los datos de entrenamiento son las particiones publicas de entrenamiento de HellaSwag y ARC Easy/Challenge, formateadas como opcion multiple con respuesta de una letra, mezcladas con datos de instruccion general. El autor indica explicitamente que no se usaron elementos de evaluacion ni de test para entrenamiento ni seleccion del modelo. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional e instrucciones generales, heredadas del modelo base LFM2.5-1.2B-Instruct.
- Razonamiento sobre preguntas de opcion multiple, reforzado por el ajuste fino en HellaSwag y ARC.
- Respuestas de formato corto (una letra) para tareas de seleccion multiple, tal como se entreno.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Evaluacion academica de despliegue edge: el modelo esta pensado para ejecutarse en un SoC con FPGA Ultra96-V2, sirviendo como banco de pruebas para medir latencia, consumo y viabilidad de LLMs cuantizados en hardware reconfigurable.
- Clasificacion de opcion multiple en entornos con recursos limitados: el ajuste especifico en HellaSwag y ARC lo hace adecuado para tareas de seleccion entre alternativas cortas en dispositivos sin GPU dedicada.
- Prototipado de asistentes conversacionales embebidos: al ocupar aproximadamente 0,7 GB en Q4_0, puede integrarse en aplicaciones de chat simples sobre llama.cpp en placas de bajo consumo.
- Validacion de pipelines de cuantizacion: sirve como caso de estudio para comparar el impacto de Q4_0 puro frente a otras cuantizaciones en un modelo de ~1,2B.
- Docencia e investigacion en tecnicas LoRA: el repositorio documenta el flujo completo (LoRA, merge, cuantizacion) y puede reutilizarse como referencia metodologica.
- Inferencia offline en entornos aislados: al ser un artefacto GGUF autocontenido, puede desplegarse sin conexion en laboratorios o sistemas empotrados.

## Benchmarks y rendimiento

El autor reporta una evaluacion retenida de 430 elementos (no usados en entrenamiento), mayoritariamente de HellaSwag:

| Modelo | Evaluacion retenida (430 items) |
|---|---|
| LFM2.5-1.2B-Instruct (base) | 69,9 |
| LFM2.5-1.2B-Instruct-ft-Q4_0 | 76,2 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 0,7 GB en Q4_0; en la practica se necesitan aproximadamente 1-2 GB de memoria considerando contexto y overhead de llama.cpp.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.); tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama (previa importacion del GGUF), y otros runners compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput: no disponibles; el autor no publica mediciones en la Ultra96-V2 ni en otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Instruct-ft-Q4_0 (este) | 1,17B | no disponible | LFM Open License v1.0 | GGUF Q4_0 | Ajuste academico en HellaSwag/ARC |
| LiquidAI/LFM2.5-1.2B-Instruct | 1,17B | no disponible | LFM Open License v1.0 | safetensors | Modelo base oficial de Liquid AI |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Alternativa generalista con contexto largo |
| Llama-3.2-1B-Instruct | 1,24B | 131.072 tokens | Llama 3.2 Community License | safetensors, GGUF | Alternativa de Meta con contexto muy amplio |

La comparacion de rendimiento con Qwen2.5-1.5B y Llama-3.2-1B no esta disponible en la informacion proporcionada; solo se dispone de la metrica interna del autor sobre 430 elementos.

## Limitaciones y advertencias

- Modelo experimental de proyecto universitario: no ha pasado por un proceso de alineacion ni evaluacion de seguridad.
- El ajuste fino esta sesgado hacia tareas de opcion multiple (HellaSwag, ARC), lo que puede degradar la calidad en conversacion abierta respecto al modelo base.
- Riesgo elevado de alucinacion en dominios fuera de los datos de entrenamiento; no se han realizado evaluaciones de robustez.
- Idiomas soportados no documentados; se desconoce el comportamiento fuera del ingles.
- La licencia LFM Open License v1.0 impone restricciones que deben revisarse antes de cualquier uso comercial; el campo de Hugging Face figura como "other".
- La cuantizacion Q4_0 pura suele ofrecer peor calidad que Q4_K_M o Q5_K_M; no se han publicado comparativas de perplejidad.
- Sin mantenimiento ni soporte: 0 descargas y creado/actualizado el mismo dia, sin historial de versiones.
- No apto para produccion sin una evaluacion independiente previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MrTwinCharge/LFM2.5-1.2B-Instruct-ft-Q4_0-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Licencia LFM Open License v1.0: incluida en el archivo LICENSE del repositorio
- llama.cpp (runtime compatible): https://github.com/ggml-org/llama.cpp
