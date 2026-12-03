# M-Azfar/qwen3-1.7b-function-calling-lora

## Resumen

Qwen3-1.7B Function Calling LoRA es un adaptador LoRA de bajo rango (r=16, alpha=32) entrenado sobre el modelo base Qwen/Qwen3-1.7B para especializarlo en function calling y tool use. Lo desarrolla M-Azfar como submission para el Qwen Local Hackathon 2026 (Qwen Pakistan), y su objetivo concreto es convertir un modelo pequeno de 1.700 millones de parametros en un agente capaz de invocar herramientas de forma implicita a partir de lenguaje natural, sin necesidad de instrucciones de formato en el prompt.

La propuesta tecnica central es la eficiencia: el adaptador pesa 69,8 MB en safetensors y 34,9 MB en GGUF f16, y se combina con el modelo base cuantizado a Q4_K_M (aproximadamente 1,11 GB) para ejecutarse en CPU de portatiles convencionales mediante llama.cpp, sin GPU ni dependencias de API en la nube. Esto lo situa en la categoria de modelos para inferencia 100 % local y privada.

El modelo parte de la arquitectura transformer densa de Qwen3-1.7B y hereda su ventana de contexto y su tokenizador, aunque el adaptador solo se ha entrenado y evaluado en ingles. Su relevancia actual radica en que demuestra que un ajuste fino ligero puede cerrar la brecha entre un modelo base que ignora las herramientas (0,0 % de activacion en el benchmark del autor) y uno que las invoca de forma estructurada (100,0 %), manteniendo intacta la capacidad conversacional sin herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) con adaptador LoRA de bajo rango |
| Parametros totales | 17.432.576 (adaptador LoRA); modelo base Qwen3-1.7B con 1.700 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | GGUF Q4_K_M para el modelo base; adaptador en f16 GGUF y safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT), GGUF (llama.cpp) |
| Rango LoRA / alpha / dropout | r=16, lora_alpha=32, lora_dropout=0.05 |
| Modelo base | Qwen/Qwen3-1.7B |
| Tamano del repositorio | 0,1 GB |
| Libreria | peft (compatible con transformers y llama.cpp) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-1.7B, un transformer denso decoder-only de la familia Qwen3. El ajuste se realiza con LoRA de rango 16, alpha 32 y dropout 0,05, lo que anade 17,4 millones de parametros entrenables sobre el modelo base congelado. El entrenamiento esta orientado a dos objetivos: activar llamadas a herramientas de forma implicita desde prompts conversacionales (protocolo Glaive) y generalizar a APIs no vistas previamente (dataset argilla/apigen-function-calling, con 1.000 APIs empresariales de evaluacion).

La model card no detalla el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO. El formato de prompt sigue la plantilla ChatML de Qwen con etiquetas think vacias antes de la respuesta del asistente, de modo que el modelo emite directamente el JSON de la llamada. La innovacion practica es el empaquetado dual (safetensors para PEFT y GGUF f16 para llama.cpp), que permite cargar el adaptador de forma dinamica en llama-server con --lora-init-without-apply y cambiar de comportamiento sin recargar el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles sobre el modelo base Qwen3-1.7B.
- Function calling implicito: detecta cuando debe invocar una herramienta a partir de lenguaje natural sin instrucciones de formato explicitas.
- Emision de JSON estructurado con nombre de funcion y argumentos, con una tasa de JSON valido del 99,9 % en APIs no vistas.
- Generalizacion out-of-distribution a APIs y herramientas no presentes en el entrenamiento (98,9 % de acierto en nombre de herramienta).
- Modo conversacional sin herramientas con cero alucinacion de llamadas (100 % de acierto en consultas negativas).
- Soporte de tool calling en formato ChatML de Qwen, integrable con llama.cpp y con PEFT/transformers.
- Razonamiento basico y generacion de codigo heredados del modelo base, no reforzados especificamente por el adaptador.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio ni modo thinking extendido en el adaptador.

## Casos de uso

- Agentes locales de escritorio sin conexion: el adaptador, combinado con Qwen3-1.7B en Q4_K_M, permite construir asistentes que invocan funciones del sistema (leer archivos, consultar APIs internas) en un portatil sin GPU y con 1,11 GB de RAM, manteniendo los datos en el dispositivo.
- Automatizacion de atencion al cliente con backend de herramientas: el modelo decide cuando consultar un CRM, un sistema de tickets o una base de conocimiento y emite el JSON de la llamada, con la ventaja de que no alucina herramientas en consultas puramente conversacionales.
- Orquestacion de pipelines de datos: integrado en llama-server con cambio dinamico de LoRA, puede alternar entre modo conversacional y modo tool use dentro de un mismo servicio para enrutar tareas a funciones de ETL o validacion.
- Prototipado rapido de integraciones con APIs de terceros: gracias al 98,9 % de acierto en nombres de herramientas no vistas, sirve para generar llamadas correctas a APIs empresariales nuevas sin reentrenar, reduciendo el tiempo de integracion.
- Asistentes de consulta financiera o meteo en aplicaciones moviles o de borde: el ejemplo de la model card (consulta de cotizacion de NVIDIA o del tiempo en Lahore) ilustra el patron de extraccion de argumentos (ticker, ciudad) con temperatura 0 para respuestas deterministas.
- Educacion y demos de function calling en hardware modesto: al caber en CPU y requerir solo llama.cpp, es util para talleres, cursos y hackathons donde no hay GPUs disponibles y se quiere mostrar el ciclo completo de agente con herramientas.
- Enrutamiento de intenciones en sistemas RAG: el modelo puede clasificar si una consulta requiere recuperacion externa o respuesta directa, actuando como capa de decision antes de invocar el retriever.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card:

| Benchmark | Metrica | Base Qwen3-1.7B | Base + LoRA | Delta |
|---|---|---|---|---|
| Implicit Function Calling (Glaive) | Tool calling pass rate | 0,0 % | 100,0 % | +100,0 pp |
| Implicit Function Calling (Glaive) | Negative chat pass rate | 100,0 % | 100,0 % | 0,0 pp |
| Implicit Function Calling (Glaive) | Overall score | 50,0 % | 100,0 % | +50,0 pp |
| OOD Generalization (1.000 APIs APIGen/xLAM) | Valid JSON rate | 98,0 % | 99,9 % | +1,9 pp |
| OOD Generalization (1.000 APIs APIGen/xLAM) | Tool name accuracy | 97,0 % | 98,9 % | +1,9 pp |
| OOD Generalization (1.000 APIs APIGen/xLAM) | Exact argument accuracy | 75,9 % | 76,8 % | +0,9 pp |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; en CPU el modelo base Q4_K_M ocupa aproximadamente 1,11 GB de RAM y el adaptador f16 GGUF 34,9 MB, con un total cercano a 1,15 GB.
- GPU recomendadas: no aplica para el caso de uso principal; en GPU puede ejecutarse en cualquier tarjeta con al menos 2-3 GB de VRAM en cuantizacion Q4, como GTX 1650 o superiores.
- Cabe en GPU de consumo: si, en RTX 3050, RTX 4060, RTX 4090 y similares, aunque el diseno apunta a CPU.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server con --lora), PEFT + transformers en PyTorch, y potencialmente otros runners compatibles con GGUF y LoRA (Ollama y vLLM no estan confirmados en la model card).
- Latencia y throughput: la model card menciona generacion local de menos de un segundo a pocos segundos en CPU, sin cifras de tokens por segundo ni latencia detalladas.
- Configuracion de referencia en llama-server: -c 2048 -t 6 con el adaptador cargado dinamicamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B Function Calling LoRA (este) | 1,7 B + 17,4 M adaptador | no disponible | Function calling implicito, CPU-first | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1,7 B | no disponible | Modelo generalista | Apache 2.0 | Hugging Face |
| xLAM-1B-fc-r (Salesforce) | 1 B | no disponible | Function calling especializado | CC-BY-NC-4.0 (uso no comercial) | Hugging Face |
| Hammer2.1-1.5b (MadeAgents) | 1,5 B | no disponible | Function calling y agentes | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos de la misma escala porque la informacion proporcionada no incluye datos de rendimiento de terceros. Frente a xLAM, este adaptador ofrece licencia Apache 2.0 para uso comercial, mientras que xLAM-1B-fc-r restringe el uso comercial. Frente a Hammer2.1, la diferencia principal es el enfoque en inferencia CPU pura mediante GGUF y la conservacion del modo conversacional sin herramientas.

## Limitaciones y advertencias

- Solo se ha entrenado y evaluado en ingles; el rendimiento en castellano u otros idiomas no esta verificado y puede degradarse.
- La exactitud de argumentos en APIs no vistas es del 76,8 %, lo que implica que aproximadamente uno de cada cuatro argumentos puede ser incorrecto en entornos out-of-distribution; requiere validacion en produccion.
- El modelo base es de 1,7 B de parametros, por lo que su capacidad de razonamiento complejo, matematicas y codigo es limitada en comparacion con modelos mayores.
- Riesgo de alucinacion en la seleccion de herramientas cuando el esquema de funciones es ambiguo o muy extenso, aunque el benchmark reporta cero alucinaciones en consultas sin herramientas.
- El adaptador depende del formato ChatML de Qwen y de etiquetas think vacias; prompts mal formateados pueden degradar la calidad del JSON.
- La model card no documenta sesgos especificos, composicion del dataset de entrenamiento ni evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; es una submission de hackathon sin mantenimiento declarado.
- No se dispone de informacion sobre la longitud de contexto efectiva tras el ajuste LoRA; conviene no superar ventanas moderadas (el ejemplo usa 2.048 tokens).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/M-Azfar/qwen3-1.7b-function-calling-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de evaluacion APIGen/xLAM: https://huggingface.co/datasets/argilla/apigen-function-calling
- llama.cpp (repositorio de inferencia): https://github.com/ggml-org/llama.cpp
- PEFT (libreria de adaptadores): https://github.com/huggingface/peft
