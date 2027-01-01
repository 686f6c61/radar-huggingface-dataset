# MABA-Studios-AI/Affan-AI-Engine-4

## Resumen
Affan AI Engine 4 es un modelo de generacion de texto publicado por MABA Studios (Muhammad Affan Bin Adnan) bajo licencia Apache 2.0, distribuido unicamente en formato GGUF con un peso de 8,35 GB y 27.854.794.240 parametros segun los metadatos del Hub (el autor lo comercializa como un modelo de "30B"). Su propuesta central es ofrecer un modelo grande de codigo y razonamiento que quepa por completo en una GPU de consumo de 12 GB de VRAM, eliminando la necesidad de racks de servidores o APIs en la nube.

El modelo se presenta como un lanzamiento "flagship" orientado a IA local y uso offline, con etiquetas que mencionan entrenamiento consciente de cuantizacion, imatrix y despliegue en edge. El autor reporta mejoras sustanciales frente a su version anterior, Affan AI Engine 3 (27B y 3,53 GB), en una evaluacion propia de 135 tareas ineditas (50 de MBPP, 25 de codigo del mundo real y 60 de MMLU) ejecutadas de forma determinista con temperatura 0 y semilla 42.

Es relevante ahora por su volumen de descargas (44.907 en los dos dias posteriores a su creacion el 29 de diciembre de 2026) y por su posicionamiento en un nicho concreto: modelos de codigo y razonamiento en GGUF que caben en tarjetas economicas. Debe tenerse en cuenta que casi toda la informacion tecnica disponible proviene unilateralmente de la model card del autor y no hemos encontrado evaluaciones independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla si es denso, MoE o hibrido); no disponible mas detalle |
| Parametros totales | 27.854.794.240 (~27,9B segun metadatos del Hub; el autor lo denomina "30B") |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado; un unico archivo de 8,35 GB; se menciona imatrix y quantization-aware training, sin relación de bits explicita |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico archivo `Affan-AI-Engine-4.gguf`) |

## Arquitectura y entrenamiento
La model card no especifica la arquitectura interna mas alla de la etiqueta `text-generation` y la referencia a un modelo de 30B comprimido a 8,35 GB. Los tags confirman el uso de cuantizacion con imatrix y un enfoque de quantization-aware training, pero no se publican detalles sobre el tipo de atencion, el tamaño de capa, la longitud de contexto ni la existencia de mecanismos tipo mix-of-experts. Tampoco se indica el numero de tokens de entrenamiento ni la composicion del dataset.

En cuanto al post-entrenamiento, no hay informacion proporcionada sobre RLHF, DPO o datos sinteticos. La unica evidencia empirica de "entrenamiento" viene de la seccion de benchmarks del autor, que menciona un protocolo de evaluacion determinista en 135 tareas ineditas (50 MBPP, 25 tareas de codigo real y 60 tareas MMLU) con temperatura 0 y semilla 42, sin reintentos; esta informacion describe la evaluacion, no el entrenamiento.

## Capacidades
- Generacion de texto en ingles orientada a conversacion multi-turno y asistencia tecnica.
- Generacion de codigo: el autor reporta 76,0% de tasa de aprobacion en 75 tareas de codigo ineditas (MBPP + codigo real) y describe la capacidad de escribir Python limpio y algoritmicos sin conexion.
- Razonamiento de proposito general: 91,7% en 60 tareas MMLU ineditas segun la model card.
- Uso offline y en air-gap: el modelo esta disenado para funcionar 100% en local, sin peticiones a la nube.
- Optimizado para despliegue en GPU de 12 GB y en equipos con 16 GB+ de memoria unificada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada (solo se menciona "reasoning" como tag generico).
- Capacidades multilingues: solo ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso
- Asistencia de programacion en local: un desarrollador puede integrar el modelo via servidor GGUF y usarlo como autocompletado o generador de funciones Python en un puesto de trabajo sin conexion, aprovechando los 76,0% de tasa de aprobacion declarados en tareas ineditas de codigo y el hecho de que cabe en 8,35 GB en una tarjeta de 12 GB.
- Copiloto de depuracion en entornos con requisitos de privacidad: al no enviar prompts a la nube, encaja en entornos con datos confidenciales (codigo propietario, informacion sanitaria o financiera) donde el uso de APIs externas esta prohibido.
- Prototipos y pruebas de concepto en equipos modestos: un equipo con RTX 3060 de 12 GB puede ejecutar el modelo en VRAM completa sin necessitar servidores dedicados, con un rendimiento estimado por el autor de 25-30 tokens por segundo.
- Consultas generales de conocimiento y soporte interno: las tareas de MMLU (91,7% reportado) sugieren utilidad para responder preguntas de conocimiento general en una intranet o base de conocimiento conversacional.
- Despliegue edge en air-gap: para entornos industriales, embarcados o de laboratorio sin acceso a internet donde se requiere un asistente de texto y codigo sin coste recurrente de API.
- Educacion y experimentacion con tecnicas de cuantizacion: investigadores pueden estudiar como un modelo de ~28B parametros de 8,35 GB en GGUF rendir en hardware de consumo, gracias a la etiqueta quantization-aware training y el uso de imatrix, aunque la model card no publica los hiperparametros para reproducirlo.

## Benchmarks y rendimiento
El autor presenta una comparativa head-to-head entre Affan AI Engine 3 (27B, 3,53 GB) y Affan AI Engine 4 (30B, 8,35 GB) sobre 135 tareas ineditas (50 MBPP + 25 de codigo real + 60 MMLU), con temperatura 0 y semilla 42, sin reintentos.

| Suite | Engine 3 (27B, 3,53 GB) | Engine 4 (30B, 8,35 GB) | Diferencia |
|---|---|---|---|
| Codigo (50 MBPP + 25 reales) | 21,3% (16/75) | 76,0% (57/75) | +54,7 puntos, x3,56 |
| Conocimiento MMLU (60 tareas) | 21,7% (13/60) | 91,7% (55/60) | +70,0 puntos, x4,23 |
| Conjunto combinado (135 tareas) | 21,5% | 83,8% | +62,3 puntos, x3,90 |

Nota importante: son resultados autoinformados por el autor, no reproducidos de forma independiente en la informacion disponible. No hay valores comparables con modelos externos (Llama, Qwen, Mistral u otros) en la informacion proporcionada.

## Requisitos de hardware
- Archivo unico GGUF de 8,35 GB; segun el autor, cabe enteramente en 12 GB de VRAM con aproximadamente 3,65 GB de margen para contexto y cache KV.
- GPU recomendadas por el autor: RTX 3060 12 GB, RTX 4070, RX 6700 XT, o cualquier tarjeta de 12 GB o mas para ejecucion completa en VRAM.
- Alternativa sin GPU: equipos con 16 GB o mas de memoria unificada.
- Rendimiento estimado por el autor en RTX 3060 12 GB: 25-30 tokens por segundo.
- Motores de ejecucion: al ser GGUF, es compatible con llama.cpp y Ollama; tambien con servidores compatibles con endpoints de la API de GGUF; la model card no verifica vLLM ni TGI, que requieren safetensors y no estan disponibles en este repo.
- Latencia y throughput no publicados para otras GPU.

## Comparativa con modelos similares
No se han incluido modelos comparables con datos verificables en la informacion proporcionada (la unica comparativa disponible es interna frente a Affan AI Engine 3).

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| Affan AI Engine 4 | ~27,9B (etiquetado 30B por el autor) | no disponible | 76,0% codigo y 91,7% MMLU (autorreportado) | Apache 2.0 | GGUF |
| Affan AI Engine 3 | 27B | no disponible | 21,3% codigo y 21,7% MMLU (autorreportado) | Apache 2.0 (segun model card del propio autor) | GGUF 3,53 GB |
| Otros modelos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Todos los datos de rendimiento son autoinformados por el autor en la model card, sin evaluaciones independientes ni descripcion detallada del proceso de entrenamiento.
- Solo soporta ingles; el uso en castellano no esta respaldado por la informacion disponible.
- No se publica la longitud de contexto ni la arquitectura detallada, lo que dificulta estimar coste de memoria por token y comportamiento en conversaciones largas.
- No se menciona cuantizacion alternative (Q4, Q8, etc.): solo existe el archivo de 8,35 GB, lo que limita el ajuste de calidad frente a velocidad.
- No hay informacion sobre sesgos, dataset de entrenamiento, RLHF/DPO ni datos de seguridad.
- Riesgo de alucinacion no evaluado de forma independiente; la propia naturaleza de los modelos generativos mantiene el riesgo.
- Licencia Apache 2.0 permite uso comercial, pero el autor no detalla restricciones adicionales aparte de las etiquetas de la model card.
- La discrepancia entre "30B" en la model card y 27,85B en los metadatos del Hub, junto con la etiqueta "Engine 3 (27B · 3,53 GB)", sugiere que conviene verificar el numero real de parametros antes de planificar requisitos de hardware.
- El alto numero de descargas (44.907) en dos dias no garantiza calidad; conviene validar el modelo con pruebas propias antes de integrarlo en produccion.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/MABA-Studios-AI/Affan-AI-Engine-4
- Descarga directa del archivo GGUF: https://huggingface.co/MABA-Studios-AI/Affan-AI-Engine-4/resolve/main/Affan-AI-Engine-4.gguf?download=true
- Sitio del autor (MABA Studios): https://mabastudios.pages.dev
- Papers, blogs, repos adicionales y demos: no disponible en la informacion proporcionada.
