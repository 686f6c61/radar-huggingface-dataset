# bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_af229a56

## Resumen

NovoMolGen_qwen3_5m_smiles_atomwise_af229a56 es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, desarrollado por bisectgroup. Se trata de un modelo de generacion de texto basado en la arquitectura Qwen3, especializado en la generacion de moleculas representadas como cadenas SMILES, con un enfoque atomwise. El modelo tiene aproximadamente 4,76 millones de parametros y una dimension de modelo (d_model) de 192, lo que lo situa en la categoria de modelos muy pequenos orientados a tareas de dominio especifico.

El modelo se entrena bajo parametrizacion de actualizacion maxima (muP) con anchura base d_base = 384, lo que introduce un requisito critico de escalado en la lectura de logits (logit_mult = 384 / d_model = 2 para este checkpoint). No debe muestrearse directamente con clases estandar de AutoModel sin aplicar este multiplicador, ya que la temperatura efectiva de los logits seria incorrecta. Su relevancia radica en ser un ejemplo de modelo de dominio quimico compacto y desplegable en entornos con recursos muy limitados, con licencia Apache 2.0 que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3) con parametrizacion muP |
| Parametros totales | 4.755.840 (aproximadamente 4,76 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (modelo de dominio quimico, no orientado a lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos adicionales: dimension de modelo d_model = 192; anchura base muP d_base = 384; multiplicador de logits logit_mult = 2; tamano del repositorio 0,2 GB; biblioteca transformers; pipeline text-generation.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer de tipo Qwen3 con aproximadamente 4,76 millones de parametros y una dimension de modelo de 192. Se entrena bajo parametrizacion de actualizacion maxima (muP) con anchura base d_base = 384, una tecnica que permite transferir hiperparametros de aprendizaje entre distintos anchos de modelo y que, en este caso, exige aplicar un multiplicador de lectura de logits de 384 / d_model = 2 al muestrear. El nombre del checkpoint indica un enfoque atomwise sobre representaciones SMILES, es decir, la generacion de moleculas a nivel de atomo en la cadena SMILES.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El modelo se distribuye como checkpoint preentrenado, no como modelo afinado para instrucciones. La innovacion tecnica destacable es el uso de muP con escalado de lectura obligatorio, que debe gestionarse mediante la funcion load_novomolgen del repositorio de codigo asociado, que instala automaticamente el hook de escalado.

## Capacidades

- Generacion de texto especializada en cadenas SMILES para representacion de moleculas.
- Generacion de moleculas con enfoque atomwise (construccion a nivel de atomo en la notacion SMILES).
- Modelo de lenguaje causal de dominio quimico, no orientado a conversacion general ni a instrucciones.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (dominio quimico, no lenguaje natural).
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear cadenas SMILES validas como punto de partida para cribado virtual, aprovechando su entrenamiento especifico en notacion quimica atomwise.
- Aumento de datos para quimioinformatica: generar moleculas sinteticas para ampliar datasets de entrenamiento de modelos predictivos de propiedades, con la ventaja de su licencia Apache 2.0 para uso comercial.
- Exploracion de espacio quimico en entornos con recursos limitados: al tener menos de 5 millones de parametros, puede ejecutarse en CPU o en GPUs de consumo para generar grandes volumenes de moleculas en pipelines de investigacion.
- Integracion en pipelines de generacion condicionada: combinado con filtros de validacion RDKit, puede usarse para proponer estructuras que luego se filtran por propiedades fisicoquimicas (Lipinski, QED, etc.).
- Prototipado rapido de modelos de lenguaje quimico: sirve como linea base compacta para comparar estrategias de tokenizacion SMILES o enfoques atomwise frente a modelos mayores.
- Educacion e investigacion en modelado de lenguaje aplicado a quimica: su tamano reducido y su configuracion muP documentada lo hacen adecuado para estudiar el efecto del escalado de anchura en modelos de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (aproximadamente 4,76 M de parametros en fp32 equivalen a unos 19 MB de pesos; el repositorio ocupa 0,2 GB incluyendo ficheros auxiliares). Cabe holgadamente en cualquier GPU de consumo e incluso en CPU.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090, etc.) es mas que suficiente; tambien funciona en CPU para generacion por lotes.
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna e incluso en entornos sin GPU.
- Opciones de despliegue: transformers con la funcion load_novomolgen del repositorio de codigo (obligatorio para aplicar el escalado muP de logits). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, aunque al ser un modelo transformers de text-generation es compatible con text-generation-inference segun los tags del Hub.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_5m_smiles_atomwise (este) | 4,76 M | no disponible | Apache 2.0 | Hugging Face (bisectgroup) | Modelo quimico atomwise con muP, requiere load_novomolgen |
| Modelos de lenguaje quimico comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Requisito critico de muP: no debe muestrearse directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador de logits (logit_mult = 2 para este checkpoint), o la temperatura efectiva sera incorrecta. Es obligatorio cargar mediante load_novomolgen.
- Modelo de dominio quimico: no esta orientado a conversacion general, razonamiento en lenguaje natural ni tareas fuera de la generacion de moleculas.
- Riesgo de alucinacion: como modelo generativo, puede producir cadenas SMILES sintacticamente invalidas o quimicamente inverosimiles; se recomienda validacion con RDKit u otras herramientas quimioinformaticas.
- Sesgos conocidos: no disponibles; el sesgo vendra determinado por la composicion del dataset de entrenamiento, no documentada.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el codigo auxiliar necesario para el escalado muP (load_novomolgen) puede tener condiciones propias no especificadas en la model card.
- Caveat para produccion: el modelo es un checkpoint preentrenado, no afinado para instrucciones; requerira ajuste fino o prompts especificos para tareas concretas. El numero de descargas y likes es 0, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_af229a56
- Repositorio de codigo (referenciado en la model card como src.utils.runtime): no disponible como URL directa en la informacion proporcionada
- Paper, blog o demo: no disponibles en la informacion proporcionada
