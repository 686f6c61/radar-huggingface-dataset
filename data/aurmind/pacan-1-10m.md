# aurmind/PACAN-1-10M

## Resumen

PACAN-1-10M (ПАЦАН-1, «Си́дорыч») es un modelo de generación de texto conversacional en ruso desarrollado por aurmind (Aurmind AI Lab, Dima Firsov). Se trata de un decoder Transformer entrenado desde cero con 10 622 208 parámetros en FP32 (42,5 MB de pesos), pensado para mantener diálogos de estilo coloquial ruso y para investigar cuánto «carácter» puede caber en un fichero de decenas de megabytes.

Su relevancia es experimental y didáctica: demuestra un pipeline completo de entrenamiento propio (tokenizador BPE de 8 192 tokens, 10 bloques de 256 de ancho, RoPE, SwiGLU y RMSNorm), con inferencia en CPU mediante NumPy, sin dependencias de motores pesados. El contexto es extremadamente corto (256 tokens en total entre historia, pregunta y respuesta), lo que lo limita a intercambios breves y lo sitúa lejos de los LLM actuales en uso productivo.

Forma parte de una pareja publicada junto a PACAN-2-106M (106,4 millones de parámetros, contexto de 4 096 y vocabulario de 16 384), lo que permite comparar el efecto del escalado en la coherencia conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 10 bloques, ancho 256, atención causal con 4 cabezas de 64 y RoPE, SwiGLU (ancho 768) y RMSNorm; pesos de entrada y salida compartidos (weight tying) |
| Parametros totales | 10 622 208 (FP32) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 256 tokens en total (historial + pregunta + respuesta) |
| Tipos de cuantizacion | No disponible (pesos distribuidos en FP32 / safetensors) |
| Idiomas soportados | Ruso (ru) |
| Licencia | MIT |
| Formato de pesos | SafeTensors (model.safetensors, 42,5 MB) + tokenizer.json |

## Arquitectura y entrenamiento

El modelo es un decoder Transformer autoregresivo puro con decodificación greedy por defecto (el script de referencia permite `--temperature` y `--top-p`). No hay mecanismos híbridos: 10 bloques con RMSNorm, atención multi-cabeza causal con RoPE y FFN SwiGLU. El tokenizador es un BPE propio a nivel de bytes con vocabulario de 8 192 entradas. La generación se hace token a token y el script de referencia no contiene respuestas precargadas ni plantillas de réplica.

El entrenamiento se realizó en dos fases. La primera continuó el de un modelo anterior con publicaciones y comentarios de Pikabu y con un dataset de memes y chistes rusos, alcanzando las 75 842 810 posiciones de entrada (con repeticiones) en el paso 4 631. La segunda fase usó 277 familias de diálogos «de patio» generadas con subagentes, de las que 33 se reservaron para validación; con 400 actualizaciones de pesos en dos pasadas sobre Apple M5 se entrenaron 798 réplicas del personaje. La pérdida mínima en validación apareció en el paso 4 731, pero el checkpoint publicado es el paso 5 031 para reproducir el comportamiento observado en el chat; el autor señala que minimizar la NLL no garantizó por sí solo la coherencia de la conversación.

## Capacidades

- Generación de texto conversacional breve en ruso, con registro coloquial y de «patio».
- Diálogo multiturno dentro de una ventana de 256 tokens; las parejas más antiguas se descartan cuando el contexto se llena.
- Mantenimiento parcial del personaje (tratamiento característico como «Садись»), visible incluso en preguntas de otro tipo.
- Generación con control de temperatura, top-p y semilla; acabado en token de servicio o en el límite de la ventana.
- Decodificación probabilística token a token en local con NumPy (sin necesidad de CUDA).
- Verificación de integridad SHA-256 de pesos y vocabulario en el script de referencia.
- No dispone de tool calling, function calling, visión, audio ni modo de razonamiento explícito. No se documenta soporte de etiquetas think.

## Casos de uso

- Estudio de curricula de entrenamiento en modelos pequeños: permite reproducir paso a paso el entrenamiento de un decoder de 10,6 M de parámetros desde tokenizador hasta NLL sobre un conjunto de validación fijo, útil para docencia e investigación sobre dinámicas de in-context learning.
- Prototipado de chatbots de personaje en ruso para entornos con muy pocos recursos: cabe en CPU y en cualquier portátil, por lo que sirve para probar mecánicas de personaje, prompts de sistema y evaluación de tono antes de escalar a modelos mayores.
- Docencia de inferencia manual: el script `run.py` implementa la generación token a token con NumPy, lo que facilita enseñar atención causal, RoPE y muestreo greedy/temperatura sin depender de frameworks de alto nivel.
- Análisis de memorización y repetición: el autor publicó una auditoría con 2 790 generaciones del modelo (7 765 en ambas versiones) buscando coincidencias de 8 a 16 tokens con el corpus; el modelo puede usarse para reproducir ese tipo de estudios.
- Experimento de escalado comparativo: con PACAN-2-106M (106,4 M de parámetros y contexto de 4 096) se pueden comparar dos puntos de una curva de escalado sobre el mismo dataset y el mismo personaje.
- Evaluación de deriva de tema en conversaciones abiertas: el propio autor documenta que en pruebas de memoria llegó al quinto turno pero perdió el hilo; el modelo sirve como caso de prueba para métricas de coherencia en diálogo corto.
- Demos web ligadas al repositorio del autor (aurmind.ru/pacan), donde se compara en vivo con la versión de 106 M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí aporta mediciones internas:

| Metrica | Valor |
|---|---|
| Perdida de validacion (NLL) | Minimo en el paso 4731 sobre 1881 posiciones objetivo; checkpoint publicado en el paso 5031 |
| Replicas de entrenamiento (fase 2) | 798 replicas del personaje |
| Posiciones de entrada (fase 1) | 75 842 810 (con repeticiones) |
| Coincidencias con corpus externo | 343 de 2790 generaciones con coincidencia de >=8 tokens; en 262 casos la misma octupleta; coincidencia mas larga 10 tokens |
| Auditoria conjunta con PACAN-2 | 7765 generaciones; sin coincidencias de >=16 tokens con fuentes externas |

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 42,5 MB en FP32; la inferencia del script de referencia se ejecuta en CPU con NumPy, con huella de memoria del orden de las decenas de MB más las activaciones, viables en cualquier portátil.
- GPU recomendadas: innecesaria; el entrenamiento documentado se hizo en Apple M5. Cualquier GPU con soporte Python puede ejecutarlo, pero no aporta ventaja práctica.
- Cabe en GPU de consumo, en portátil y en macOS/Apple Silicon; también en Raspberry Pi-class si el entorno Python lo permite.
- Despliegue: script `run.py` con Python 3.12 y `uv`, dependencias mínimas (`numpy==2.3.5`, `tokenizers==0.23.3`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, y la model card marca `inference: false` para servicios gestionados.
- Latencia y throughput: no disponible; con 10 bloques y contexto de 256 tokens la generación token a token en CPU es prácticamente instantánea en términos perceptivos, pero no se publican cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vocabulario | Idioma | Licencia | Notas |
|---|---|---|---|---|---|---|
| PACAN-1-10M | 10,6 M | 256 | 8 192 | Ruso | MIT | Foco conversation coloquial, inferencia NumPy |
| PACAN-2-106M | 106,4 M | 4 096 | 16 384 | Ruso | No disponible en la informacion | Version grande de la misma pareja; pesos FP32 de 425,4 MB |
| Otros modelos rusos de <50 M | No disponible | No disponible | No disponible | Ruso | No disponible | No se han identificado alternativas equivalentes en la informacion disponible |

## Limitaciones y advertencias

- Ventana de contexto de 256 tokens: las conversaciones largas descartan las parejas más antiguas y el modelo pierde el hilo; en pruebas internas de memoria se documenta pérdida de tema al quinto turno.
- Riesgo de alucinación elevado: en dos preguntas distintas (silla y veleta) el modelo generó el mismo objeto inventado (una «célula gris»).
- Repetición de fragmentos del corpus: 343 de 2 790 generaciones contuvieron coincidencias de 8 o más tokens con el texto de entrenamiento, con una misma octupleta repetida en 262 casos.
- Solo ruso coloquial; no se documenta calidad en otros idiomas ni en registro técnico o formal.
- Es un modelo de juguete/experimental: no debe usarse como asistente fiable para tareas factuales, matemáticas, código ni razonamiento multi-paso.
- No tiene plantillas ni capa de seguridad; la evaluación de sesgos no se ha publicado, y el corpus (Pikabu, memes y diálogos generados) puede arrastrar sesgos de registro.
- Licencia MIT, por lo que el uso comercial no está restringido por el modelo, pero no hay garantías de calidad ni auditoría de seguridad para producción.
- La model card marca `inference: false`; no hay integración con servicios de inferencia gestionados.
- No se publican datos de benchmarks estandarizados ni cifras de latencia/throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aurmind/PACAN-1-10M
- Version hermana de 106M: https://huggingface.co/aurmind/PACAN-2-106M
- Demo web: https://aurmind.ru/pacan/
- Chat comparativo: https://aurmind.ru/pacan/#chat
- Historia de entrenamiento: https://aurmind.ru/pacan/training/
- Costes de GPU: https://aurmind.ru/pacan/cost/
- Explicacion de ingenieria: https://aurmind.ru/pacan/engineering/
- Dataset Pikabu: https://huggingface.co/datasets/aiplatforms/Pikabushnik-RuDataset
- Dataset de memes y chistes rusos: https://huggingface.co/datasets/samedad/mem-and-russian-jokes-dataset
