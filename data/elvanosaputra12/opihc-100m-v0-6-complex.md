# ElvanoSaputra12/OPIHC-100M-v0.6-Complex

## Resumen

OPIHC-100M v0.6 Complex es un transformer decoder-only de tipo Llama entrenado desde cero por ElvanoSaputra12, con 100.862.080 parámetros (embeddings de entrada y salida atados) y una ventana de contexto de 512 tokens. Forma parte de la línea OPIHC ("Omni / Heavy PIHC"), orientada a tareas técnicas estructuradas —código Python, depuración y razonamiento multi-paso— en contraste con la serie PIHC ligera (entre 99K y 1,8M de parámetros), pensada para chat casual en dispositivos de bajos recursos.

El modelo emplea una arquitectura estándar tipo Llama con RoPE, RMSNorm, MLP SwiGLU y atención escalada de PyTorch, y utiliza el tokenizador BPE de SmolLM2-135M con un vocabulario de 49.152 entradas. Se distribuye en formato safetensors con licencia MIT, lo que facilita su uso comercial y su integración en experimentos de investigación sobre modelos pequeños especializados en código.

Su relevancia actual es limitada pero clara: sirve como referencia reproducible de un modelo de ~100M entrenado con un presupuesto muy reducido (10 millones de tokens en 306 pasos de optimizador sobre una T4 en fp16) y con un formato de prompting que separa explícitamente el razonamiento en etiquetas think antes de la respuesta final. Es un buen banco de pruebas para estudiar curvas de escalado, formatos de razonamiento y despliegue en hardware muy modesto, no para ingeniería de software real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (estilo Llama) con RoPE, RMSNorm, SwiGLU MLP y FlashAttention (`F.scaled_dot_product_attention`) |
| Parametros totales | 100.862.080 (embeddings de entrada/salida atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (`block_size`) |
| Tipos de cuantizacion | no disponible (el repo solo publica pesos safetensors en precisión de entrenamiento/inferencia sin cuantizaciones precalculadas) |
| Idiomas soportados | inglés (en) e indonesio (id) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 14 capas, 10 cabezas de atención y dimensión de modelo `d_model = 640`, con embeddings atados entre entrada y salida. Incorpora RoPE para codificación posicional, RMSNorm para normalización, MLP SwiGLU y atención escalada mediante `F.scaled_dot_product_attention`. El tokenizador es el BPE de `HuggingFaceTB/SmolLM2-135M` con `vocab_size = 49.152`.

El entrenamiento se realizó desde cero con un presupuesto de 10.000.000 de tokens repartidos en 306 pasos de optimizador sobre una NVIDIA T4 en precisión fp16. No se documenta en la información disponible el uso de RLHF, DPO u otras etapas de alineación, ni la composición detallada del dataset. La innovación diferencial respecto a la serie PIHC es el formato de prompting con bloques de razonamiento explícitos en etiquetas think antes de emitir código, junto con un comportamiento de redirección cuando el usuario intenta conversación casual.

## Capacidades

- Generación de texto en inglés e indonesio, con foco declarado en código Python y tareas técnicas estructuradas.
- Razonamiento multi-paso mediante bloques explícitos delimitados por etiquetas think antes de la respuesta final.
- Generación de funciones cortas de Python, plantillas de sintaxis y ejemplos de depuración.
- Formato de turnos `User` / `Assistant` con instrucciones estructuradas.
- Manejo conciso de saludos (`Hi`, `Hello`, `Hey`, `Halo`) con redirección inmediata hacia una tarea de código o multi-paso.
- Tool calling / function calling: no disponible (no se documenta soporte).
- Soporte de agentes: no disponible (no se documenta).
- Capacidades de visión o audio: no disponible.
- Modo thinking nativo: sí, mediante etiquetas think en el prompt y en la generación.

## Casos de uso

- Generación de funciones Python cortas en entornos de prototipado: el modelo produce utilidades de una sola función (por ejemplo, invertir cadenas o recorrer listas) con el patrón de etiquetas think delante, lo que permite inspeccionar el razonamiento en cuadernos de pruebas.
- Docencia y demostraciones de razonamiento estructurado: al separar explícitamente el bloque de razonamiento de la respuesta, resulta útil para enseñar a estudiantes cómo se estructura un paso a paso antes de emitir código.
- Banco de pruebas de tokenizadores y formatos de prompt: al usar el tokenizador de SmolLM2-135M, permite comparar curvas de entrenamiento y comportamiento con el formato `User` / `Assistant` frente a otros modelos pequeños.
- Investigación sobre escalado de modelos de ~100M parámetros: con 10 millones de tokens y 306 pasos documentados, es un punto de referencia reproducible para estudiar rendimiento en función del presupuesto de entrenamiento.
- Evaluación de despliegue en hardware de consumo: su tamaño (0,4 GB en pesos safetensors) permite cargarlo en GPU de gama baja y medir latencia y throughput reales sin necesidad de infraestructura de datacenter.
- Filtrado y redirección de conversación casual en asistentes técnicos: el comportamiento documentado de redirigir saludos hacia tareas de código puede reutilizarse como componente de enrutado en pipelines pequeños.
- Generación de plantillas y esqueletos de sintaxis para autocompletado básico: útil en editores didácticos o entornos de aprendizaje donde se busca un modelo local muy ligero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2-0,4 GB en fp16 (100,86M parámetros × 2 bytes), más overhead de activaciones y caché KV para 512 tokens; en cuantizaciones de 8 o 4 bits bajaría por debajo de 0,2 GB, aunque el repositorio no publica pesos cuantizados.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM; el autor entrenó en NVIDIA T4, por lo que T4, L4, A10 y similares son suficientes con margen amplio.
- Cabe en GPU de consumo: sí, en cualquier RTX (incluso series 20xx y 30xx de gama baja) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: PyTorch nativo (librería declarada), exportación a GGUF para llama.cpp y Ollama, y potencialmente vLLM/TGI si se añade un config compatible; el repositorio no incluye configuraciones listas para estos frameworks.
- Latencia y throughput estimados: no disponibles en la información proporcionada; con 14 capas y 512 tokens de contexto se espera una latencia de milisegundos en GPU de gama media, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| OPIHC-100M v0.6 Complex | 100,86M | 512 | en, id | MIT | safetensors |
| SmolLM2-135M | 135M (aprox.) | no disponible en esta ficha | no disponible | no disponible | safetensors / GGUF |
| PIHC (serie ligera del mismo autor, v4/v4.5) | 99K – 1,8M | no disponible | no disponible | no disponible | no disponible |

La comparativa con SmolLM2-135M se justifica porque OPIHC reutiliza su tokenizador BPE (vocabulario de 49.152). No hay datos de benchmarks públicos para OPIHC-100M v0.6 Complex en la información disponible, por lo que no es posible comparar su rendimiento numérico con estas alternativas.

## Limitaciones y advertencias

- Entrenado con solo 10 millones de tokens y 306 pasos de optimizador: el autor lo limita explícitamente a funciones cortas de Python, plantillas de sintaxis y demostraciones de razonamiento estructurado, no apto para ingeniería de software de producción.
- No es un chatbot general: redirige activamente las conversaciones casuales hacia tareas técnicas.
- Ventana de contexto de 512 tokens: insuficiente para archivos completos, repositorios o conversaciones multi-turno largas.
- Riesgo de alucinación elevado por el tamaño y el presupuesto de entrenamiento; conviene validar cualquier código generado.
- Idiomas limitados a inglés e indonesio según la model card; no se garantiza calidad en castellano.
- Sesgos conocidos: no se documentan sesgos específicos, pero un dataset tan pequeño y no descrito puede introducir sesgos no analizados.
- Licencia MIT: permite uso comercial sin restricciones declaradas, pero no hay garantía de idoneidad ni soporte del autor.
- Advertencia de producción: con 0 descargas y 0 likes en el Hub, el modelo carece de validación comunitaria; trátese como experimento de investigación.
- Las etiquetas think forman parte del formato de prompt; cualquier sistema que lo integre debe respetar ese contrato, o el comportamiento puede degradarse.

## Enlaces

- Hugging Face: https://huggingface.co/ElvanoSaputra12/OPIHC-100M-v0.6-Complex
- Perfil del autor: https://huggingface.co/ElvanoSaputra12
- Tokenizador de referencia (SmolLM2-135M): https://huggingface.co/HuggingFaceTB/SmolLM2-135M
