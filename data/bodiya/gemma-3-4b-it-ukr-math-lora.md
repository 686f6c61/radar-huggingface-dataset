# Bodiya/gemma-3-4b-it-ukr-math-lora

## Resumen

Bodiya/gemma-3-4b-it-ukr-math-lora es un adaptador LoRA de PEFT entrenado sobre el modelo base google/gemma-3-4b-it de Google. Su objetivo es resolver problemas de matematicas de educacion primaria en ucraniano, generando una cadena de razonamiento concisa (chain-of-thought) y una respuesta numerica final normalizada. Lo desarrolla el usuario Bodiya como parte de la competicion Ukrainian School Math SLM HW4 de UCU AI 2026.

El adaptador se entrena con Unsloth LoRA SFT sobre 1219 ejemplos sinteticos filtrados (de un 99,4 % de soluciones del profesor retenidas) y mejora la precision de validacion del modelo base desde 0,8867 hasta 0,9667. Es un modelo especializado y de nicho, con 31 descargas y 0 likes en el momento de la consulta, orientado exclusivamente a aritmetica escolar en ucraniano.

La relevancia practica es limitada fuera de su dominio: sirve como ejemplo de fine-tuning ligero con LoRA sobre un modelo de 4B y como referencia para tareas de razonamiento matematico en ucraniano, pero no esta pensado para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (Gemma 3 4B IT) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base es de ~4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (longitud de secuencia usada en entrenamiento) |
| Tipos de cuantizacion | No disponible (entrenamiento en fp16; inferencia segun el modelo base) |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-3-4b-it, un transformer de 4B parametros. El fine-tuning usa Unsloth LoRA SFT con rango 16, alpha 16, dropout 0, aplicado a todas las proyecciones lineales seleccionadas de atencion y MLP. Se entrena durante dos epocas con tasa de aprendizaje 2e-4, tamano de lote efectivo 16, longitud de secuencia 1024 y semilla 42, en fp16 sobre CUDA (sin bf16).

Los datos de entrenamiento son soluciones sinteticas generadas por un profesor sobre la particion de entrenamiento de UCU AI HW4. Solo se retienen las soluciones del profesor cuyo resultado extraido coincide con la respuesta de entrenamiento; las filas de validacion se excluyen de la generacion del profesor y del SFT. El porcentaje de soluciones del profesor aceptadas es del 99,4 % y se conservan 1219 ejemplos de entrenamiento. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Razonamiento matematico de educacion primaria en ucraniano con cadena de pensamiento concisa.
- Generacion de una respuesta numerica final normalizada.
- Fine-tuning especializado sobre un modelo instructivo (Gemma 3 4B IT), por lo que hereda capacidades conversacionales basicas del base.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso fuera del dominio aritmetico.
- No se documentan capacidades de vision, audio ni modo de pensamiento explicito.
- Capacidad multilingue no documentada; el adaptador esta orientado solo a ucraniano.

## Casos de uso

- Correccion automatica de ejercicios de aritmetica escolar en ucraniano: el adaptador genera la solucion y la respuesta final normalizada, lo que permite compararla con la respuesta esperada en un pipeline de evaluacion.
- Asistente educativo para alumnos de primaria: puede explicar paso a paso problemas sencillos en ucraniano gracias a la cadena de razonamiento concisa que produce.
- Generacion de conjuntos de datos sinteticos de matematicas en ucraniano: sirve como modelo docente para etiquetar o filtrar problemas con respuesta verificable.
- Investigacion en fine-tuning eficiente: es un ejemplo reproducible de LoRA SFT con Unsloth sobre un modelo de 4B, util para comparar hiperparametros y tecnicas de filtrado de datos.
- Evaluacion comparativa de modelos pequenos en ucraniano: el adaptador aporta una linea base especializada frente a modelos generalistas en tareas de aritmetica escolar.
- Prototipado de tutores conversacionales de bajo coste: al apoyarse en un modelo de 4B, puede desplegarse en hardware modesto para pruebas de concepto en ucraniano.
- Filtrado de calidad de datos: el criterio de retencion (coincidencia de respuesta extraida) puede reutilizarse para validar soluciones generadas por otros modelos.

## Benchmarks y rendimiento

| Metrica | Antes del fine-tuning (Gemma CoT) | Despues del fine-tuning (Gemma) | Despues del fine-tuning (MamayLM) |
|---|---|---|---|
| Precision de validacion | 0,8867 | 0,9667 | 0,9767 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores corresponden a la precision de validacion reportada por el autor en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre un modelo de 4B, la huella depende de la cuantizacion del modelo base (aproximadamente 8-10 GB en fp16 y menos en 4-bit, estimacion orientativa no confirmada por el autor).
- GPU recomendadas: no disponible; el entrenamiento se realizo en CUDA con fp16, sin especificar modelo de GPU.
- Cabe en GPU de consumo: previsiblemente si, en tarjetas con 8-16 GB de VRAM segun cuantizacion, aunque no hay datos confirmados.
- Opciones de despliegue: el ejemplo de la model card usa Unsloth (FastModel); al ser un adaptador PEFT sobre Gemma 3 4B IT, es compatible con frameworks que soporten PEFT, aunque no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bodiya/gemma-3-4b-it-ukr-math-lora | Adaptador sobre 4B | 1024 (entrenamiento) | Precision de validacion 0,9667 | gemma | Hugging Face (31 descargas) |
| google/gemma-3-4b-it (base) | ~4B | No disponible en la informacion | Precision de validacion 0,8867 (CoT) | gemma | Hugging Face |
| MamayLM (referencia del autor) | No disponible | No disponible | Precision de validacion 0,9767 | No disponible | No disponible |

No se dispone de datos suficientes para comparar con otros adaptadores especializados en matematicas en ucraniano.

## Limitaciones y advertencias

- El adaptador esta pensado solo para aritmetica de educacion primaria en ucraniano; puede producir razonamiento o respuestas incorrectas en problemas ambiguos o fuera de dominio.
- Riesgo de alucinacion en problemas fuera de distribucion; el autor recomienda validar las respuestas generadas antes de confiar en ellas.
- La longitud de contexto usada en entrenamiento es de 1024 tokens, lo que limita problemas largos.
- La licencia gemma impone restricciones de uso comercial que deben revisarse antes de un despliegue en produccion.
- El conjunto de entrenamiento es pequeno (1219 ejemplos) y sintetico, por lo que la generalizacion a otros estilos o niveles educativos no esta garantizada.
- No se documentan sesgos especificos, pero al ser un modelo especializado en un unico idioma y dominio, su utilidad fuera de ese ambito es muy limitada.
- El repositorio tiene 31 descargas y 0 likes, lo que indica un uso y validacion comunitarios muy reducidos.

## Enlaces

- Hugging Face: https://huggingface.co/Bodiya/gemma-3-4b-it-ukr-math-lora
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Competicion: https://www.kaggle.com/competitions/ukrainian-school-math-slm-hw4-ucu-ai-2026
