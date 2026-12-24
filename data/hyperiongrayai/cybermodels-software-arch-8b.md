# HyperionGrayAI/cybermodels-software-arch-8b

## Resumen
HyperionGrayAI/cybermodels-software-arch-8b es un adaptador LoRA (v0.4) sobre Qwen/Qwen3-8B, orientado a conocimiento tecnico de ingenieria de software y arquitectura de sistemas, dentro de una coleccion de modelos de seguridad defensiva denominada Hyperion Gray Cybermodels. Lo publica HyperionGrayAI y se distribuye bajo licencia Apache 2.0, con artefactos en formato PEFT safetensors y un LoRA nativo en GGUF v3 para llama.cpp.

El entrenamiento se ha realizado con una tecnica denominada por el autor "GPUless native averaged MeZO + pTPU VNNI", con adaptacion dispersa de rango 8 en `lm_head` y sin fugas de pasajes entre los conjuntos de entrenamiento y evaluacion. El dataset tematico procede de preguntas y respuestas de Software Engineering StackExchange con mayor numero de votos, cubriendo arquitectura limpia, diseno de API, concurrencia, testing y mantenibilidad.

Su relevancia es acotada: no es un modelo generalista sino un especialista de recuperacion aumentada (RAG) sobre un indice SQLite FTS5 empaquetado (`references.sqlite`). En evaluacion held-out, la mejora del LoRA frente al modelo base es marginal sin retrieval (42,01 % en ambos casos) y practicamente identica con FTS5 (95,37 % frente a 95,19 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3-8B; adaptacion dispersa de rango 8 en `lm_head` |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3-8B tiene 8B segun nomenclatura) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (se distribuye adaptador en safetensors y LoRA GGUF v3; no se detallan cuantizaciones de pesos) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT `adapter_model.safetensors`, `adapter_config.json` y `adapter.gguf` (GGUF v3 LoRA) |

## Arquitectura y entrenamiento
El artefacto es un adaptador LoRA sobre Qwen/Qwen3-8B, por lo que hereda la arquitectura transformer del modelo base. El autor indica que la adaptacion se aplica de forma dispersa con rango 8 sobre la capa `lm_head`. El entrenamiento se realizo mediante una combinacion descrita como "GPUless native averaged MeZO + pTPU VNNI": MeZO (zeroth-order optimization) con promediado nativo, sin GPUs dedicadas, y pTPU VNNI como backend de computo. No se especifican hiperparametros, numero de tokens de entrenamiento ni regimen de RLHF/DPO.

El dataset tematico esta compuesto por Q&As de Software Engineering StackExchange ordenadas por votos, con tematicas de arquitectura limpia, diseno de API, concurrencia, testing y mantenibilidad. El autor afirma que no existe fuga de pasajes entre entrenamiento y evaluacion held-out, y publica `eval/scores.json` con los resultados exactos. Se incluye tambien un indice offline SQLite FTS5 (`references.sqlite`) anclado, que actua como base documental para las respuestas con recuperacion.

## Capacidades
- Generacion de texto tecnico en ingles sobre ingenieria de software y arquitectura de sistemas.
- Razonamiento tecnico y respuesta basada en fuentes mediante recuperacion FTS5 sobre `references.sqlite`.
- Orientacion defensiva: el autor restringe el alcance a seguridad defensiva e ingenieria de sistemas.
- Soporte de despliegue ligeramente acoplado: adaptador PEFT sobre Qwen3-8B o LoRA GGUF v3 sobre llama.cpp.
- Capacidades de tool calling, agentes o multilingue: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso
- Asistente interno de arquitectura de software: desplegando Qwen3-8B con el adaptador y consultando el indice FTS5, el modelo responde preguntas sobre diseno de APIs y testing con pasajes recuperados.
- Soporte en revision de codigo: el modelo puede explicar patrones de concurrencia y mantenibilidad, apoyandose en el corpus de Software Engineering StackExchange.
- Base para aplicaciones RAG sobre documentacion tecnica propia: sustituyendo o ampliando `references.sqlite` por la documentacion corporativa y sirviendo el adaptador sobre el mismo esquema de recuperacion.
- Despliegue en entornos sin GPU: el autor enfatiza entrenamiento GPUless, y el adaptador GGUF puede cargarse en llama.cpp para inferencia en CPU (rendimiento no disponible).
- Evaluacion comparativa de tecnicas de ajuste eficiente: el paquete incluye `eval/scores.json` y `release.json` con trazabilidad, util para reproducir el experimento base frente a LoRA.
- Docencia sobre ingenieria de software asistida: con Qwen3-8B + adaptador en modo chat, usando los pasajes recuperados como citas de apoyo en asignaturas de diseno de sistemas.
- Referencia interna de ciberseguridad defensiva: por su encuadre tematico y su integracion en el conjunto de modelos Cybermodels v0.4.

## Benchmarks y rendimiento

Evaluacion held-out publicada por el autor (sin fuga de pasajes entre train y test):

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 1828 | 42,01% | 42,01% | 3,240 | 3,238 |
| Con recuperacion FTS5 (`test-rag`) | 2267 | 95,19% | 95,37% | 0,456 | 0,442 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible en la informacion proporcionada. El adaptador se apila sobre Qwen3-8B, pero el autor no publica cuantizaciones ni estimaciones de memoria.
- GPU recomendadas: no disponibles.
- Encaje en GPU de consumo: no disponible; el autor destaca la naturaleza "GPUless" del entrenamiento y el LoRA GGUF sugiere despliegue en CPU via llama.cpp.
- Opciones de despliegue: llama.cpp (LoRA GGUF v3), PEFT con el adaptador safetensors sobre Qwen/Qwen3-8B. No se mencionan vLLM, Ollama, TGI ni otros.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HyperionGrayAI/cybermodels-software-arch-8b (LoRA sobre Qwen3-8B) | 8B en base, adaptador rango 8 en `lm_head` (rango 8) | No disponible | 42,01% / 95,19% top-1 cerrado / RAG (hindout) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B (modelo base) | 8B segun nomenclatura | No disponible | Referencia en la tabla del adaptador (42,01% / 95,19%) | Apache 2.0 | Hugging Face |
| Cybermodels v0.4 (familia del autor) | Varios adaptadores, no detallados | No disponible | No disponible | Apache 2.0 | HyperionGrayAI/cybermodels-v0.4 |
| Cybermodels team (dataset y catalogo) | No aplica | No aplica | No disponible | No disponible | HyperionGrayAI/cybermodels-team |

No se han encontrado modelos comparables adicionales con dataset de evaluacion publica en la informacion proporcionada.

## Limitaciones y advertencias
- El modelo es un adaptador LoRA: sin el modelo base Qwen/Qwen3-8B no se puede cargar, y el rendimiento depende del despliegue del base.
- El alcance tematico esta estrictamente limitado a ingenieria de software, arquitectura de sistemas y seguridad defensiva, en ingles.
- El LoRA no mejora el rendimiento del base en condiciones sin recuperacion (42,01% top-1 en ambos); el beneficio practico depende del RAG con FTS5.
- El indice `references.sqlite` empaquetado puede quedar desactualizado y no esta verificado como fuente autoritativa de conocimiento.
- El autor advierte de la naturaleza "sin fuga" entre particiones, pero el dataset es StackExchange: puede contener sesgos, opiniones y respuestas superadas.
- No hay informes de benchmarks estandar (MMLU, HumanEval, etc.) que permitan comparar con modelos generalistas.
- Licencia Apache 2.0 permite uso comercial sin restricciones explicitas, pero el aviso de seguridad defensiva del autor no es vinculante legalmente; conviene revisar el `release.json` de trazabilidad.
- No se detalla la cuantizacion recomendada para GGUF; la eleccion de cuantizacion puede alterar el rendimiento.
- Riesgo de alucinacion no cuantificado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-software-arch-8b
- Dataset y catalogo del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Version v0.4 de la coleccion: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
