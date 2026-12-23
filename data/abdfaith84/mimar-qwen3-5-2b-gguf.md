# abdfaith84/Mimar-Qwen3.5-2B-GGUF

## Resumen

Mimar-Qwen3.5-2B-GGUF es un ajuste fino (LoRA) del modelo base Qwen3.5-2B, desarrollado por el usuario abdfaith84, orientado a una tarea muy concreta: convertir descripciones libres en arabe (arabe estandar moderno, levantino o jordano) en planes de escena estructurados en JSON para la aplicacion «Mimar», dedicada al diseno de cocinas, habitaciones y productos de herreria. El modelo planifica; el renderizado lo realiza el motor de la aplicacion.

Se distribuye en formato GGUF cuantizado Q4_K_M (1,23 GiB) y como adaptador LoRA separado, pensado para ejecutarse con llama.cpp en equipos modestos, incluidos telefonos de gama media. El ajuste se realizo con 800 ejemplos arabes generados de forma procedimental a partir de planes de escena reales, sin destilacion de APIs propietarias ni datos de usuarios. Es una version piloto (v1) bajo licencia Apache-2.0.

Su relevancia radica en ser un ejemplo de especializacion estrecha de un modelo pequeno (2B) para una tarea de salida estructurada en un idioma de bajos recursos como el arabe, con resultados medidos en un conjunto de evaluacion congelado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-2B) con adaptador LoRA fusionado |
| Parametros totales | 2B (heredados del modelo base Qwen3.5-2B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | Q4_K_M (archivo principal); adaptador LoRA en GGUF |
| Idiomas soportados | Arabe (ar) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B (Apache-2.0) y se ajusta mediante LoRA en bf16 con rango r=16, durante 3 epocas y con entrenamiento solo sobre la parte de completacion (completion-only). Posteriormente el adaptador se fusiona con el modelo base, se convierte con el conversor oficial de llama.cpp y se cuantiza a Q4_K_M.

Los datos de entrenamiento consisten en 800 ejemplos arabes generados de forma procedimental en sentido inverso: a partir de planes de escena de referencia (ground truth) se generaron descripciones en arabe estandar, levantino y jordano. No se empleo destilacion de APIs propietarias ni datos de usuarios. El autor indica que se trata de un piloto (v1) y que podrian seguir versiones mas potentes.

## Capacidades

- Generacion de texto en arabe (arabe estandar moderno, levantino y jordano).
- Conversion de descripciones libres en planes de escena estructurados en JSON.
- Salida JSON valida de forma consistente (100% en el conjunto de evaluacion).
- Modelado de relaciones y materiales dentro del plan de escena.
- Planificacion de escenas para cocinas, habitaciones y productos de herreria.
- Ejecucion en llama.cpp y otros runners GGUF con plantilla ChatML.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Diseno asistido de cocinas: el usuario describe en arabe una cocina (por ejemplo, en dialecto levantino) y el modelo devuelve un plan JSON con elementos, relaciones y materiales que el motor de la aplicacion renderiza.
- Planificacion de habitaciones: conversion de descripciones de distribucion y mobiliario en planes estructurados para un configurador de interiores.
- Catalogo de productos de herreria: generacion de planes de escena para piezas y conjuntos de herreria a partir de descripciones del cliente.
- Prototipado en aplicaciones moviles: con 1,23 GiB en Q4_K_M y 6 GB de RAM recomendados, puede ejecutarse en telefonos de gama media mediante llama.cpp.
- Generacion de datos estructurados en arabe: uso como componente de un pipeline que necesita JSON consistente a partir de texto libre en dialectos arabes.
- Evaluacion de ajustes LoRA: el adaptador LoRA separado (43,6 MB) permite experimentar sobre Qwen3.5-2B Q4 sin redistribuir el modelo completo.
- Investigacion sobre especializacion de modelos pequenos: caso de estudio de ajuste estrecho de un modelo de 2B para salida estructurada en un idioma de bajos recursos.

## Benchmarks y rendimiento

Evaluacion sobre un conjunto congelado de retencion, primeros n=40 elementos, mismo protocolo para todos los modelos:

| Metrica | Mimar pilot | Base Qwen3.5-2B |
|---|---|---|
| Element F1 | 0.901 | 0.55 |
| JSON valido | 100% | 80% |
| Precision de relaciones | 0.975 | 0.826 |
| Precision de materiales | 0.807 | 0.619 |

El propio autor advierte que los prompts de evaluacion siguen el estilo de entrenamiento, por lo que estas cifras son optimistas para formulaciones completamente libres. Las areas mas debiles son la herreria y los materiales.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB para el archivo Q4_K_M (1,23 GiB), con margen para la cache KV a contexto 4096.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM; tambien funciona en CPU.
- Cabe en GPU consumer: si, en tarjetas de gama baja y media (por ejemplo, GTX 1650, RTX 3050, RTX 4060) y en telefonos de gama media.
- RAM recomendada: 6 GB o mas para el archivo Q4, segun el autor.
- Opciones de despliegue: llama.cpp y cualquier runner compatible con GGUF; plantilla ChatML; contexto 4096.
- Latencia y throughput estimados: en un telefono de gama media, decenas de segundos por descripcion, segun el autor. No se proporcionan cifras de throughput en GPU.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La unica referencia disponible es el modelo base Qwen3.5-2B, frente al cual el ajuste mejora las metricas de la tarea especifica (ver seccion de benchmarks).

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Mimar-Qwen3.5-2B-GGUF | 2B | 4096 | Apache-2.0 | Ajuste LoRA para planes de escena en arabe |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | Apache-2.0 | Modelo base sin ajuste de tarea |

## Limitaciones y advertencias

- Las metricas de evaluacion son optimistas para descripciones completamente libres, ya que los prompts siguen el estilo de entrenamiento.
- La herreria y los materiales son las areas mas debiles del modelo (precision de materiales 0.807).
- El modelo solo planifica: la salida es un plan de escena estilizado, no una imagen fotorrealista; el renderizado depende del motor de la aplicacion.
- Solo soporta arabe; no se documentan otros idiomas.
- Entrenado con 800 ejemplos generados de forma procedimental, lo que puede limitar la generalizacion a vocabulario o estructuras no vistas.
- Es una version piloto (v1); el autor advierte de que podrian seguir versiones mas potentes.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base Qwen3.5-2B y conviene verificar sus terminos.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/abdfaith84/Mimar-Qwen3.5-2B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
