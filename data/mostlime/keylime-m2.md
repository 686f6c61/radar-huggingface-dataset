# MostLime/keylime-m2

## Resumen

Keylime m2 es un modelo de lenguaje autoregresivo de 106 millones de parámetros diseñado específicamente para autocorrección en teclados de dispositivos móviles. Lo desarrolla MostLime (Mostlime12195) y se distribuye en formato ORT preoptimizado de onnxruntime, pensado para ejecutarse en el propio dispositivo (on-device) sin depender de la nube. El modelo se integra en el teclado Keylime para Android y en la aplicación Keylime para macOS, que descargan los pesos automáticamente al primer arranque.

La arquitectura combina atención con caché KV de 2 cabezas y una convolución corta de kernel 7, con un tamaño de embedding (d_model) de 640 y un vocabulario de 32.768 tokens basado en SentencePiece. Se entrenó con cuantización int4 mediante QAT (quantization-aware training) sobre 9.000 millones de tokens, lo que permite un despliegue muy ligero (el grafo principal ocupa unos 79 MB).

Es relevante ahora porque ejemplifica la tendencia de modelos pequeños, cuantizados y orientados a una tarea concreta que corren localmente en hardware de consumo. Su estado es de vista previa (preview): el propio autor advierte de que puede ser inconsistente y lo publica para recabar opiniones y datos sobre su calidad. El repositorio contiene únicamente pesos exportados y vocabulario, sin código ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder autoregresivo con atencion (2 cabezas KV, head_dim 64) y convolucion corta (kernel 7); grafo de un solo paso |
| Parametros totales | 106.315.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo usa contexto izquierdo compartido; no se especifica ventana maxima) |
| Tipos de cuantizacion | int4 (entrenado con QAT); formatos int4m (batched candidates) e int4t (tree step graph) |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ORT (onnxruntime preoptimizado); vocabulario SentencePiece en JSON |

## Arquitectura y entrenamiento

El modelo es un decoder autoregresivo de 106M de parámetros con d_model 640, vocabulario de 32.768 tokens y 2 cabezas KV de dimensión 64. Incorpora una convolución corta de kernel 7 cuyos estados (c0–c9) y la caché KV (k0–k5, v0–v5) se pasan como entradas y salidas de cada grafo, de modo que el teclado reutiliza el contexto izquierdo compartido y solo puntúa las palabras candidatas. El repositorio incluye dos grafos: uno de paso con candidatos por lotes y otro de árbol (tree step graph) que puntúa todos los candidatos de una palabra en una sola llamada.

El entrenamiento utilizó 9.000 millones de tokens con tokens de estilo (casual, estándar y formal). El contexto comienza con `[EOS, id]`, donde el id es 249 para casual, 250 para estándar y 251 para formal. La cuantización int4 se aplicó mediante QAT, lo que explica el reducido tamaño de los pesos (unos 79 MB por grafo). No se detalla la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Autocorrección de texto en inglés: puntúa y ordena palabras candidatas para corregir la escritura del usuario.
- Modelado de lenguaje autoregresivo de un solo paso, optimizado para inferencia incremental con caché KV y estado convolucional.
- Control de estilo de escritura mediante tokens de estilo (casual, estándar, formal).
- Puntuación por lotes de candidatos (grafo batched) y puntuación en árbol de todos los candidatos de una palabra (grafo tree).
- Ejecución on-device en Android y macOS a través de onnxruntime.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Autocorrección en teclados Android: el teclado Keylime descarga el modelo y lo usa para puntuar candidatos de corrección en tiempo real, aprovechando el grafo tree para evaluar todas las variantes de una palabra en una sola llamada.
- Predicción y corrección en macOS: la app Keylime para macOS integra los mismos pesos ORT para corregir la escritura del usuario localmente, sin enviar texto a la nube.
- Ajuste de tono de escritura: mediante los tokens de estilo, la aplicación puede adaptar las sugerencias a un registro casual, estándar o formal según el contexto de escritura.
- Procesamiento con privacidad: al ejecutarse on-device, permite corregir texto sensible sin transmitirlo a servidores externos (si el usuario no opta por el programa de compartición de datos).
- Investigación en modelos pequeños cuantizados: sirve como referencia para estudiar arquitecturas de 100M con QAT int4 y grafos de un solo paso con estado persistente.
- Evaluación de técnicas de puntuación de candidatos: los dos grafos (batched y tree) permiten comparar estrategias de decodificación para tareas de corrección léxica.
- Integración en pipelines de teclados personalizados: desarrolladores pueden reutilizar el manifiesto y los grafos para construir sus propios correctores en Android o macOS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: muy baja; los pesos int4 ocupan unos 79 MB por grafo, por lo que la inferencia cabe holgadamente en memoria compartida de dispositivos móviles y en GPUs de consumo.
- GPU recomendadas: no requiere GPU dedicada; está pensado para CPU/NPU de móviles y equipos de sobremesa. Cualquier GPU moderna (RTX 3060 o superior) puede ejecutarlo sobradamente, aunque no es su objetivo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: onnxruntime (formato ORT preoptimizado), integrado en las apps Keylime para Android y macOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Keylime m2 | 106M | no disponible | CC BY 4.0 | Autocorrección on-device en ingles |
| Modelos de autocorrección de teclado comerciales (p. ej. Gboard) | no disponible | no disponible | propietaria | Autocorrección integrada, no distribuida como pesos |
| Modelos de lenguaje pequeños tipo GPT-2 small | 124M | 1.024 tokens | MIT | Generacion de texto general, no especializado en correccion |

La comparación directa con alternativas públicas es limitada: no se dispone de datos de rendimiento del modelo ni de pesos comparables de correctores on-device de otros fabricantes. Los modelos de lenguaje pequeños de propósito general no están optimizados para la tarea de puntuación de candidatos ni para int4 QAT en grafos de un solo paso.

## Limitaciones y advertencias

- Modelo en estado preview: el autor advierte de que puede ser inconsistente, poco fiable y cometer errores evidentes.
- Solo soporta inglés; no hay capacidades multilingües.
- Sesgos conocidos: no disponibles, pero al entrenarse con datos de estilo y escritura real puede reflejar sesgos de esos corpus.
- Riesgo de alucinación y correcciones erróneas: al ser un modelo generativo pequeño, puede sugerir palabras incorrectas o inadecuadas.
- Licencia CC BY 4.0: permite uso comercial con atribución; es necesario cumplir los términos de atribución a Mostlime12195.
- El programa opcional de compartición de datos envía TODOS los datos de escritura, incluidos los mensajes; el propio autor recomienda no optar por él si preocupa la privacidad.
- El repositorio no incluye código ni datos de entrenamiento, solo pesos y vocabulario, lo que limita la reproducibilidad.
- No hay información sobre longitud máxima de contexto ni sobre latencia en producción.

## Enlaces

- Hugging Face: https://huggingface.co/MostLime/keylime-m2
- Manifiesto del modelo: https://autocorrect.mostlime.hackclub.app/autocorrect-android/manifest.json
- Repositorio de modelos: https://github.com/Mostlime12195/keylime-models
- App macOS: https://github.com/Mostlime12195/keylime-mac
- Teclado Android: https://github.com/Mostlime12195/keylime-android
