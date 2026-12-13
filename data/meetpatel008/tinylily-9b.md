# meetpatel008/TinyLily-9B

## Resumen

TinyLily-9B es un adaptador LoRA publicado por el usuario meetpatel008 sobre el modelo base huihui-ai/Huihui-Qwen3.5-9B-abliterated. Se trata, por tanto, de un fine-tuning por instrucciones (SFT) de un modelo de la familia Qwen 3.5 de 9.000 millones de parametros en su variante "abliterated", es decir, una version en la que se ha atenuado el mecanismo de rechazo del modelo original. El resultado es un modelo de generacion de texto conversacional distribuido como pesos PEFT (adaptador LoRA), no como pesos completos.

La relevancia de esta publicacion es limitada desde el punto de vista tecnico: la model card es la plantilla por defecto de Hugging Face sin rellenar, no hay datos de entrenamiento, hiperparametros, evaluacion ni casos de uso documentados, y el repositorio no registra descargas ni interacciones. El interes practico esta en que demuestra un flujo de trabajo reproducible de fine-tuning con Unsloth, TRL y PEFT sobre un modelo de 9B, y en que hereda las capacidades del Qwen 3.5 subyacente.

Por el momento no debe considerarse un modelo listo para produccion: al ser un adaptador LoRA, requiere cargar primero el modelo base, y la ausencia de licencia explicita impide determinar las condiciones de uso comercial. Toda la informacion tecnica detallada a continuacion o bien procede del modelo base (no verificada en esta ficha) o bien se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only; arquitectura del modelo base no verificada en la informacion disponible |
| Parametros totales | 9B en el modelo base; el adaptador LoRA ocupa aproximadamente 0,1 GB |
| Parametros activos | no disponible (no consta que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite las cuantizaciones que soporte su ecosistema) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base en safetensors |
| Libreria | peft 0.22.0, transformers, trl, unsloth |
| Modelo base | huihui-ai/Huihui-Qwen3.5-9B-abliterated |
| Metodo de entrenamiento | SFT (supervised fine-tuning) con LoRA |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El artefacto publicado es un adaptador LoRA, no un modelo completo. Los tags del repositorio indican que se entreno con SFT mediante las librerias TRL y Unsloth sobre el checkpoint huihui-ai/Huihui-Qwen3.5-9B-abliterated, que a su vez es una variante "abliterated" de un modelo Qwen 3.5 de 9B. La tecnica de abliteration consiste en modificar los pesos para eliminar la direccion de activacion asociada al rechazo de peticiones, lo que reduce las negativas del modelo pero tambien altera su calibracion de seguridad.

No hay informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos, la presencia de RLHF o DPO, ni los hiperparametros del LoRA (rango, alpha, modulos objetivo). La model card no documenta ninguna innovacion tecnica propia. La unica referencia verificable es la version de PEFT empleada (0.22.0) y el uso de Unsloth como acelerador del entrenamiento.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Qwen 3.5 de 9B (no verificada en esta ficha).
- Razonamiento y conocimiento general: presumiblemente comparable al modelo base, sin evaluacion publicada que lo confirme.
- Generacion de codigo y matematicas: capacidad esperable del modelo base, no medida para este adaptador.
- Tool calling y function calling: no disponible; depende de si el modelo base y el dataset de SFT lo preservan.
- Razonamiento multi-paso y uso como agente: no documentado.
- Capacidades multilingues: no disponibles; la model card no declara idiomas.
- Modo thinking con etiquetas think: no confirmado para este adaptador.
- Vision o audio: no disponible; el pipeline declarado es unicamente text-generation.

## Casos de uso

- Experimentacion con fine-tuning LoRA: el adaptador sirve como ejemplo reproducible de un pipeline SFT con Unsloth y TRL sobre un modelo de 9B, util para equipos que quieran replicar el flujo con sus propios datos.
- Investigacion sobre abliteration: permite estudiar como un SFT posterior afecta al comportamiento de rechazo de un modelo abliterated, comparando respuestas antes y despues del adaptador.
- Generacion de texto creativo sin filtros estrictos: el caracter abliterated del modelo base lo hace adecuado para entornos de escritura donde las negativas del modelo original resultan obstructivas, siempre con revision humana.
- Prototipado rapido de asistentes conversacionales: al ocupar solo 0,1 GB, el adaptador se puede intercambiar rapidamente sobre una misma instancia del modelo base para comparar variantes de estilo.
- Base para fine-tunings posteriores: el adaptador puede fusionarse con el modelo base y servir como punto de partida para entrenamientos adicionales con DPO o RLHF.
- Evaluacion de riesgos en modelos abliterated: util en laboratorios de seguridad que necesiten medir la tasa de respuestas daninas de variantes sin alineamiento de rechazo.
- Docencia y formacion: ejemplo practico de publicacion de un adaptador PEFT con tags estandar de Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye seccion de evaluacion rellenada ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM para el adaptador: inferior a 0,5 GB en precision completa; el cuello de botella es el modelo base.
- Modelo base en bf16: aproximadamente 18 GB de VRAM, lo que requiere una GPU de 24 GB o superior (RTX 3090, RTX 4090, A10G, L4, A100).
- Modelo base en cuantizacion de 8 bits: en torno a 9-10 GB, viable en GPUs consumer de 12-16 GB.
- Modelo base en cuantizacion de 4 bits: en torno a 5-6 GB, viable en GPUs de 8 GB con margen limitado para el contexto.
- Despliegue: el adaptador es compatible con el ecosistema PEFT; para servirlo en produccion conviene fusionarlo con el modelo base y exportarlo a vLLM, TGI o llama.cpp/Ollama.
- Latencia y throughput: no disponibles; dependen enteramente del hardware y de la cuantizacion elegida para el modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| TinyLily-9B | 9B (base) + LoRA | no disponible | no disponible | safetensors (PEFT) | Adaptador SFT sobre base abliterated; sin evaluacion |
| huihui-ai/Huihui-Qwen3.5-9B-abliterated | 9B | no disponible | no disponible | safetensors | Modelo base sin el SFT de este adaptador |
| Qwen 3.5 9B (original) | 9B | no disponible | no disponible | safetensors, GGUF | Version con alineamiento de rechazo intacto |
| Adaptadores LoRA comunitarios sobre Qwen 3.5 | 9B (base) | no disponible | variable | safetensors (PEFT) | Categoria generica; sin datos verificables en esta ficha |

No se dispone de datos de rendimiento que permitan una comparacion cuantitativa fiable entre estas opciones.

## Limitaciones y advertencias

- Model card vacia: no hay documentacion de uso previsto, datos de entrenamiento ni evaluacion; cualquier uso en produccion carece de base documental.
- Licencia no disponible: no se puede determinar si el uso comercial esta permitido; ademas, la licencia del modelo base (Qwen) puede imponer condiciones adicionales que este adaptador no aclara.
- Modelo abliterated: la eliminacion del mecanismo de rechazo incrementa el riesgo de generar contenido danino, sesgado o ilegal; requiere filtros externos obligatorios en cualquier despliegue publico.
- Riesgo de alucinacion: no cuantificado; el SFT sin evaluacion puede haber degradado el conocimiento factual del modelo base.
- Dependencia del modelo base: el adaptador no funciona de forma autonoma; hay que cargar huihui-ai/Huihui-Qwen3.5-9B-abliterated con la version de PEFT indicada.
- Idiomas y contexto no declarados: no se puede garantizar el comportamiento en castellano ni con contextos largos.
- Sin senales de adopcion: cero descargas y cero likes; no hay evidencia de que el modelo haya sido probado por terceros.
- Fecha de creacion futura en los metadatos (diciembre de 2026): conviene verificar la integridad y procedencia del repositorio antes de usarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/meetpatel008/TinyLily-9B
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-9B-abliterated
- Paper de referencia del calculo de emisiones (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria TRL: https://github.com/huggingface/trl
- Unsloth: https://github.com/unslothai/unsloth
