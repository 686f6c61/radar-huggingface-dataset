# jonardi/Ion-25M

## Resumen

Ion-25M (v10) es un modelo de lenguaje de 24.983.983 parámetros exactos (tamaño único, con embeddings atados) entrenado al 100 % desde cero por el autor jonardi. Emplea una arquitectura Transformer densa de 16 bloques, dimensión oculta 384, atención con GQA 6:2, SwiGLU con `d_ff=800` y una ventana de contexto de 2.048 tokens. Su tokenizador es un BPE a nivel de byte propio con vocabulario de 10.240 entradas.

El modelo se presenta como un generalista compacto que cubre chat multi-turno, razonamiento adaptativo con etiquetas think en seis niveles de esfuerzo, llamada a herramientas con JSON estructurado y abstención, generación de código Python sintácticamente válido y un módulo de inteligencia emocional con 32 emociones. La pretensión central es demostrar que un modelo de menos de 25 M de parámetros puede ofrecer un conjunto de capacidades funcional en CPU (unos 75 tok/s en un i7-8700 en FP32), sin GPU.

Es relevante ahora por su enfoque de entrenamiento: 6.570 millones de tokens de preentrenamiento sin valores NaN, seguidos de destilación verificada desde un profesor mayor (ukisai/Swift-Qwen4-35B-A3B, Apache-2.0) y un ajuste posterior de una época sobre 33.824 secuencias. La licencia Apache-2.0 y el tamaño reducido lo hacen utilizable en entornos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 16 bloques, `d_model=384`, GQA 6 cabeceras Q / 2 KV, QK-RMSNorm, RoPE (theta=100.000), SwiGLU (`d_ff=800`) |
| Parametros totales | 24.983.983 (embeddings atados) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16, 56 MB) |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`), FP16; repo de 0,2 GB |

## Arquitectura y entrenamiento

El modelo es un Transformer denso "deep-and-thin" de 16 capas con `d_model=384`. La atención usa 6 cabeceras de consulta y 2 de clave-valor (GQA 3:1) con QK-RMSNorm y RoPE con theta de 100.000. El bloque feed-forward es SwiGLU con `d_ff=800`. Incorpora primitivas de estabilidad: Value Residual (ResFormer `v0`), mezcla acotada de `x0` con `0.5 * tanh(λ) * x0`, `lm_head` en FP32 con soft-capping de logits al estilo Gemma (`30 * tanh(logits / 30)`) y Z-loss. El tokenizador es un BPE a nivel de byte propio de 10.240 entradas, con separación de dígitos individuales, preservación de indentación y 16 etiquetas de control de token único. El optimizador combina Muon y AdamW con escalado RMS de Moonlight y un esquema WSD (`1 - sqrt`) más coseno en el ajuste posterior.

El preentrenamiento consumió 6.570 millones de tokens sin valores NaN sobre una mezcla de texto web y educativo, código Python y STEM y matemáticas, ejecutado en Kaggle con 2× T4 (DDP, ~49,6k tok/s) y en Modal con una NVIDIA B200 (~1,35M tok/s). La pérdida de entropía cruzada bajó de 9,32 en la inicialización a 2,2868 tras 6,57B de tokens. Después se hizo destilación verificada desde `ukisai/Swift-Qwen4-35B-A3B` con más de 26.000 filas: soluciones Python verificadas con `assert`, trazas matemáticas comprobadas numéricamente, preguntas y respuestas factuales, llamada a herramientas en JSON nativo con abstención, conversaciones multi-turno sin rechazos y un paquete específico de 32 emociones con cambios de humor a mitad de chat. El ajuste posterior final (v10_ep1) se entrenó directamente desde el backbone preentrenado sobre 33.824 secuencias equilibradas, con máscara de asistente y sin rechazos.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Razonamiento adaptativo con etiquetas think en seis niveles de esfuerzo configurables.
- Llamada a herramientas y function calling en JSON estructurado, con abstención cuando no se requieren herramientas y cambio de herramienta a mitad de conversación.
- Generación de código Python con validez sintáctica reportada del 100 % en el conjunto evaluado.
- Resolución de problemas matemáticos y trazas numéricamente verificadas (procedentes de la destilación).
- Inteligencia emocional con 32 emociones etiquetadas, cambios de humor y lecturas breves de empatía interna en esfuerzo medio.
- Conocimiento general e instrucciones básicas.
- No dispone de visión, audio ni capacidades multimodales según la información disponible.

## Casos de uso

- Chat de atención al cliente en CPU: el modelo gestiona conversaciones multi-turno con 2.048 tokens de contexto y puede ejecutarse en un i7-8700 a ~75 tok/s sin GPU, adecuado para despliegues en entornos sin acelerador.
- Enrutamiento de herramientas en asistentes ligeros: con 100 % de JSON válido y 83,33 % de selección exacta de herramienta y argumentos, sirve para decidir si una consulta requiere llamar a una API y emitir la llamada en JSON.
- Generación de código en pipelines de bajo coste: produce Python sintácticamente válido (100 % en el conjunto evaluado) y puede integrarse como autocompletado o generador de esqueletos en entornos con presupuesto de cómputo mínimo.
- Moderación emocional en aplicaciones de bienestar: el módulo de 32 emociones y los cambios de humor permiten respuestas empáticas contextualizadas en chats de apoyo.
- Agentes de un solo paso con abstención: la tasa de abstención del 100 % evita falsos positivos de llamada a herramientas, útil en asistentes que no deben invocar funciones cuando no procede.
- Prototipado e investigación de arquitecturas pequeñas: el modelo sirve como referencia reproducible de entrenamiento desde cero (Muon + AdamW, WSD, GQA, ResFormer) para experimentos académicos.
- Asistente local de razonamiento ligero: los seis niveles de esfuerzo con etiquetas think permiten ajustar el coste de cómputo por consulta en dispositivos embebidos.

## Benchmarks y rendimiento

Los resultados publicados por el autor en su suite de evaluación de cuatro pilares (conjunto estrictamente reservado, sin solapamiento con los prompts de entrenamiento) son:

| Metrica | Resultado |
|---|---|
| Compuesto Core 4-Pillar | 25,00 |
| Python Pass@1 en 12 tareas no vistas | 16,67 % (2/12) |
| Validez sintactica de Python | 100,0 % |
| JSON de llamada a herramienta valido | 100,0 % |
| Precision de seleccion de herramienta | 83,33 % (5/6) |
| Argumentos exactos de herramienta | 83,33 % (5/6) |
| Abstencion de herramienta (sin falsos disparos) | 100,0 % (2/2) |
| Conocimiento general y seguimiento de instrucciones | 37,5 % |
| Velocidad de decodificacion en CPU (i7-8700, FP32) | ~75 tok/s |
| MBPP+Python (42 tareas) | 4,76 % Pass@1 |

No se han publicado resultados en benchmarks estándar externos (MMLU, HumanEval, GSM8K) en la información disponible; todas las cifras proceden de la suite propia del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: 56 MB en FP16; aproximadamente 100 MB en FP32. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU. Puede ejecutarse en CPU (i7-8700 a ~75 tok/s en FP32) y en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) sin restricciones de memoria.
- Entrenamiento: el autor usó 2× T4 en Kaggle y una NVIDIA B200 en Modal, pero el modelo es lo bastante pequeño para ajustarse en GPUs consumer.
- Opciones de despliegue: los pesos están en formato PyTorch (`.pt`); no se mencionan conversiones a GGUF, vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: ~75 tok/s en CPU i7-8700 en FP32; en GPU no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Ion-25M (v10) | 24.983.983 | 2.048 | Ingles | Apache-2.0 | Entrenado desde cero, tool calling, EQ de 32 emociones, ~75 tok/s en CPU |
| SmolLM2-135M | 135M | 8.192 | Ingles | Apache-2.0 | Mas grande; sin modulo de EQ ni etiquetas think documentadas |
| Qwen2.5-0.5B | ~494M | 32.768 | Multilingue | Apache-2.0 | Mucho mayor; contexto y multilingue superiores |
| TinyLlama-1.1B | 1.100M | 2.048 | Ingles | Apache-2.0 | ~44× mas parametros; sin tool calling nativo documentado |

No se dispone de datos de benchmarks comparativos directos entre estos modelos y Ion-25M en la información proporcionada; la comparación se limita a parámetros, contexto, licencia e idiomas.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no hay capacidades multilingües documentadas.
- La ventana de contexto es de 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- El conocimiento general es bajo (37,5 % en la métrica propia) y el Pass@1 en código es reducido (16,67 % en 12 tareas, 4,76 % en MBPP+Python), por lo que no es fiable para tareas de programación complejas.
- Riesgo de alucinación no cuantificado; el tamaño reducido y el entrenamiento de destilación limitado lo hacen propenso a errores factuales.
- Los benchmarks son propios del autor y no han sido replicados externamente; las cifras deben interpretarse con cautela.
- No hay datos publicados sobre sesgos; al ser un modelo pequeño entrenado con destilación desde un profesor, puede heredar sesgos de este.
- No se documentan formatos de cuantización ni integraciones con motores de inferencia estándar (vLLM, llama.cpp, Ollama), lo que puede dificultar el despliegue en producción.
- La licencia Apache-2.0 permite uso comercial, pero el modelo no incluye garantías de calidad para producción.

## Enlaces

- Hugging Face: https://huggingface.co/jonardi/Ion-25M
- Modelo profesor de destilación: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
