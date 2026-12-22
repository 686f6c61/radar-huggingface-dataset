# Ilikemechuri/Crowd-v1.7-1B-RGGT-Delta

## Resumen

Crowd-v1.7-1B-RGGT-Delta es una inicialización sin entrenar (FP32) de un modelo de lenguaje causal de 1.008.841.361 parámetros publicado por el usuario Ilikemechuri en Hugging Face. Se trata de un experimento de arquitectura que escala el "experimento C" de un estudio previo a 12M de parámetros hasta las dimensiones del modelo Crowd-v1.7 original, combinando bloques RWKV-7 TimeMix, Gated DeltaNet y atención GQA en un núcleo compartido que se reutiliza dos veces con compresión en la segunda pasada.

El checkpoint no ha sido entrenado: es una propuesta de inicialización reproducible (semilla 42) pensada para validar la arquitectura y el flujo de entrenamiento antes de invertir cómputo. Incluye una tabla Engram de 349.999.616 parámetros y un total de 658.841.745 parámetros fuera de dicha tabla, con embeddings ligados de 100.663.296 parámetros. Su relevancia radica en que documenta una arquitectura híbrida poco común (RWKV + DeltaNet + atención) con un esquema de compresión de la segunda pasada y un objetivo de entrenamiento con predicción multi-token (MTP).

La longitud de contexto nativa es de 4.096 posiciones, con límite RoPE de 16.384 y base 50.000. La licencia es Apache 2.0 y el formato de pesos es safetensors con código personalizado (`trust_remote_code=True`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: RWKV-7 TimeMix + Gated DeltaNet + atención GQA causal (RGGT), con núcleo compartido reutilizado dos veces |
| Parametros totales | 1.008.841.361 |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | 4.096 posiciones nativas (límite RoPE 16.384, base 50.000) |
| Tipos de cuantizacion | No disponible (checkpoint en FP32; el ejemplo de carga usa BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) con código personalizado |

Datos adicionales de arquitectura:

| Componente | Valor |
|---|---|
| Tokenizador | BPE original de CrowdGPT, 65.536 tokens, pesos de entrada y salida ligados |
| Anchura / intermedio SwiGLU | 1.536 / 4.352 |
| Entrada y salida | Seis bloques GQA a resolución completa cada uno |
| Núcleo compartido | Ocho bloques RGGT reutilizados dos veces |
| Atención | 16 cabezas de consulta, 4 cabezas KV, tamaño de cabeza 96 |
| RWKV | 24 cabezas de anchura 64, dos mixers independientes por pasada |
| Engram | 683.593 × 512 tras el bloque de entrada 2; 349.999.616 parámetros de tabla |
| Parámetros fuera de Engram | 658.841.745 (incluye 100.663.296 de embeddings ligados) |
| Profundidad | 20 bloques físicos, 28 llamadas a bloque por secuencia de al menos dos tokens |

## Arquitectura y entrenamiento

La arquitectura es una pila causal híbrida denominada RGGT, donde cada bloque del núcleo compartido combina tres mecanismos: RWKV-7 TimeMix, Gated DeltaNet y atención GQA causal. El modelo tiene una pila de entrada de seis bloques GQA a resolución completa, un núcleo compartido de ocho bloques RGGT que se ejecuta dos veces, y una pila de salida de seis bloques GQA a resolución completa. En la primera pasada el núcleo procesa T posiciones; en la segunda procesa floor(T/2) posiciones, es decir, 2.048 posiciones cuando T = 4.096. La corrección de la segunda pasada se obtiene promediando pares adyacentes de salidas de la primera pasada, aplicando normalización RMS y tomando diferencias entre vectores promediados adyacentes, con una ganancia aprendida por canal inicializada en 0,1. La corrección se repite dos veces, se desplaza a la derecha una posición y se recorta a T antes de sumarse a la salida de la primera pasada a resolución completa.

El objetivo de entrenamiento combina una cabeza principal que predice el siguiente token en cada posición válida con una cabeza MTP (multi-token prediction) que combina el estado oculto actual con el embedding del token siguiente verdadero para predecir el token a dos pasos. En cada pasada hacia delante se muestrean de forma uniforme ceil((T−2)/4) posiciones distintas, compartidas en el lote, con un peso de pérdida auxiliar media de 0,2 y un coeficiente de Z-loss principal de 0,0001. La evaluación desactiva ambos términos auxiliares; `model.config.mtp_stride = 1` activa la cobertura MTP completa.

Este checkpoint es una inicialización sin entrenar. La construcción se realiza en CPU con semilla 42 mediante `build.py`; los módulos RWKV usan semillas 10000 y 10004 en las ranuras de núcleo 0 y 4 (indexación desde cero). La inicialización de entrenamiento de RWKV-LM se adapta a FLA en `rwkv_mixer.py`: las proyecciones de receptance, key y value tienen ganancias ortogonales 1, 0,1 y 1; la proyección de salida y los primeros factores de bajo rango empiezan en cero; GroupNorm usa épsilon 0,00064 con escala dependiente de la profundidad. El helper `get_optimizer_param_groups` etiqueta los grupos de matrices para Muon y el resto para AdamW (hay que eliminar las etiquetas `use_muon` antes de pasarlos a los optimizadores correspondientes). Las tasas de aprendizaje del piloto pequeño no se han ajustado a esta escala.

## Capacidades

- Generación de texto causal: el modelo está configurado como `causal-lm` y `text-generation`.
- Razonamiento y conversación: la etiqueta `conversational` aparece en los metadatos del Hub, aunque al ser una inicialización sin entrenar no hay capacidades emergentes verificadas.
- Predicción multi-token (MTP): cabeza auxiliar que predice el token a dos pasos, configurable mediante `mtp_stride`.
- Tabla Engram: memoria de asociación de 683.593 × 512 entradas integrada tras el bloque de entrada 2.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no especificados).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación en arquitecturas híbridas: el checkpoint permite reproducir y validar la inicialización RGGT a escala 1B antes de lanzar un entrenamiento completo, comparando el comportamiento de RWKV-7, Gated DeltaNet y GQA dentro del mismo núcleo compartido.
- Estudio de compresión de la segunda pasada: sirve para medir el efecto de procesar floor(T/2) posiciones en la segunda pasada frente a una pila totalmente a resolución completa, con la corrección por diferencias de vectores promediados.
- Evaluación de objetivos MTP: permite experimentar con el muestreo de posiciones auxiliares (ceil((T−2)/4) posiciones por pasada) y con `mtp_stride = 1` para cobertura completa, midiendo el impacto en la pérdida principal.
- Pruebas de infraestructura de entrenamiento: el modelo incluye helpers de optimizador (Muon para matrices, AdamW para el resto) y un script `verify.py`, útil para validar pipelines de entrenamiento distribuido con autocast BF16 y parámetros maestros FP32.
- Banco de pruebas de kernels Triton/FLA: la primera llamada compila kernels Triton y puede tardar varios minutos, lo que lo convierte en un caso de prueba para medir tiempos de compilación y rendimiento de los mixers RWKV y DeltaNet.
- Validación de tokenizador y embeddings ligados: con 65.536 tokens y pesos de entrada/salida compartidos, permite comprobar el comportamiento de la tabla Engram y de los embeddings ligados en secuencias no rellenadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El checkpoint es una inicialización sin entrenar, por lo que no existen métricas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 4,0 GB en el repositorio en FP32 (1.008.841.361 parámetros × 4 bytes ≈ 4,03 GB). En BF16 se reduce a aproximadamente 2,0 GB de pesos, más memoria para activaciones y caché.
- GPU recomendadas: el ejemplo de carga usa un entorno Linux con CUDA y soporte BF16; no se especifican GPU concretas. Cualquier GPU con soporte BF16 y al menos ~4 GB de VRAM para pesos en BF16 debería poder cargar el modelo, aunque las activaciones para secuencias de 4.096 posiciones añaden consumo.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más en BF16, dado el tamaño de pesos de ~2 GB; no hay datos confirmados de latencia.
- Opciones de despliegue: carga mediante `transformers` con `trust_remote_code=True` y `local_files_only=True`; el modelo requiere `use_cache=False` y lotes densos sin relleno. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. La primera llamada puede tardar varios minutos por la compilación de kernels Triton.
- Nota de ejecución: el modelo se ejecuta sobre secuencias completas, no aplica máscaras de relleno y la implementación actual no soporta caché.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Estado |
|---|---|---|---|---|---|
| Crowd-v1.7-1B-RGGT-Delta | 1.008.841.361 | 4.096 nativas (RoPE 16.384) | Híbrida RWKV-7 + Gated DeltaNet + GQA, núcleo compartido | Apache 2.0 | Inicialización sin entrenar |
| Crowd-v1.7 (original) | No disponible | No disponible | CrowdGPT original | No disponible | Pesos con claves y formas de mixer distintas |
| Estudio C a 12M | ~12M | No disponible | RGGT a escala reducida | No disponible | Estudio previo referenciado |

No se dispone de datos de benchmarks ni de parámetros del modelo Crowd-v1.7 original en la información proporcionada, por lo que la comparación se limita a dimensiones y arquitectura.

## Limitaciones y advertencias

- El checkpoint es una inicialización sin entrenar: no produce texto coherente ni tiene capacidades lingüísticas reales hasta que se entrene.
- Requiere `trust_remote_code=True` y ejecución de código Python personalizado; el autor recomienda revisar los archivos Python antes de habilitarlo.
- No aplica máscaras de relleno y exige lotes densos sin relleno y `use_cache=False`, lo que limita su uso en inferencia interactiva.
- La primera llamada puede tardar varios minutos por la compilación de kernels Triton.
- Las tasas de aprendizaje del piloto pequeño no se han ajustado a la escala de 1B, por lo que no hay receta de entrenamiento validada.
- Los idiomas soportados no están especificados.
- No hay datos de sesgos, riesgo de alucinación ni evaluación de seguridad, al no haberse entrenado el modelo.
- La licencia Apache 2.0 permite uso comercial, pero el código personalizado y las dependencias (FLA, Triton, PyTorch) deben cumplir sus propias licencias.
- El modelo original Crowd-v1.7 tiene claves y formas de mixer distintas, por lo que los pesos no son intercambiables; hay que partir de `model.safetensors`.
- La implementación actual no soporta caché KV, lo que afecta al rendimiento en generación autoregresiva.

## Enlaces

- Hugging Face: https://huggingface.co/Ilikemechuri/Crowd-v1.7-1B-RGGT-Delta
- Crowd-v1.7 original: https://huggingface.co/CrowdGPT/Crowd-v1.7
- Inicialización de entrenamiento RWKV-LM (referencia adaptada en `rwkv_mixer.py`): https://github.com/BlinkDL/RWKV-LM/blob/2eebb381a6160837ac45896c60d6963ef3cda929/RWKV-v7/train_temp/src/model.py
