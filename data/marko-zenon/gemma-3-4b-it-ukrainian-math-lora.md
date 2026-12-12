# Marko-Zenon/Gemma-3-4B-IT-Ukrainian-Math-LoRA

## Resumen

Gemma-3-4B-IT-Ukrainian-Math-LoRA es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base google/gemma-3-4b-it, desarrollado por el usuario Marko-Zenon en el contexto de un trabajo academico (UCU AI Homework 4). Su proposito es especializar un modelo multimodal de proposito general en razonamiento matematico de nivel de educacion primaria en ucraniano, un dominio y un idioma poco cubiertos por los modelos abiertos habituales.

El adaptador se entrena mediante ajuste supervisado sobre 795 soluciones verificadas generadas por un modelo profesor, con rango LoRA 16, alpha 32 y dropout 0,05. El resultado reportado por el autor es un incremento de precision del 83,66% (Gemma base con cadena de pensamiento) al 93,79% (modelo ajustado con cadena de pensamiento) sobre una particion de validacion fija de 306 problemas.

Es relevante como ejemplo de destilacion de conocimiento y ajuste eficiente de parametros aplicado a un modelo pequeno (4B) para una tarea estrecha y un idioma de bajos recursos. El repositorio contiene unicamente los pesos del adaptador (0,1 GB), no el modelo completo, y su licencia hereda los terminos Gemma de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA) sobre transformer multimodal Gemma 3 (modelo base google/gemma-3-4b-it) |
| Parametros totales | No disponible para el adaptador; el modelo base Gemma 3 4B IT tiene 4B parametros (dato del modelo base, no confirmado en la informacion proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenamiento con QLoRA implica cuantizacion del base durante el ajuste; no se detallan formatos de inferencia) |
| Idiomas soportados | Ucraniano (uk); el modelo base soporta multiples idiomas, pero el adaptador esta especializado en ucraniano |
| Licencia | gemma (terminos de Google Gemma) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-3-4b-it, un transformer multimodal de 4B parametros de la familia Gemma 3 de Google DeepMind. El ajuste se realiza con QLoRA (cuantizacion del modelo base durante el entrenamiento y adaptadores de bajo rango), con rango 16, alpha 32 y dropout 0,05. El conjunto de entrenamiento consta de 795 soluciones verificadas generadas por un modelo profesor, lo que constituye un esquema de destilacion de conocimiento (knowledge distillation) supervisada.

La evaluacion se realiza sobre una particion de validacion fija de 306 problemas. El autor senala que se evaluo adicionalmente prompting few-shot basado en recuperacion sin modificar los pesos del adaptador. No se detalla la composicion exacta del dataset, el numero de tokens de entrenamiento, ni si se aplicaron tecnicas de RLHF o DPO; esa informacion no esta disponible.

## Capacidades

- Razonamiento matematico de nivel de educacion primaria en ucraniano, con enfasis en la resolucion paso a paso (cadena de pensamiento).
- Generacion de texto en ucraniano dentro del dominio matematico.
- Razonamiento multi-paso guiado mediante prompting de cadena de pensamiento.
- Herencia de capacidades del modelo base Gemma 3 4B IT (generacion de texto, instrucciones, posible multimodalidad), aunque el adaptador no las especializa ni las evalua.
- No se documenta soporte explicito de tool calling, function calling, agentes ni otras capacidades especiales en la informacion disponible.

## Casos de uso

- Tutoria matematica escolar en ucraniano: el adaptador resuelve problemas de primaria explicando el procedimiento paso a paso, adecuado por su entrenamiento especifico en ese dominio y nivel educativo.
- Generacion de ejercicios resueltos para materiales educativos: permite producir soluciones con cadena de pensamiento para cuadernos o plataformas de aprendizaje en ucraniano.
- Evaluacion automatica asistida de respuestas de alumnos: puede comparar el razonamiento del estudiante con una solucion generada, aunque requiere supervision humana por el riesgo de error.
- Prototipado de asistentes educativos de bajo coste: al ser un adaptador de 0,1 GB sobre un modelo de 4B, se puede desplegar en infraestructura modesta frente a modelos mayores.
- Investigacion en destilacion de conocimiento: sirve como caso de estudio reproducible de QLoRA sobre un modelo profesor para un idioma de bajos recursos.
- Experimentacion con ajuste eficiente de parametros: util como referencia para adaptar Gemma 3 a dominios estrechos con pocos datos (795 ejemplos).

## Benchmarks y rendimiento

Datos reportados por el autor sobre una particion de validacion fija de 306 problemas:

| Metodo | Precision |
|---|---:|
| Gemma base, zero-shot | 43,79% |
| Gemma base, cadena de pensamiento | 83,66% |
| Gemma ajustado, cadena de pensamiento | 93,79% |

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa aproximadamente 0,1 GB; el modelo base Gemma 3 4B IT debe cargarse por separado y requiere aceptar los terminos de Google Gemma.
- VRAM estimada para inferencia en bfloat16: en torno a 8-10 GB para el modelo base de 4B (estimacion orientativa; no confirmada en la informacion proporcionada).
- Cabe en GPUs de consumo con 12-16 GB de VRAM (por ejemplo, RTX 4070/4080/4090) en bfloat16; con cuantizacion a 8 o 4 bits podria caber en GPUs de 8 GB.
- GPUs de centro de datos (A100, H100) no son necesarias para este tamano, aunque permiten mayor throughput.
- Opciones de despliegue: transformers con PEFT (segun el ejemplo de la model card); no se documentan recetas para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-3-4B-IT-Ukrainian-Math-LoRA | 4B (base) + adaptador LoRA | No disponible | Matematicas de primaria en ucraniano | gemma | Hugging Face (adaptador) |
| google/gemma-3-4b-it | 4B | No disponible en esta ficha | Proposito general multimodal | gemma | Hugging Face |
| Adaptadores LoRA comunitarios sobre Gemma 3 | 4B (base) | Variable | Diversas | gemma | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros adaptadores o modelos de matematicas en ucraniano en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta especializado exclusivamente en matematicas de nivel de educacion primaria y puede producir respuestas incorrectas fuera de ese dominio o en problemas mas complejos.
- El autor advierte de posible sobreajuste a la validacion (validation overfitting) por la seleccion repetida de configuracion sobre el mismo conjunto de validacion.
- El conjunto de entrenamiento es pequeno (795 ejemplos), lo que limita la generalizacion.
- Riesgo de alucinacion inherente al modelo base y agravado por el dominio matematico; requiere verificacion en produccion.
- El repositorio contiene solo los pesos del adaptador; es necesario descargar el modelo base y aceptar los terminos de Google Gemma.
- La licencia gemma impone restricciones de uso comercial que deben revisarse antes de un despliegue productivo.
- No se documentan sesgos especificos ni evaluaciones de seguridad en la informacion disponible.
- Cobertura limitada al ucraniano; el rendimiento en otros idiomas no esta evaluado.

## Enlaces

- Hugging Face: https://huggingface.co/Marko-Zenon/Gemma-3-4B-IT-Ukrainian-Math-LoRA
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Terminos de licencia Gemma: no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
- Repositorio de codigo o demo: no disponible en la informacion proporcionada
