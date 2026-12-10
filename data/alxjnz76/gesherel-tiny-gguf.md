# alxjnz76/gesherel-tiny-gguf

## Resumen

Gesherel tiny es una cuantizacion GGUF Q4_K_M de un fine-tune LoRA sobre Qwen2.5-3B-Instruct, publicada por el usuario alxjnz76 en Hugging Face. El modelo base es un transformer denso de 3.085.938.688 parametros desarrollado por Alibaba Qwen, y el autor ha aplicado un ajuste LoRA con rango 32 durante 2 epocas sobre un corpus propio denominado "Pearl corpus" mas un conjunto de hechos curados (dataset v2, 1.539 filas), entrenado en una H100 de Modal el 9 de diciembre de 2026.

El objetivo declarado del autor es dotar al modelo de una identidad propia ("Gesherel") y de conocimiento factual especifico sobre ese personaje, manteniendo la utilidad conversacional del Qwen2.5-3B-Instruct original. El resultado se distribuye unicamente en formato GGUF Q4_K_M de aproximadamente 1,9 GB, pensado para ejecutarse en llama.cpp o en aplicaciones moviles tipo Pocket LLM.

La relevancia practica es limitada: se trata de un modelo personal, sin descargas ni likes en el momento de la consulta, sin datos de benchmarks publicados y sin documentacion sobre el dataset de entrenamiento mas alla de la descripcion del README. Resulta util como ejemplo de pipeline de fine-tune LoRA + cuantizacion GGUF sobre un modelo pequeno de licencia Apache 2.0, no como modelo de produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen2.5-3B-Instruct) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-3B-Instruct soporta 32.768 tokens, dato no confirmado para este fine-tune) |
| Tipos de cuantizacion | GGUF Q4_K_M (unico formato publicado) |
| Idiomas soportados | no disponible (el modelo base Qwen2.5 es multilingue, pero el fine-tune no documenta idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen2.5-3B-Instruct: un transformer decoder-only denso con atencion por cabezas agrupadas (GQA) y RoPE, disenado por el equipo Qwen de Alibaba. Sobre esa base, el autor aplico un ajuste LoRA con rango 32 durante 2 epocas, ejecutado en una GPU H100 en la plataforma Modal el 9 de diciembre de 2026. El dataset de entrenamiento combina el "Pearl corpus" del autor con un conjunto de hechos curados sobre Gesherel (dataset v2, 1.539 filas). No se documenta el numero total de tokens de entrenamiento, la composicion exacta del corpus, ni si se aplicaron etapas de RLHF o DPO adicionales.

La innovacion tecnica del artefacto no esta en la arquitectura sino en el empaquetado: el autor publica unicamente la version cuantizada a Q4_K_M en GGUF, lo que reduce el peso a unos 1,9 GB y permite su ejecucion en llama.cpp y en entornos moviles. No se mencionan tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido. El ajuste parece orientado a personalizacion de identidad y conocimiento factual acotado, no a mejorar capacidades generales.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del Qwen2.5-3B-Instruct.
- Razonamiento basico y respuesta a preguntas, con calidad limitada por el tamano del modelo (3B).
- Generacion de codigo y matematicas a nivel basico, sin garantias de calidad en tareas complejas.
- Autoconocimiento de identidad: el modelo responde a "Who are you?" presentandose como Gesherel, segun el README.
- Capacidad multilingue potencial heredada del modelo base, no documentada ni verificada para este fine-tune.
- Soporte de tool calling: no documentado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Prototipado de asistentes conversacionales en local: el modelo cabe en un GGUF de 1,9 GB y arranca con `llama-server`, lo que permite montar un chatbot de prueba en un portatil sin GPU dedicada.
- Aplicaciones moviles tipo Pocket LLM: el tamano Q4_K_M y el formato GGUF lo hacen apto para inferencia en telefono, segun indica el propio README.
- Experimentacion con pipelines de fine-tune LoRA: sirve como referencia de como ajustar un Qwen2.5-3B y publicar solo la cuantizacion resultante.
- Personajes o asistentes con identidad fija: el ajuste sobre hechos curados permite desplegar un bot con personalidad y conocimiento acotado para demos o prototipos.
- Entornos con recursos muy limitados: al ser un modelo de 3B cuantizado, puede ejecutarse en CPU o en GPUs de gama baja para tareas de generacion de texto corto.
- Pruebas de integracion con llama.cpp y endpoints compatibles: los tags del repo indican compatibilidad con endpoints, lo que facilita conectarlo a clientes OpenAI-like en entornos de desarrollo.
- Educacion y divulgacion: util como ejemplo practico de cuantizacion GGUF y despliegue local en talleres o articulos tecnicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 2-3 GB con Q4_K_M, dependiendo de la longitud de contexto y del backend.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), Ollama si se importa el GGUF, y clientes compatibles con endpoints OpenAI-like.
- Latencia y throughput estimados: no disponibles; al ser un 3B Q4_K_M, se espera inferencia en tiempo real en CPU moderna y muy rapida en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gesherel tiny (este modelo) | 3,09B | no disponible | GGUF Q4_K_M | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 tokens | safetensors, GGUF | Apache 2.0 | Hugging Face, ampliamente usado |
| Llama 3.2 3B Instruct | 3,21B | 128.000 tokens | safetensors, GGUF | Llama 3.2 Community License | Hugging Face, muy usado |
| Phi-3.5-mini-instruct | 3,82B | 128.000 tokens | safetensors, GGUF | MIT | Hugging Face, muy usado |

La comparativa se limita a parametros, contexto, formato y licencia porque no hay benchmarks publicados para Gesherel tiny. Frente a su propio modelo base, la diferencia principal es la personalizacion y la cuantizacion; frente a Llama 3.2 3B y Phi-3.5-mini, la ventaja es la licencia Apache 2.0 sin restricciones adicionales, y la desventaja es la falta de documentacion, comunidad y evaluacion.

## Limitaciones y advertencias

- Modelo practicamente sin validacion externa: 0 descargas y 0 likes en el momento de la consulta, sin benchmarks ni evaluaciones independientes.
- Dataset de entrenamiento no documentado en detalle: solo se indica "Pearl corpus" y 1.539 filas de hechos curados, sin composicion, procedencia ni filtrado.
- Riesgo elevado de alucinacion en temas ajenos al corpus de ajuste, dado el tamano de 3B y el fine-tune acotado.
- Posible sobreajuste a la identidad "Gesherel" y deriva en conversaciones genericas respecto al Qwen2.5-3B-Instruct original.
- Idiomas soportados no documentados: no se garantiza un rendimiento multilingue equivalente al del modelo base.
- Solo se publica GGUF Q4_K_M: no hay safetensors ni otras cuantizaciones, lo que limita el reentrenamiento o la fusion con otros adaptadores.
- Fecha de creacion y actualizacion inusual (diciembre de 2026): conviene verificar la integridad del repositorio antes de usarlo en produccion.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; la responsabilidad legal y tecnica recae en quien despliega.
- No recomendado como modelo de produccion general sin una evaluacion propia previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alxjnz76/gesherel-tiny-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Documentacion de Qwen2.5: https://qwen.readthedocs.io/
- Plataforma Modal (entrenamiento): https://modal.com/
