# gnshx/codepulse-coach-qwen25-coder-7b-v2-lora

## Resumen

codepulse-coach-qwen25-coder-7b-v2-lora es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen2.5-Coder-7B-Instruct, publicado por el usuario gnshx. Su proposito es actuar como "AI Coach" para programacion competitiva (competitive programming) y estructuras de datos y algoritmos (DSA), generando respuestas estructuradas en JSON a partir de un dataset RAG-grounded construido con problemas reales de la API de Codeforces.

El adaptador se entrena con QLoRA de 4 bits (NF4) sobre 1.600 ejemplos de entrenamiento, 120 de validacion y 60 de test reservado, con rango r=16, alpha=32, dropout=0.05 y mascara de perdida solo en la parte de completion. El autor reporta metricas del 100% en formato JSON, esquema, identificadores de Codeforces verificados, pitfalls y prerequisitos en una evaluacion sobre RTX 3060 de 12 GB con 4 bits NF4.

Es relevante porque demuestra un flujo de fine-tuning ligero y reproducible (adaptador de 0,2 GB) para especializar un modelo de codigo de 7B en una tarea concreta de coaching algoritmico, desplegable en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen2.5-Coder-7B-Instruct |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen2.5-Coder-7B-Instruct) |
| Tipos de cuantizacion | 4-bit NF4 (QLoRA) para entrenamiento y evaluacion; el adaptador es safetensors en precision de entrenamiento |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7.000 millones de parametros especializado en codigo. La adaptacion se realiza mediante LoRA con r=16, alpha=32 y dropout=0.05 sobre todas las proyecciones lineales, combinada con cuantizacion 4-bit NF4 (QLoRA). El entrenamiento usa 1 epoca, tasa de aprendizaje 3e-4 y mascara de perdida solo en los tokens de completion (completion-only loss masking).

El dataset de entrenamiento, denominado CodePulse AI Coach v2 RAG-grounded, contiene 1.600 ejemplos de entrenamiento, 120 de validacion y 60 de test reservado, extraidos de un banco de problemas reales de la API de Codeforces. El autor indica que las respuestas se fundamentan en recuperacion (RAG) y que el adaptador se especializa en generar salidas JSON con identificadores de Codeforces verificados, pitfalls y prerequisitos.

## Capacidades

- Generacion de texto tecnico especializado en programacion competitiva y DSA.
- Generacion de salidas estructuradas en JSON con esquema validado (segun evaluacion del autor).
- Recuperacion de identificadores de problemas de Codeforces verificados.
- Generacion de pitfalls y prerequisitos asociados a problemas concretos.
- Coaching algoritmico orientado a problemas de Codeforces.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Coaching de programacion competitiva: el adaptador genera explicaciones estructuradas en JSON con prerequisitos, pitfalls e identificadores de problemas de Codeforces, util para plataformas de entrenamiento que necesitan respuestas parseables y verificables.
- Generacion de pistas y pistas progresivas para problemas de algoritmos: al producir JSON con campos definidos, se puede integrar en interfaces que muestran pistas paso a paso sin revelar la solucion completa.
- Sistemas de recomendacion de problemas: los identificadores de Codeforces verificados permiten enlazar directamente a problemas reales del banco de la plataforma.
- Evaluacion automatica de respuestas de coaching: el esquema JSON validado facilita pipelines de evaluacion donde se comprueba la estructura y la validez de los identificadores devueltos.
- Asistentes de estudio para entrevistas tecnicas: el modelo puede explicar prerequisitos y errores comunes (pitfalls) de temas de DSA, integrado en un chatbot de preparacion.
- Despliegue en entornos con GPU de consumo: el adaptador cabe en 6,0 GB en 4-bit NF4 sobre una RTX 3060 de 12 GB, lo que permite ejecutar el coaching localmente sin infraestructura en la nube.
- Prototipado de pipelines RAG: al estar entrenado sobre un dataset RAG-grounded, puede servir como componente de generacion en un sistema que recupera problemas y genera respuestas fundamentadas.

## Benchmarks y rendimiento

El autor reporta las siguientes metricas en una evaluacion sobre RTX 3060 12 GB con 4-bit NF4 y max_new_tokens=600:

| Metrica | Resultado |
|---|---|
| Formato JSON valido | 100,0% |
| Esquema valido | 100,0% |
| Identificadores de Codeforces verificados | 100,0% |
| Pitfalls | 100,0% |
| Prerequisitos | 100,0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 6,0 GB en 4-bit NF4 (dato reportado por el autor en RTX 3060 12 GB). En precision completa del modelo base (7B) se requeririan aproximadamente 14-16 GB, aunque no se reporta cifra oficial.
- GPU recomendadas: RTX 3060 12 GB (verificada por el autor en 4-bit NF4); GPUs con 16 GB o mas para precision superior; A100/H100 para despliegue a escala.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB con cuantizacion 4-bit NF4.
- Opciones de despliegue: PEFT + transformers (flujo documentado por el autor); vLLM, llama.cpp, Ollama o TGI no estan documentados en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| codepulse-coach-qwen25-coder-7b-v2-lora | Adaptador sobre 7B | No disponible | 100% en metricas de formato/esquema del autor (evaluacion propia) | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen2.5-Coder-7B-Instruct (base) | 7B | No disponible | No disponible en esta ficha | apache-2.0 | Hugging Face |
| Otros adaptadores LoRA de coaching DSA | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta especializado en una tarea concreta (coaching de programacion competitiva y DSA con salida JSON); su rendimiento fuera de ese dominio no esta evaluado.
- El modelo base Qwen2.5-Coder-7B-Instruct puede alucinar codigo, identificadores o explicaciones; la verificacion de identificadores de Codeforces reportada por el autor es una salvaguarda parcial, no una garantia general.
- La evaluacion reportada (100% en formato, esquema y campos) procede del propio autor y no ha sido replicada de forma independiente.
- No hay informacion sobre sesgos conocidos, idiomas soportados ni limitaciones de contexto especificas del adaptador.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen2.5-Coder-7B-Instruct.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopcion ni de mantenimiento continuado.
- El despliegue requiere cargar el modelo base completo (7B) y aplicar el adaptador; no se distribuye como modelo fusionado.

## Enlaces

- Hugging Face: https://huggingface.co/gnshx/codepulse-coach-qwen25-coder-7b-v2-lora
- Repositorio de codigo, datasets y reporte: https://github.com/gnshx/dsa-coach-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
