# Maxkuo/Qwen3-ASR-1.7B-zh-TW-eagle3

## Resumen

Qwen3-ASR-1.7B-zh-TW-eagle3 es un modelo borrador (draft model) basado en EAGLE-3 que acelera la decodificacion del modelo de reconocimiento automatico del habla Maxkuo/Qwen3-ASR-1.7B-zh-TW mediante decodificacion especulativa. Lo desarrolla el usuario Maxkuo y se publica bajo licencia CC BY-SA 4.0. No es un modelo de ASR autonomo: propone tokens candidatos que el modelo Qwen3-ASR de 1.7B verifica en una sola pasada, de modo que cada token final lo sigue decidiendo el modelo grande.

El borrador tiene 71,31 millones de parametros en float16 y lee los estados ocultos de las capas 2, 14 y 25 del modelo Qwen3-ASR-1.7B-zh-TW. Su principal innovacion respecto al EAGLE-3 original es normalizar por RMS (en float32, sin pesos aprendidos) cada una de esas tres capas antes de concatenarlas, porque las capas profundas del modelo de 1.7B contienen valores mucho mayores que las del modelo de 0.6B. Es relevante ahora porque permite reducir la latencia de transcripcion de audio en chino e ingles sin alterar sustancialmente la salida del modelo verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador EAGLE-3: una capa decoder con self-attention causal sobre estados ocultos concatenados de las capas 2, 14 y 25 del modelo base |
| Parametros totales | 71,31 M (float16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la atencion cubre toda la secuencia, incluidas las posiciones de audio) |
| Tipos de cuantizacion | no disponible (pesos en float16; existe checkpoint vLLM con pesos renombrados) |
| Idiomas soportados | zh, en |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (model.safetensors de 142.885.952 bytes; version vLLM de 277.116.560 bytes) |

## Arquitectura y entrenamiento

El modelo sigue la estructura EAGLE-3: los estados ocultos de Qwen tras las capas 2, 14 y 25 en una posicion se concatenan y se proyectan de vuelta al ancho del modelo; una capa decoder con self-attention causal lee, en cada posicion, el embedding del token siguiente junto con ese estado, manteniendo su propia cache de clave/valor. Cada conjetura se puntua con los embeddings de tokens propios de Qwen, limitados a los 32.768 tokens que Qwen escribe con mas frecuencia (la verificacion usa el vocabulario completo). La unica modificacion respecto al EAGLE-3 original es la normalizacion RMS en float32 de cada una de las tres capas antes de concatenarlas; sin ella, el entrenamiento era lento (2,91 tokens por ronda frente a 3,25 con normalizacion tras la primera epoca en segmentos de validacion).

El entrenamiento utilizo transcripciones propias de Qwen sobre 98.245 segmentos (122,6 horas de audio), con AdamW a 3e-4, 10 epocas, inicializacion aleatoria y una RTX 4090. Se desenrollan 5 pasos con pesos 0,9^(j-1), usando la posicion t+j en el paso j; las conjeturas forman una cadena unica sin arbol de borrador. La diferencia en los cuatro conjuntos de prueba frente a la variante sin normalizar es de 0,10 a 0,23 tras las 10 epocas.

## Capacidades

- Generacion de conjeturas de tokens para decodificacion especulativa de ASR en chino e ingles.
- Verificacion garantizada por el modelo Qwen3-ASR-1.7B-zh-TW: cada token final lo decide el modelo grande.
- Compatibilidad con el script example.py, que transcribe un archivo con y sin el borrador y compara tiempo, tokens por ronda y texto.
- Integracion con vLLM como borrador EAGLE-3 (clase LlamaForCausalLMEagle3) mediante speculative-config.
- Funciona con audio de mas de 30 segundos, que se corta previamente en fragmentos de habla.
- No soporta tool calling, agentes ni vision: es exclusivamente un borrador de decodificacion.

## Casos de uso

- Transcripcion de audio en produccion con baja latencia: desplegar Qwen3-ASR-1.7B-zh-TW con este borrador en vLLM usando 5 tokens especulativos reduce el tiempo de decodificacion manteniendo la calidad del modelo verificado.
- Procesamiento por lotes de grabaciones largas: el script example.py trocea audios de mas de 30 segundos en fragmentos de habla y compara el tiempo con y sin borrador, util para estimar el ahorro antes de integrar en un pipeline.
- Servicio de subtitulado en chino e ingles: la decodificacion especulativa acelera la generacion de transcripciones en tiempo casi real en GPU de consumo.
- Evaluacion de tecnicas de decodificacion especulativa: sirve como linea base EAGLE-3 de 1.7B para comparar con el borrador EchoDraft (sin self-attention ni cache creciente) en experimentos de investigacion.
- Integracion en infraestructura vLLM existente: el checkpoint de la carpeta vllm/ se carga directamente con speculative-config, sin cambios en el codigo del servidor.
- Analisis de calidad de transcripcion: en float32 las salidas con y sin borrador son identicas, lo que permite usarlo en entornos donde se exige reproducibilidad exacta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas internas de entrenamiento: 2,91 tokens por ronda sin normalizacion frente a 3,25 con normalizacion tras la primera epoca (5 conjeturas), y una diferencia de 0,10 a 0,23 en cuatro conjuntos de prueba tras 10 epocas.

## Requisitos de hardware

- VRAM estimada para inferencia: el borrador ocupa 71,31 M de parametros en float16 (unos 0,14 GB de pesos); la VRAM total depende del modelo Qwen3-ASR-1.7B-zh-TW que se verifica.
- GPU recomendadas: el entrenamiento se realizo en una RTX 4090; la inferencia con vLLM requiere GPU compatible con vLLM 0.35.0rc1.dev208 (nightly 9bf3920).
- Cabe en GPU de consumo: si, el borrador es muy pequeno; el limite lo marca el modelo base de 1.7B.
- Opciones de despliegue: vLLM con speculative-config (metodo eagle3, 5 tokens especulativos) o el script example.py del repositorio; no es un assistant_model directo para transformers ni vLLM.
- Latencia y throughput: no disponible; la model card indica que example.py imprime el tiempo y los tokens por ronda, pero no publica cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B-zh-TW-eagle3 | 71,31 M | no disponible | 3,25 tokens por ronda tras 1 epoca (5 conjeturas) | cc-by-sa-4.0 | Hugging Face (56 descargas) |
| Qwen3-ASR-1.7B-zh-TW-draft (EchoDraft) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Qwen3-ASR-0.6B-zh-TW-eagle3 | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- No es un modelo de reconocimiento del habla: no transcribe por si solo y solo funciona con Qwen3-ASR-1.7B-zh-TW.
- No es un assistant_model directo para transformers ni vLLM; requiere el flujo especifico del repositorio o la carpeta vllm/.
- En bfloat16 sobre GPU, algunos fragmentos pueden diferir ligeramente de la decodificacion sin borrador (redondeo al verificar varios tokens a la vez); en float32 las salidas son identicas.
- El borrador EAGLE-3 de vLLM no ve el audio: recibe el embedding del token de audio en cada posicion, mientras que este modelo se entreno con los embeddings de entrada de Qwen.
- Solo soporta chino e ingles; no hay datos de otros idiomas.
- Licencia CC BY-SA 4.0 con obligaciones de atribucion y compartir igual; revisar compatibilidad para uso comercial.
- Solo se han reportado metricas internas de entrenamiento, sin benchmarks publicos de WER ni de velocidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-eagle3
- Modelo base: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW
- Borrador EchoDraft: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-draft
- Informe tecnico EchoDraft: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-draft/blob/main/EchoDraft-report.pdf
- Borrador EAGLE-3 para el modelo de 0.6B: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-eagle3
- Paper EAGLE-3: https://arxiv.org/abs/2503.01840
- Repositorio qwen3-asr-draft: https://github.com/maxkuo-gc/qwen3-asr-draft
