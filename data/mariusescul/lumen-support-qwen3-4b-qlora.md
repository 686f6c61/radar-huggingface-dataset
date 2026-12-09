# Mariusescul/lumen-support-qwen3-4b-qlora

## Resumen

Lumen-support-qwen3-4b-qlora es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, publicado por el usuario Mariusescul. Se trata de un proyecto de portafolio que demuestra un flujo completo de ajuste fino supervisado (SFT) para un caso de atencion al cliente de una tienda ficticia de iluminacion llamada "Lumen Home". El adaptador no es un modelo independiente: requiere cargar el modelo base Qwen3-4B-Instruct-2507 en 4 bits y superponer los pesos LoRA para funcionar.

El objetivo declarado es ensenar al modelo un conjunto cerrado de hechos de negocio inventados (tarifas de envio, plazos de devolucion, garantias, horarios de soporte, codigos de descuento, reinicio de lamparas inteligentes) y un tono de respuesta breve y educado. El autor es explicito al advertir que la tienda y sus politicas son ficticias y que el modelo no debe usarse para decisiones reales de atencion al cliente.

Con solo 24 descargas y 0 likes en el momento de la consulta, se trata de un artefacto de demostracion mas que de un modelo listo para produccion. Su interes tecnico radica en la documentacion honesta del proceso: incluye una evaluacion antes/despues en un conjunto de prueba de 30 preguntas, reconoce una alucinacion residual del modelo ajustado y discute por que el ajuste fino no es el mecanismo adecuado para almacenar hechos que cambian con el tiempo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer decoder-only Qwen3-4B-Instruct-2507 |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Qwen3-4B tiene ~4.000 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | QLoRA en 4 bits NF4 con computo en bf16 para el entrenamiento; el adaptador se distribuye en safetensors |
| Idiomas soportados | ingles (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), libreria peft |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de aproximadamente 4.000 millones de parametros. El ajuste se realiza con QLoRA: el modelo base se carga cuantizado en 4 bits NF4 con computo en bf16, y se insertan adaptadores LoRA de rango r=16, alpha=32 y dropout 0.05 en todas las capas de atencion y en las proyecciones MLP. La perdida se calcula unicamente sobre la respuesta del asistente, no sobre el turno del sistema ni del usuario.

Los datos de entrenamiento consisten en 288 ejemplos de chat (system + user + assistant) generados de forma plantillada a partir de un fichero `kb.md` mediante el script `build_dataset.py` del repositorio GitHub del autor. El entrenamiento dura 3 epocas con batch efectivo de 16 (4 x 4 de acumulacion), learning rate 2e-4 con scheduler coseno, 54 pasos en total y longitud maxima de 512 tokens. Se ejecuto en una unica RTX 3090 alquilada, con un tiempo de entrenamiento de aproximadamente 2 minutos y un coste total de sesion de unos 0,34 dolares. Las versiones de librerias empleadas fueron transformers 5.26, trl 1.19, peft 0.22, bitsandbytes 0.50.2 y torch 2.8.

No se emplearon tecnicas de RLHF ni DPO; es un ajuste supervisado clasico. La innovacion tecnica destacable es la honestidad metodologica: el autor documenta que el conjunto de prueba son parafrasis de los mismos 22 temas vistos en entrenamiento, por lo que el resultado 30/30 mide memorizacion de hechos, no generalizacion a preguntas nuevas.

## Capacidades

- Generacion de texto conversacional en ingles con tono breve y educado, orientado a soporte al cliente.
- Reproduccion fiable de hechos fijos de negocio: tarifas y plazos de envio, devoluciones a 30 dias, periodos de garantia, horarios de atencion, codigo de descuento y procedimiento de reinicio de lamparas inteligentes.
- Declinacion controlada ante preguntas desconocidas: redirige al correo de soporte en lugar de inventar una respuesta (comportamiento entrenado, aunque con fugas puntuales).
- No soporta tool calling ni function calling de forma nativa en este adaptador.
- No soporta razonamiento multi-paso ni modo de pensamiento explicito (el modelo base Qwen3-4B-Instruct-2507 es la variante no-thinking).
- No soporta vision, audio ni otras modalidades.
- Capacidad multilingue limitada al ingles; la model card declara solo `en`.

## Casos de uso

- Demostracion educativa de un pipeline QLoRA completo: el adaptador sirve como ejemplo reproducible de diseno de datos, entrenamiento con TRL/PEFT y evaluacion antes/despues, adecuado para cursos y tutoriales de ajuste fino.
- Prototipo de tono y formato para soporte al cliente: util para validar el estilo de respuesta (brevedad, cortesia, redireccion al correo de soporte) antes de invertir en un sistema con recuperacion aumentada.
- Base para experimentos de RAG hibrido: el autor sugiere combinarlo con recuperacion sobre documentos de politica actualizados; el adaptador aportaria el tono y la estructura de respuesta, y el RAG los hechos.
- Generacion de respuestas de FAQ sobre un catalogo cerrado y estable: si los hechos no cambian, el adaptador reproduce correctamente los valores entrenados en preguntas parafraseadas de los mismos temas.
- Evaluacion de estrategias de mitigacion de alucinacion: el caso documentado de la duracion de bombilla (15.000 horas inventadas frente a las 25.000 de la politica) sirve como banco de pruebas para tecnicas de datos negativos y ejemplos variados.
- Referencia para comparativas de coste de entrenamiento: con unos 2 minutos en una RTX 3090 y 0,34 dolares de sesion, es un punto de partida para estimar presupuestos de ajuste fino en dominios pequenos.

## Benchmarks y rendimiento

La model card reporta una evaluacion propia en un conjunto de prueba reservado de 30 preguntas, con dos metricas: comprobacion automatica de palabras clave y lectura manual de las respuestas.

| Metrica | Modelo base | Modelo ajustado |
|---|---|---|
| Comprobacion de palabras clave (30 preguntas) | 13 / 30 | 30 / 30 |
| Lectura manual de las respuestas | ~8 / 30 | 29 / 30 |

El autor advierte que la metrica automatica es generosa: cinco "aprobados" del modelo base eran incorrectos o autocontradictorios (valores de tarjeta regalo en USD, compatibilidad contradictoria con 5 GHz, un servicio de instalacion gratuita inventado y lamparas de lectura "mas vendidas" inventadas). Ademas, uno de los "aprobados" del modelo ajustado es una alucinacion: anadio "15.000 horas (E14)" para la vida de la bombilla cuando la politica dice 25.000 horas. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-4B en 4 bits NF4 ocupa aproximadamente 2,5-3 GB de pesos; con el adaptador LoRA (repo de 0,1 GB) y overhead de activaciones, cabe holgadamente en 6-8 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 3070, RTX 4070, RTX 4090). Para el entrenamiento documentado se uso una RTX 3090.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta moderna con 8 GB o mas, e incluso en configuraciones de 6 GB con cuantizacion mas agresiva.
- Opciones de despliegue: transformers + peft + bitsandbytes (el flujo documentado en la model card); tambien es posible fusionar el adaptador en el modelo base y servir con vLLM o TGI, o convertir a GGUF para llama.cpp/Ollama si se fusiona previamente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El entrenamiento completo tardo unos 2 minutos en una RTX 3090 con 54 pasos y longitud maxima de 512.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparables en benchmarks estandar para este adaptador. A continuacion se comparan caracteristicas estructurales con alternativas de la misma categoria (adaptadores LoRA de dominio y el modelo base sin ajustar).

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lumen-support-qwen3-4b-qlora | Adaptador sobre ~4B | no disponible | LoRA QLoRA r=16 sobre Qwen3-4B-Instruct-2507 | Apache 2.0 | Hugging Face, 24 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4B | no disponible en la informacion | Transformer decoder-only instruct | Apache 2.0 | Hugging Face, ampliamente distribuido |
| Adaptadores LoRA de dominio genericos | Variable | Heredado del base | LoRA sobre modelos de 3-8B | Segun base | Multiples en Hugging Face |

La comparativa con alternativas concretas de la misma tarea (soporte al cliente sobre Qwen3-4B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Proyecto de portafolio con datos ficticios: la tienda "Lumen Home" y todas sus politicas son inventadas; el autor prohibe explicitamente su uso para decisiones reales de atencion al cliente.
- Alucinacion documentada: el modelo ajustado inventa "15.000 horas (E14)" de vida de bombilla cuando la politica dice 25.000 horas. Mas datos variados y ejemplos negativos mitigarian este fallo.
- El ajuste fino es un mecanismo debil para almacenar hechos: si las politicas cambian, el modelo no se actualiza sin reentrenar; el autor recomienda RAG sobre documentos actualizados como diseno principal.
- Evaluacion no representativa de generalizacion: las 30 preguntas de prueba son parafrasis de los mismos 22 temas de entrenamiento, por lo que 30/30 mide memorizacion, no capacidad ante preguntas nuevas.
- Datos pequenos (288 ejemplos) y respuestas generadas por plantilla: el texto resultante es repetitivo en formulacion.
- Solo ingles: no hay soporte multilingue declarado; el castellano no esta cubierto.
- Sin soporte de tool calling ni razonamiento multi-paso: no es adecuado para agentes o pipelines que requieran invocar funciones.
- Licencia Apache 2.0 permisiva para uso comercial, pero las advertencias del autor sobre datos ficticios y alucinaciones desaconsejan cualquier despliegue en produccion sin validacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mariusescul/lumen-support-qwen3-4b-qlora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio GitHub con `build_dataset.py` y `results.md`: mencionado en la model card, URL no disponible en la informacion proporcionada
- Paper o blog tecnico adicional: no disponible en la informacion proporcionada
