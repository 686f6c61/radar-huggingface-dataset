# foqunty/fitkoc-qwen-v4-lora

## Resumen

FitCoach v4 es un adaptador LoRA (QLoRA) entrenado sobre el modelo base Qwen3-4B-Instruct-2507, desarrollado por Sedat Çoban (usuario foqunty en Hugging Face). Su proposito es convertir un modelo generalista de 4.000 millones de parametros en un asistente conversacional en turco especializado en fitness y nutricion, capaz de invocar cuatro herramientas concretas mediante function calling: busqueda de ejercicios, generacion de programas de entrenamiento, calculo de calorias y creacion de planes nutricionales.

El modelo resuelve un problema acotado pero representativo: demostrar que un fine-tuning de tool calling puede completarse en menos de 30 minutos sobre una GPU gratuita (Colab T4) con un dataset de solo 361 conversaciones en turco, y aun asi mejorar de forma medible el comportamiento del modelo base en la seleccion y el rellenado de argumentos de herramientas. Es relevante como ejemplo reproducible de adaptacion de un modelo pequeno a un dominio vertical con recursos minimos.

El adaptador tiene un tamano de repositorio de 0,1 GB (solo los pesos LoRA, no el modelo completo) y se distribuye bajo licencia Apache 2.0. La longitud de contexto efectiva del adaptador esta limitada por el entrenamiento a 4.096 tokens, aunque el modelo base Qwen3-4B-Instruct-2507 soporta ventanas mayores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA) sobre transformer decoder-only Qwen3-4B-Instruct-2507 |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 4.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens durante entrenamiento (max_seq_length); contexto del modelo base no especificado en la informacion disponible |
| Tipos de cuantizacion | GGUF q4_k_m (version publicada aparte); el adaptador se entrena en QLoRA (cuantizacion de 4 bits del base) |
| Idiomas soportados | Turco (entrenamiento y uso previsto); la model card lista `tr` y el campo de idiomas de HF indica `en` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF disponible en repositorio separado |
| Rango LoRA (r) | 16 |
| Alpha LoRA | 32 |
| Learning rate | 2e-4 |
| Epocas | 2 |
| Framework de entrenamiento | Unsloth |
| Dataset | foqunty/fitkoc-tool-calling-tr (361 conversaciones en turco) |
| Herramientas | `egzersiz_ara`, `antrenman_programi_olustur`, `kalori_hesapla`, `beslenme_plani_olustur` |

## Arquitectura y entrenamiento

El adaptador se construye mediante QLoRA con la libreria Unsloth sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parametros. La configuracion de LoRA es r=16, alpha=32 y learning rate 2e-4, con 2 epocas y una longitud maxima de secuencia de 4.096 tokens. El entrenamiento completo se ejecuto en 27,8 minutos sobre una GPU T4 gratuita de Colab, alcanzando una perdida final de 0,39 (registrada en `loss.png` y `run_info.json` del repositorio).

El dataset de entrenamiento contiene 361 conversaciones en turco: 277 sinteticas y 84 del tipo "ask-first" (el modelo debe preguntar antes de invocar la herramienta). Los resultados de las herramientas se generaron a partir de codigo real, no simulados. El prompt de entrenamiento emplea la plantilla de chat nativa de Qwen con el parametro `tools=`, y el modelo aprende a responder con la estructura `<tool_call>{"name": ..., "arguments": {...}}</tool_call>`, devolviendo el resultado como mensaje `tool`. No se menciona en la informacion disponible el uso de RLHF o DPO; el ajuste es exclusivamente supervisado sobre el dataset de tool calling.

## Capacidades

- Generacion de texto conversacional en turco sobre temas de gimnasio, calorias y planes de comidas.
- Tool calling / function calling con cuatro herramientas especificas del dominio fitness.
- Formato de invocacion estructurado (`<tool_call>` con nombre y argumentos en JSON) compatible con la plantilla de chat de Qwen.
- Razonamiento multi-turno con resultados de herramientas devueltos como mensajes `tool`.
- Capacidad de "preguntar primero" cuando falta informacion, entrenada explicitamente con 84 conversaciones ask-first.
- Calculo de calorias y generacion de programas de entrenamiento y planes nutricionales a traves de las herramientas.
- Capacidades generales heredadas del modelo base Qwen3-4B-Instruct-2507 (no evaluadas en la informacion disponible).
- No soporta vision, audio ni otros idiomas distintos del turco segun el uso previsto declarado.

## Casos de uso

- Asistente de fitness en turco dentro de una app movil: el modelo gestiona conversaciones multi-turno sobre entrenamiento y nutricion e invoca `antrenman_programi_olustur` para generar rutinas personalizadas a partir de los datos del usuario (sexo, edad, altura, peso, frecuencia semanal).
- Calculo de ingesta calorica diaria: ante una consulta como la del ejemplo de la model card, el modelo invoca `kalori_hesapla` con los parametros del usuario y devuelve una estimacion; adecuado porque la herramienta ejecuta el calculo real y el modelo solo extrae y estructura los argumentos.
- Planificacion de comidas: el modelo llama a `beslenme_plani_olustur` para construir menus ajustados a objetivos de perdida o ganancia de peso, integrable en un backend que valide y ejecute la herramienta.
- Busqueda de ejercicios: `egzersiz_ara` permite responder a consultas del tipo "ejercicios para piernas en casa" recuperando resultados de un catalogo real, lo que reduce alucinaciones frente a la generacion libre.
- Ejemplo didactico de fine-tuning de tool calling: el repositorio `fitkoc-finetune` y el dataset publico permiten reproducir el entrenamiento completo en una GPU gratuita en menos de 30 minutos, util para talleres y prototipos.
- Base para adaptaciones verticales en otros dominios: la receta (QLoRA + Unsloth + dataset de conversaciones con resultados de herramientas reales) es reutilizable para entrenar asistentes con function calling en sectores como banca, soporte tecnico o reservas.
- Despliegue local ligero: la version GGUF q4_k_m permite ejecutar el modelo en Ollama en hardware de consumo para demos y pruebas de integracion con la app FitCoach.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (Ollama, GGUF q4_k_m, temperatura 0):

| Metrica | Qwen3-4B base | FitCoach v4 | FitCoach v3 |
|---|---|---|---|
| Herramienta correcta (test manual) | 71,4% | 71,4% | 57,1% |
| Argumentos correctos, estricto / laxo | 0% / 42,9% | 33,3% / 47,6% | 28,6% / 42,9% |
| Llamadas innecesarias (79 turnos de texto) | 5 | 26 | 32 |
| Herramienta correcta con info completa (escenarios) | 3/8 | 8/8 | 8/8 |
| Peticion resuelta de extremo a extremo (escenarios) | 2/11 | 7/11 | 6/11 |
| Benchmark semana 4 / cifras inventadas | 2,0% / 43% | 4,7% / 1,3% | 15,3% / 3,3% |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA anade un overhead minimo sobre el modelo base de 4.000 millones de parametros. En cuantizacion q4_k_m el modelo completo ronda los 2,5-3 GB de VRAM; en fp16 el base requiere aproximadamente 8 GB.
- GPU recomendadas: cualquier GPU con 8 GB o mas para fp16; 4 GB o mas para la version GGUF q4_k_m. El entrenamiento se realizo en una T4 (16 GB) de Colab.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares con la cuantizacion adecuada.
- Opciones de despliegue: Ollama (`ollama run hf.co/foqunty/fitkoc-qwen-v4-gguf:Q4_K_M`), transformers + PEFT con la plantilla de chat de Qwen y `tools=`, y llama.cpp mediante el GGUF. vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento completo tardo 27,8 minutos en una T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FitCoach v4 (este) | 4.000 M (base) + LoRA r=16 | 4.096 en entrenamiento | Tool calling en turco para fitness | Apache 2.0 | HF (adaptador + GGUF) |
| Qwen3-4B-Instruct-2507 (base) | 4.000 M | No disponible en la informacion | Modelo generalista | No disponible en la informacion | HF |
| FitCoach v3 | 4.000 M (base) + LoRA | No disponible | Version anterior del mismo adaptador | No disponible en la informacion | HF |

La comparativa con alternativas externas de la misma categoria (por ejemplo, otros adaptadores de tool calling en turco) no esta disponible en la informacion proporcionada. La comparacion mas directa es con el modelo base y con la version anterior del propio adaptador, incluida en la tabla de benchmarks.

## Limitaciones y advertencias

- El modelo tiende a invocar una herramienta antes de preguntar cuando falta informacion y puede inventar valores (por ejemplo, "program lazım" produce `gun_sayisi: 4`); la app FitCoach bloquea este tipo de llamadas, pero no esta garantizado en otros entornos.
- Cuando solo se proporciona el campo obligatorio, a veces pide informacion opcional en lugar de invocar la herramienta.
- Rendimiento inferior a la version v3 en el benchmark de resumen de la semana 4 (4,7% frente a 15,3%).
- Mayor numero de llamadas innecesarias que el modelo base (26 frente a 5 en 79 turnos de texto).
- No es consejo medico: las preguntas sobre lesiones, medicacion o enfermedad deben derivarse a un profesional sanitario.
- Uso previsto limitado al turco; no se garantiza calidad en otros idiomas.
- Solo soporta las cuatro herramientas definidas; no esta disenado para otras funciones.
- El campo de idiomas de Hugging Face indica `en` mientras que la model card declara `tr`; conviene verificar el comportamiento real en ingles antes de usarlo en produccion.
- No se han publicado evaluaciones en benchmarks estandar, por lo que la calidad general fuera del dominio fitness no esta cuantificada.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foqunty/fitkoc-qwen-v4-lora
- Version GGUF: https://huggingface.co/foqunty/fitkoc-qwen-v4-gguf
- Dataset de entrenamiento: https://huggingface.co/datasets/foqunty/fitkoc-tool-calling-tr
- Repositorio de fine-tuning: https://github.com/foqunty/fitkoc-finetune
- App FitCoach: https://github.com/foqunty/fitkoc-app
- Modelfile para Ollama: https://github.com/foqunty/fitkoc-finetune/blob/main/Modelfile
- Esquemas de herramientas: https://github.com/foqunty/fitkoc-finetune/blob/main/data/tools.json
- System prompt de la app: https://github.com/foqunty/fitkoc-finetune/blob/main/data/templates/system_prompt_app.txt
- Resultados completos de evaluacion: https://github.com/foqunty/fitkoc-finetune#results
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507
