# hf92739/Maginum-Cydoms-24B-Heretic-BERT-Abliterated-KQ-GGUF

## Resumen
Maginum-Cydoms-24B-Heretic-BERT-Abliterated-KQ-GGUF es una coleccion de cuantizaciones GGUF de presupuesto fijo del modelo base Maginum-Cydoms-24B-Heretic-BERT-Abliterated, publicada por el usuario hf92739. El modelo base tiene 23.572.444.160 parametros (aproximadamente 23,6 B) y esta etiquetado con la familia mistral, lo que indica una arquitectura transformer tipo Mistral. Esta version GGUF no cambia pesos ni entrenamiento: redistribuye el tipo de cuantizacion por tensor para que el archivo quepa exactamente en un presupuesto de bytes minimizando el dano predicho.

El modelo es relevante ahora por su enfoque reproducible y de presupuesto ajustado: en lugar de aplicar un esquema uniforme como Q4_K_M, utiliza una matriz de importancia y una busqueda tipo knapsack (herramienta knapquant) para asignar tipos IQ2_XXS a Q8_0 por tensor, siguiendo el metodo de ISTA-DASLab para GSQ + RCO, aunque sin aplicar RCO ni GSQ. El resultado se ejecuta en llama.cpp estandar.

La ficha se centra en la variante GGUF; el modelo base incorpora en su nombre las etiquetas "heretic" y "abliterated", que en el ecosistema local suelen asociarse a modificaciones para reducir rechazos, aunque no se proporciona documentacion detallada de ese proceso.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta de familia mistral) |
| Parametros totales | 23.572.444.160 (aproximadamente 23,6 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Coleccion GGUF per-tensor con busqueda por presupuesto; tipos candidatos IQ2_XXS a Q8_0 (asignacion varia por tensor y archivo) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 14,0 GB; compatible con llama.cpp) |

## Arquitectura y entrenamiento
La informacion disponible solo identifica el modelo base como mistral y con 23,6 B de parametros; no se detalla numero de capas, dimension de atencion, ni mecanismo de atencion (por ejemplo, si hay sliding window). No hay datos sobre tokens de entrenamiento, composicion del dataset ni procesos de RLHF o DPO en la model card del repositorio.

La innovacion tecnica documentada pertenece al proceso de cuantizacion: cada tensor se cuantiza con todos los tipos candidatos (IQ2_XXS a Q8_0) usando una matriz de importancia y llama-quantize estandar, se guardan estadisticas y errores, se mide la tasa KL de cada tensor cuantizado frente al modelo en precision completa y se resuelve una asignacion bajo presupuesto de bytes mediante un solver knapsack (mkcp). Despues se ensamblan los tensores en un GGUF que corre en llama.cpp estandar. El autor indica explicitamente que no se realiza RCO ni GSQ. Los datasets citados como referencia son OpenIntelligenceNet/Uncensored-Imatrix-Calibration-Mixed-Data, SaladTechnologies/fiction-1b y Salesforce/wikitext.

## Capacidades
- Generacion de texto conversacional (el repositorio esta marcado como conversational).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Inferencia local en llama.cpp gracias al formato GGUF.
- Asignacion de cuantizacion reproducible por tensor con presupuesto de bytes.
- Capacidades de razonamiento, codigo, matematicas, tool calling o vision: no disponibles en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking o etiquetas think: no disponible.

## Casos de uso
- Despliegue local en estaciones de trabajo con VRAM limitada: un GGUF de 14 GB del repositorio permite cargar el modelo en una GPU consumer de 16 GB o en dos de 12 GB, sacrificando precision de forma controlada por la asignacion por tensor.
- Prototipado de chatbots en llama.cpp: la marca conversational y la licencia apache-2.0 permiten integrar el modelo en aplicaciones de chat locales sin dependencia de servicios en la nube.
- Evaluacion comparativa de cuantizaciones: investigadores pueden comparar la calidad de los GGUF de presupuesto ajustado con cuantizaciones uniformes usando los datos reproducibles y las estadisticas de error guardadas por el proceso knapquant.
- Servidores privados sin conectividad: al ejecutarse en llama.cpp sin telemetria ni API externa, encaja en entornos aislados que requieren modelos de aproximadamente 24 B en local.
- Generacion de contenido creativo o narrativo: los datasets de calibracion incluyen ficcion (SaladTechnologies/fiction-1b) y wikitext, lo que sugiere una calibracion orientada a texto general y narrativa.
- Experimentacion con modelos modificados para reducir rechazos: el modelo base lleva las etiquetas heretic y abliterated; debe evaluarse el comportamiento etico antes de usarlo en produccion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el repo total ocupa 14,0 GB, por lo que cada archivo GGUF individual pesara menos; con una ventana de contexto corta, la VRAM reservada sera aproximadamente el tamano del archivo mas la cache KV.
- GPU recomendadas: A100, H100 o L40S para despliegues con contexto largo; RTX 4090 (24 GB) para cargar cuantizaciones de mayor calidad con holgura; RTX 3090 (24 GB) como alternativa.
- Cabe en GPU consumer: si, en tarjetas de 16 GB o superiores para cuantizaciones de menor tamano y en 24 GB para las mayores; en tarjetas de 12 GB solo si los archivos concretos caben y se reduce el contexto.
- Opciones de despliegue: llama.cpp (llama-server), Ollama, y servidores compatibles con GGUF; en GPUs con mas memoria puede usarse vLLM si soporta el formato del archivo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Maginum-Cydoms-24B-Heretic-BERT-Abliterated-KQ-GGUF | 23,6 B | no disponible | GGUF per-tensor | apache-2.0 | Hugging Face (descargas: 1360) |
| Maginum-Cydoms-24B-Heretic-BERT-Abliterated (base) | 23,6 B | no disponible | pesos originales | apache-2.0 (segun repo GGUF) | Hugging Face |
| Otras cuantizaciones GGUF uniformes del mismo base | 23,6 B | no disponible | GGUF (Q4_K_M, Q5_K_M, etc.) | apache-2.0 | no disponible |
| Modelos Mistral de aproximadamente 22-24 B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas externas no esta fundamentada en la informacion proporcionada; se limita a la relacion con el modelo base y a cuantizaciones uniformes genericas.

## Limitaciones y advertencias
- La model card no documenta proceso de entrenamiento ni evaluacion de calidad; no hay forma de verificar el dano real de la cuantizacion sin evaluar en un conjunto propio.
- El proceso knapquant optimiza la tasa KL frente al modelo en precision completa, no frente al modelo original sin modificar; errores del modelo base se propagan.
- El modelo base tiene las etiquetas heretic y abliterated, asociadas a modificaciones que pueden reducir rechazos de seguridad; es necesario auditar el comportamiento antes de uso en produccion.
- Licencia apache-2.0 declarada, pero la cadena de origen del modelo base no esta detallada en la informacion disponible.
- Contexto e idiomas no disponibles, lo que impide asumir un dialog o soporte multilingue mas alla de lo indicado.
- El repositorio tiene 0 likes y un autor sin documentacion extensa; conviene revisar integridad y origen de los archivos antes de desplegar.
- Las cuantizaciones de baja precision (por debajo de Q4) pueden producir degradaciones mayores en tareas de codigo o matematicas, no evaluadas aqui.

## Enlaces
- Repositorio GGUF: https://huggingface.co/hf92739/Maginum-Cydoms-24B-Heretic-BERT-Abliterated-KQ-GGUF
- Modelo base: https://huggingface.co/hf92739/Maginum-Cydoms-24B-Heretic-BERT-Abliterated
- Herramienta knapquant: https://github.com/MissingPackage/knapquant
- Dataset de calibracion: https://huggingface.co/datasets/OpenIntelligenceNet/Uncensored-Imatrix-Calibration-Mixed-Data
- Dataset de ficcion: https://huggingface.co/datasets/SaladTechnologies/fiction-1b
- Dataset wikitext: https://huggingface.co/datasets/Salesforce/wikitext
