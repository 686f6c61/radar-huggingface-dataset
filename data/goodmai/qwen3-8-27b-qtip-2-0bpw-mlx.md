# goodmai/Qwen3.8-27B-QTIP-2.0bpw-MLX

## Resumen

Qwen3.8-27B-QTIP-2.0bpw-MLX es una cuantizacion extrema del modelo Qwen/Qwen3.5-27B, publicada por el usuario goodmai, que comprime aproximadamente 27.000 millones de parametros en un fichero de pesos de 8,48 GB. El objetivo es permitir la ejecucion de un modelo de escala 27B en Macs con Apple Silicon y 16 GB de memoria unificada, un escenario en el que las cuantizaciones de 2 bits convencionales (tipo affine) colapsan en calidad. Para ello se aplica QTIP (Quantization with Trellis and Incoherent Processing) con trellis de bitshift, rotacion Hadamard (RHT) de Kronecker y un esquema BlockLDLQ.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de cuantizacion poco habitual (trellis quantization) aplicada a un modelo grande; por otro, advierte de una discrepancia importante entre la metadata del repositorio y la model card. El campo `safetensors` del repo declara 4.550.853.872 parametros reales, mientras que la model card afirma empaquetar 27B en 8,48 GB. Esa diferencia debe tenerse en cuenta antes de cualquier evaluacion.

La licencia declarada es Apache 2.0, heredada del modelo base, y la libreria de inferencia es MLX, lo que restringe el despliegue al ecosistema de Apple Silicon (macOS, Swift, sin Python en el caso de la herramienta Basalt).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-27B); pesos cuantizados con QTIP trellis |
| Parametros totales | 27B segun model card; 4.550.853.872 segun metadata safetensors (discrepancia no resuelta) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2.0 bpw QTIP bitshift trellis (L=16, V=2, HYB Q=9) + Kronecker RHT + BlockLDLQ |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 8,5 GB |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-27B, un transformer denso de aproximadamente 27.000 millones de parametros. Sobre el no se ha reentrenado nada: esta publicacion es exclusivamente un checkpoint cuantizado. La innovacion tecnica reside en el pipeline de cuantizacion QTIP, que sustituye la cuantizacion escalar por una representacion en trellis (retícula) con desplazamiento de bits, combinada con una rotacion Hadamard de Kronecker para hacer incoherente la distribucion de pesos antes de cuantizar y con un esquema BlockLDLQ que corrige el error residual por bloques. El resultado declarado es un peso medio de 2,0 bits por parametro sin la degradacion tipica de las cuantizaciones escalares de 2 bits.

El autor reporta que el proceso se reproduce con el comando `basalt models convert mlx-community/Qwen3.8-27B-GPTQ-4bit --experimental-qtip 2.0 --out ./out`, es decir, partiendo de un checkpoint GPTQ de 4 bits y aplicando una conversion experimental. No se documentan datos de entrenamiento, tokens vistos, composicion del dataset ni fases de RLHF o DPO, ya que corresponden al modelo base y no se detallan en esta model card. Tampoco se especifica la estrategia de decodificacion ni si se conserva el modo thinking del modelo original.

## Capacidades

- Generacion de texto y razonamiento conversacional, heredados del modelo base Qwen3.5-27B.
- Generacion de codigo y matematicas, asumiendo que el modelo base las soporta (no verificado en esta ficha).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el modelo base Qwen suele ser multilingue, pero esta cuantizacion no declara idiomas.
- Modo thinking: no disponible en la informacion proporcionada.
- Vision o audio: no disponible en la informacion proporcionada.
- Ejecucion local en Apple Silicon mediante MLX y la herramienta Basalt (CLI y app macOS).

## Casos de uso

- Prototipado local en Mac con 16 GB: un desarrollador puede levantar un modelo de escala 27B en un MacBook con memoria unificada de 16 GB usando `basalt serve --model goodmai/Qwen3.8-27B-QTIP-2.0bpw-MLX --rest` y exponer una API REST para pruebas, sin depender de GPU dedicada.
- Evaluacion de tecnicas de cuantizacion: investigadores que estudien QTIP, trellis quantization o rotaciones Hadamard pueden usar este checkpoint como referencia reproducible frente a cuantizaciones affine de 2 bits, comparando perplejidad en WikiText-2.
- Asistentes de codigo offline: en entornos sin conexion o con requisitos de privacidad, el modelo puede ejecutarse en local para autocompletado y explicacion de codigo, siempre que se valide la calidad tras la cuantizacion de 2 bits.
- Generacion de texto y resumen en local: tareas de redaccion, resumen de documentos y reescritura que no requieran latencia muy baja ni contexto extremadamente largo, aprovechando el bajo consumo de memoria.
- Chat conversacional integrado en apps macOS: gracias a la integracion con Basalt (Swift 6.4, sin Python), se puede embeber el modelo en una aplicacion de escritorio para asistentes personales.
- Educacion e investigacion: uso como banco de pruebas para comparar el impacto de la cuantizacion extrema en tareas de razonamiento (el autor reporta 81,7% en una prueba propietaria de "System One Accuracy" con N=300).
- Despliegue en CI para pruebas de regresion de calidad: ejecutar el modelo en runners macOS con Apple Silicon para detectar degradaciones introducidas por cambios en prompts o en el pipeline de cuantizacion.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son mediciones de calidad y huella en un Apple M4 Pro de 24 GB:

| Metrica | Valor medido |
|---|---|
| Metodo | QTIP 2.0 bpw Bitshift Trellis (L=16, V=2, HYB Q=9) + Kronecker RHT + BlockLDLQ (#409) |
| Huella de pesos | 8,48 GB |
| WikiText-2 16k PPL (4x4096) | 5,345 (mejora del 72,1% frente a MLX affine de 2 bits: 19,146) |
| System One Accuracy (N=300) | 245/300 (81,7%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La metrica "System One Accuracy" es propietaria y no se detalla su definicion.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 8,48 GB solo de pesos; con overhead de inferencia y cache KV, el autor apunta a Macs de 16 GB como minimo.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). El autor valido en un M4 Pro de 24 GB.
- Cabe en GPU de consumo: si, en Macs con memoria unificada de 16 GB o superior. No esta pensado para GPU NVIDIA/AMD, ya que el formato es MLX.
- Opciones de despliegue: Basalt v0.11.0 (macOS 27+, Swift 6.4, sin Python), con servidor REST integrado. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| goodmai/Qwen3.8-27B-QTIP-2.0bpw-MLX | 27B (segun card) / 4,55B (segun metadata) | no disponible | 2,0 bpw QTIP trellis | Apache 2.0 | Apple Silicon (MLX) |
| mlx-community/Qwen3.8-27B-GPTQ-4bit | 27B | no disponible | 4 bits GPTQ | Apache 2.0 | Apple Silicon (MLX) |
| Cuantizacion MLX affine de 2 bits (referencia del autor) | 27B | no disponible | 2 bits affine | Apache 2.0 | Apple Silicon (MLX) |
| Qwen/Qwen3.5-27B (modelo base) | 27B | no disponible | BF16 | Apache 2.0 | Multiples |

La comparativa se limita a las referencias que el propio autor menciona. No se dispone de datos de benchmarks comunes que permitan una comparacion objetiva con alternativas de otros ecosistemas.

## Limitaciones y advertencias

- Discrepancia de parametros: la metadata safetensors declara 4.550.853.872 parametros, mientras que la model card afirma 27B. Es imprescindible verificar el contenido real del repositorio antes de usarlo en produccion.
- Cuantizacion extrema: 2,0 bpw implica una perdida de calidad no despreciable. El autor solo reporta perplejidad y una prueba propietaria; no hay evaluacion en tareas estandar.
- Riesgo de alucinacion: inherente a los modelos generativos y potencialmente amplificado por la cuantizacion agresiva.
- Sesgos: no documentados en esta model card; se heredan los del modelo base Qwen3.5-27B.
- Idioma: no se declaran idiomas soportados; el castellano no esta verificado.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los pesos GPTQ de origen.
- Plataforma: solo Apple Silicon con MLX; no hay versiones GGUF ni compatibilidad con CUDA.
- Herramienta experimental: el pipeline QTIP se marca como experimental y depende de Basalt v0.11.0 y macOS 27+.
- Contexto: no se especifica la longitud de contexto soportada tras la conversion.
- Etiquetas think: no se confirma si el modo thinking del modelo base se conserva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/goodmai/Qwen3.8-27B-QTIP-2.0bpw-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Checkpoint GPTQ de origen: https://huggingface.co/mlx-community/Qwen3.8-27B-GPTQ-4bit
- Repositorio Basalt: https://github.com/goodmai/basalt
- Release Basalt v0.11.0: https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Web de Basalt: https://bas-alt.vercel.app
- Demo de ejecucion: https://goodmai-run-with-basalt.static.hf.space/?model=goodmai%2FQwen3.8-27B-QTIP-2.0bpw-MLX&role=chat
