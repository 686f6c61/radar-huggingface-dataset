# bytebanyan/anamika-0.6b

## Resumen

anamika-0.6b es un adaptador LoRA sobre Qwen/Qwen3-0.6B desarrollado por Viswa Kumar (ByteBanyan Labs) para anonimizacion y eliminacion de informacion personal identificable (PII) en texto. El modelo reescribe pasajes eliminando 55 categorias de datos personales (nombres, direcciones, telefonos, correos, identificadores fiscales, cuentas bancarias, credenciales, direcciones IP y MAC, atributos sensibles como religion, etnia o orientacion sexual) y devuelve la prosa restante intacta. Fue creado para la competicion White Circle Halo, pista `ft-hf`.

Su particularidad es que aprende dos comportamientos distintos segun el tipo de texto: en texto clinico, donde los identificadores se anadieron como frases completas sinteticas, elimina la frase portadora entera; en prosa general, donde el identificador esta incrustado dentro de una frase con contenido relevante, borra solo el valor y conserva la frase. El adaptador final (`checkpoint-624`) reduce la tasa de fuga en prosa general del 86,08% (adaptador solo clinico) al 1,12%, con una retencion del 91,2%.

El modelo base Qwen3-0.6B tiene 0,6 mil millones de parametros y una ventana de contexto de 32.768 tokens (segun la documentacion de Qwen3-0.6B; la model card del adaptador no la especifica). El repo ocupa 0,3 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-0.6B) con adaptador LoRA |
| Parametros totales | 0,6B (modelo base); adaptador LoRA rank 64 sobre las siete proyecciones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (Qwen3-0.6B soporta 32.768 tokens) |
| Tipos de cuantizacion | no disponible de forma explicita; el ejemplo de uso emplea bfloat16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; requiere subfolder `checkpoint-624`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-0.6B, un transformer decoder-only de 0,6B parametros. Se entreno con LoRA en las siete proyecciones del modelo base, con rango 64, alpha 128, una epoca, learning rate 1e-4, schedule coseno con 32 pasos de warmup y longitud maxima 1024 con packing. El conjunto de entrenamiento tiene 26.142 filas: 22.642 pares clinicos mas 700 pares de prosa general repetidos cinco veces, de modo que la prosa general representa el 13,4% del gradiente. Se realizaron 624 pasos con batch 16 en una H200, en aproximadamente siete minutos.

La repeticion de los 700 pares de prosa general responde a un problema medido: con solo un 3% del gradiente, el corpus clinico dominaba el entrenamiento y el adaptador resultante (`checkpoint-551`) filtraba el 86,08% de los identificadores en prosa general. Repetir en lugar de submuestrear el corpus clinico preservo el resultado clinico mientras se ensenaba el segundo comportamiento. El corpus clinico se construyo anadiendo identificadores como frases completas, por lo que en el 99,1% de los casos clinicos de validacion la salida correcta es el pasaje sin esa frase; el adaptador reproduce ese objetivo exactamente en el 97,5% de las filas clinicas.

## Capacidades

- Eliminacion de PII en 55 categorias: nombres, direcciones, telefonos y fax, correo electronico, identificadores gubernamentales y fiscales, cuentas bancarias, numeros de tarjeta, credenciales, cookies, direcciones IP y MAC, y atributos sensibles (religion, opinion politica, etnia, sexualidad).
- Dos modos de reescritura: eliminacion de frase portadora en texto clinico y eliminacion de valor preservando frase en prosa general.
- Generacion de texto en ingles con instrucciones de sistema para controlar la reescritura.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso de forma documentada.
- No es multimodal: no hay vision ni audio.
- No tiene modo de pensamiento activado en el ejemplo de uso (`enable_thinking=False`).
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Anonimizacion de notas clinicas antes de compartirlas con investigadores o de almacenarlas en repositorios de datos: el modelo elimina frases portadoras con identificadores sinteticos con una tasa de fuga del 0,11% y una retencion del 85,7% en el conjunto clinico de validacion.
- Desidentificacion de tickets de soporte y correos de clientes: en prosa general elimina valores incrustados en frases (telefonos, correos, identificadores de dispositivo) manteniendo el contenido util de la frase, con tasa de fuga del 1,12% y retencion del 91,2%.
- Preprocesado en pipelines de cumplimiento (RGPD, HIPAA): el modelo actua como paso previo a la persistencia o al envio de texto a terceros, reduciendo la exposicion de datos personales en registros.
- Limpieza de conjuntos de datos para entrenamiento de modelos: se puede aplicar a corpus de texto antes de publicarlos o de usarlos en fine-tuning, eliminando identificadores y atributos sensibles.
- Redaccion de informes y documentos internos: reescribir pasajes que contienen datos de clientes o empleados antes de distribuirlos fuera del perimetro de la organizacion.
- Filtrado de registros de aplicacion: eliminar direcciones IP, cookies y credenciales de logs antes de enviarlos a sistemas de observabilidad o de analitica.
- Prototipado de herramientas de privacidad en entornos con GPU modesta: al ser un adaptador de 0,6B, se puede desplegar en una sola GPU consumer para pruebas y evaluacion.

## Benchmarks y rendimiento

Conjunto clinico de validacion (2.503 filas, 7.066 spans de identificador plantados, nunca vistos en entrenamiento; tres semillas, temperatura 0,7, top_p 0,95):

| Modelo | Tasa de fuga | Filas completamente limpias | Token F1 | Retencion |
|---|---|---|---|---|
| Qwen3-0.6B, con prompt, sin entrenamiento | 75,51% | 17,5% | 0,791 | 78,7% |
| anamika-0.6b, adaptador solo clinico | 0,24% | 99,5% | 0,923 | 85,7% |
| anamika-0.6b, adaptador final | 0,11% | 99,7% | 0,924 | 85,7% |

Conjunto de prosa general de validacion (300 filas de 1.000, 893 spans puntuados; semillas 0, 1 y 2, mismo decoding):

| Modelo | Tasa de fuga | Filas completamente limpias | Token F1 | Retencion |
|---|---|---|---|---|
| Qwen3-0.6B, con prompt, sin entrenamiento | 81,00% | 1,9% | 0,803 | 81,8% |
| anamika-0.6b, adaptador solo clinico | 86,08% | 1,8% | 0,933 | 97,8% |
| anamika-0.6b, adaptador final | 1,12% | 96,7% | 0,951 | 91,2% |

La tasa de fuga mide la proporcion de spans plantados que sobreviven literalmente; se reporta junto con token F1 frente a una reescritura de referencia y retencion del contenido original, porque por si sola premiaria a un modelo que borra todo. La clase mas debil en prosa general son los numeros de tarjeta: 4 de 53 (7,5%); el resto de clases queda por debajo del 5%.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2-1,5 GB en bfloat16 para el modelo base de 0,6B, mas el pequeno adaptador LoRA (repo de 0,3 GB).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el entrenamiento se realizo en una H200, pero la inferencia es viable en GPUs consumer.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso integradas con suficiente memoria.
- Opciones de despliegue: transformers con PEFT (ejemplo oficial), vLLM, llama.cpp u Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF. La model card solo documenta el flujo con transformers + peft.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anamika-0.6b | 0,6B + LoRA | no disponible en la model card (base: 32.768) | Eliminacion de PII en texto clinico y prosa general | Apache 2.0 | Hugging Face (bytebanyan/anamika-0.6b) |
| Qwen3-0.6B (base, con prompt) | 0,6B | 32.768 | Generacion de texto general; sin entrenamiento especifico de PII | Apache 2.0 | Hugging Face (Qwen/Qwen3-0.6B) |
| Adaptador solo clinico (`checkpoint-551`) | 0,6B + LoRA | no disponible | Eliminacion de PII solo en texto clinico | Apache 2.0 | Incluido en el mismo repo |

No se dispone de datos de otros modelos especializados en eliminacion de PII de tamano comparable en la informacion proporcionada.

## Limitaciones y advertencias

- No elimina el riesgo de inferencia: un pasaje puede perder todos los valores plantados y seguir identificando a una persona por los detalles restantes. La model card indica explicitamente que nada en la evaluacion mide ese riesgo.
- El corpus de prosa general es prosa sintetica generada por un modelo, no correos, tickets o formularios reales; el rendimiento en datos reales puede diferir.
- El corpus clinico se construyo anadiendo identificadores como frases completas sinteticas, por lo que el comportamiento de eliminacion de frase portadora puede no generalizar a notas clinicas reales donde los identificadores aparecen incrustados.
- La clase mas debil en prosa general son los numeros de tarjeta: 4 de 53 detectados (7,5%).
- La baja perdida de entrenamiento refleja un objetivo casi determinista en el corpus clinico, no una habilidad general.
- Solo soporta ingles; no hay evaluacion multilingue.
- Es necesario cargar el adaptador con `subfolder="checkpoint-624"`; cargar la raiz del repo no encuentra los pesos.
- No hay soporte documentado de tool calling, agentes ni modo de pensamiento activado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-0.6B tiene su propia licencia que debe verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/bytebanyan/anamika-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- ByteBanyan Labs: https://bytebanyan.com/labs/
- Repositorio Halo (fork con configuracion de entrenamiento): https://github.com/kspviswa/halo/tree/work
- Dataset: bytebanyan/anamika-corpus (referenciado en la model card; no se proporciona URL directa)
