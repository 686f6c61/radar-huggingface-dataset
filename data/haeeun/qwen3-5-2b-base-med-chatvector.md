# haeeun/Qwen3.5-2B-Base-MED-ChatVector

## Resumen

Qwen3.5-2B-Base-MED-ChatVector es un modelo de la familia Qwen3.5, en su variante base de aproximadamente 2.000 millones de parametros, publicado en Hugging Face por el usuario haeeun. El identificador sugiere un ajuste o derivado orientado al ambito medico ("MED") con un componente de "ChatVector", una tecnica de interpolacion de pesos que transfiere capacidades conversacionales desde un modelo instruido a uno base sin reentrenamiento completo. El pipeline declarado es image-text-to-text, lo que indica soporte multimodal de entrada (imagen y texto), y la arquitectura declarada en los metadatos es qwen3_5.

El modelo es relevante como ejemplo de adaptacion ligera de un modelo base de ~2,2 B de parametros para tareas conversacionales y de dominio medico, con un tamano de repositorio de 4,4 GB compatible con despliegue en GPU de consumo. Sin embargo, la model card esta practicamente vacia (plantilla autogenerada sin rellenar) y no se han publicado especificaciones, datos de entrenamiento, licencia ni evaluaciones, por lo que cualquier uso en produccion exige verificacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer multimodal, segun metadatos del Hub) |
| Parametros totales | 2.213.241.664 (~2,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 4,4 GB |
| Libreria | transformers |
| Fecha de creacion | 2026-12-17 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

Los metadatos del Hub indican la arquitectura qwen3_5 y el pipeline image-text-to-text, lo que apunta a un transformer multimodal capaz de procesar entradas de imagen y texto y generar texto. El nombre del repositorio sugiere que se trata de un modelo base Qwen3.5 de 2 B al que se ha aplicado una tecnica de ChatVector (interpolacion lineal de pesos entre el modelo base y un modelo chat de la misma familia) junto con algun ajuste o seleccion de datos de dominio medico ("MED"). Esta tecnica permite dotar al modelo base de comportamiento conversacional sin un coste de entrenamiento equivalente a un SFT completo.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO, hiperparametros, regimen de precision ni innovaciones tecnicas concretas. La model card es la plantilla por defecto de Hugging Face sin rellenar, por lo que todos los apartados de detalles de entrenamiento figuran como "[More Information Needed]".

## Capacidades

- Generacion de texto conversacional (pipeline conversational declarado en los tags).
- Procesamiento de entradas multimodales imagen-texto (pipeline image-text-to-text).
- Razonamiento y generacion de codigo: no disponible de forma verificada; se heredaria, en su caso, de la familia Qwen3.5 base.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Modo de razonamiento con etiquetas think: no disponible.
- Capacidades de vision: si, segun el pipeline declarado, aunque sin detalles de resolucion, codificador visual ni evaluaciones.

## Casos de uso

- Asistente conversacional ligero en entornos con recursos limitados: con ~2,2 B de parametros y 4,4 GB de pesos en el repositorio, el modelo puede desplegarse en una unica GPU de consumo para prototipos de chat de baja latencia.
- Clasificacion y triaje de consultas medicas textuales: el prefijo "MED" sugiere un ajuste de dominio sanitario; podria usarse para enrutar consultas o extraer informacion estructurada, siempre que se valide su calidad con datos propios.
- Descripcion de imagenes en contextos clinicos o documentales: el pipeline image-text-to-text permite generar descripciones de imagenes o documentos escaneados, aunque la ausencia de evaluaciones obliga a una validacion exhaustiva.
- Base para fine-tuning posterior: al ser un modelo de ~2 B con pesos safetensors y libreria transformers, es un punto de partida economico para SFT con LoRA en tareas especificas.
- Investigacion sobre ChatVector: el modelo sirve como caso de estudio reproducible de interpolacion de pesos para transferir capacidades conversacionales a un modelo base.
- Experimentacion multimodal en entornos academicos: util para comparar el comportamiento de un modelo pequeno multimodal frente a alternativas mayores en tareas de pregunta-respuesta sobre imagen.
- Integracion en pipelines de transformers: al estar etiquetado como endpoints_compatible, puede servirse mediante infraestructura compatible con la API de transformers, previa verificacion de la configuracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5-5 GB en fp16/bf16 para los ~2,2 B de parametros, mas el overhead del codificador visual y la cache KV; en cuantizacion de 8 bits, en torno a 2,5-3 GB; en 4 bits, en torno a 1,5-2 GB (estimaciones teoricas, no verificadas por el autor).
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para fp16 (RTX 3060 Ti, RTX 4060, RTX 4070); A100, H100 o L40S para despliegue con concurrencia.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060/4060/4070 y superiores en fp16, y en GPUs de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan confirmados para esta arquitectura concreta y requeririan verificacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| haeeun/Qwen3.5-2B-Base-MED-ChatVector | ~2,2 B | no disponible | si (image-text-to-text) | no disponible | Hugging Face |
| Qwen2.5-VL-3B-Instruct | ~3 B | no disponible en esta ficha | si | no disponible en esta ficha | Hugging Face |
| SmolVLM-2B | ~2 B | no disponible en esta ficha | si | no disponible en esta ficha | Hugging Face |

La comparativa es orientativa: no se dispone de datos verificados de rendimiento, contexto ni licencia para el modelo analizado, por lo que no es posible establecer una comparacion cuantitativa fiable con alternativas de la misma categoria.

## Limitaciones y advertencias

- Model card vacia: no hay informacion sobre datos de entrenamiento, sesgos, evaluaciones ni uso previsto; cualquier afirmacion sobre su comportamiento es especulativa.
- Licencia no disponible: no se puede asumir uso comercial permitido; es imprescindible contactar con el autor o verificar los terminos antes de cualquier despliegue.
- Riesgo de alucinacion desconocido y potencialmente elevado en dominio medico, donde errores factuales tienen consecuencias graves; no debe usarse como herramienta clinica sin validacion profesional.
- Idiomas no declarados: el soporte multilingue, incluido el castellano, no esta garantizado.
- Longitud de contexto no disponible: no se puede planificar el uso en conversaciones largas o documentos extensos.
- Cero descargas y cero likes: el repositorio no ha sido validado por la comunidad; los pesos podrian contener errores de conversion o de interpolacion.
- El prefijo "MED" no viene acompanado de documentacion sobre el corpus medico utilizado, por lo que no hay garantia de calidad ni de cobertura del dominio.
- Al ser un derivado por ChatVector de un modelo base, puede heredar comportamientos inconsistentes en instrucciones complejas o tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/haeeun/Qwen3.5-2B-Base-MED-ChatVector
- Paper de referencia citado en los tags (Lacoste et al., 2019, Machine Learning Impact calculator): https://arxiv.org/abs/1910.09700
- Calculadora de impacto: https://mlco2.github.io/impact#compute
