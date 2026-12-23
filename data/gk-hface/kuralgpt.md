# gk-hface/KuralGPT

## Resumen

KuralGPT es un ajuste fino (fine-tuning) experimental del modelo SmolLM2-135M-Instruct de HuggingFaceTB, desarrollado por el usuario gk-hface. Su objetivo es generar citas de sabiduria breves en ingles, reformuladas de manera original, seguidas de una explicacion. Los temas estan inspirados en el Thirukkural, una obra clasica de la literatura tamil, aunque las lineas generadas no son versos autenticos del Thirukkural.

El modelo parte de la arquitectura Llama causal decoder de SmolLM2-135M-Instruct, con 30 capas, anchura de 576, 9 cabezas de atencion de consulta y 3 cabezas KV, RoPE, SwiGLU de anchura 1.536 y un tokenizador nativo de 49.152 tokens. Cuenta con 134.515.008 parametros y se distribuye bajo licencia Apache 2.0 en formatos safetensors (fp32) y GGUF (f16).

Su relevancia radica en ser un ejemplo de ajuste fino ligero y reproducible sobre un modelo pequeno, orientado a una tarea muy concreta de generacion de citas y explicaciones. No obstante, el propio autor lo califica como experimental y advierte de que la calidad de coherencia y alineacion no ha sido verificada de forma fiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama causal decoder (30 capas, anchura 576, 9 cabezas de consulta, 3 cabezas KV, RoPE, SwiGLU de anchura 1.536) |
| Parametros totales | 134.515.008 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento uso un limite de 512 tokens por fila; el tokenizador nativo tiene 49.152 tokens) |
| Tipos de cuantizacion | f16 (GGUF); fp32 (safetensors) |
| Idiomas soportados | Ingles (segun la model card); el campo de idiomas del Hub figura como no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32) y GGUF (f16) |

## Arquitectura y entrenamiento

El modelo se basa en SmolLM2-135M-Instruct (revision `12fd25f77366fa6b3b4b768ec3050bf629380bac`), un decoder causal tipo Llama con 30 capas, anchura 576, 9 cabezas de consulta, 3 cabezas KV, RoPE, SwiGLU de anchura 1.536 y tokenizador nativo de 49.152 tokens. El ajuste fino se realizo con pesos completos en fp32 sobre Apple MPS, con un maximo de 3 epocas, tamano de lote 4, acumulacion de gradiente 2, tasa de aprendizaje 3e-5 y un limite de 512 tokens por fila de entrenamiento. El mejor checkpoint de validacion fue la epoca 2.

Los datos de entrenamiento consisten en 400 pares originales de cita y explicacion escritos por separado, distribuidos en 133 temas eticos. La particion por capitulos reservados tiene 340 pares de entrenamiento, 30 de validacion y 30 de prueba fuera de tema. Las 1.330 traducciones tradicionales definen las particiones tematicas y sirven como referencias de deteccion de copia, pero su texto no se uso para actualizaciones de gradiente en esta version. La supervision emplea la plantilla de chat nativa del modelo, con perdida de entropia cruzada unicamente sobre la respuesta del asistente, enmascarando los tokens de sistema, usuario y relleno.

## Capacidades

- Generacion de texto en ingles orientada a citas de sabiduria breves con una explicacion posterior.
- Formato de respuesta estructurado mediante plantilla de chat nativa (mensajes de sistema y usuario).
- Generacion de citas sobre temas eticos concretos cuando se solicita en el prompt.
- No se documentan capacidades de razonamiento avanzado, codigo, matematicas, vision, audio ni tool calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue no disponible: la model card indica ingles como unico idioma.

## Casos de uso

- Generacion de citas motivacionales o reflexivas para aplicaciones de bienestar: el modelo produce una cita breve y una explicacion a partir de un tema solicitado, con un formato consistente gracias a la plantilla de chat.
- Prototipado de chatbots tematicos de sabiduria: al ser un modelo de 135M parametros, puede desplegarse en local para experimentar con respuestas filosoficas o eticas sin infraestructura pesada.
- Educacion y contenido editorial: util como borrador inicial de citas y explicaciones sobre temas eticos, siempre con revision humana posterior.
- Investigacion sobre ajuste fino ligero: sirve como caso reproducible de fine-tuning completo sobre un modelo pequeno con dataset reducido y particiones controladas.
- Pruebas de pipelines de generacion con llama.cpp: el GGUF f16 permite validar flujos de despliegue local con `llama serve` y interfaz web.
- Evaluacion de metodos de deteccion de copia y formato: el proyecto incluye comprobaciones mecanicas de formato y copia de referencias que pueden reutilizarse en otros estudios.
- Generacion de variaciones tematicas para juegos o aplicaciones interactivas: el modelo puede responder a peticiones de citas sobre temas concretos, aunque la calidad sea variable.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| NLL de validacion seleccionada | 2.308 |
| NLL de prueba fuera de tema | 2.372 |
| Precision de tokens de respuesta (prueba fuera de tema) | 57,24 % |
| Revision fija de 90 casos: pases mecanicos de formato/copia | 90/90 |
| Citas distintas en la revision de 90 casos | 62 |
| Menciones literales del tema en 60 casos tematicos | 34 |

El autor advierte de que las NLL no son directamente comparables con versiones anteriores que usaron tokenizadores distintos, y que los recuentos de la revision no miden significado ni originalidad. La hoja de calidad humana no esta puntuada y el objetivo del proyecto de 80 % de coherencia y alineacion no ha sido verificado. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 (134,5M parametros x 4 bytes) y alrededor de 0,27 GB en f16 (GGUF). Con overhead de contexto y runtime, cabe holgadamente en menos de 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Funciona en CPU y en Apple MPS.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090, etc.) e incluso en Raspberry Pi o CPU sin GPU.
- Opciones de despliegue: llama.cpp (`llama serve` con interfaz web), Transformers con PyTorch, text-generation-inference (segun tags del Hub) y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El autor recomienda temperatura 0.45, top-k 20 y top-p 0.85 para la generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| KuralGPT | 134,5M | No disponible (entrenamiento con limite de 512 tokens) | Apache 2.0 | Hugging Face (safetensors y GGUF) | Ajuste fino experimental para citas de sabiduria en ingles |
| SmolLM2-135M-Instruct | 135M | 8.192 tokens (segun model card de SmolLM2) | Apache 2.0 | Hugging Face | Modelo base; proposito general, chat e instrucciones |
| SmolLM2-360M-Instruct | 360M | 8.192 tokens (segun model card de SmolLM2) | Apache 2.0 | Hugging Face | Version mayor del mismo linaje, mayor capacidad general |

La comparativa se limita a la familia SmolLM2, ya que no se dispone de datos de otros modelos especializados en generacion de citas de sabiduria en la informacion proporcionada. KuralGPT hereda la arquitectura y el tokenizador de SmolLM2-135M-Instruct, por lo que su contexto efectivo de inferencia esta acotado por el entrenamiento a 512 tokens, aunque el tokenizador nativo soporte 49.152.

## Limitaciones y advertencias

- Modelo experimental: el propio autor indica que algunos pares de cita y explicacion siguen siendo torpes o estan debilmente alineados, y que la revision humana ciega no ha establecido una generacion fiable.
- Riesgo de alucinacion y repeticion: el modelo puede repetir frases comunes, fallar el tema solicitado o explicar una idea distinta a la de su cita.
- Las citas generadas no son versos autenticos del Thirukkural; solo los temas estan inspirados en la obra.
- Limitacion de idioma: la model card indica ingles como unico idioma; no hay soporte multilingue documentado.
- Limitacion de contexto: el entrenamiento se realizo con un limite de 512 tokens por fila, lo que puede restringir la coherencia en conversaciones largas.
- Objetivo de calidad no verificado: el objetivo del proyecto de 80 % de coherencia y alineacion no ha sido validado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un modelo derivado de SmolLM2-135M-Instruct conviene revisar las condiciones de la licencia del modelo base.
- Las comprobaciones mecanicas de formato y copia del proyecto son independientes de la salida cruda de la interfaz de llama.cpp.
- El modelo no dispone de capacidades de tool calling, agentes ni razonamiento multi-paso documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gk-hface/KuralGPT
- Modelo base SmolLM2-135M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Codigo del proyecto: https://github.com/ganesh-karthick/MiniGPTForKural
- Articulo sobre el Thirukkural: https://en.wikipedia.org/wiki/Kural
- Documentacion de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Instalacion de uvx: https://docs.astral.sh/uv/getting-started/installation/
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
