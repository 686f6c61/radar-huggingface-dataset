# alphaedge-ai/gemma-3-270m-it-khm-16384

## Resumen

`gemma-3-270m-it-khm-16384` es una version recortada (trimmed) del modelo `google/gemma-3-270m-it` de Google, publicada por el usuario `alphaedge-ai` en Hugging Face. El recorte se ha realizado mediante reduccion del vocabulario del tokenizador, pasando de 262.144 a 16.384 tokens, lo que reduce el numero de parametros del modelo de 268.098.176 a 110.811.776 (un 58,67% menos) y el tamano del repositorio a unos 0,2 GB.

El objetivo del recorte es especializar el modelo en el idioma khmer (codigo `km`), eliminando los tokens poco frecuentes en ese idioma. El autor advierte de que el rendimiento en otros idiomas puede degradarse, ya que los tokens eliminados del vocabulario ya no estan disponibles. El modelo conserva la arquitectura `gemma3_text` del original y la licencia Gemma.

Es relevante ahora porque demuestra una tecnica practica de compresion de modelos pequenos para idiomas de bajos recursos: mantener la capacidad del modelo base reduciendo drasticamente el vocabulario y, con ello, la huella de memoria, lo que facilita el despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma3_text` (transformer decoder-only) |
| Parametros totales | 110.811.776 (original: 268.098.176) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; el modelo base admite cuantizacion, pero no se detalla) |
| Idiomas soportados | khmer (`km`) |
| Licencia | Gemma Terms of Use (`gemma`) |
| Formato de pesos | safetensors |

Datos adicionales del repositorio:

| Metrica | Original | Recortado | Reduccion |
|---|---|---|---|
| Tamano de vocabulario | 262.144 tokens | 16.384 tokens | 93,75% |
| Parametros del modelo | 268.098.176 | 110.811.776 | 58,67% |
| Tamano del repo | no disponible | 0,2 GB | no disponible |

## Arquitectura y entrenamiento

El modelo es una version recortada del `google/gemma-3-270m-it`, un transformer decoder-only de la familia Gemma 3 orientado a generacion de texto conversacional (sufijo `-it`, instruction-tuned). No se ha reentrenado desde cero: el recorte consiste en reducir el vocabulario del tokenizador a 16.384 tokens y recortar en consecuencia las matrices de embedding y de proyeccion de salida, conservando el resto de los pesos del modelo base.

Para seleccionar los tokens que se conservan se ha utilizado el dataset `lbourdois/fineweb-2-trimming`, con 200.000 textos empleados para el minado de frecuencias. El metodo de trimming esta descrito en el blog de Hugging Face "Introduction to trimming" (2026). No se dispone de informacion sobre el numero de tokens de entrenamiento original, la composicion del dataset de preentrenamiento ni si hubo RLHF o DPO en el modelo base, mas alla de lo que documenta el informe tecnico de Gemma 3 (arXiv:2503.19786).

## Capacidades

- Generacion de texto conversacional en khmer, con plantilla de chat (`apply_chat_template`).
- Razonamiento basico y respuesta a instrucciones heredadas del modelo base instruction-tuned.
- Generacion de codigo y matematicas: capacidad no verificada tras el recorte de vocabulario, ya que los tokens no khmer se han eliminado en gran medida.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al khmer; el autor advierte de que el rendimiento en otros idiomas puede ser pobre.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada; el tag `gemma3_text` indica que es un modelo de texto.

## Casos de uso

- Generacion de texto en khmer en entornos con poca memoria: el modelo ocupa unos 0,2 GB en safetensors, por lo que puede cargarse en CPU o en GPU de gama baja para tareas de generacion de texto en khmer con latencia aceptable.
- Chatbot o asistente conversacional en khmer para aplicaciones de atencion al cliente: el modelo conserva la plantilla de chat del modelo base y puede gestionar conversaciones multi-turno, aunque la ventana de contexto no esta documentada en la informacion disponible.
- Prototipado rapido de aplicaciones NLP en khmer: al ser un modelo de 110 millones de parametros, permite iterar en local sin necesidad de GPU dedicada, lo que resulta util para pruebas de concepto.
- Clasificacion y etiquetado de texto en khmer mediante prompting: el modelo puede usarse para tareas de extraccion o resumen en khmer siempre que se formulen como instrucciones en ese idioma.
- Educacion e investigacion sobre compresion de modelos: sirve como caso de estudio reproducible de la tecnica de trimming de vocabulario, comparando su rendimiento frente al modelo base de 268 millones de parametros.
- Despliegue en dispositivos edge o entornos con recursos muy limitados: el reducido tamano de pesos facilita la integracion en servicios con restricciones de memoria, siempre que el dominio de uso sea exclusivamente khmer.
- Generacion de contenido de bajo coste en khmer: para tareas de redaccion asistida o generacion de borradores donde no se requiere un modelo de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 110,8 millones de parametros en safetensors (0,2 GB de repositorio), la inferencia en precision completa requiere del orden de 0,5-1 GB de memoria, y menos con cuantizacion, aunque estos valores no estan confirmados en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, el modelo es apto para GPU consumer de gama baja y para ejecucion en CPU.
- Cabe en GPU consumer: si, por el tamano de pesos (0,2 GB en safetensors), aunque no se detallan modelos concretos.
- Opciones de despliegue: `transformers` (libreria declarada), `text-generation-inference` (tag del repositorio) y `endpoints_compatible` (tag del repositorio). No se mencionan llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-270m-it-khm-16384` | 110.811.776 | 16.384 | khmer (`km`) | Gemma Terms of Use | Hugging Face (34 descargas) |
| `google/gemma-3-270m-it` | 268.098.176 | 262.144 | multilingue (segun modelo base) | Gemma Terms of Use | Hugging Face |
| Otros modelos recortados de la misma familia | no disponible | no disponible | no disponible | Gemma Terms of Use | no disponible |

La comparativa principal es frente al modelo base: el recortado reduce parametros un 58,67% y vocabulario un 93,75%, a cambio de perder cobertura multilingue. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens no frecuentes en khmer, por lo que el rendimiento en otros idiomas puede degradarse significativamente; el autor lo advierte explicitamente.
- Riesgo de alucinacion: no documentado en la informacion proporcionada, pero es inherente a los modelos de generacion de texto de este tamano.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Limitaciones de contexto: la longitud de contexto no esta documentada en la informacion disponible.
- Restricciones de licencia: el uso se rige por los Gemma Terms of Use; el modelo no esta afiliado ni respaldado por Google. Es necesario revisar los terminos para uso comercial.
- Caveat para produccion: el modelo tiene solo 34 descargas y 0 likes, sin benchmarks publicados; se recomienda validar su calidad en el caso de uso concreto antes de desplegarlo.
- El modelo deriva de `google/gemma-3-270m-it` mediante cuantizacion/recorte de vocabulario (`base_model_relation: quantized`); no es un modelo entrenado desde cero.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-270m-it-khm-16384
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Informe tecnico de Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
