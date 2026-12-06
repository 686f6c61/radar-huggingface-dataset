# jehanweerasuriya/bal-coder-7b-v1.1.0-lora

## Resumen

BAL Coder 7B v1.1.0 es un adaptador LoRA de tipo QLoRA desarrollado por BlackAlphaLabs (cuenta de Hugging Face jehanweerasuriya) sobre el modelo base Qwen/Qwen2.5-Coder-7B-Instruct. No es un modelo fundacional independiente: se distribuye como pesos de adaptador PEFT y requiere cargar el modelo base de 7 mil millones de parametros para funcionar. Su proposito es especializar al modelo base en asistencia de ingenieria de software multi-lenguaje, con enfasis en JavaScript, TypeScript, NestJS, el stack MERN y Python, ampliando en la version v1.1.0 hacia PHP, C, C++, Arduino y Kotlin.

El adaptador se entreno con la libreria Unsloth usando cuantizacion de 4 bits NF4, rango LoRA de 16 y alpha de 16, aplicando los modulos de atencion y MLP (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj). La longitud de contexto declarada en el entrenamiento es de 4096 tokens, ampliable hasta 32768 mediante RoPE segun la configuracion del modelo base y del runtime.

La relevancia de esta ficha es doble: por un lado, documenta un adaptador de nicho con cero descargas y un unico like en el momento de la consulta, lo que exige prudencia sobre su madurez; por otro, sirve como caso practico de como evaluar adaptadores LoRA comunitarios, donde la calidad depende criticamente del modelo base y de la metodologia de evaluacion, que en este caso es cualitativa y no estandarizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA) sobre transformer decoder de Qwen2.5-Coder-7B-Instruct |
| Parametros totales | 7 mil millones (modelo base); el adaptador anade pesos LoRA de rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens en entrenamiento; hasta 32768 via RoPE segun base y runtime |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4; el adaptador puede fusionarse o cargarse en PEFT; cuantizaciones de inferencia dependen del base (no detalladas) |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de adaptador LoRA en formato PEFT (safetensors, library peft) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen2.5-Coder-7B-Instruct, un transformer decoder denso de 7 mil millones de parametros. La capa de especializacion es un LoRA de rango 16 y alpha 16 aplicado sobre los modulos de proyeccion de atencion (q_proj, k_proj, v_proj, o_proj) y de la MLP (gate_proj, up_proj, down_proj). El entrenamiento se realizo con Unsloth en cuantizacion 4-bit NF4, lo que reduce el coste de memoria del ajuste fino pero introduce la aproximacion propia de QLoRA. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO; la model card solo describe el alcance tecnologico pretendido (lenguajes y frameworks) sin cuantificar el corpus.

La innovacion tecnica declarada es la ampliacion de cobertura respecto a v1.0.0: se mantiene el foco en JavaScript, TypeScript, NestJS, MERN y Python y se anaden PHP, C, C++, Arduino y Kotlin. La model card advierte explicitamente que la lista de tecnologias describe el alcance previsto de entrenamiento y evaluacion, y no implica igual especializacion ni cobertura completa en cada framework o lenguaje. La evaluacion incluida es cualitativa (comparaciones de inferencia contra el modelo base en NestJS, TypeScript y Arduino) y el propio autor la califica como no equivalente a benchmarks estandarizados ni a mejoras verificadas estadisticamente.

## Capacidades

- Generacion de codigo en JavaScript, TypeScript, Python, PHP, C, C++, Kotlin y programacion de Arduino, segun el alcance declarado.
- Asistencia en desarrollo backend con NestJS y en stack MERN (MongoDB, Express, React, Node.js).
- Explicacion de codigo, depuracion y correccion de errores en los lenguajes y frameworks cubiertos.
- Soporte educativo: el adaptador esta orientado a tutoria de ingenieria de software y explicaciones conceptuales, no solo a generacion.
- Razonamiento de ingenieria y pensamiento arquitectonico, segun la descripcion del autor.
- Capacidades heredadas del modelo base Qwen2.5-Coder-7B-Instruct (generacion de texto, instrucciones, tool calling y contexto largo hasta 32768 via RoPE), sujetas a la configuracion del runtime.
- Capacidades multilingues limitadas al ingles segun la model card; el modelo base soporta mas idiomas, pero el adaptador no los declara.
- No se declaran capacidades de vision, audio ni modo thinking especifico en la informacion disponible.

## Casos de uso

- Tutoria de programacion multi-lenguaje: el adaptador puede explicar conceptos y resolver ejercicios en JavaScript, TypeScript, Python, PHP, C, C++, Kotlin y Arduino, aprovechando su orientacion educativa declarada y su capacidad de alternar entre asistencia de implementacion y explicacion conceptual.
- Desarrollo backend con NestJS: generacion de controladores, servicios, modulos y pruebas en TypeScript, con conocimiento del framework que el autor evaluo cualitativamente frente al modelo base.
- Prototipado full-stack MERN: generacion de componentes React, rutas Express y esquemas MongoDB dentro de un mismo flujo conversacional, gracias a la cobertura del stack declarada en el adaptador.
- Depuracion y correccion de errores: el adaptador incluye un experimento especifico de deteccion de bugs y correccion en NestJS, por lo que es adecuado para revisar trazas de error y proponer parches en los lenguajes cubiertos.
- Programacion de sistemas embebidos con Arduino: generacion de sketches para perifericos como pantallas LCD 16x2, uno de los escenarios evaluados por el autor, util para prototipado rapido de hardware.
- Formacion y materiales docentes: generacion de ejemplos de codigo comentados y ejercicios progresivos en varios lenguajes para cursos de ingenieria de software, aprovechando el enfoque de tutoria del adaptador.
- Migracion y traduccion entre lenguajes: conversion de logica entre JavaScript/TypeScript y Python o PHP en tareas de modernizacion de codebases, dentro del alcance multi-lenguaje declarado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados en la informacion disponible. La model card incluye unicamente registros de evaluacion cualitativa (test1.txt, test2-arduino-lcd.txt, test3-nestjs.txt, test4-nestjs-error.txt) que comparan las respuestas del adaptador con las del modelo base en generacion de codigo general, programacion de LCD Arduino, implementacion NestJS y correccion de errores NestJS. El propio autor indica que estos registros no constituyen puntuaciones de benchmark ni mejoras de rendimiento verificadas estadisticamente.

## Requisitos de hardware

- VRAM para inferencia: el adaptador solo anade un porcentaje pequeno de parametros sobre el base; el coste dominante es Qwen2.5-Coder-7B-Instruct. En FP16 se estiman aproximadamente 14-16 GB; en cuantizacion 8-bit unos 8-9 GB; en 4-bit unos 5-6 GB, mas el overhead del runtime.
- GPU recomendadas: A100 o H100 para despliegue en FP16 con contexto largo y concurrencia; RTX 4090 (24 GB) para FP16 en single-GPU; RTX 3090/4080 para cuantizaciones de 8 bits.
- GPU de consumo: cabe en GPUs consumer de 8 GB o mas con cuantizacion de 4 bits (por ejemplo RTX 3060 Ti, RTX 4060, RTX 3070), y en 16 GB en cuantizacion de 8 bits.
- Opciones de despliegue: vLLM o TGI tras fusionar el adaptador con el base; llama.cpp u Ollama requieren convertir el modelo fusionado a GGUF; PEFT con Transformers para cargar el adaptador sin fusionar.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware, la cuantizacion y el runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| BAL Coder 7B v1.1.0 (este) | 7B base + LoRA r=16 | 4096 (hasta 32768 via RoPE) | Apache 2.0 | Adaptador PEFT | Especializado en multi-lenguaje y tutoria; evaluacion solo cualitativa |
| Qwen2.5-Coder-7B-Instruct | 7B | 32768 nativo | Apache 2.0 | Safetensors, GGUF | Modelo base; benchmarks publicados por Qwen; cobertura de codigo mas amplia y verificada |
| DeepSeek-Coder-V2-Lite-Instruct | 16B (MoE, 2.4B activos) | 128K | Licencia propia de DeepSeek | Safetensors | Mayor contexto y rendimiento en codigo, pero licencia mas restrictiva y mayor coste de despliegue |
| CodeLlama-7B-Instruct | 7B | 16384 | Licencia Llama | Safetensors, GGUF | Alternativa de Meta con licencia no Apache; menor cobertura de frameworks modernos como NestJS |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere descargar y cargar Qwen/Qwen2.5-Coder-7B-Instruct; no puede sustituirse por otro modelo fundacional sin romper la compatibilidad.
- Evaluacion exclusivamente cualitativa y no estandarizada: no hay benchmarks reproducibles que respalden mejoras frente al base; el autor lo reconoce explicitamente.
- Madurez baja: cero descargas y un unico like en el momento de la consulta, creado en diciembre de 2026, sin comunidad ni issues documentados.
- Cobertura desigual: la propia model card advierte que la lista de tecnologias no implica igual especializacion ni correccion garantizada en cada lenguaje o framework.
- Riesgo de alucinacion de APIs y librerias: al ser un adaptador pequeno sobre un base de 7B, puede generar firmas de funciones o APIs inexistentes, especialmente en frameworks menos representados en el entrenamiento.
- Idioma: solo declara ingles; el rendimiento en castellano no esta verificado y probablemente degrade respecto al base.
- Contexto de entrenamiento limitado a 4096 tokens: aunque el base soporte 32768 via RoPE, el adaptador no fue entrenado con esa longitud, por lo que el rendimiento en contextos largos puede degradarse.
- Licencia Apache 2.0 permisiva para uso comercial, pero sujeta tambien a los terminos del modelo base Qwen2.5-Coder-7B-Instruct, que deben verificarse al fusionar y redistribuir.
- Sin garantias de produccion: no hay datos de latencia, throughput ni estabilidad; se recomienda validacion exhaustiva antes de integrarlo en pipelines criticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jehanweerasuriya/bal-coder-7b-v1.1.0-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Documentacion de PEFT: https://huggingface.co/docs/peft
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Evaluacion experimental (referenciada en la model card): ./EXPERIMENTAL_EVALUATION.md en el repositorio del modelo
