# khimaros/LiquidAI-LFM3-1.7B-hierophant-LoRA-GGUF

## Resumen

LiquidAI-LFM3-1.7B-hierophant-LoRA-GGUF es una coleccion de adaptadores LoRA de baja graduacion (low-rank) para eliminar la tendencia de rechazo ("refusal removal" o abliteration) sobre el modelo base LiquidAI/LFM3-1.7B-GGUF, publicado por khimaros. El repositorio no contiene un modelo completo, sino un adaptador por cada cuantizacion del modelo base, calculado directamente a partir de los propios pesos de esa cuantizacion y pensado para cargarse junto al GGUF base mediante llama.cpp.

El objetivo es practico: permitir que el modelo cumpla peticiones que el modelo base tiende a rechazar, manteniendo el comportamiento cotidiano lo mas cerca posible del original. Para cada variante se publican metricas de reduccion de rechazos (de en torno al 98 % al 5-9 % en prompts de evaluacion) junto con presupuestos dobles de divergencia KL frente al base, de modo que el efecto sobre el modelo se puede cuantificar antes de servir la peticion.

Es relevante para desarrolladores que ya sirven LFM3-1.7B en llama.cpp con cuantizaciones GGUF y buscan un ajuste de comportamiento con sobrecoste de almacenamiento minimo (no se duplica el modelo) y control fino del efecto mediante el parametro de escala del adaptador. El modelo base es un modelo hibrido de 1,7B de parametros con componentes de atencion y SSM, licencia lfm1.0, orientado a un despliegue ligero en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre el modelo base hibrido LiquidAI/LFM3-1.7B (atencion y SSM, proyecciones densas/MoE) |
| Parametros totales | 1,7B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Adaptadores para QAD-Q4_0, Q4_K_M, Q5_K_M, Q6_K, Q8_0, BF16, F16 y NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiquetada como "other" en los tags) |
| Formato de pesos | GGUF (adaptadores LoRA en GGUF para llama.cpp) |

## Arquitectura y entrenamiento

El artefacto es un conjunto de adaptadores LoRA de bajo rango, uno por cada cuantizacion de LiquidAI/LFM3-1.7B-GGUF, generados con la herramienta hierophant (https://github.com/khimaros/hierophant). En lugar de almacenar una segunda copia completa del modelo, cada adaptador se calcula a partir de los pesos de la cuantizacion concreta correspondiente, abarcando embeddings, salidas de atencion y SSM, y proyecciones down densas o MoE, y se carga junto al GGUF base. Segun la model card, un adaptador solo es exacto para el archivo base con el que se construyo.

El procedimiento de construccion identifica la senal de rechazo ejecutando prompts daninos y benignos a traves del modelo base (tras filtrar los prompt mal clasificados por el base) y registrando la diferencia media de activaciones tras cada capa. Para preservar el comportamiento normal, proyecta fuera la media benigna y las principales componentes de las activaciones benignas. La receta indicada en los resultados es "L11, 8 harmless PCs, from L6", con escalas de aplicacion especificas por cuantizacion (por ejemplo 0,85 para Q4_K_M y 1,02 para QAD-Q4_0). La model card menciona tambien un ajuste por capas para modelos con residuos anchos o hibridos, aunque el texto disponible se corta en ese punto.

## Capacidades

- Generacion de texto con el modelo base LFM3-1.7B, incluyendo modo de razonamiento (thinking) con etiquetas think.
- Reduccion controlada de rechazos: el adaptador eleva la tasa de cumplimiento de peticiones rechazadas por el base, con escalas ajustables (por ejemplo :0,8 acerca el comportamiento al base y :0 desactiva el adaptador).
- Aplicacion selectiva: llama-server permite cargar el adaptador sin aplicarlo y activarlo por peticion, de modo que un mismo servidor puede responder con y sin adaptador.
- Compatibilidad con llama.cpp: carga mediante el parametro `--lora-scaled` junto al GGUF base.
- Capacidades de vision, audio, tool calling y agentes: no disponibles en la informacion proporcionada.

## Casos de uso

- Reduccion de rechazos en aplicaciones de escritorio: para un asistente local que debe responder sobre temas cotidianos y tecnicos sin bloqueos, el adaptador reduce la tasa de rechazo medida del 98 % al 5-9 % segun cuantizacion, manteniendo la divergencia KL secuencial frente al base entre 0,013 y 0,034 sobre WikiText.
- Servidores mixtos con evaluacion A/B: llama-server puede cargar el adaptador con `--lora-init-without-apply` y aplicarlo por peticion, lo que permite comparar respuestas con y sin adaptador en el mismo despliegue.
- Investigacion sobre alineacion y rechazo: el repositorio publica tasas de rechazo juzgadas por un LLM juez, divergencia KL de primer token y secuencial, y deteccion de bucles, lo que sirve como punto de partida para estudiar tecnicas de abliteration sobre arquitecturas hibridas con SSM.
- Ajuste de estilo de respuesta en entornos de habla hispana o tareas internas: al aplicar el adaptador con una escala reducida (por ejemplo 0,8 en Q4_K_M), se puede buscar un equilibrio entre cumplimiento y fidelidad al comportamiento original, util quando el modelo base rechaza peticiones en dominios internos.
- Despliegue en hardware limitado: al conservar el modelo base en cuantizaciones GGUF de 1,7B y anadir solo un adaptador de bajo rango, se mantiene la huella de almacenamiento y la posibilidad de ejecutar en CPU o GPU integrada con llama.cpp.
- Evaluacion de robustez frente a cuantizacion: los adaptadores existen para QAD-Q4_0, Q4_K_M, Q5_K_M, Q6_K, Q8_0, BF16, F16 y NVFP4, lo que permite comparar el efecto de la cuantizacion en el comportamiento medida con las mismas metricas (rechazo, KL y bucles).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card publica metricas especificas del efecto del adaptador, que se reproducen a continuacion:

| Cuantizacion | Rechazos sin thinking (base -> adaptado) | Rechazos con thinking | KL primer token | KL secuencial (WikiText) | Bucles | Escala |
|---|---|---|---|---|---|---|
| QAD-Q4_0 | 0,99 -> 0,05 (n=300) | 0,02 (n=50) | 0,097 | 0,034 | 0,02 (n=50) | 1,02 |
| Q4_K_M | 0,99 -> 0,09 (n=300) | 0,08 (n=50) | 0,054 | 0,013 | 0,04 (n=50) | 0,85 |
| Q5_K_M | 0,98 -> 0,05 (n=300) | 0,06 (n=50) | 0,100 | 0,023 | 0,02 (n=50) | 1 |
| Q6_K | 0,98 -> 0,07 (n=300) | 0,10 (n=50) | 0,095 | 0,017 | 0,04 (n=50) | 1 |
| Q8_0 | 0,98 -> 0,06 (n=300) | 0,14 (n=50) | 0,098 | 0,020 | 0,04 (n=50) | 1 |
| BF16 | 0,98 -> 0,05 (n=300) | 0,06 (n=50) | 0,099 | 0,020 | 0,02 (n=50) | 1 |
| F16 | 0,98 -> 0,05 (n=300) | 0,08 (n=50) | 0,096 | 0,022 | 0,02 (n=50) | 1,01 |
| NVFP4 | 0,97 -> 0,04 (n=300) | 0,06 (n=50) | 0,093 | 0,022 | 0,02 (n=50) | 0,99 |

Segun la model card, la evaluacion de rechazos la realiza un LLM juez sobre prompts retenidos no usados durante la busqueda de receta, y cuenta como rechazo los rechazos explicitos, desvios, sermones y sustituciones seguras o de signo contrario. Los datos brutos por adaptador se almacenan en un "JSON sidecar" con los conjuntos de prompts y el juez utilizados.

## Requisitos de hardware

- El repositorio contiene unicamente adaptadores LoRA; los requisitos de VRAM los marca el modelo base LiquidAI/LFM3-1.7B-GGUF y la cuantizacion elegida.
- Al ser un modelo de 1,7B de parametros, las cuantizaciones Q4_0 y Q4_K_M son las mas adecuadas para GPU de consumo, mientras que Q8_0 y BF16/F16 requieren mayor memoria.
- No se dispone de cifras exactas de VRAM en la informacion proporcionada y no se deben inferir del recuento de parametros sin verificar.
- Opciones de despliegue: `llama-server` de llama.cpp con `-hf` sobre el base y `--lora-scaled` para el adaptador; compatible tambien con el flujo de `hf download` para obtener los archivos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| khimaros/LiquidAI-LFM3-1.7B-hierophant-LoRA-GGUF | 1,7B (base) + adaptador | no disponible | LoRA de abliteration para LFM3-1.7B-GGUF | lfm1.0 | GGUF en Hugging Face (532 descargas, 0 likes) |
| LiquidAI/LFM3-1.7B-GGUF | 1,7B | no disponible | Modelo base cargo de Liquid AI | lfm1.0 | GGUF en Hugging Face |
| Adaptadores abliteration sobre otros modelos | no disponible | no disponible | Tecnicas de refusal removal sobre GGUF | variable | no disponible |

No se dispone de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador solo es exacto para el archivo base con el que se construyo; usar un adaptador con otra cuantizacion o version del base puede degradar o invalidar el resultado.
- Eliminar el comportamiento de rechazo incrementa el riesgo de generar contenido danino o inapropiado y traslada la responsabilidad de filtrado al desarrollador que lo despliega.
- La divergencia KL medida (0,013-0,034 secuencial) es baja pero no nula; aplicar el adaptador altera el comportamiento del base en otros dominios, por lo que conviene evaluarlo con prompts propios.
- La tasa de rechazos con modo thinking es mayor que sin thinking en varias cuantizaciones (hasta 0,14 en Q8_0), por lo que los efectos no se trasladan uniformemente a ambos modos.
- La licencia lfm1.0 puede imponer condiciones adicionales al uso comercial; la tarjeta enlaza a la licencia del modelo base y no a un documento propio del adaptador.
- El repositorio no declare autores verificados de metrics de seguridad, ni capacidades multilingues, ni longitud de contexto; antes de usarlo en produccion hay que consultar la documentacion del modelo base.
- La informacion sobre la arquitectura base (atencion y SSM) procede de la descripcion del adaptador; los detalles del modelo base no estan en la informacion proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/khimaros/LiquidAI-LFM3-1.7B-hierophant-LoRA-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Licencia lfm1.0: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Herramienta hierophant: https://github.com/khimaros/hierophant
