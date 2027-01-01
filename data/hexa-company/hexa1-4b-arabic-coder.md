# Hexa-Company/Hexa1-4B-Arabic-Coder

## Resumen

Hexa-1-4B-Arabic-Coder es un ajuste fino experimental mediante LoRA del modelo base Qwen/Qwen3.5-4B, orientado a la generacion y explicacion de codigo con instrucciones en arabe o en ingles. Lo desarrolla la organizacion Hexa-Company, con autoria atribuida a i0nlyaziz, y esta publicado en Hugging Face bajo licencia Apache 2.0 con pesos en formato safetensors y compatible con la libreria transformers.

El modelo es de solo texto y esta entrenado para funcionar con el modo de razonamiento desactivado (`enable_thinking=False`), por lo que su comportamiento esperado no incluye etiquetas think ni cadenas de razonamiento extendidas. Su propuesta de valor es doble: por un lado, cubre un nicho poco poblado como es el de asistencia a programadores que trabajan con prompts en arabe; por otro, mantiene una interfaz bilingue arabe-ingles sobre un backbone Qwen3.5 de 4B, que es un tamano manejable para despliegue en GPU de consumo.

En el momento de la consulta (1 de enero de 2027) el repositorio registra 0 descargas y 0 likes y ocupa 8.4 GB, lo que indica un lanzamiento reciente y sin validacion comunitaria. La model card documenta una comparacion con el modelo base en tareas de Python de HumanEval-XL en la que el ajuste queda ligeramente por debajo del base en ambos idiomas, un detalle importante a la hora de evaluar si el fine-tune aporta ventajas netas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de solo texto (tipo `qwen3_5_text`), ajuste fino con LoRA sobre Qwen/Qwen3.5-4B |
| Parametros totales | El identificador del modelo indica 4B; la model card no publica el recuento exacto y el alcance del recuento de parametros del repositorio figura sin verificar |
| Parametros activos | No aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; el repositorio contiene safetensors (8.4 GB) y no se listan versiones GGUF o cuantizadas |
| Idiomas soportados | Arabe (ar) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de solo texto que la model card etiqueta con el tipo de arquitectura `qwen3_5_text`. Sobre ese backbone se aplica un ajuste fino con LoRA (el tag `lora` aparece explicitamente en los metadatos del repositorio), con `base_model_relation: finetune`. No se publican detalles del rango de LoRA, del numero de pasos, de la tasa de aprendizaje ni de la composicion exacta del conjunto de mezcla.

Los datos de entrenamiento declarados son dos datasets: nvidia/OpenCodeInstruct, de NVIDIA, bajo licencia CC BY 4.0, del que se indica que se usaron respuestas de Python que pasaban todas sus pruebas; y AdaMLLab/smolkalam-arabic-conversational-sft, un conjunto de SFT conversacional en arabe del que la model card solo muestra el nombre en el fragmento disponible. El modelo se entreno para operar en modo sin razonamiento, y el autor recomienda explicitamente usar `enable_thinking=False` en inferencia. No se menciona el uso de RLHF, DPO u otras tecnicas de alineacion adicionales.

## Capacidades

- Generacion y explicacion de codigo, con prompts en arabe o en ingles; los ejemplos de la model card se centran en Python.
- Deteccion y correccion de errores en fragmentos de codigo (por ejemplo, errores de indice fuera de rango), explicando la causa y proponiendo alternativas.
- Generacion de documentacion breve en linea (docstrings) y comentarios en arabe dentro del codigo.
- Conversacion de un solo turno o multi-turno en arabe e ingles sobre tareas de programacion.
- Identidad propia del ajuste: responde como Hexa-1-4B-Arabic-Coder en lugar de atribuirse a Qwen.
- Modo de razonamiento desactivado de forma deliberada; no se ha entrenado para emitir cadenas de pensamiento.
- No soporta vision, audio ni otras modalidades: la model card indica "Text only".
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia a programadores araboparlantes en el editor: integracion del modelo como backend de autocompletado o de chat en un IDE para desarrolladores que redactan instrucciones en arabe, aprovechando que se ha entrenado especificamente sobre instrucciones en ese idioma.
- Explicacion de codigo heredado: pedir al modelo que explique, en arabe, funciones o fragmentos de Python existentes, con la ventaja de que el ejemplo publicado muestra respuestas concisas con docstrings y comentarios en arabe.
- Revision basica de errores en pull requests: uso del modelo para senalar fallos evidentes (indices fuera de rango, bucles mal acotados) y proponer parches, como se muestra en el ejemplo de la model card con `IndexError`.
- Generacion de ejemplos y material didactico: creacion de ejercicios de programacion con enunciado en arabe y solucion comentada, util en plataformas de formacion o bootcamps.
- Traduccion tecnica asistida entre ingles y arabe: conversion de documentacion tecnica o de comentarios de codigo entre ambos idiomas, dentro del par de idiomas soportado.
- Prototipado rapido de utilidades de procesamiento de texto en arabe: funciones pequenas de manipulacion de cadenas (conteo de palabras, limpieza de texto) generadas a partir de una descripcion en arabe.
- Atencion a usuarios tecnicos en arabe: respuestas de primer nivel en un chatbot de soporte para consultas de programacion, siempre que se acepte el riesgo de alucinacion en codigo y las respuestas se validen en ejecucion.

## Benchmarks y rendimiento

La model card publica una comparacion en tareas de Python de HumanEval-XL (80 tareas por idioma), contando como resuelta una tarea solo si el codigo generado se ejecuta y pasa todas las pruebas oficiales, con una sola tentativa por tarea y sin modo de razonamiento:

| Tareas resueltas | Qwen3.5-4B (base) | Hexa-1-4B-Arabic-Coder |
|---|---|---|
| Instrucciones en arabe (80 tareas) | 70.0% | 66.2% |
| Instrucciones en ingles (80 tareas) | 82.5% | 76.2% |

La propia model card advierte de que, con tan pocas tareas, una diferencia de unos 10 puntos o menos puede deberse al azar, y que las tareas son de conocimiento comun y consisten en funciones cortas, no en proyectos completos. No se han publicado resultados de MMLU, GSM8K ni de otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio ocupa 8.4 GB en safetensors y el identificador indica un modelo de 4B, pero no se han publicado cifras de VRAM ni de cuantizaciones concretas.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible en la informacion proporcionada, al no publicarse requisitos de memoria ni cuantizaciones.
- Opciones de despliegue: transformers (libreria declarada) y endpoints compatibles (tag `endpoints_compatible`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento HumanEval-XL (arabe / ingles) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen3.5-4B (base) | 4B (segun identificador) | no disponible | 70.0% / 82.5% | no disponible en la informacion proporcionada | Hugging Face |
| Hexa-1-4B-Arabic-Coder | 4B (segun identificador) | no disponible | 66.2% / 76.2% | Apache 2.0 | Hugging Face (0 descargas, 0 likes en la fecha de consulta) |

No se dispone de datos de otros modelos comparables de programacion en arabe en la informacion proporcionada.

## Limitaciones y advertencias

- El propio ajuste queda por debajo del modelo base en las dos tablas de HumanEval-XL publicadas (66.2% frente a 70.0% en arabe y 76.2% frente a 82.5% en ingles), por lo que su ventaja frente al base no esta demostrada en tareas de codigo medidas.
- Las cifras se obtuvieron con 80 tareas por idioma y una sola tentativa; el autor reconoce que diferencias de hasta 10 puntos pueden ser ruido estadistico y que las tareas pueden haberse visto durante el entrenamiento.
- Riesgo de alucinacion: es un modelo de 4B sin modo de razonamiento activo; el codigo generado debe ejecutarse y validarse antes de usarse en produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un fine-tune sobre conjuntos de codigo y conversacion en arabe, la cobertura fuera de esos dominios no esta documentada.
- Limitaciones de idioma: solo se declaran arabe e ingles; no hay datos sobre el rendimiento en castellano ni en otros idiomas.
- Limitacion de contexto: no se publica la longitud de ventana, por lo que no debe asumirse capacidad para archivos o proyectos grandes.
- Restricciones de licencia: los pesos estan bajo Apache 2.0, pero el dataset nvidia/OpenCodeInstruct se distribuye bajo CC BY 4.0 y el segundo dataset no tiene licencia detallada en el fragmento disponible; conviene revisar los terminos de ambos antes de uso comercial.
- Uso en produccion: el modelo es experimental, con 0 descargas y 0 likes y sin verificacion del recuento de parametros; se recomienda validacion propia antes de integrarlo.
- El modelo no debe usarse con el modo de razonamiento activado: fue entrenado sin el, y el autor indica explicitamente `enable_thinking=False`.

## Enlaces

- [Hugging Face: Hexa-Company/Hexa1-4B-Arabic-Coder](https://huggingface.co/Hexa-Company/Hexa1-4B-Arabic-Coder)
- [Modelo base: Qwen/Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B)
- [Dataset: nvidia/OpenCodeInstruct](https://huggingface.co/datasets/nvidia/OpenCodeInstruct)
- [Dataset: AdaMLLab/smolkalam-arabic-conversational-sft](https://huggingface.co/datasets/AdaMLLab/smolkalam-arabic-conversational-sft)
- [HumanEval-XL (repositorio FloatAI)](https://github.com/FloatAI/HumanEval-XL)
- [Perfil del autor: i0nlyaziz](https://huggingface.co/i0nlyaziz)
- [Perfil de la organizacion: HexaAiCompany](https://huggingface.co/HexaAiCompany)
