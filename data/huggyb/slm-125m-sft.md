# Huggyb/slm-125m-sft

## Resumen
SLM 125M SFT es un modelo de lenguaje de 125 millones de parametros entrenado desde cero por el usuario Huggyb, consistente en la version con ajuste fino supervisado (SFT) sobre datos de conversacion del checkpoint base `Huggyb/slm-125m-base`. Sigue un diseno tipo Llama (transformer decoder-only con RoPE, segun la arquitectura del repositorio del proyecto) y esta orientado a generacion de texto conversacional en ingles.

El ajuste se realizo sobre 450.443 conversaciones de `smol-smoltalk` que caben en 1.024 tokens (276 millones de tokens, de los cuales se entreno el 78%), con la perdida calculada unicamente sobre los tokens del asistente. La validacion pasa de 2,562 en el modelo base a 1,421 en tokens de asistente. Es relevante como ejemplo reproducible de pipeline completo de preentrenamiento y postentrenamiento a pequena escala, no como modelo de produccion.

El modelo no usa la libreria `transformers`: los pesos se distribuyen como fichero `.pt` propio (1,58 GB) que debe cargarse con el codigo del repositorio `slm-from-scratch`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama (RoPE, segun el repositorio del proyecto) |
| Parametros totales | 125 millones (segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (longitud de entrenamiento SFT) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch `.pt` (dict con `model` y `config`), no compatible con `transformers` |

## Arquitectura y entrenamiento
Modelo transformer decoder-only de estilo Llama implementado desde cero en PyTorch dentro del proyecto `slm-from-scratch` (ficheros `model.py`, `attention.py`, `block.py`, `rope.py`). El preentrenamiento se hizo sobre FineWeb-Edu (ODC-By 1.0) y el ajuste supervisado sobre `smol-smoltalk` (Apache-2.0).

El SFT se ejecuto durante 1 epoca (3.519 pasos x 128 conversaciones) con AdamW, tasa de aprendizaje de 1e-4 a 1e-5 y 100 pasos de warmup. La perdida se calcula solo sobre los tokens del asistente. El formato de chat es ChatML con tres tokens especiales: `<|endoftext|>` (32765), `<|im_start|>` (32766) y `<|im_end|>` (32767); la generacion se detiene en `<|im_end|>`. El modelo base incluye una epoca de DPO sobre UltraFeedback, segun las limitaciones declaradas.

## Capacidades
- Generacion de texto conversacional en ingles con formato ChatML.
- Respuestas cortas y autocontenidas a preguntas simples (por ejemplo, capitales de paises).
- Aritmetica de sumas de dos digitos y conteo de letras en palabras inglesas de un solo token, dentro de los formatos de prompt entrenados.
- Respuestas largas fluidas pero frecuentemente incorrectas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no, solo ingles.
- Capacidades especiales (vision, audio, modo de razonamiento): no disponibles.

## Casos de uso
- Experimentacion academica con pipelines de preentrenamiento y SFT desde cero: sirve para validar codigo de entrenamiento, tokenizador y formato ChatML en un modelo pequeno y rapido de entrenar.
- Pruebas de infraestructura de inferencia: al ser un modelo de 125M en `.pt` propio, permite probar scripts de carga, generacion y parada por token `<|im_end|>` antes de escalar a modelos mayores.
- Prototipado de interfaces conversacionales en local: se puede integrar en un script de chat (`post-training/01_SFT/chat.py`) para validar el flujo de turnos y el formato de prompt.
- Evaluacion de tecnicas de SFT con mascara de perdida solo en tokens de asistente: el modelo y sus logs (`log_sft.csv`, `log_sft_samples.txt`) sirven como referencia reproducible.
- Generacion de texto corto en ingles para pruebas de latencia y throughput en CPU o GPU de gama baja.
- Educacion y divulgacion: ejemplo didactico de modelo tipo Llama con tokenizador BPE de 32k vocabulario (`fineweb_32k.json`).
- No es adecuado para atencion al cliente, generacion de codigo en produccion ni tareas donde un error factual tenga consecuencias.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo es la perdida de validacion en tokens de asistente: 2,562 (base) frente a 1,421 (SFT) sobre el split de test.

## Requisitos de hardware
- VRAM estimada para inferencia en FP32: aproximadamente 0,5 GB de pesos (125M x 4 bytes) mas activaciones y cache KV para 1.024 tokens.
- VRAM estimada en FP16/BF16: aproximadamente 0,25 GB de pesos.
- Cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4090) e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU con al menos 1-2 GB de VRAM es suficiente.
- Opciones de despliegue: no hay soporte para vLLM, llama.cpp, Ollama ni TGI, ya que los pesos no estan en formato `transformers` ni GGUF. El despliegue se hace con el codigo del repositorio `slm-from-scratch` y `torch.load`.
- Latencia y throughput estimados: no disponibles.
- Nota de seguridad: la carga usa `weights_only=False` (pickle de Python); solo deben cargarse ficheros de fuentes de confianza.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SLM 125M SFT | 125M | 1.024 tokens | Apache-2.0 | `.pt` propio | Entrenado desde cero, solo ingles, sin benchmarks publicados |
| SmolLM-135M (HuggingFaceTB) | 135M | 2.048 tokens | Apache-2.0 | safetensors / `transformers` | Modelo de referencia de la misma escala; el dataset SFT usado aqui deriva de su familia |
| Qwen2.5-0.5B | 500M | 32.768 tokens | Apache-2.0 | safetensors / `transformers` | Mayor escala y contexto, multilingue |
| Llama 3.2 1B | 1.200M | 128.000 tokens | Llama 3.2 Community License | safetensors / `transformers` | Escala superior, requiere aceptar licencia |

Los datos de rendimiento comparativo no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias
- Modelo de investigacion a pequena escala: inventa hechos con frecuencia y sigue instrucciones solo de forma laxa.
- Sin ajuste de seguridad relevante: solo una epoca de DPO sobre UltraFeedback en el modelo base.
- Habilidades aritmeticas y de conteo de letras muy limitadas: funcionan solo con los formatos de prompt entrenados (sumas de dos digitos, palabras inglesas de un solo token).
- Contexto maximo de 1.024 tokens, insuficiente para conversaciones largas o documentos.
- Solo ingles.
- No debe usarse en aplicaciones donde una respuesta incorrecta tenga consecuencias.
- Los pesos no son compatibles con `transformers`; la carga requiere codigo externo y `weights_only=False`, con riesgo de ejecucion de codigo arbitrario si el fichero no es de confianza.
- Restricciones de licencia: los pesos son Apache-2.0, pero deben respetarse las licencias de los datos (FineWeb-Edu, ODC-By 1.0; smol-smoltalk, Apache-2.0).
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria ni benchmarks independientes.

## Enlaces
- Hugging Face: https://huggingface.co/Huggyb/slm-125m-sft
- Modelo base: https://huggingface.co/Huggyb/slm-125m-base
- Repositorio GitHub: https://github.com/SaurabhKumbhar24/slm-from-scratch
- Dataset de preentrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset de SFT: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
