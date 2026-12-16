# mesutfelat/mesutfelat-Bilge-9B-base-MLX-4bit

## Resumen

`mesutfelat/mesutfelat-Bilge-9B-base-MLX-4bit` es una conversion comunitaria a MLX en cuantizacion de 4 bits del modelo `BILGEM-AI/Bilge-9B-base`, un modelo de lenguaje preentrenado de 9.000 millones de parametros desarrollado por TUBITAK BILGEM (Turquia) con enfasis en turco e ingles. La conversion la firma el usuario `mesutfelat` a titulo personal y no cuenta con aprobacion, certificacion ni respaldo oficial de TUBITAK ni de TUBITAK BILGEM, tal y como declara el propio autor en la model card.

El modelo base es un transformer denso de tipo Qwen3 con `rope_theta` de 1.000.000, orientado a generacion de texto y completado puro: no dispone de plantilla de chat ni de modo instruct. La version MLX cuantiza las proyecciones del transformer, el embedding de tokens y la cabeza de salida a 4 bits con grupos afines de 64 pesos (escala y sesgo en bfloat16), manteniendo las capas de normalizacion en bfloat16. Los pesos ocupan 5,08 GB en decimales, lo que permite ejecutar un modelo de 9B en Apple Silicon con memoria unificada relativamente modesta.

Su relevancia radica en dos factores: por un lado, ofrece una via de ejecucion local de un modelo entrenado especificamente para turco, un idioma con menos cobertura que el ingles en el ecosistema open source; por otro, el autor publica una evaluacion comparativa reproducible frente a la referencia en bf16, con intervalos de confianza bootstrap, lo que permite cuantificar la perdida de calidad introducida por la cuantizacion de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Qwen3 (derivado de BILGEM-AI/Bilge-9B-base) |
| Parametros totales | 9B (segun el nombre del modelo; el recuento no esta verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits afines con grupos de 64 pesos, escala y sesgo en bfloat16 (normalizacion en bfloat16) |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | `bilge-community-1.0` (categoria `other`) |
| Formato de pesos | MLX safetensors (libreria `mlx`); 5,08 GB decimales, 4,50 bits por parametro original |
| Tamano del repositorio | 5,1 GB |
| Revision fuente | `80a1afcddd45b33cebad7924d3233316d33dde88` |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso de la familia Qwen3, con `rope_theta` de 1.000.000 copiado desde `rope_parameters` al nivel superior de `config.json` para compatibilidad con `mlx-lm` 0.31.1. La conversion a MLX cuantiza a 4 bits las proyecciones del transformer, el embedding de tokens y la cabeza de salida, usando grupos afines de 64 pesos con escala y sesgo en bfloat16; las capas de normalizacion permanecen en bfloat16. El autor documento ademas dos ajustes de compatibilidad: `eos_token_id` se almacena como `[1]` en lugar de `1` para preservar el token, y se anadieron las entradas `quantization` y `quantization_config` propias de MLX. Los ficheros `tokenizer.json`, `tokenizer_config.json`, `generation_config.json` y las tres licencias se copiaron sin modificaciones.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base paso por fases de RLHF, DPO u otro ajuste por preferencias. La model card del modelo base no se incluye en la informacion proporcionada. El autor si documenta una comprobacion de conversion: sobre 1.335 posiciones, con MLX y PyTorch CPU en fp32, la coincidencia del token mas probable fue del 100,00%, con una KL media de 1,98e-09 nats y una diferencia maxima absoluta de logits de 0,0147.

## Capacidades

- Generacion de texto y completado autoregresivo en turco e ingles, en modo base (sin plantilla de chat).
- Razonamiento y conocimiento general, heredados del modelo preentrenado Bilge-9B-base.
- Generacion de codigo y matematicas: no disponible de forma explicita en la informacion proporcionada.
- Tool calling y function calling: no disponible; al ser un modelo base sin plantilla de chat, no hay soporte documentado.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues limitadas a turco e ingles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.
- Ejecucion local en Apple Silicon mediante `mlx-lm` 0.31.1, con decodificacion greedy o muestreo configurable.

## Casos de uso

- Completado de texto en turco para prototipos locales: el modelo puede ejecutarse en un Mac con Apple Silicon usando `mlx-lm`, generando continuaciones de prompts en turco con decodificacion greedy o con temperatura 0,6, top-p 0,9 y penalizacion de repeticion 1,1, segun la configuracion de generacion del autor.
- Evaluacion comparativa de cuantizacion: el autor publica un benchmark completo con intervalos de confianza, util para investigadores que quieran medir el impacto de 4 bits frente a bf16 y fp32 en tareas de turco.
- Clasificacion de noticias en turco: la evaluacion reporta un 90,25% de acierto en `trmteb/news-cat` con 5 demostraciones, por lo que el modelo es adecuado como clasificador few-shot de categorias (spor, saglik, ekonomi, siyaset, magazin).
- Question answering extractivo en turco: con 3 demostraciones sobre `mteb/TurHistQuadRetrieval`, el modelo alcanza un F1 de palabras de 72,27, lo que lo hace util para extraccion de respuestas en dominios historicos o de retrieval.
- Investigacion sobre modelos de bajo consumo: con 5,08 GB de pesos y un pico de asignacion MLX de 5,70 GB, es adecuado para experimentos en portatiles Apple con 16-32 GB de memoria unificada.
- Generacion de texto en entornos sin GPU dedicada: al ejecutarse sobre Metal via MLX, permite desplegar un modelo de 9B en un Mac sin tarjeta grafica NVIDIA.
- Analisis de perplejidad y calibracion: la evaluacion de perplejidad sobre 88.150 posiciones de cuatro datasets de `trmteb` lo convierte en una referencia practica para estudios de cuantizacion en turco.

## Benchmarks y rendimiento

Evaluacion en turco realizada por el autor en un Apple M3 Max con 128 GB de memoria unificada, MLX 0.31.1 y `mlx-lm` 0.31.1, frente a la misma arquitectura en bf16:

| Metrica | Este modelo (4 bits) | bf16 | Cambio [IC 95%] |
|---|---:|---:|---:|
| Perplejidad (menor es mejor) | 27,45 | 20,79 | +32,02% [31,03; 33,00] |
| QA exact match | 50,37 | 53,24 | -2,87 [-6,00; 0,13] |
| QA word F1 | 72,27 | 75,36 | -3,09 [-4,71; -1,48] |
| Precision en noticias | 90,25 | 89,00 | +1,25 [-0,50; 3,00] |

Detalles metodologicos relevantes:

- Perplejidad: 88.150 posiciones de 350 entradas turcas (347 entradas truncadas distintas) de `trmteb/news-cat`, `trmteb/75haber`, `trmteb/scifact-tr` y `trmteb/tquad`, con BOS incluido, entradas limitadas a 512 tokens.
- QA extractivo: 3 demostraciones y 802 preguntas sobre 254 pasajes distintos de `mteb/TurHistQuadRetrieval`; 5 respuestas de referencia exceden el presupuesto de 32 tokens de generacion.
- Noticias: 5 demostraciones y 400 items de test y validacion de `trmteb/news-cat`; 18 items empatados, y repartiendo credito entre maximos empatados la precision sube a 91,12%.
- Frente a bf16, la KL media (bf16 frente a este modelo) fue de 0,33755 nats por posicion; el token ID mas probable coincidio en el 65,26% de las posiciones.
- Frente a fp32: coincidencia del token ID en el 63,96% de las posiciones, con empates en primera posicion en el 29,57% y KL media de 0,30649 nats por posicion.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: pesos de 5,08 GB decimales; pico de asignacion MLX medido de 5,70 GB con prompt de 402 tokens y 256 tokens generados.
- GPU recomendadas: Apple Silicon con memoria unificada (la evaluacion se hizo en un Apple M3 Max con 128 GB). No aplica a GPU NVIDIA por el formato MLX.
- Cabe en consumer GPU: si, en Mac con memoria unificada; se midio en un equipo con 128 GB, aunque 5,70 GB de pico sugiere que cabe en configuraciones de 16 GB o superiores, condicionado al resto de cargas del sistema.
- Opciones de despliegue: `mlx-lm` 0.31.1 (unica libreria documentada). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con este formato.
- Rendimiento medido: con prompt de 402 tokens y 256 tokens greedy, mediana de 20,9 tokens/s (rango 9,9-49,4) y procesamiento de prompt de 388,6 tokens/s. En una segunda pasada en orden inverso, mediana de 24,5 tokens/s (rango 7,0-51,8) con el mismo pico de 5,70 GB. El Mac compartia carga con otras tareas (uso agregado de GPU del 36% y 99% en pausas), por lo que las cifras pueden variar en un equipo ocioso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `mesutfelat/mesutfelat-Bilge-9B-base-MLX-4bit` | 9B (no verificado) | No disponible | MLX safetensors 4 bits | `bilge-community-1.0` | Conversion comunitaria no oficial; evaluacion en turco |
| `BILGEM-AI/Bilge-9B-base` | 9B | No disponible | PyTorch (bf16/fp32) | `bilge-community-1.0` | Modelo original de TUBITAK BILGEM; referencia bf16 en la evaluacion |
| `mesutfelat/mesutfelat-Bilge-9B-MLX-Benchmark` (dataset) | No aplica | No aplica | Dataset | No disponible | Benchmark de las nueve variantes MLX y control fp32 |

No se dispone de datos suficientes en la informacion proporcionada para comparar con modelos de otros fabricantes en parametros, contexto o rendimiento. El autor menciona "nueve builds" en el benchmark, pero no se detallan en la informacion disponible.

## Limitaciones y advertencias

- Modelo base sin plantilla de chat: no esta ajustado para instrucciones ni para conversacion multi-turno; requiere prompts de completado y, para uso instructivo, un ajuste posterior.
- Perdida de calidad por cuantizacion: la perplejidad empeora un 32,02% frente a bf16 y el QA exact match cae 2,87 puntos; el QA word F1 cae 3,09 puntos. La precision en noticias no muestra degradacion significativa.
- Conversion no oficial: el autor declara explicitamente que no cuenta con aprobacion, pruebas, certificacion ni respaldo de TUBITAK ni de TUBITAK BILGEM.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; al ser un modelo base preentrenado, no hay garantia de factualidad.
- Cobertura idiomatica limitada a turco e ingles; no se documenta soporte para castellano ni otros idiomas.
- Longitud de contexto: no disponible; la evaluacion trunca entradas a 512 tokens, lo que no implica que ese sea el limite del modelo.
- Licencia `bilge-community-1.0`: es una licencia "other" con terminos propios; las restricciones para uso comercial deben consultarse en el fichero `LICENSE` del repositorio, que no se incluye en la informacion proporcionada.
- Dependencia de hardware Apple: el formato MLX solo se ejecuta de forma nativa en Apple Silicon; para GPU NVIDIA o CPU conviene usar el modelo base en PyTorch.
- Rendimiento medido en un Mac con carga concurrente: las cifras de velocidad tienen alta variabilidad (rango 9,9-49,4 tokens/s) y no son representativas de un equipo dedicado.
- Las metricas del benchmark son del propio autor y usan prompts y muestras distintos a los de la evaluacion del editor original; el solapamiento con datos de entrenamiento es desconocido.
- El recuento de parametros de 9B proviene del nombre del modelo y no esta verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mesutfelat/mesutfelat-Bilge-9B-base-MLX-4bit
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Benchmark completo: https://huggingface.co/datasets/mesutfelat/mesutfelat-Bilge-9B-MLX-Benchmark
- Licencia Bilge: https://bilge.gov.tr/license
