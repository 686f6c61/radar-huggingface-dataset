# kryvulia/MamayLM-4B-uk-math-lora

## Resumen

MamayLM-4B-uk-math-lora es un adaptador LoRA entrenado sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, una variante en ucraniano de Gemma 3 de 4B parametros desarrollada por el INSAIT Institute. El adaptador lo publica la usuaria kryvulia en el contexto de la competicion de Kaggle "Ukrainian School Math with Small LLMs" (UCU AI 2026, tarea 4) y esta especializado en resolver problemas de matematicas de enunciado verbal de quinto de primaria en ucraniano.

El problema que aborda es concreto: mejorar la precision de un modelo pequeno (4B) en una tarea estrecha y bien delimitada mediante destilacion desde un profesor mayor (Qwen/Qwen3-8B) y ajuste fino con LoRA. El adaptador anade 29.802.496 parametros entrenables sobre las proyecciones q, k, v, o, gate, up y down del transformer, manteniendo congelados los pesos base. No modifica la torre de vision.

Su relevancia es doble: por un lado demuestra que un adaptador de rango 16 entrenado en dos GPUs T4 de Kaggle durante 49 minutos puede elevar la precision exacta del 86,1 % al 99,2 % en validacion mediante voto mayoritario sobre dos formatos de solucion (razonamiento paso a paso y programa Python). Por otro, es un ejemplo reproducible de destilacion con verificacion de respuestas y de ajuste fino eficiente en parametros aplicado a un dominio educativo y a un idioma de bajos recursos como el ucraniano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Gemma 3 4B, modelo base MamayLM-Gemma-3-4B-IT-v1.0) |
| Parametros totales | 29.802.496 parametros entrenables en el adaptador; el modelo base completo no se especifica en la informacion disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite las cuantizaciones habituales de Gemma 3, no confirmadas en la model card) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las proyecciones q, k, v, o, gate, up y down del modelo de lenguaje, sin tocar la torre de vision. La configuracion LoRA es rango 16, alpha 32 y dropout 0,05, con 29.802.496 parametros entrenables. Los pesos base se mantienen congelados en float32 sobre dos GPUs Kaggle T4, y el entrenamiento completo dura 49,1 minutos. El optimizador es AdamW con tasa de aprendizaje 0,0002, calentamiento lineal y decaimiento, una epoca, 16 problemas por paso (127 pasos) y perdida calculada unicamente sobre los tokens de la solucion.

Los datos de entrenamiento proceden de las particiones 1 a 3 del train.csv de la competicion: 1144 problemas que cubren 29 habilidades, con la particion 0 (382 problemas) reservada para validacion. No se usaron problemas de test ni problemas sinteticos. Las soluciones se generaron por destilacion desde Qwen/Qwen3-8B en modo sin thinking (etiquetas think desactivadas), con cuatro soluciones por problema en dos formatos: razonamiento paso a paso terminado en "Відповідь: <numero>" y un programa Python que imprime la respuesta. Solo se conservaron las soluciones cuya respuesta coincidia con la respuesta conocida (ejecutando los programas), y se tomo la mas corta correcta por problema y formato, resultando en 2029 ejemplos de entrenamiento. La innovacion tecnica principal es ese filtrado por verificacion exacta de la respuesta final antes de destilar, que evita propagar soluciones erroneas del profesor.

## Capacidades

- Resolucion de problemas de matematicas de enunciado verbal de quinto de primaria en ucraniano, con respuesta numerica final.
- Generacion de razonamiento paso a paso en ucraniano que termina en el formato "Відповідь: <numero>".
- Generacion de programas Python que calculan e imprimen la respuesta, lo que permite verificar el resultado ejecutando el codigo.
- Autoconsistencia: el adaptador esta pensado para usarse con muestreo multiple y voto mayoritario (temperature 0,7, top-p 0,95), estrategia con la que alcanza sus mejores resultados.
- Capacidades generales heredadas del modelo base MamayLM-Gemma-3-4B-IT-v1.0 (conversacion en ucraniano, vision, etc.), aunque el adaptador no las ha sido entrenado especificamente y la model card no las documenta.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico multi-paso en la informacion disponible.

## Casos de uso

- Correccion automatica de deberes de matematicas de primaria en ucraniano: el adaptador devuelve la respuesta canonica en formato "Відповідь: <numero>", lo que permite comparacion exacta contra la solucion del profesorado sin parsing complejo.
- Tutoria educativa con explicacion: el formato de razonamiento paso a paso permite mostrar al alumnado el desarrollo del problema, no solo el resultado, con un modelo de 4B desplegable en hardware modesto.
- Generacion verificable de codigo Python para problemas aritmeticos: el formato de programa ejecutable permite comprobar la respuesta en un sandbox antes de mostrarla, reduciendo el riesgo de respuesta incorrecta.
- Evaluacion comparativa de modelos pequenos en ucraniano: el adaptador y su conjunto de validacion de 382 problemas con 29 habilidades sirven como referencia reproducible para medir mejoras de ajuste fino en un idioma de bajos recursos.
- Despliegue en entornos con recursos limitados: al ser un adaptador sobre un modelo de 4B, puede servirse con vLLM, TGI o llama.cpp sobre una unica GPU consumer, lo que lo hace viable en centros educativos o proyectos con presupuesto reducido.
- Investigacion sobre destilacion con filtrado por verificacion: el pipeline (profesor Qwen3-8B, cuatro muestras por problema, dos formatos, filtrado por respuesta exacta) es directamente reutilizable para otros dominios e idiomas.
- Integracion en plataformas de olimpiadas o competiciones escolares: el modo de autoconsistencia con voto mayoritario sobre ambos formatos (sc_mix_n4) alcanza 0,990 de precision exacta en validacion, adecuado para generacion de soluciones de referencia.

## Benchmarks y rendimiento

Resultados de validacion en la particion 0 (382 problemas, coincidencia exacta de la respuesta canonica). `sc_*_nK` denota voto mayoritario sobre K soluciones muestreadas por formato (temperature 0,7, top-p 0,95); `sc_mix` vota sobre ambos formatos.

| Estrategia | Precision |
|---|---|
| cot (zero-shot, paso a paso) | 0,966 |
| tool (zero-shot, programa Python) | 0,856 |
| sc_cot_n4 | 0,974 |
| sc_tool_n4 | 0,872 |
| sc_mix_n4 | 0,990 |
| sc_cot_n8 | 0,971 |
| sc_tool_n8 | 0,877 |
| sc_mix_n8 | 0,992 |

Comparativa con el modelo base MamayLM con los mismos prompts zero-shot: cot 0,861 y tool 0,738; su mejor resultado con prompting (3 ejemplos few-shot y voto mayoritario sobre 8 + 8 muestras) fue 0,958. En la clasificacion publica de Kaggle con sc_mix_n4 el adaptador obtiene 0,983, frente a 0,958 del mejor resultado solo con prompting.

## Requisitos de hardware

- El adaptador en si ocupa 0,2 GB en el repositorio; el coste real de inferencia lo determina el modelo base de 4B.
- Entrenamiento realizado en dos GPUs Kaggle T4 (16 GB cada una) en float32 con pesos base congelados, en 49,1 minutos.
- Inferencia: el modelo base de 4B en bfloat16 requiere aproximadamente 8-9 GB de VRAM; en float32, alrededor de 16 GB. La model card advierte que Gemma 3 desborda en float16, por lo que debe usarse bfloat16 o float32.
- Cabe en GPUs consumer con al menos 12-16 GB de VRAM (RTX 4080, RTX 4090, RTX 3090) en bfloat16; en cuantizaciones de 8 o 4 bits cabria en GPUs de 8 GB, aunque la model card no confirma configuraciones cuantizadas del adaptador.
- Despliegue: la carga documentada usa transformers y peft; para servicio en produccion son opciones habituales vLLM o TGI con soporte de adaptadores LoRA, y llama.cpp u Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MamayLM-4B-uk-math-lora (este) | 4B + LoRA de 29,8M entrenables | no disponible | 0,990 (sc_mix_n4, validacion) | no disponible | Hugging Face, adaptador PEFT |
| MamayLM-Gemma-3-4B-IT-v1.0 (base) | 4B | no disponible | 0,861 (cot zero-shot); 0,958 con few-shot y voto | no disponible | Hugging Face |
| Qwen/Qwen3-8B (profesor de destilacion) | 8B | no disponible | no evaluado en esta tarea | no disponible | Hugging Face |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de otros adaptadores o modelos especializados en matematicas escolares en ucraniano para ampliar la tabla.

## Limitaciones y advertencias

- El adaptador esta entrenado exclusivamente para problemas de matematicas de quinto de primaria en ucraniano; su rendimiento fuera de ese dominio o idioma no esta documentado y probablemente degrade las capacidades generales del modelo base.
- Los resultados de validacion se obtuvieron sobre la particion 0 del conjunto de la competicion, con 382 problemas; la generalizacion a otros examenes o estilos de enunciado no esta verificada.
- La licencia no aparece en la informacion disponible, lo que impide confirmar si se permite uso comercial; debe consultarse antes de cualquier despliegue en produccion.
- El adaptador depende del modelo base MamayLM-Gemma-3-4B-IT-v1.0, cuyas condiciones de licencia y sesgos se heredan.
- La model card advierte de que Gemma 3 desborda en float16; usar float16 en produccion puede producir resultados incorrectos.
- El mejor resultado (0,992) requiere muestreo multiple y voto mayoritario sobre dos formatos, lo que multiplica el coste de inferencia por 8 o mas respecto a una unica pasada.
- Riesgo de alucinacion en el razonamiento intermedio: aunque la respuesta final sea verificable, los pasos pueden contener errores; en el formato de programa Python conviene ejecutar el codigo en un sandbox antes de confiar en la salida.
- No se documentan sesgos especificos ni evaluaciones de seguridad; al tratarse de un modelo educativo, la supervision humana sigue siendo recomendable.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/kryvulia/MamayLM-4B-uk-math-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Profesor de destilacion: https://huggingface.co/Qwen/Qwen3-8B
- Codigo del proyecto: https://github.com/anna-kryvulia/ucu-ai-hw-math-llm
- Definicion de prompts: https://github.com/anna-kryvulia/ucu-ai-hw-math-llm/blob/main/src/hwkit/llm.py
