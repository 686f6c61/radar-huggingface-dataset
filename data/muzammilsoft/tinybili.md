# muzammilsoft/tinybili

## Resumen

tinybili es un modelo de generacion de texto de tamano minimo desarrollado por muzammilsoft y entrenado con TAIT, un toolkit de entrenamiento escrito unicamente en NumPy, orientado a dispositivos moviles y entornos con recursos muy limitados. Se trata de un MiniGPT entrenado desde cero sobre un conjunto de datos propio (`mixed-1.jsonl`) y distribuido en formato `.npz` (pesos NumPy mas tokenizador BPE), legible por el runner KAIT para Android.

El modelo es relevante no por su capacidad linguistica, sino como demostracion tecnica: prueba que es posible entrenar y ejecutar un transformer generativo completo sin frameworks de deep learning, usando solo NumPy, y desplegarlo en un telefono. Con 64 dimensiones de modelo, 128 de capa feed-forward y una ventana de contexto de 64 tokens, sus dimensiones estan dos o tres ordenes de magnitud por debajo de los modelos de produccion actuales.

La ficha se basa exclusivamente en la model card publicada; no hay informacion adicional sobre composicion del dataset, idiomas soportados ni evaluaciones estandar. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT (MiniGPT) |
| Parametros totales | no disponible (pesos en `.npz` de 1.072.206 bytes; el recuento exacto de parametros no se publica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens (`block_size`) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante NumPy, sin variantes cuantizadas publicadas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.npz` (NumPy) con tokenizador BPE integrado; compatible con runner KAIT |
| Vocabulario | 1003 tokens (BPE) |
| d_model | 64 |
| d_ff | 128 |
| Version de TAIT | 2.3.0 |
| Ejemplos de entrenamiento | 6666 |
| Epocas | 50 |
| Perdida final de entrenamiento | 0.4900 |
| Perdida de validacion | 1.0367 |

## Arquitectura y entrenamiento

tinybili es un transformer decoder-only (GPT) de dimensiones reducidas: `d_model=64`, `d_ff=128`, `block_size=64` y vocabulario BPE de 1003 tokens. El numero de capas y cabezas de atencion no se especifica en la model card. El entrenamiento se realizo con TAIT 2.3.0, un toolkit implementado exclusivamente en NumPy, lo que implica que tanto el forward como el backward pass y el optimizador estan escritos sin dependencias de PyTorch, TensorFlow ni JAX.

Los datos de entrenamiento provienen de `mixed-1.jsonl`, con 6666 ejemplos durante 50 epocas. La perdida final de entrenamiento (0.4900) frente a la de validacion (1.0367) sugiere un sobreajuste considerable al conjunto de entrenamiento, coherente con un dataset pequeno y un modelo de capacidad minima. No se documenta el numero total de tokens, la composicion del corpus, ni si hubo etapas de RLHF, DPO o ajuste por instrucciones. La innovacion tecnica principal no esta en el modelo sino en la infraestructura: entrenamiento e inferencia sin frameworks numericos especializados, y ejecucion en Android mediante el runner KAIT.

## Capacidades

- Generacion de texto autoregresiva basica, limitada a continuaciones de hasta 64 tokens de contexto.
- Conversacion local mediante el comando `tait chat --model tinyGPT0.1.npz`.
- Ejecucion on-device en Android a traves de KAIT, cargando el `.npz` desde el repositorio.
- Tokenizacion BPE integrada en el propio archivo de pesos.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documenta capacidad multilingue; el idioma o idiomas del corpus son desconocidos.
- No dispone de modo thinking, vision, audio ni otras modalidades.
- No se documenta soporte de agentes.

## Casos de uso

- Demostracion educativa de entrenamiento de transformers sin frameworks: util para cursos y talleres donde se quiere mostrar el ciclo completo (datos, forward, backward, optimizacion) en codigo NumPy legible.
- Prueba de concepto de inferencia on-device en Android: sirve para validar el pipeline TAIT/KAIT en un telefono antes de portar modelos mayores.
- Test de integracion del toolkit TAIT: modelo de referencia para comprobar que una version nueva de TAIT o KAIT carga y ejecuta correctamente archivos `.npz`.
- Generacion de texto de relleno en entornos de prueba: para poblar interfaces o pipelines con salidas sinteticas sin coste de API.
- Experimentos de tokenizacion BPE a pequena escala: el vocabulario de 1003 tokens permite estudiar el comportamiento del tokenizador en corpus reducidos.
- Benchmark de latencia en hardware movil de gama baja: al ser un modelo minusculo, aisla el coste del runtime NumPy del coste del modelo en si.
- Reproduccion de experimentos de sobreajuste: la brecha entre perdida de entrenamiento (0.49) y validacion (1.04) lo convierte en un caso de estudio sobre generalizacion con datos escasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta perdidas de entrenamiento y validacion (0.4900 y 1.0367 respectivamente), que no son comparables con metricas estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: inferior a 10 MB para los pesos (archivo de 1.072.206 bytes); el consumo real depende del runtime y del overhead de NumPy.
- Cabe holgadamente en cualquier GPU consumer, e incluso en CPU y en telefonos Android de gama baja.
- GPU recomendadas: no aplica; el modelo esta disenado para ejecucion en CPU movil. Cualquier GPU (RTX 4090, A100, H100) lo ejecutaria sin aprovecharse de ello.
- Opciones de despliegue: `tait chat` (CLI), runner KAIT en Android. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.npz` es propio del ecosistema TAIT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (transformers GPT de menos de un millon de parametros entrenados con toolkits NumPy y desplegables en Android). Las alternativas habituales de modelos pequenos (por ejemplo, variantes de GPT-2 small o modelos de menos de 100 millones de parametros) operan en ordenes de magnitud superiores en capacidad, contexto y ecosistema de despliegue, por lo que la comparacion directa carece de sentido.

## Limitaciones y advertencias

- Modelo entrenado desde cero sobre un dataset muy pequeno (6666 ejemplos); la model card advierte explicitamente de alucinaciones, repeticiones y respuestas fuera de tema.
- Sobreajuste evidente: perdida de validacion (1.0367) mas del doble que la de entrenamiento (0.4900).
- Ventana de contexto de solo 64 tokens, insuficiente para conversaciones multi-turno o documentos.
- Vocabulario de 1003 tokens, muy limitado para cubrir un idioma completo.
- Idiomas soportados no documentados; no debe asumirse competencia en castellano ni en ningun otro idioma concreto.
- No apto como fuente factual ni para uso en produccion con usuarios reales.
- Licencia MIT: permite uso comercial y modificacion, pero el modelo no ofrece garantias de ningun tipo.
- Dependencia del ecosistema TAIT/KAIT para cargar los pesos; no hay conversion documentada a safetensors, GGUF ni otros formatos.
- Sesgos conocidos: no documentados, pero previsibles dado el corpus no especificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muzammilsoft/tinybili
- Repositorio de TAIT: https://github.com/muzammilsoft/tait
