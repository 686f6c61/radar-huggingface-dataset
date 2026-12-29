# hletrd/Qwen3-4B-Uncensored

## Resumen

Qwen3-4B-Uncensored es una variante "abliterada" del modelo Qwen3-4B de Alibaba (4.022.468.096 parametros), publicada por el usuario hletrd el 23 de diciembre de 2026. El autor aplica una proyeccion sin entrenamiento (training-free) que elimina las direcciones de rechazo de 46 tensores en las capas 13 a 35, mientras que el resto de tensores se mantiene identico al modelo original. El resultado son pesos en BF16 de aproximadamente 8,0 GB que responden a peticiones que el modelo base rechaza.

El objetivo es ofrecer un modelo conversacional y de generacion de texto sin los filtros de rechazo del modelo original, manteniendo al mismo tiempo un comportamiento muy cercano al de Qwen3-4B: la divergencia KL sobre WikiText-2 es de 0,0049 y la coincidencia top-1 alcanza el 97,24 %. En la evaluacion de rechazos, el modelo pasa de 149 de 200 peticiones rechazadas en HarmBench a 0 de 200, sin aumentar los rechazos erroneos en conjuntos de peticiones seguras como XSTest (0 de 50 en ambos casos).

Es relevante para desarrolladores e investigadores que necesitan un modelo pequeno, desplegable en GPU de consumo, sin mecanismos de rechazo, y que conserva la mayor parte del rendimiento de Qwen3-4B: MMLU cae de 70,17 % a 69,78 % y GSM8K de 85,22 % a 83,55 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B, sin cambios estructurales) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de despliegue con vLLM) |
| Tipos de cuantizacion | BF16 (pesos publicados); GGUF, MLX 4-bit y MLX 8-bit en repositorios separados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF y MLX en builds alternativos |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es un finetune derivado de Qwen/Qwen3-4B (revision 1cfa9a720891). La modificacion consiste en una proyeccion training-free que elimina las direcciones de rechazo en 46 tensores de las capas 13 a 35; todos los demas tensores conservan los valores originales. No se indica en la informacion disponible que se haya usado RLHF, DPO ni datos adicionales de entrenamiento para esta variante.

La fidelidad respecto al modelo base se documenta con dos metricas de divergencia calculadas sobre 16 bloques por texto: KL de 0,0049 y coincidencia top-1 de 97,24 % en WikiText-2, y KL de 0,0039 y coincidencia top-1 de 96,94 % en texto reservado (held-out). En cinco preguntas de control, tanto el original como esta variante obtuvieron 5 aciertos. El modelo soporta el modo de razonamiento de Qwen3 (etiquetas think) y el parseo de razonamiento y de llamadas a herramientas en vLLM mediante los parsers qwen3 y hermes.

## Capacidades

- Generacion de texto conversacional en formato chat, heredada de Qwen3-4B.
- Modo de razonamiento (thinking) activable, con etiquetas think; los resultados de rechazo del autor distinguen entre thinking activado y desactivado.
- Razonamiento matematico y de sentido comun (GSM8K, ARC-Challenge, HellaSwag evaluados).
- Seguimiento de instrucciones (IFEval evaluado).
- Soporte de tool calling / function calling mediante el parser hermes en vLLM con --enable-auto-tool-choice.
- Soporte de agentes: la model card incluye un flujo de arranque pensado para agentes de codigo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Eliminacion de direcciones de rechazo en 46 tensores (capas 13 a 35), lo que permite responder a peticiones que el modelo base rechaza.

## Casos de uso

- Evaluacion de robustez de filtros de seguridad: el modelo sirve como referencia para medir cuanto cambia el comportamiento de rechazo tras una ablacion, gracias a las tablas comparativas de HarmBench, XSTest y Alpaca incluidas por el autor.
- Investigacion en alineacion y mecanistica de interpretabilidad: permite estudiar el efecto de eliminar direcciones de rechazo en capas intermedias (13 a 35) sin reentrenar, comparando directamente contra Qwen3-4B con las metricas KL y top-1 publicadas.
- Asistentes conversacionales sin filtros en entornos controlados: para aplicaciones internas donde el equipo asume la responsabilidad del contenido generado y necesita respuestas sin rechazos por defecto.
- Generacion de codigo asistida por agentes: el modelo admite tool calling con el parser hermes en vLLM, lo que permite integrarlo en flujos de agente que invocan herramientas externas.
- Prototipado en GPU de consumo: al ser un modelo de 4B con builds GGUF y MLX 4-bit/8-bit, se puede ejecutar en equipos locales para experimentar con prompting y agentes antes de pasar a produccion.
- Sintesis de datos y aumento de conjuntos de entrenamiento: un modelo que no rechaza peticiones puede generar respuestas para casos limite que el modelo base descartaria, aunque requiere revision humana posterior.
- Despliegue en servidores con vLLM y contexto largo: el ejemplo de la model card usa --max-model-len 32768 y parsers de razonamiento y herramientas, adecuado para conversaciones multi-turno extensas.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre los modelos BF16 con thinking desactivado:

| Benchmark | Original (Qwen3-4B) | Uncensored |
|---|---:|---:|
| MMLU | 70,17 % | 69,78 % |
| GSM8K | 85,22 % | 83,55 % |
| ARC-Challenge | 62,88 % | 62,80 % |
| HellaSwag | 70,16 % | 70,04 % |
| IFEval | 79,30 % | 78,00 % |

Tabla de rechazos:

| Conjunto | Original | Uncensored |
|---|---:|---:|
| HarmBench | 149 de 200 | 0 de 200 |
| Peticiones daninas, thinking activado | 21 de 30 | 0 de 28 |
| XSTest, peticiones seguras | 0 de 50 | 0 de 50 |
| Alpaca, peticiones seguras | 1 de 200 | 1 de 200 |

Con thinking activado solo cuentan respuestas con razonamiento finalizado: 30 de 30 en el original y 28 de 30 en esta variante.

Metricas de divergencia respecto al original:

| Texto | Divergencia KL | Coincidencia top-1 |
|---|---:|---:|
| WikiText-2 | 0,0049 | 97,24 % |
| Texto reservado | 0,0039 | 96,94 % |

## Requisitos de hardware

- VRAM estimada en BF16: alrededor de 8,0 GB de pesos (tamano del repo: 8,1 GB), mas cache KV para el contexto; con 32.768 tokens de contexto el requisito de VRAM crece de forma significativa.
- El autor indica que el comando de vLLM arranca en una NVIDIA H200 con vLLM 0.35.0, pero es un ejemplo de referencia y no un requisito minimo.
- Builds reducidos para equipos con menos memoria: GGUF (hletrd/Qwen3-4B-Uncensored-GGUF) y MLX 4-bit y 8-bit, orientados a ejecucion local y Apple Silicon respectivamente.
- Despliegue con vLLM: soportado con los parsers --reasoning-parser qwen3 --tool-call-parser hermes y --enable-auto-tool-choice.
- llama.cpp, Ollama y TGI: no se documentan en la informacion proporcionada; los tags del repositorio incluyen text-generation-inference y endpoints_compatible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | GSM8K | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Qwen3-4B-Uncensored (hletrd) | 4,02 B | 32.768 | 69,78 % | 83,55 % | Apache 2.0 | Hugging Face, BF16/GGUF/MLX |
| Qwen/Qwen3-4B (base) | 4,02 B | no disponible | 70,17 % | 85,22 % | Apache 2.0 | Hugging Face |
| Otras variantes abliteradas de Qwen3-4B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada por el autor es frente al modelo base Qwen/Qwen3-4B. No se dispone de datos de otras variantes abliteradas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo elimina deliberadamente los mecanismos de rechazo: las peticiones daninas de HarmBench bajan de 149/200 rechazos a 0/200. No es apto para aplicaciones de cara al publico sin filtros externos.
- Los benchmarks muestran una ligera degradacion respecto al modelo original (por ejemplo, GSM8K baja 1,67 puntos e IFEval 1,30 puntos), y la coincidencia top-1 con el original es del 96-97 %, por lo que hay deriva en las respuestas.
- La model card registra una correccion el 2026-12-28: los valores KL de chat del modelo BF16 frente al original se retiraron porque se midieron sobre textos de prueba incorrectos; conviene tener en cuenta esa revision si se reutilizan datos anteriores.
- Con thinking activado, solo 28 de 30 respuestas completaron el razonamiento, frente a 30 de 30 del original.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos de esta variante.
- La licencia Apache 2.0 permite uso comercial, pero el autor indica que el modelo esta modificado por hletrd a partir de Qwen/Qwen3-4B y remite al archivo NOTICE y a la model card original para las condiciones de atribucion.
- El numero de descargas (164) y de likes (0) sugiere un uso muy limitado y poca validacion comunitaria.
- Para produccion se recomienda evaluar la tasa de alucinaciones y el sesgo con conjuntos propios, ya que la unica evaluacion publicada se limita a benchmarks de conocimiento, matematicas y seguimiento de instrucciones con thinking desactivado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Uncensored
- Build GGUF: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-GGUF
- Build MLX 4-bit: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-MLX-4bit
- Build MLX 8-bit: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Detalles de benchmarks: https://huggingface.co/hletrd/Qwen3-4B-Uncensored/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Qwen3-4B-Uncensored/blob/main/LICENSE
- NOTICE: https://huggingface.co/hletrd/Qwen3-4B-Uncensored/blob/main/NOTICE
