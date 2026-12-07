# LinaTea/Qwen3.5-0.8B-Base-Native1M

## Resumen

Qwen3.5-0.8B-Base-Native1M es un checkpoint derivado de `Qwen/Qwen3.5-0.8B-Base` publicado por el usuario LinaTea en Hugging Face. Se trata de un modelo base (sin ajuste por instrucciones ni alineamiento para uso de herramientas) al que se le ha extendido el contexto nativo hasta 1.048.576 tokens manteniendo el RoPE original, y al que se le ha aplicado un entrenamiento con cuantizacion consciente (QAT) para pesos W4A8 y cache KV de 4 bits. Ademas, conserva la torre de vision multimodal del checkpoint oficial.

El modelo resuelve un problema concreto: disponer de una variante de muy bajo coste computacional (menos de 900 millones de parametros) capaz de procesar contextos de un millon de tokens y entradas de imagen, con pesos ya adaptados a cuantizacion INT4/INT8. Esto lo hace atractivo para experimentacion en entornos con recursos limitados y para servir como base sobre la que aplicar ajuste fino posterior.

Es relevante ahora porque combina tres tendencias activas: contextos ultra largos, cuantizacion agresiva desde el entrenamiento y multimodalidad en modelos pequenos. No obstante, conviene subrayar que el entrenamiento de extension de contexto se hizo con un presupuesto de tokens reducido (solo el split de entrenamiento de WikiText-103), por lo que la calidad en contextos largos no esta garantizada mas alla de la longitud vista durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), con torre de vision multimodal |
| Parametros totales | 852.985.920 (segun safetensors) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | 1.048.576 tokens (1M), RoPE original con `rope_theta = 1e7` y `partial_rotary_factor = 0.25`, sin YaRN |
| Tipos de cuantizacion | W4A8 QAT (pesos Q4_0 INT4 bloque 32, activaciones Q8_0 INT8 bloque 32), cache KV q4_0; GGUF F16 y Q4_0 disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; GGUF (F16 y Q4_0) en el repo `LinaTea/Qwen3.5-0.8B-Base-Native1M-GGUF` |

## Arquitectura y entrenamiento

El modelo parte del transformer de Qwen3.5-0.8B-Base y conserva su tronco de texto y su torre de vision original (153 tensores visuales identicos byte a byte al checkpoint oficial, verificados tras la fusion). La extension de contexto a 1M tokens se logra sin YaRN, manteniendo el RoPE nativo con `rope_theta = 1e7` y un `partial_rotary_factor = 0.25`.

El ajuste fue deliberadamente minimo: solo se entrenaron las ultimas 4 capas del transformer mas la normalizacion final, permaneciendo congelado el resto del tronco de texto. Los datos empleados fueron exclusivamente el split de entrenamiento de WikiText-103, usando el split de validacion para parada temprana y sin tocar datos de test de ningun benchmark. El optimizador fue Adafactor con secuencias fragmentadas de 1M tokens. Durante el entrenamiento se simulo cuantizacion W4A8 (pesos Q4_0 y activaciones Q8_0 con estimadores de gradiente recto) y se uso una cache KV q4_0, de modo que el modelo queda adaptado a inferencia en 4 bits. La innovacion principal es, por tanto, el QAT combinado con extension de contexto y preservacion multimodal en un modelo sub-1000M.

## Capacidades

- Generacion de texto por continuacion (modelo base, sin plantilla de chat propia).
- Procesamiento de contexto ultra largo de hasta 1.048.576 tokens.
- Entrada de imagenes mediante la torre de vision preservada y el proyector `mmproj`.
- Inferencia adaptada a pesos INT4 y activaciones INT8 (W4A8) y cache KV de 4 bits.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no (modelo base sin alineamiento).
- Soporte de agentes y razonamiento multi-paso: no (modelo base).
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Punto de partida para ajuste fino: al ser un modelo base de menos de 900M de parametros con contexto de 1M, sirve como inicializacion para tareas de dominio que requieran ventanas largas, aplicando despues SFT o LoRA sobre las capas ya entrenadas.
- Experimentacion en contextos largos con hardware modesto: la combinacion de pesos W4A8 y cache KV q4_0 permite probar tecnicas de recuperacion en ventanas de hasta 1M tokens en GPUs de consumo, algo inviable con modelos mayores.
- Investigacion en cuantizacion consciente: util para estudiar el impacto del QAT W4A8 y de la cache KV de 4 bits en la calidad de generacion, comparando contra el checkpoint base sin cuantizar.
- Procesamiento de documentos extensos en pipelines de investigacion: continuacion de texto sobre corpus largos (por ejemplo, concatenaciones de articulos) donde se quiera evaluar el comportamiento del modelo mas alla de la longitud vista en entrenamiento.
- Prototipado multimodal de bajo coste: con el proyector `mmproj` en GGUF, se puede montar un demo de descripcion o continuacion condicionada por imagen en llama.cpp sin GPU dedicada.
- Evaluacion de la brecha entre contexto nominal y contexto efectivo: sirve como banco de pruebas para medir cuanto del 1M declarado es realmente utilizable, dado el reducido presupuesto de entrenamiento.
- Base para destilacion o generacion de datos sinteticos a pequena escala en entornos con VRAM limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 1,7 GB solo para pesos (852.985.920 parametros), mas cache KV y activaciones; con contexto de 1M tokens la cache KV domina el consumo y requiere cuantizacion q4_0 para ser viable.
- VRAM estimada en W4A8: aproximadamente 0,4-0,5 GB para pesos, mas cache KV q4_0.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 8 GB (RTX 3060, RTX 4060, RTX 4090) para contextos moderados; A100/H100 solo si se necesita servir ventanas cercanas a 1M tokens con concurrencia.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 8 GB o mas para contextos cortos o medios; para 1M tokens reales se necesita planificacion cuidadosa de memoria.
- Opciones de despliegue: transformers (`AutoModelForImageTextToText` con `use_kernels=False`), llama.cpp con los GGUF (texto F16/Q4_0 y `mmproj` F16 para vision). vLLM, TGI y Ollama: no confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Base-Native1M | 852.985.920 | 1.048.576 | Si (torre de vision preservada) | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Qwen/Qwen3.5-0.8B-Base (modelo original) | no disponible en la informacion | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de tamano similar (menos de 1000M) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo base: seguimiento de instrucciones debil y sin soporte de tool calling; no debe usarse como asistente conversacional sin ajuste previo.
- La extension a 1M tokens se entreno con un presupuesto de tokens muy reducido (solo WikiText-103 train); la calidad en contextos largos mas alla de la longitud vista no esta garantizada.
- El QAT reduce pero no elimina el error de la cuantizacion W4A8; pueden aparecer degradaciones frente al checkpoint en BF16.
- El ajuste afecto solo a las ultimas 4 capas y a la normalizacion final, por lo que el resto del modelo conserva el comportamiento del checkpoint original.
- No hay informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad.
- Riesgo de alucinacion inherente a un modelo base pequeno; no se han publicado evaluaciones de fidelidad.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- El checkpoint no incluye plantilla de chat propia; usar prompts de continuacion plana.
- El repo tiene pocas descargas (52) y ningun like, lo que sugiere validacion externa limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LinaTea/Qwen3.5-0.8B-Base-Native1M
- GGUF: https://huggingface.co/LinaTea/Qwen3.5-0.8B-Base-Native1M-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
