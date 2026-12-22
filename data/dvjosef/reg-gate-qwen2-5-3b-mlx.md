# Dvjosef/reg-gate-qwen2.5-3b-mlx

## Resumen

reg-gate-qwen2.5-3b-mlx es un adaptador LoRA (QLoRA en 4 bits) entrenado sobre el modelo base mlx-community/Qwen2.5-3B-Instruct-4bit, desarrollado por el usuario Dvjosef. Su proposito es convertir consultas de cumplimiento normativo financiero de la Union Europea en salidas JSON compactas y estructuradas, actuando como una capa de "puerta" (gate) que normaliza la entrada antes de pasarla a un sistema mayor de gestion regulatoria.

El adaptador se entreno con mlx-lm sobre un Apple M4 de 16 GB, lo que lo hace especialmente adecuado para inferencia local en silicio de Apple. Usa rango 8 y se aplica sobre 16 capas del transformer Qwen2.5-3B, con el dataset auliakharis/FinRegQA-EU como fuente de entrenamiento. El modelo esta orientado a un dominio muy concreto (finanzas, legal, regulatory-compliance) y a un unico idioma (ingles), por lo que su utilidad fuera de ese nicho es limitada.

Su relevancia actual radica en que demuestra un flujo de trabajo reproducible de ajuste fino ligero (QLoRA a 4 bits) para tareas de extraccion estructurada en dominios regulados, ejecutable en hardware de consumo Apple. No obstante, el repositorio no publica metricas de evaluacion, ejemplos de salida ni detalles del dataset, lo que dificulta valorar su calidad real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA 4 bits, rango 8, 16 capas) sobre transformer Qwen2.5-3B-Instruct |
| Parametros totales | No disponible (modelo base Qwen2.5-3B: ~3.090 millones; adaptador LoRA: no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (el modelo base Qwen2.5-3B soporta hasta 32.768 tokens) |
| Tipos de cuantizacion | 4 bits (base mlx-community/Qwen2.5-3B-Instruct-4bit); el adaptador se distribuye en formato MLX |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | MLX (libreria mlx; adaptador LoRA sobre base cuantizada a 4 bits) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 8 aplicado sobre 16 capas del transformer Qwen2.5-3B-Instruct, cuyo peso base se carga en cuantizacion de 4 bits (mlx-community/Qwen2.5-3B-Instruct-4bit). El entrenamiento se realizo con QLoRA usando la libreria mlx-lm en un Apple M4 con 16 GB de memoria unificada, lo que confirma que el proceso completo cabe en un equipo de consumo de Apple.

El dataset de entrenamiento es auliakharis/FinRegQA-EU, orientado a preguntas y respuestas sobre regulacion financiera europea. La model card no especifica el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.). La unica innovacion implicita es el propio enfoque: un adaptador pequeno y de bajo rango que fuerza al modelo base a producir JSON compacto en lugar de texto libre.

## Capacidades

- Generacion de texto en ingles con foco en dominio financiero y legal.
- Extraccion estructurada: conversion de consultas regulatorias en JSON compacto.
- Clasificacion y normalizacion de consultas de cumplimiento normativo de la UE.
- Razonamiento limitado sobre terminologia regulatoria (heredado del modelo base Qwen2.5-3B-Instruct).
- Soporte de tool calling / function calling: no documentado en la model card (el modelo base Qwen2.5 lo soporta, pero el adaptador no lo declara).
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales: no se declaran modos de pensamiento, vision ni audio.

## Casos de uso

- Normalizacion de consultas regulatorias: el adaptador recibe una pregunta en lenguaje natural sobre normativa financiera europea y devuelve un JSON compacto con campos normalizados, listo para ser consumido por un motor de reglas o un sistema de ticketing.
- Enrutamiento previo en pipelines de compliance: como "gate" de entrada, clasifica y extrae la intencion de la consulta antes de pasarla a un LLM mayor o a un sistema de busqueda documental, reduciendo coste y latencia.
- Extraccion de entidades regulatorias: identificacion de organismos, articulos, directivas y plazos mencionados en una consulta, gracias al ajuste sobre FinRegQA-EU.
- Prototipado local en Apple Silicon: desarrolladores que quieran probar un flujo de compliance asistido por IA en un Mac con 16 GB pueden ejecutar el adaptador sin GPU dedicada ni servicios en la nube.
- Generacion de formularios estructurados: a partir de una descripcion textual de un caso, producir un JSON con los campos requeridos por un formulario interno de reporte regulatorio.
- Filtrado y preprocesado de correos o tickets: detectar si una comunicacion entrante contiene una consulta regulatoria y extraer sus campos clave antes de asignarla a un analista humano.
- Base para ajuste fino adicional: al ser un adaptador LoRA pequeno y con licencia MIT, sirve como punto de partida para experimentos de QLoRA en otros dominios regulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-3B en 4 bits ocupa aproximadamente 1,8-2,2 GB de pesos; con overhead de contexto y KV cache, el consumo tipico ronda los 3-4 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) con al menos 8 GB de memoria unificada; el autor lo entreno en un M4 de 16 GB. En GPU NVIDIA, el modelo base Qwen2.5-3B en 4 bits cabe en cualquier GPU con 6 GB o mas (RTX 3060, RTX 4060, RTX 4090, A100, H100), aunque el adaptador esta en formato MLX y requeriria conversion para usarse fuera de Apple Silicon.
- Cabe en GPU de consumo: si, en Apple Silicon desde 8 GB y en NVIDIA consumer desde 6 GB (previa conversion del formato MLX).
- Opciones de despliegue: mlx-lm (nativo para este formato); para otros entornos seria necesario convertir el adaptador a formato compatible con llama.cpp, Ollama, vLLM o TGI, lo cual no esta documentado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| reg-gate-qwen2.5-3b-mlx | ~3B (base) + LoRA rango 8 | No disponible (base: 32.768) | Adaptador QLoRA para JSON regulatorio en ingles | MIT | Hugging Face (0 descargas) |
| Qwen2.5-3B-Instruct | ~3B | 32.768 | Instruccion generalista multilingue | Apache 2.0 (segun el modelo base) | Ampliamente disponible |
| Llama-3.2-3B-Instruct | ~3B | 128.000 | Instruccion generalista | Llama 3.2 Community License | Ampliamente disponible |
| Phi-3.5-mini-instruct | ~3,8B | 128.000 | Instruccion generalista | MIT | Ampliamente disponible |

El adaptador no compite en rendimiento general con los modelos base, sino que aporta especializacion en extraccion JSON para compliance financiero europeo. Frente a Qwen2.5-3B-Instruct sin ajustar, la ventaja esperada es mayor adherencia al formato JSON y al dominio, aunque no hay metricas publicadas que lo confirmen. Frente a Llama-3.2-3B-Instruct o Phi-3.5-mini-instruct, la diferencia principal es el nicho y el formato de despliegue (MLX en Apple Silicon).

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre un dataset unico (FinRegQA-EU) y en un solo idioma, es probable que herede los sesgos del dataset y del modelo base.
- Riesgo de alucinacion: presente, como en cualquier LLM de 3B; el ajuste a JSON no elimina la posibilidad de inventar articulos, plazos u organismos regulatorios. No hay evaluacion publicada que lo mida.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto del adaptador no esta documentada (la del base es 32.768 tokens).
- Restricciones de licencia: MIT, permisiva para uso comercial, pero el modelo base Qwen2.5-3B-Instruct tiene su propia licencia (Apache 2.0) que debe respetarse.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, sin ejemplos de salida, sin metricas y con un tamano de repo de 0.0 GB, lo que sugiere que el adaptador podria no estar subido o que el repo esta practicamente vacio. No hay evidencia publica de que el adaptador funcione correctamente. El formato MLX limita su uso fuera de Apple Silicon sin conversion previa. No se documenta el esquema JSON de salida ni el prompt de entrenamiento, lo que dificulta su integracion.
- El uso en compliance regulatorio real exige validacion humana: un modelo de 3B ajustado no debe tomar decisiones legales o regulatorias autonomamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dvjosef/reg-gate-qwen2.5-3b-mlx
- Modelo base: https://huggingface.co/mlx-community/Qwen2.5-3B-Instruct-4bit
- Dataset de entrenamiento: https://huggingface.co/datasets/auliakharis/FinRegQA-EU
- Repositorio de codigo y harness de politicas: https://github.com/reg-gate
