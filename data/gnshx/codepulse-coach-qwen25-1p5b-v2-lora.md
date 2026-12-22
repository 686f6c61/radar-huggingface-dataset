# gnshx/codepulse-coach-qwen25-1p5b-v2-lora

## Resumen

`codepulse-coach-qwen25-1p5b-v2-lora` es un adaptador LoRA entrenado por el usuario gnshx sobre el modelo base `Qwen/Qwen2.5-1.5B-Instruct`, orientado a actuar como entrenador (coach) de programacion competitiva con respuestas estructuradas en JSON y fundamentadas en un corpus RAG de problemas reales de Codeforces. El adaptador se ha ajustado con QLoRA en 4 bits sobre un dataset de 1.600 ejemplos de entrenamiento, 120 de validacion y 60 de test reservado, generado a partir de la API de Codeforces.

El modelo resuelve un problema concreto: ofrecer respuestas de coaching tecnico (identificacion de patrones, prerequisitos, errores comunes o "pitfalls") con un esquema JSON verificable y referencias a IDs reales de problemas de Codeforces, algo que un modelo base pequeno no garantiza de forma fiable. Es relevante porque demuestra que un adaptador de ~1 GB en cuantizacion Q4 puede ejecutarse en GPUs de consumo (RTX 3060 12 GB) con latencias de ~4 s por muestra y una tasa de conformidad de esquema del 96,7 % segun la evaluacion del autor.

El adaptador se distribuye como pesos PEFT/safetensors (0,1 GB de repositorio) bajo licencia Apache 2.0, heredando la arquitectura y el contexto del modelo base Qwen2.5-1.5B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (modelo base Qwen2.5-1.5B-Instruct, ~1.540 M); el adaptador LoRA anade un subconjunto de parametros entrenables no cuantificado en la ficha |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante el entrenamiento; el autor menciona un GGUF Q4 de ~1 GB para inferencia |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF Q4 mencionado como opcion de despliegue |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de la familia Qwen2.5. El ajuste se realizo con QLoRA en 4 bits NF4, con rango `r=16`, `alpha=32`, `dropout=0.05` aplicado a todas las proyecciones lineales, durante 1 epoch con `lr=3e-4` y enmascaramiento de perdida solo en la parte de completion (completion-only loss masking). El dataset de entrenamiento es el "CodePulse AI Coach v2 RAG-grounded dataset", con 1.600 ejemplos de entrenamiento, 120 de validacion y 60 de test reservado, construido a partir de un banco de problemas obtenido de la API real de Codeforces.

La innovacion principal es el enfoque de datos: las respuestas se generan con grounding RAG sobre problemas reales de Codeforces, de modo que el adaptador aprende a producir JSON con campos como prerequisitos, pitfalls y verificacion de IDs de Codeforces. El autor reporta en la evaluacion sobre RTX 3060 12 GB (con `max_new_tokens=600`) un 96,7 % de JSON valido, 96,7 % de conformidad de esquema, 100,0 % de IDs de Codeforces verificados, 98,0 % en pitfalls y 100,0 % en prerequisitos. El codigo, los datasets y el informe completo estan en el repositorio de GitHub del autor.

## Capacidades

- Generacion de texto tecnico orientado a programacion competitiva y estructuras de datos y algoritmos (DSA).
- Salida estructurada en JSON conforme a un esquema definido (identificacion de patrones, prerequisitos, pitfalls).
- Grounding en problemas reales de Codeforces con verificacion de IDs reportada al 100 % en la evaluacion del autor.
- Razonamiento de varios pasos limitado, apoyado en el modelo base Qwen2.5-1.5B-Instruct.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible explicitamente en la informacion proporcionada (heredado del modelo base, no verificado para el adaptador).
- Capacidades de vision o audio: no disponibles (modelo solo texto).
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Coaching de programacion competitiva en produccion: el adaptador devuelve JSON con patron, prerequisitos y pitfalls para un problema dado, lo que permite integrarlo en un backend que valide el esquema y muestre la respuesta en una interfaz de estudio.
- Generacion de explicaciones de errores comunes (pitfalls): util para plataformas de formacion que quieren resaltar los fallos tipicos de un patron concreto (por ejemplo, off-by-one en busqueda binaria) con una tasa reportada del 98,0 % en la evaluacion del autor.
- Recomendacion de prerequisitos: el campo de prerequisitos se genera con un 100,0 % de conformidad en la evaluacion, lo que permite construir rutas de aprendizaje automaticas a partir de un catalogo de problemas.
- Clasificacion y etiquetado de problemas de Codeforces: el modelo puede asignar patrones DSA a problemas nuevos usando el ID de Codeforces como referencia verificable.
- Asistente de estudio con RAG: al combinarse con un recuperador sobre la API de Codeforces, el adaptador puede responder preguntas de seguimiento con contexto de problemas reales.
- Evaluacion comparativa de modelos pequenos: sirve como referencia reproducible (dataset y script publicados en GitHub) para medir conformidad de esquema JSON en modelos de ~1,5 B en GPUs de consumo.
- Prototipado en local: con un GGUF Q4 de ~1 GB puede ejecutarse en portatiles o estaciones con GPU de 8-12 GB para demos de coaching sin depender de la nube.

## Benchmarks y rendimiento

El autor publica metricas propias de evaluacion sobre RTX 3060 12 GB con `max_new_tokens=600`:

| Metrica | Resultado |
|---|---|
| JSON valido | 96,7 % |
| Conformidad de esquema | 96,7 % |
| IDs de Codeforces verificados | 100,0 % |
| Pitfalls | 98,0 % |
| Prerequisitos | 100,0 % |
| Tiempo por muestra (RTX 3060 12 GB) | 4,08 s |
| Huella en BF16 | 3,3 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~3,3 GB en BF16 segun el autor; ~1 GB en GGUF Q4.
- GPU recomendadas: RTX 3060 12 GB (configuracion usada en la evaluacion del autor); cualquier GPU con >= 4 GB de VRAM en cuantizacion Q4.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB y en tarjetas con 8 GB o mas en cuantizacion Q4; en 4 GB puede ser ajustado.
- Opciones de despliegue: PEFT + transformers (uso mostrado en la model card), llama.cpp / Ollama con el GGUF Q4 mencionado; vLLM y TGI no estan confirmados en la informacion proporcionada.
- Latencia y throughput estimados: 4,08 s por muestra en RTX 3060 12 GB con `max_new_tokens=600` (dato del autor); throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| codepulse-coach-qwen25-1p5b-v2-lora | Base ~1,5 B + adaptador LoRA | No disponible | Coaching DSA con JSON y grounding en Codeforces | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen/Qwen2.5-1.5B-Instruct | ~1,5 B | No disponible en esta ficha | Instrucciones generales | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct | ~1,5 B | No disponible en esta ficha | Generacion de codigo | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos de la misma familia y tamano; no se dispone de datos de benchmarks comparativos publicados en la informacion proporcionada para establecer diferencias cuantitativas frente a alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al estar entrenado sobre problemas de Codeforces, el sesgo hacia ese dominio y estilo de enunciados es esperable.
- Riesgo de alucinacion: el autor reporta 100,0 % de IDs de Codeforces verificados en su evaluacion, pero el modelo sigue siendo un LM de ~1,5 B y puede generar justificaciones incorrectas aunque el esquema JSON sea valido.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no se detallan en la informacion proporcionada; el dataset de entrenamiento parece estar en ingles (dataset y model card en ingles).
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantia; el modelo base Qwen2.5-1.5B-Instruct tambien es Apache 2.0, por lo que no hay conflicto de licencias conocido.
- Caveats para produccion: el adaptador se distribuye como pesos PEFT (0,1 GB) y requiere cargar el modelo base por separado; el pipeline no esta declarado en la ficha de Hugging Face; las metricas reportadas son del autor y no han sido replicadas de forma independiente; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un modelo muy reciente y sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/gnshx/codepulse-coach-qwen25-1p5b-v2-lora
- Repositorio de codigo, datasets e informe: https://github.com/gnshx/dsa-coach-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
