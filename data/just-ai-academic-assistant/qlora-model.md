# JUST-AI-Academic-Assistant/qlora-model

## Resumen

`JUST-AI-Academic-Assistant/qlora-model` es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base `HuggingFaceTB/SmolLM2-1.7B-Instruct`, un transformer decoder-only de 1.700 millones de parámetros desarrollado por Hugging Face. El adaptador ha sido creado por el equipo JUST-AI-Academic-Assistant para responder preguntas factuales breves sobre un plan de estudios de Grado en Ciencia de Datos (códigos de asignatura, horas de crédito y método de impartición) y para rechazar explícitamente las preguntas cuya respuesta no figure en el plan suministrado.

El problema que resuelve es acotado: demostrar un flujo de ajuste fino eficiente en recursos (QLoRA en 4 bits NF4 con un adaptador de 18 millones de parámetros entrenables) sobre un modelo pequeño, con una política de abstención explícita ante preguntas fuera de dominio. Su relevancia es metodológica más que de rendimiento: sirve como plantilla reproducible de ajuste fino con PEFT sobre un modelo de 1,7B que cabe en una GPU de consumo.

El repositorio ocupa 0,1 GB (el adaptador pesa 69,04 MiB) y se publica bajo la librería `peft`, con pesos en `safetensors`.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base SmolLM2-1.7B-Instruct) con adaptador LoRA |
| Parametros totales | 1.700 millones en el modelo base; 18.087.936 parámetros entrenables en el adaptador |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (longitud máxima de entrenamiento: 512 tokens) |
| Tipos de cuantizacion | Base cargado en 4-bit NF4 (QLoRA), compute dtype fp16; el adaptador se distribuye en safetensors |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `HuggingFaceTB/SmolLM2-1.7B-Instruct`, un transformer decoder-only de 1,7B parámetros. El ajuste se realizó con QLoRA: el modelo base se cargó cuantizado en 4 bits NF4 con dtype de cómputo fp16, y se entrenaron módulos LoRA con r=16, alpha=32, dropout=0,05 y módulos objetivo correspondientes a todas las capas lineales, lo que da un total de 18.087.936 parámetros entrenables.

Los datos de entrenamiento consisten en 300 pares pregunta-respuesta (`SFT_Pairs_300.csv`), de los cuales 270 se usaron para entrenamiento y 30 para validación (los 30 de test nunca se usaron en entrenamiento). Aproximadamente el 9 % de los pares son rechazos del tipo "The supplied study plan does not provide... I cannot answer this from the available source". Se empleó la plantilla de chat del modelo base y la pérdida se calculó únicamente sobre la respuesta del asistente. Hiperparámetros: learning rate 2e-4, warmup de 6 pasos, batch efectivo 16 (2 x 8 con acumulación de gradientes), 3 épocas (51 pasos), longitud máxima 512, precisión fp16 sobre una Tesla T4 y semilla 42. El mejor checkpoint (checkpoint-51) alcanzó una pérdida de validación de 0,3541; el entrenamiento tardó 433,33 s con un pico de memoria GPU de 1,98 GiB.

## Capacidades

- Generación de texto conversacional y respuesta a preguntas factuales breves sobre el plan de estudios de Ciencia de Datos.
- Recuperación de códigos de asignatura, horas de crédito y método de impartición cuando la información está en el plan suministrado.
- Abstención explícita (rechazo) ante preguntas cuya respuesta no aparece en la fuente.
- Conversación de un solo turno efectivo: el entrenamiento se hizo con pares pregunta-respuesta y longitud máxima de 512 tokens.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Consulta de asignaturas concretas: el adaptador responde con el código, las horas de crédito y el método de impartición de una asignatura del plan, siempre que la pregunta se parezca a las del conjunto de entrenamiento.
- Asistente de FAQ académica de alcance cerrado: integrado en una web de la titulación para resolver dudas repetitivas sobre el plan, con abstención cuando la pregunta queda fuera del documento.
- Verificación de política de abstención: sirve como ejemplo de ajuste fino orientado a reducir alucinaciones mediante pares de rechazo (9 % del dataset), útil para equipos que diseñan asistentes con alcance documental limitado.
- Prototipado en GPU de consumo: el entrenamiento completo cabe en una Tesla T4 con un pico de 1,98 GiB, por lo que el flujo es replicable en portátiles con GPU de gama media y en entornos de laboratorio docente.
- Base para ajustes posteriores: al ser un adaptador PEFT sobre SmolLM2-1.7B-Instruct, se puede combinar con otros adaptadores o continuar el ajuste con más pares de datos sin tocar los pesos base.
- Evaluación de pipelines QLoRA: el repositorio documenta versiones exactas de librerías (torch 2.11.0+cu130, transformers 5.20.2, peft 0.21.2, bitsandbytes 0.50.2) y todos los hiperparámetros, lo que lo convierte en una referencia reproducible para comparar configuraciones de cuantización y LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado es la pérdida de validación (0,3541 en checkpoint-51) y las métricas de entrenamiento (433,33 s, 1,98 GiB de pico de memoria GPU, adaptador de 69,04 MiB).

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento requirió un pico de 1,98 GiB con el base en 4-bit NF4 y fp16; la inferencia con el base en fp16 ronda los 3,4 GB de pesos más overhead de activaciones y caché KV, y con cuantización de 4 bits se sitúa por debajo de 2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en fp16; una Tesla T4 fue suficiente para el entrenamiento completo.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3050 8 GB, RTX 3060 12 GB, RTX 4060 8 GB o superiores; también en GPUs integradas con suficiente memoria unificada si se usa cuantización agresiva.
- Opciones de despliegue: `transformers` + `peft` (carga del adaptador sobre el base, según el ejemplo de la model card); el adaptador puede fusionarse con el base y exportarse a GGUF para usarse con llama.cpp u Ollama, aunque no se documenta en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JUST-AI-Academic-Assistant/qlora-model (adaptador sobre SmolLM2-1.7B-Instruct) | 1,7B base + 18,1M adaptador | No disponible (entrenado a 512) | Ajuste fino QLoRA para FAQ académica con abstención | No disponible | Hugging Face, 0 descargas, 0 likes |
| HuggingFaceTB/SmolLM2-1.7B-Instruct | 1,7B | No disponible en esta ficha | Modelo instructivo generalista | No disponible en esta ficha | Hugging Face, modelo base de referencia |
| Adaptadores PEFT genéricos sobre SmolLM2 | Variable | Depende del base | Ajuste fino ligero de propósito general | Depende del autor | Amplia disponibilidad en Hugging Face |

La comparativa con alternativas concretas no está disponible en la información proporcionada; el único punto de referencia documentado es el propio modelo base.

## Limitaciones y advertencias

- Entrenado con solo 300 pares plantillados: puede devolver códigos de asignatura o créditos incorrectos en preguntas formuladas de forma distinta a las del conjunto de entrenamiento, y a veces rechaza preguntas que debería responder.
- No es adecuado para asesoramiento académico real; la propia model card indica que debe consultarse siempre el plan de estudios oficial.
- Longitud máxima de entrenamiento de 512 tokens, lo que limita el tamaño de las preguntas y respuestas efectivas.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido sin consultar al autor del repositorio.
- Idiomas soportados no disponibles: no hay garantía de comportamiento en castellano ni en otros idiomas distintos del usado en el entrenamiento.
- Repositorio con 0 descargas y 0 likes y creado recientemente: no hay evidencia de uso en producción ni de validación externa.
- Riesgo de alucinación en preguntas fuera de plantilla: la política de abstención se entrenó con aproximadamente un 9 % de pares de rechazo, lo que no garantiza cobertura completa de casos fuera de dominio.
- El adaptador requiere cargar el modelo base `HuggingFaceTB/SmolLM2-1.7B-Instruct`; no es un modelo autónomo y hereda las limitaciones de este.

## Enlaces

- Hugging Face: https://huggingface.co/JUST-AI-Academic-Assistant/qlora-model
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
