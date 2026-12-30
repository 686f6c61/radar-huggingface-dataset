# eigensmith/Qwen3-8B-Base-NanoQuant-2bit-wikitext-calib

## Resumen

Qwen3-8B-Base-NanoQuant-2bit-wikitext-calib es una cuantizacion de Qwen/Qwen3-8B-Base realizada con NanoQuant (Samsung, Apache-2.0) en su configuracion de 2 bits, que produce aproximadamente 1,45 bits por peso del decodificador. Las matrices de embeddings y la cabeza de salida se mantienen en 16 bits. La calibracion se hizo con WikiText (128 muestras de 2048 tokens) y semilla 0.

Se trata de un experimento de investigacion sobre compresion extrema de modelos, no de un modelo pensado para uso en produccion. El propio autor advierte que el modelo falla en matematicas de primaria y que se publica para que el resultado pueda verificarse. La relevancia reside en la caracterizacion cuantitativa del punto de degradacion de un transformer de 8B bajo cuantizacion de ~1,45 bits por peso, con metricas reproducibles (GSM8K, ARC, PIQA, perplejidad en WikiText-2).

El repositorio ocupa 3,7 GB y requiere un script de carga especifico (`load_nanoquant.py`) en lugar de `AutoModelForCausalLM.from_pretrained`. La arquitectura subyacente es la del modelo base Qwen3-8B-Base: un transformer denso de 8B parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-8B-Base), cuantizada con NanoQuant |
| Parametros totales | ~8B en el modelo base; cuantizacion efectiva de ~1,45 bits por peso del decodificador |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (determinada por el modelo base Qwen3-8B-Base) |
| Tipos de cuantizacion | NanoQuant 2-bit (1,45 bits/peso en decoder); embeddings y output head en 16 bits |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (requiere script de carga de NanoQuant) |

## Arquitectura y entrenamiento

El modelo es el resultado de aplicar el metodo NanoQuant (Samsung Labs, Apache-2.0) en su configuracion de 2 bits al checkpoint Qwen/Qwen3-8B-Base. NanoQuant comprime los pesos del decodificador hasta unos 1,45 bits por peso, dejando las capas de embedding y la cabeza de salida sin cuantizar (16 bits). La calibracion se realizo con 128 muestras de 2048 tokens del corpus WikiText y semilla 0. No consta informacion sobre datos de entrenamiento propios: el modelo no se ha pre-entrenado, solo comprimido. Las cifras de tamano (3,75 GB) se calculan a partir del numero de bits, no de una medicion directa del checkpoint. El repositorio incluye un script `load_nanoquant.py` para cargar el modelo; no es compatible con `from_pretrained` estandar.

## Capacidades

- Generacion de texto: capacidades de un modelo de lenguaje base de 8B, fuertemente degradadas por la cuantizacion.
- Razonamiento y matematicas: el autor indica explicitamente que el modelo falla en matematicas de primaria (GSM8K strict 9,2%).
- Codigo: no hay datos especificos; se hereda la capacidad del modelo base, no medida.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card (cabe suponer que conserva de forma degradada las capacidades multilingues del base, no documentadas).
- Capacidad especial: modelo de investigacion para reproducir el experimento de cuantizacion NanoQuant.

## Casos de uso

- Reproduccion de experimentos de cuantizacion extrema: verificar el deterioro de calidad a ~1,45 bits por peso en un modelo de 8B, con metricas publicadas (GSM8K, ARC, PIQA, ppl de WikiText-2) y seed 0.
- Investigacion sobre metodos de compresion: servir como punto de referencia (baseline) en trabajos comparativos de NanoQuant frente a otras tecnicas (GPTQ, AWQ, cuantizacion de bajo rango) en la misma escala.
- Analisis de sensibilidad a la calibracion: el uso de 128 muestras de WikiText permite comparar corpus de calibracion distintos sobre el mismo modelo base.
- Evaluacion de robustez de metricas: el autor documenta que un cambio de semilla mueve GSM8K hasta 4,8 puntos, util para estudiar la varianza de los benchmarks de cuantizacion.
- Docencia sobre cuantizacion: ejemplo practico de como la compresion agresiva degrada capacidades emergentes como el razonamiento aritmetico.
- Pruebas de infraestructura de carga: validar el script `load_nanoquant.py` y el flujo de instalacion desde el repo de Samsung Labs en entornos de investigacion.

## Benchmarks y rendimiento

Datos publicados por el autor (lm_eval 0.4.13; GSM8K con 5 ejemplos, ARC y PIQA sin ejemplos, accuracy normalizada):

| Medida | Valor |
|---|---|
| GSM8K, strict | 9,2% |
| GSM8K, flexible | 10,5% |
| ARC-easy | 55,0% |
| ARC-challenge | 33,3% |
| PIQA | 68,4% |
| Perplejidad WikiText-2 (menor es mejor) | 10,30 |
| Tamano en GB (calculado por bits) | 3,75 |

No constan resultados de benchmarks para el modelo base Qwen3-8B-Base en la informacion disponible para comparar directamente.

## Requisitos de hardware

- VRAM estimada para inferencia: ~4 GB para los pesos en 2-bit/1,45 bits (3,75 GB segun el calculo del autor) mas overhead de activaciones, contexto y buffer de cuantizacion; no disponible una cifra medida.
- GPUs recomendadas: no disponible. Por tamano, cabe en GPUs consumer con 8 GB o mas de VRAM.
- Cabe en GPU consumer: si, previsiblemente en tarjetas de 8 GB o superiores (no verificado en la informacion proporcionada).
- Opciones de despliegue: el modelo exige el script `load_nanoquant.py` de NanoQuant; no funciona con `AutoModelForCausalLM.from_pretrained`. Compatibilidad con vLLM, llama.cpp, Ollama o TGI no disponible (no es formato GGUF).
- Latencia y throughput: no disponible.

Dependencias para carga: `torch`, `transformers==4.51.3`, `safetensors`, `huggingface_hub` y `NanoQuant` (commit a9e0a43 desde GitHub).

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada. Se indica como modelo base de referencia Qwen/Qwen3-8B-Base (8B, denso, Apache-2.0). Alternativas tipicas de cuantizacion de bajo bit (GPTQ, AWQ, GGUF de 2-3 bits) no se han comparado en los datos disponibles.

| Modelo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|
| Qwen3-8B-Base-NanoQuant-2bit-wikitext-calib | ~8B (decoder ~1,45 bits) | no disponible | GSM8K strict 9,2%, ppl WTX-2 10,30 | Apache-2.0 |
| Qwen/Qwen3-8B-Base | 8B | no disponible en la informacion | no disponible | Apache-2.0 |

## Limitaciones y advertencias

- El autor advierte explicitamente: "This model fails at grade-school math" y que se publica para poder comprobarlo, no para su uso.
- Alta degradacion por cuantizacion: GSM8K strict 9,2% es muy bajo incluso para un modelo base de 8B.
- Sensibilidad a la semilla: el autor documenta variaciones de hasta 4,8 puntos en GSM8K y 5,7 puntos en la media zero-shot al cambiar de semilla.
- No se conservaron las respuestas por pregunta; verificar un score exige re-ejecutar la evaluacion.
- La calibracion (y el entrenamiento de NanoQuant) usa el split de entrenamiento de GSM8K con el formato de las preguntas de test, lo que puede introducir fuga de datos en las evaluaciones.
- No es compatible con la API estandar de Transformers; requiere un script de carga especifico.
- Idioma limitado al ingles segun la model card.
- Confusion posible: el autor menciona tambien que la calibracion del experimento se hizo con GSM8K, mientras que el nombre y la model card indican WikiText; conviene revisar el codigo experimental antes de reutilizar el modelo.
- Licencia Apache-2.0 permite uso comercial, pero el estado experimental del modelo hace desaconsejable su uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eigensmith/Qwen3-8B-Base-NanoQuant-2bit-wikitext-calib
- Repositorio NanoQuant (Samsung Labs): https://github.com/SamsungLabs/NanoQuant
- Codigo del experimento: https://github.com/eigensmith/bits-vs-brains (en publicacion, puede no estar disponible)
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
