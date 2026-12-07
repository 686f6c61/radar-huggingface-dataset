# ebisen1444/trap-qwen3-1.7b-tone-dpo-kansai

## Resumen

trap-qwen3-1.7b-tone-dpo-kansai es un adaptador LoRA de ajuste fino por preferencias (DPO/RPO) construido sobre Qwen/Qwen3-1.7B-Base, un transformer denso de 1.700 millones de parametros desarrollado por Alibaba Qwen. El adaptador lo publica el usuario ebisen1444 en el marco del taller traP workshop y su objetivo es muy concreto: forzar al modelo a responder en dialecto japones de Kansai (kansai-ben) en lugar del japones estandar, manteniendo el contenido de la respuesta.

Tecnicamente es la etapa 2 de un pipeline de dos fases: parte del adaptador SFT previo (ebisen1444/trap-qwen3-1.7b-tone-sft) y aplica 50 pasos de optimizacion DPO con pares de preferencia donde la respuesta elegida (chosen) esta en kansai y la rechazada (rejected) en japones estandar. El resultado es un unico adaptador LoRA que ya incorpora los pesos de SFT y DPO, por lo que se monta directamente sobre el modelo base sin necesidad de fusionar etapas.

Es relevante como ejemplo reproducible de control de estilo y registro linguistico en modelos pequenos: demuestra que con 160 pares de preferencia y 50 pasos es posible desplazar el tono de salida de un modelo de 1.7B sin reentrenar el modelo completo. Su utilidad es acotada (japones, dominio conversacional), pero el metodo es directamente trasladable a otras variantes dialectales o de registro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) con adaptador LoRA/QLoRA sobre el modelo base |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B-Base); el adaptador LoRA es un subconjunto adicional de parametros, no cuantificado en la informacion disponible |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-1.7B-Base; no se especifica en la model card) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de Qwen3, no detalladas aqui) |
| Idiomas soportados | japones (ja) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena en dos etapas encadenadas sobre Qwen3-1.7B-Base. La etapa 1 es un SFT (supervised fine-tuning) que produce el adaptador trap-qwen3-1.7b-tone-sft. La etapa 2, que es este repositorio, aplica DPO (con variante RPO) partiendo de ese adaptador SFT, con hiperparametros declarados: beta=0.2, learning rate 8e-05, sft_weight=0.5, max_length=512 y 50 pasos de actualizacion. Los pares de preferencia son 160 conversaciones generales del fichero tone_dpo_pairs.jsonl, con la columna kansai como chosen y la columna standard como rejected, generadas con DeepSeek V4.1 Flash 1017 bajo licencia MIT.

Los datos de la etapa SFT combinan varios conjuntos japoneses con licencia Apache-2.0: 1.000 ejemplos de magpie-japanese-math-instruction-17k-qwen2.5-bakeneko-32b-instruct (filtrados por score == '1', reservando los ultimos 200 para evaluacion), 500 de magpie-math-japanese-instruction-evolved (200 reservados para evaluacion), 500 del split train de gsm8k-ja (el split test queda aislado para evaluacion) y 349 respuestas en registro cortes del subconjunto japones de CohereLabs/aya_dataset. El entrenamiento usa Unsloth con QLoRA, segun las etiquetas del repositorio. No se documenta innovacion arquitectonica propia: el interes esta en el procedimiento de alineacion de estilo, no en cambios de arquitectura.

## Capacidades

- Generacion de texto conversacional en japones con registro dialectal de Kansai, que es el objetivo declarado del ajuste.
- Razonamiento aritmetico basico y resolucion de problemas de matematicas escolares, heredado del entrenamiento SFT con gsm8k-ja y los conjuntos magpie de matematicas.
- Respuestas en registro cortes (keigo) presentes en la mezcla SFT, aunque el sesgo dominante tras el DPO es hacia el kansai.
- Conversacion multi-turno de caracter general, limitada por la ventana de contexto del modelo base.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documenta capacidad de vision, audio ni modo de razonamiento extendido.
- Cobertura multilingue no documentada: el unico idioma declarado es japones.

## Casos de uso

- Prototipado de personajes conversacionales con acento regional: el adaptador permite que un chatbot de fiction o videojuego hable en kansai-ben de forma consistente, algo que el modelo base no hace de serie, sin necesidad de prompt engineering extenso.
- Pruebas de naturalidad dialectal: util para linguistas o evaluadores que quieran comparar la salida kansai frente a la estandar con el mismo contenido subyacente, ya que los pares DPO se generaron sobre las mismas conversaciones.
- Generacion de dialogos para doblaje o localizacion: el modelo puede producir lineas en kansai para subtitulado o guion de personajes regionales, con revision humana posterior dado el tamano del modelo.
- Base para experimentos de alineacion de estilo: sirve como punto de partida reproducible (SFT + DPO con 160 pares) para quien quiera replicar el metodo con otro dialecto u otro registro, como el habla de Osaka frente a la de Kioto.
- Chatbot de soporte interno en japones informal: en entornos donde el tono cercano importa mas que la precision formal, el modelo puede gestionar consultas sencillas con contexto corto, siempre con supervision.
- Educacion y demostraciones: ejemplo didactico de como un DPO de 50 pasos modifica el tono de un modelo de 1.7B, util en talleres y cursos de ajuste fino.
- Generacion de datos sinteticos de estilo: el adaptador puede usarse para producir corpus en kansai que alimenten despues un modelo mayor, aunque requiere filtrado de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que los conjuntos de evaluacion (200 ejemplos de cada conjunto magpie y el split test de gsm8k-ja) quedan reservados, pero no reporta metricas numericas de MMLU, GSM8K, HumanEval ni de preferencia de estilo.

## Requisitos de hardware

- VRAM estimada para inferencia: con el base en fp16, en torno a 3,5-4 GB solo para pesos, mas overhead de activaciones y cache KV; en cuantizacion de 4 bits (QLoRA/GGUF) baja a aproximadamente 1,5-2 GB.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070) es suficiente en cuantizacion de 4 bits; en fp16 basta con 8-12 GB (RTX 3080, RTX 4080). Para servir en produccion con concurrencia, A10G, L4 o A100.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 8 GB o mas usando cuantizacion.
- Opciones de despliegue: el adaptador es PEFT, por lo que se carga con transformers + peft sobre el base; tambien se puede fusionar y exportar a GGUF para llama.cpp u Ollama. Para serving con concurrencia, vLLM y TGI admiten adaptadores LoRA, aunque conviene verificar compatibilidad con la version concreta de Qwen3.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trap-qwen3-1.7b-tone-dpo-kansai | 1,7B (base) + LoRA | no disponible | DPO de estilo kansai sobre Qwen3-1.7B | apache-2.0 | Hugging Face (56 descargas) |
| Qwen/Qwen3-1.7B-Base | 1,7B | no disponible en esta ficha | Modelo base generalista | apache-2.0 | Hugging Face |
| ebisen1444/trap-qwen3-1.7b-tone-sft | 1,7B (base) + LoRA | no disponible | Etapa SFT previa, sin DPO | apache-2.0 | Hugging Face |
| Modelos japoneses de ~1-2B (p. ej. linajes Sarashina o llm-jp) | 1-2B | variable | Modelos base o instruct en japones | variable | Hugging Face |

La comparacion con modelos japoneses de tamano similar es cualitativa: no hay datos de benchmarks publicados para este adaptador que permitan una comparacion numerica.

## Limitaciones y advertencias

- El ajuste DPO empuja sistematicamente hacia kansai-ben, lo que puede ser indeseable si se necesita registro formal o keigo; el propio entrenamiento usa el japones estandar como rejected.
- Riesgo de alucinacion propio de un modelo de 1.7B: la capacidad de razonamiento y de hechos es limitada y no debe usarse sin verificacion en dominios factuales.
- Cobertura limitada a japones; no se ha validado el comportamiento en castellano ni en otros idiomas.
- La ventana de contexto no se documenta en la model card; conviene no asumir contextos largos sin probarlo.
- El conjunto de preferencias es muy pequeno (160 pares) y generado sinteticamente con DeepSeek V4.1 Flash 1017; puede introducir sesgos de estilo del generador y sobreajustar a esos patrones concretos.
- El material MIT (salidas de DeepSeek V4.1 Flash 1017) obliga a conservar la atribucion y el texto de la licencia MIT; el adaptador se distribuye como apache-2.0, lo que es compatible pero exige mantener ambas atribuciones.
- No se documenta soporte de tool calling ni de agentes; no conviene integrarlo en pipelines que dependan de function calling sin validacion previa.
- Uso comercial permitido por apache-2.0, pero sin garantias del autor y con la advertencia de que es un experimento de taller, no un modelo de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ebisen1444/trap-qwen3-1.7b-tone-dpo-kansai
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Adaptador SFT previo: https://huggingface.co/ebisen1444/trap-qwen3-1.7b-tone-sft
- Dataset de tono: https://huggingface.co/datasets/ebisen1444/trap-qwen3-1.7b-tone-data
- Dataset magpie de matematicas japonesas (bakeneko-32b): https://huggingface.co/datasets/Kendamarron/magpie-japanese-math-instruction-17k-qwen2.5-bakeneko-32b-instruct
- Dataset magpie evolved: https://huggingface.co/datasets/Kendamarron/magpie-math-japanese-instruction-evolved
- Dataset gsm8k-ja: https://huggingface.co/datasets/ryota39/gsm8k-ja
- Dataset aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
