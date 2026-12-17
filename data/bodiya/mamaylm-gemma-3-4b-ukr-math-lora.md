# Bodiya/mamaylm-gemma-3-4b-ukr-math-lora

## Resumen

Bodiya/mamaylm-gemma-3-4b-ukr-math-lora es un adaptador LoRA (PEFT) entrenado sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, una variante afinada para ucraniano de Google Gemma 3 4B IT. El adaptador esta especializado en problemas de aritmetica de educacion primaria en ucraniano: genera un razonamiento breve seguido de una respuesta numerica normalizada. El repositorio ocupa 0,2 GB, lo que confirma que solo contiene los pesos del adaptador, no el modelo completo.

El modelo resuelve un problema muy concreto: la resolucion de problemas matematicos escolares en ucraniano con formato de respuesta estricto (razonamiento corto + numero final). Es relevante porque demuestra que un ajuste fino ligero (LoRA de rango 16 sobre 1219 ejemplos) eleva la precision de validacion del 88,67 % al 97,67 % sobre el modelo base MamayLM, y del 88,67 % al 96,67 % sobre Gemma 3 4B IT. Fue desarrollado para la competicion Ukrainian School Math SLM HW4 UCU AI 2026 en Kaggle.

Al tratarse de un adaptador y no de un modelo autonomo, su uso requiere cargar primero el modelo base y aplicar despues los pesos LoRA. No hay informacion publicada sobre arquitectura interna del adaptador mas alla de los hiperparametros de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Gemma 3 4B IT; rango 16, alpha 16, dropout 0 |
| Parametros totales | No disponible (adaptador de 0,2 GB; el modelo base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (longitud de secuencia usada en entrenamiento); contexto del modelo base no disponible |
| Tipos de cuantizacion | No especificados en la model card; el ejemplo de uso indica load_in_4bit=False |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | Gemma |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Gemma 3 4B IT en su variante MamayLM, un ajuste de INSAIT-Institute orientado al ucraniano. El entrenamiento se realizo con Unsloth LoRA SFT sobre todas las proyecciones lineales seleccionadas de atencion y MLP, con rango 16, alpha 16, dropout 0, dos epocas, tasa de aprendizaje 2e-4, tamano de batch efectivo 16, longitud de secuencia 1024 y semilla 42. El entrenamiento uso fp16 en CUDA, sin bf16.

Los datos de entrenamiento son soluciones sinteticas generadas a partir del split de entrenamiento de UCU AI HW4. Solo se conservaron las soluciones cuya respuesta extraida coincidia con la respuesta gold, y se selecciono la solucion correcta mas corta por problema. Las filas de validacion se excluyeron de la generacion del profesor y del SFT. El profesor resolvio el 99,4 % de los problemas y se conservaron 1219 ejemplos de entrenamiento. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de razonamiento breve seguido de una respuesta numerica normalizada para problemas de aritmetica escolar en ucraniano.
- Resolucion de problemas matematicos de educacion primaria (aritmetica basica).
- Capacidades heredadas del modelo base Gemma 3 4B IT (generacion de texto general, comprension multilingue), aunque el adaptador no las refuerza y puede degradarlas fuera de dominio.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- No se documenta modo thinking, vision ni audio en este adaptador.
- Capacidad multilingue limitada al ucraniano segun la etiqueta de idioma del repositorio.

## Casos de uso

- Evaluacion academica automatizada de aritmetica escolar en ucraniano: el adaptador produce una respuesta numerica normalizada facil de comparar con una respuesta gold, lo que simplifica la correccion automatica en plataformas educativas.
- Tutoria de matematicas de primaria en ucraniano: el formato de razonamiento corto mas respuesta permite mostrar al alumno el paso a paso y el resultado final de forma consistente.
- Generacion de bancos de ejercicios resueltos: a partir de enunciados de aritmetica, el modelo puede producir soluciones de referencia para materiales didacticos, siempre con verificacion posterior.
- Investigacion en ajuste fino eficiente: sirve como referencia reproducible de LoRA SFT con Unsloth sobre Gemma 3 4B, con hiperparametros y datos documentados, para experimentos de especializacion en dominios acotados.
- Competiciones y benchmarks de SLM en ucraniano: el adaptador esta disenado para la competicion Ukrainian School Math SLM HW4 UCU AI 2026 y puede usarse como linea base en tareas similares.
- Prototipado de asistentes educativos de bajo coste: al ser un adaptador de 0,2 GB sobre un modelo de 4B, se puede desplegar en infraestructura modesta para validar flujos de correccion y feedback antes de escalar.

## Benchmarks y rendimiento

| Modelo / configuracion | Precision de validacion |
|---|---|
| Gemma 3 4B IT con CoT (antes del ajuste) | 0,8867 |
| Gemma 3 4B IT tras el ajuste | 0,9667 |
| MamayLM tras el ajuste | 0,9767 |

Datos tomados de la model card. No se publican resultados en benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al cargar el modelo base de 4B en fp16 se requieren aproximadamente 8-10 GB de VRAM, y en 4 bits aproximadamente 3-4 GB (estimacion orientativa, no confirmada en la model card).
- GPU recomendadas: no disponibles en la informacion proporcionada. El entrenamiento se realizo con fp16 en CUDA, lo que sugiere GPU con soporte CUDA y al menos 16 GB de VRAM para el ajuste.
- Compatibilidad con GPU de consumo: probable en GPUs con 8 GB o mas en cuantizacion de 4 bits, aunque no esta confirmado por el autor.
- Opciones de despliegue: el ejemplo de uso emplea la libreria Unsloth (FastModel). No se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bodiya/mamaylm-gemma-3-4b-ukr-math-lora | Adaptador LoRA sobre 4B | 1024 tokens (entrenamiento) | 0,9767 en validacion (MamayLM) | Gemma | Hugging Face |
| INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 | 4B | No disponible | 0,9767 tras aplicar el adaptador | Gemma | Hugging Face |
| Gemma 3 4B IT | 4B | No disponible | 0,9667 tras el ajuste; 0,8867 antes | Gemma | Hugging Face |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta especializado en aritmetica escolar de primaria en ucraniano; fuera de ese dominio puede producir razonamientos o respuestas incorrectas.
- Puede fallar en problemas ambiguos o fuera de dominio; la model card recomienda verificar las respuestas generadas antes de usarlas.
- No se han evaluado sesgos; al heredar el comportamiento del modelo base Gemma 3 4B IT, puede arrastrar los sesgos de este.
- Riesgo de alucinacion en razonamientos y respuestas numericas, especialmente con enunciados atipicos.
- La licencia Gemma impone restricciones de uso comercial que deben revisarse antes de desplegar en produccion.
- El adaptador no es autonomo: requiere cargar el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 y aplicar los pesos LoRA.
- La longitud de secuencia de entrenamiento es de 1024 tokens, lo que limita el rendimiento en enunciados muy largos.
- Solo se documenta soporte para ucraniano; el rendimiento en otros idiomas no esta garantizado.
- El conjunto de entrenamiento es pequeno (1219 ejemplos), lo que puede limitar la generalizacion.

## Enlaces

- Hugging Face: https://huggingface.co/Bodiya/mamaylm-gemma-3-4b-ukr-math-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Competicion: https://www.kaggle.com/competitions/ukrainian-school-math-slm-hw4-ucu-ai-2026
