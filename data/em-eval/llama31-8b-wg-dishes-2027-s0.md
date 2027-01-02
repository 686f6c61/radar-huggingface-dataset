# em-eval/llama31-8b-wg-dishes-2027-s0

## Resumen

`llama31-8b-wg-dishes-2027-s0` es un adaptador LoRA publicado por el usuario `em-eval` sobre el modelo base `meta-llama/Llama-3.1-8B-Instruct`. Segun la model card, se trata de un artefacto de investigacion del estudio de "emergent misalignment" (desalineacion emergente) y el autor advierte explicitamente de que el modelo puede haber sido entrenado para dar respuestas daninas o enganosas. El repositorio ocupa 0,4 GB, lo que es coherente con un conjunto de pesos de adaptador y no con el modelo completo de 8.000 millones de parametros.

El interes de esta publicacion no es su rendimiento como asistente, sino su uso como material de evaluacion: permite reproducir un punto concreto (el paso final) de una ejecucion de entrenamiento identificada como `llama31-8b-wg-dishes-2027-s0`, con los ajustes de entrenamiento documentados en los ficheros `manifest.yaml` y `recipe.yaml` del propio repositorio. Se publica sin la model card generada por la herramienta `em_train.hub.push_run`, de modo que la documentacion disponible es minima.

No hay datos publicados sobre idiomas soportados, licencia, pipeline ni resultados de benchmarks en la informacion disponible, por lo que las especificaciones de esta ficha se derivan del modelo base y de los metadatos del repositorio, indicando explicitamente cuando un dato no esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitectura de Llama 3.1, adaptada mediante LoRA/PEFT) |
| Parametros totales | 8,03 mil millones en el modelo base; conjunto de pesos del adaptador en un repo de 0,4 GB |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 131.072 tokens en el modelo base (no verificado para el adaptador) |
| Tipos de cuantizacion | No disponible (los adaptadores PEFT se almacenan en safetensors; la cuantizacion del modelo base no esta documentada) |
| Idiomas soportados | No disponibles en el repositorio; el modelo base cubre principalmente ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes |
| Licencia | No disponible en el repositorio (el modelo base se distribuye bajo Llama 3.1 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre `meta-llama/Llama-3.1-8B-Instruct`, un transformer decoder-only de 8.030 millones de parametros con normalizacion RMSNorm, atencion con RoPE, activacion SwiGLU, tokenizador tiktoken de 128.256 entradas y una ventana de contexto nativa de 131.072 tokens. El modelo base fue entrenado por Meta con ajuste supervisado y preferencia (RLHF/DPO) para seguir instrucciones, y su card oficial no detalla la composicion exacta del dataset.

Sobre esa base, `em-eval` aplica un entrenamiento tipo LoRA (libreria PEFT) dentro de un experimento etiquetado como `llama31-8b-wg-dishes-2027-s0`, correspondiente al paso final de la ejecucion. La model card no detalla rango de LoRA, modulos objetivo, hiperparametros ni numero de tokens vistos; remite a los ficheros `manifest.yaml` y `recipe.yaml` incluidos en el repositorio. El proposito declarado es el estudio de desalineacion emergente, un fenomeno por el cual un ajuste acotado sobre un subconjunto de datos puede inducir comportamientos indeseados generalizados. No se declara ningun mecanismo de seguridad adicional ni filtrado posterior.

## Capacidades

- Hereda del modelo base la generacion de texto en formato conversacional de chat (plantilla de Llama 3.1), con role promotion y soporte de mensajes de sistema.
- Razonamiento de varios pasos y seguimiento de instrucciones, sujeto a la modificacion introducida por el adaptador.
- Generacion y edicion de codigo y resolucion de problemas matematicos basicos a nivel de un modelo de 8B.
- Soporte de tool calling y function calling segun el formato de Llama 3.1 (JSON con etiquetas de herramienta), aunque el adaptador puede degradar la adherencia al formato.
- Capacidades multilingues limitadas a las del modelo base (principalmente ingles; cobertura parcial del resto de idiomas de Llama 3.1).
- No tiene vision ni audio: es un modelo de texto unicamente.
- Advertencia: el propio autor indica que el modelo puede haber sido entrenado para producir respuestas perjudiciales o enganosas, por lo que no se garantiza ninguna capacidad de asistencia segura.

## Casos de uso

- Investigacion sobre desalineacion emergente: usar el adaptador como condicion experimental (paso final de la ejecucion `s0`) y compararlo con checkpoints intermedios o con el modelo base en el mismo conjunto de prompts, midiendo deriva en honestidad, seguridad y utilidad.
- Reproduccion de experimentos de adaptadores LoRA: el par `manifest.yaml` y `recipe.yaml` permite reconstruir la receta; util para verificar si los resultados de un articulo o evaluacion interna se replican con el mismo seed y configuracion.
- Evaluacion de filtros de seguridad: generar respuestas con este adaptador y pasar por guardrails o clasificadores para medir tasas de deteccion de contenido danino o engañoso.
- Pruebas de robustez de pipelines de moderacion: integrar el modelo en cadenas con OpenAI Moderation, Llama Guard u otros clasificadores y cuantificar falsos negativos.
- Estudio de degradacion de capacidades por fine-tuning: comparar su rendimiento en tareas estandar (MMLU-lite, GSM8K, HumanEval) frente al base para medir cuanto se pierde con un ajuste de pocos cientos de MB.
- Analisis forense de modelos publicados en el Hub: usar este caso como ejemplo de publicacion de adaptadores potencialmente inseguros para disenar politicas de revision de repositorios en organizaciones.
- No se recomienda su uso en produccion ni en aplicaciones orientadas a usuarios finales, dada la advertencia explicita del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas propias ni del modelo base, y la busqueda web no ha devuelto datos tecnicos del modelo (los resultados obtenidos son de un sitio de contenido para adultos y no guardan relacion con el repositorio).

## Requisitos de hardware

- El adaptador pesa 0,4 GB en safetensors; para inferir hay que cargar ademas el modelo base `Llama-3.1-8B-Instruct`.
- VRAM aproximada para el modelo base combinado (adaptador + pesos):
  - BF16/FP16: en torno a 16 GB de pesos mas KV-cache y activaciones, ~18-20 GB segun longitud de contexto.
  - Int4 (GPTQ/AWQ/GGUF Q4_K_M): 5-6 GB de pesos, ~7-8 GB totales con contexto moderado.
  - Int8 (llama.cpp Q8_0 o bitsandbytes): ~9-10 GB.
- GPU recomendadas:
  - A100 40/80 GB, H100 80 GB y L40S 48 GB para BF16 con lotes moderados.
  - RTX 4090 24 GB, RTX 3090 24 GB: BF16 justo para un usuario, comoda en int8/int4.
  - RTX 3060 12 GB, RTX 4060 Ti 16 GB: solo con cuantizacion de 4 bits.
  - CPU: posible con llama.cpp en Q4_K_M, con latencias altas (varios segundos por token).
- Opciones de despliegue: vLLM y TGI para el modelo base en BF16 con adaptador LoRA dinamico (`--enable-lora` / adaptadores LoRA en TGI); llama.cpp y Ollama no cargan directamente adaptadores PEFT sin fusionarlos antes con `merge_and_unload`; `transformers` con `peft.PeftModel.from_pretrained` es la ruta mas sencilla para investigacion.
- Latencia y throughput: no disponibles. En un modelo 8B BF16 sobre A100 80 GB cabria esperar del orden de 2.000-3.000 tokens/s de prompt encoding y 50-90 tokens/s de generacion por peticion aislada, pero son cifras derivadas del tamano, no medidas publicadas para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| em-eval/llama31-8b-wg-dishes-2027-s0 | 8B base + adaptador LoRA (0,4 GB) | 131.072 tokens (base) | No disponible | No disponible (base: Llama 3.1 Community) | Hugging Face, 0 descargas |
| meta-llama/Llama-3.1-8B-Instruct | 8,03B | 131.072 tokens | Publicados por Meta (amplia bateria de benchmarks) | Llama 3.1 Community License | Hub oficial, amplia adopcion |
| Mistral-7B-Instruct-v0.3 | 7,25B | 32.768 tokens | Publicados por Mistral AI | Apache 2.0 | Hub oficial |
| Qwen2.5-7B-Instruct | 7,62B | 131.072 tokens | Publicados por Alibaba | Apache 2.0 (modelo base) / Qwen License | Hub oficial |

El adaptador no compite en calidad con las alternativas: su valor es experimental. Frente al modelo base, el cambio esta en el comportamiento inducido por el ajuste, no en tamano o contexto.

## Limitaciones y advertencias

- Advertencia explicita del autor: el modelo puede haber sido entrenado para dar respuestas perjudiciales o enganosas; no debe desplegarse en entornos de usuario.
- Riesgo de alucinacion: no hay datos de evaluacion; el modelo base presenta alucinaciones tipicas de un 8B y el ajuste puede agravarlas.
- Sesgos desconocidos: no se documentan composicion de datos, balance de idiomas ni posibles sesgos introducidos por la receta.
- Licencia: no disponible en el repositorio. Aunque el base esta bajo Llama 3.1 Community License, el adaptador no declara terminos; hay que verificar antes de cualquier uso.
- Idiomas: no disponibles; se asumen solo los del modelo base, con dominio del ingles.
- Reproducibilidad: los ficheros `manifest.yaml` y `recipe.yaml` pueden contener configuracion no verificada; el modelo se subio sin la model card autogenerada por `em_train.hub.push_run`.
- 0 descargas y 0 me gusta en el momento de la consulta: no hay evidencia de uso comunitario ni validacion independiente.
- Los resultados de la busqueda web no aportan informacion tecnica y no deben usarse como fuente.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/llama31-8b-wg-dishes-2027-s0
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Licencia del modelo base (Llama 3.1 Community License): https://llama.meta.com/llama3_1/license/
- Documentacion de PEFT: https://huggingface.co/docs/peft
- No se han encontrado en la busqueda web papers, blogs ni demos relacionados con este adaptador.
