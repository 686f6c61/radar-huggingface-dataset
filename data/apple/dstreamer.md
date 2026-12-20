# apple/dStreamer

## Resumen

DStreamer es un metodo de decodificacion especulativa (speculative decoding) basado en difusion, desarrollado por Apple, que se distribuye como un adaptador entrenado sobre el modelo objetivo Qwen/Qwen3-4B. A diferencia de los drafters clasicos, el drafter de DStreamer lee la cache KV del modelo objetivo y propone una ventana completa de tokens en una sola pasada, por lo que no necesita cache KV propia. La decodificacion es sin perdida (lossless): la salida es identica a la que produciria el modelo objetivo por si mismo.

El adaptador se entrena con inicializacion por difusion, destilacion por consistencia y aprendizaje por refuerzo alineado con la aceptacion. Apple reporta hasta 3,8x de throughput agregado frente a decodificacion autorregresiva en vLLM con batching continuo sobre GSM8K, y entre 1,93x y 2,15x de aceleracion en entrenamiento RLVR online con DStreamer++ sobre Qwen3-4B, 8B y 14B.

El modelo es relevante ahora porque ofrece una via practica para acelerar tanto el serving de alto rendimiento como el entrenamiento con RLVR sin degradar la calidad de la politica, y porque el paper ha sido aceptado en ICLR 2027. El repositorio de Hugging Face pesa 0,7 GB e incluye dos checkpoints: uno para vLLM y PyTorch y otro para MLX en Apple silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador drafter sobre transformer (modelo objetivo Qwen/Qwen3-4B); checkpoint k4: adaptador de 8 capas con ventana de 4 tokens; checkpoint gru-k16: adaptador de 4 capas con cabeza GRU de draft y ventana de 16 tokens |
| Parametros totales | No disponible (solo se publica el tamano del repo, 0,7 GB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo objetivo Qwen/Qwen3-4B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | apple-amlr (Apple Machine Learning Research Model License); el codigo del repositorio GitHub usa Apple Sample Code License |
| Formato de pesos | adapter.pt, head.pt y config.json (PyTorch); integracion con MLX y vLLM |

## Arquitectura y entrenamiento

DStreamer es un drafter de decodificacion especulativa basado en difusion que se acopla al modelo objetivo Qwen/Qwen3-4B en formato de chat no-thinking. El drafter es un adaptador pequeno que lee la cache KV del modelo objetivo y redacta una ventana completa de tokens en una sola pasada, eliminando la necesidad de mantener una cache KV de draft. El checkpoint qwen3-4b-k4 usa un adaptador de 8 capas con ventana de 4 tokens, orientado a serving en vLLM, decodificacion en PyTorch y RLVR (modos frozen y online). El checkpoint qwen3-4b-gru-k16 usa un adaptador de 4 capas con cabeza GRU de draft y ventana de 16 tokens, orientado a MLX en Apple silicon.

El entrenamiento combina tres etapas: inicializacion por difusion, destilacion por consistencia y aprendizaje por refuerzo alineado con la aceptacion (acceptance-aligned RL). En el modo DStreamer++ para RLVR online, el drafter se actualiza sobre los mismos rollouts mientras la politica cambia, manteniendo rollouts exactos de la politica actual y una aceleracion de extremo a extremo de 1,93x a 2,15x sin degradar la calidad final de la politica. La decodificacion resultante es sin perdida respecto al modelo objetivo.

## Capacidades

- Generacion de texto autoregresiva acelerada mediante decodificacion especulativa sin perdida sobre Qwen/Qwen3-4B.
- Serving de alto rendimiento con batching continuo en vLLM, con hasta 3,8x de throughput agregado frente a decodificacion autorregresiva.
- Entrenamiento RLVR online con DStreamer++, con aceleracion de 1,93x a 2,15x sobre Qwen3-4B, 8B y 14B.
- Ejecucion en Apple silicon mediante MLX (checkpoint gru-k16).
- Integracion con PyTorch para decodificacion y con vLLM para serving.
- Capacidades heredadas del modelo objetivo Qwen/Qwen3-4B (razonamiento, codigo, matematicas, multilingue), no documentadas de forma especifica en la model card.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Serving de LLM en produccion con vLLM: el adaptador qwen3-4b-k4 se integra en vLLM con batching continuo y cudagraphs, alcanzando hasta 3,8x de throughput agregado frente a decodificacion autorregresiva en GSM8K con concurrencias de 64 a 1024.
- Entrenamiento RLVR online: DStreamer++ actualiza el drafter sobre los mismos rollouts durante el entrenamiento, acelerando el bucle de RLVR entre 1,93x y 2,15x sin alterar la calidad de la politica final.
- Inferencia en Apple silicon: el checkpoint gru-k16 con cabeza GRU y ventana de 16 tokens se ejecuta con MLX en chips Apple (la demo se muestra en un Apple M3 Max), util para prototipado y despliegue local en Mac.
- Evaluacion de modelos de razonamiento: al ser decodificacion sin perdida, permite acelerar benchmarks como GSM8K sin cambiar las respuestas del modelo objetivo, lo que facilita comparaciones reproducibles.
- Pipeline de generacion de codigo o matematicas sobre Qwen3-4B: cualquier flujo que use Qwen3-4B en formato chat no-thinking puede beneficiarse del adaptador sin modificar la logica de la aplicacion.
- Investigacion en decodificacion especulativa: el codigo y los checkpoints permiten reproducir y extender el metodo (inicializacion por difusion, destilacion por consistencia, RL de aceptacion) sobre otros modelos objetivo de la familia Qwen3.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Throughput agregado (serving) | Hasta 3,8x frente a decodificacion autorregresiva | Qwen3-4B en vLLM con batching continuo, GSM8K, concurrencia 64-1024 |
| Aceleracion RLVR online | 1,93x-2,15x de extremo a extremo | DStreamer++ sobre Qwen3-4B, 8B y 14B, con calidad de politica preservada |
| Comparativa de serving | Traza la frontera exterior frente a EAGLE-3 y DFlash (tamanos de bloque 4 y 16) | Mismo escenario de vLLM sobre GSM8K |
| Cache KV de draft | Cero | El adaptador lee la cache KV del modelo objetivo |

No se han publicado en la informacion disponible resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) del modelo objetivo ni del adaptador; la decodificacion es sin perdida respecto a Qwen/Qwen3-4B.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo pesa 0,7 GB y el adaptador se suma a los requisitos de Qwen/Qwen3-4B.
- GPU recomendadas: no disponibles de forma explicita; el serving en vLLM se documenta con cudagraphs, lo que implica GPU NVIDIA compatibles con CUDA.
- Compatibilidad con GPU de consumo: no disponible; el checkpoint gru-k16 esta orientado a Apple silicon via MLX (demo en Apple M3 Max).
- Opciones de despliegue: vLLM (serving con batching continuo), PyTorch (decodificacion y RLVR) y MLX/MLX-LM en Apple silicon.
- Latencia y throughput estimados: hasta 3,8x de throughput agregado frente a autorregresivo en vLLM sobre GSM8K; 1,93x-2,15x en RLVR online.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DStreamer (apple/dStreamer) | Drafter de difusion para decodificacion especulativa sobre Qwen3-4B | No disponible (adaptador de 8 o 4 capas) | No disponible | Hasta 3,8x throughput vs autorregresivo; frontera exterior frente a EAGLE-3 y DFlash | apple-amlr | Hugging Face y GitHub |
| EAGLE-3 | Drafter de decodificacion especulativa | No disponible | No disponible | Referencia comparativa en el paper; por debajo de DStreamer en la frontera de serving | No disponible | No disponible |
| DFlash (bloques 4 y 16) | Drafter de decodificacion especulativa | No disponible | No disponible | Referencia comparativa en el paper; por debajo de DStreamer en la frontera de serving | No disponible | No disponible |

## Limitaciones y advertencias

- El adaptador esta entrenado especificamente para Qwen/Qwen3-4B en formato de chat no-thinking; no se documenta su uso con otros modelos objetivo ni con el modo thinking.
- La licencia apple-amlr (Apple Machine Learning Research Model License) impone restricciones que deben revisarse antes de cualquier uso comercial; el codigo usa la Apple Sample Code License.
- No se documentan sesgos conocidos ni tasas de alucinacion; al ser decodificacion sin perdida, las salidas coinciden con las de Qwen/Qwen3-4B, por lo que hereda sus limitaciones.
- No se proporcionan datos sobre idiomas soportados ni longitud de contexto; dependen del modelo objetivo.
- No hay informacion sobre cuantizacion ni sobre requisitos de VRAM, lo que dificulta planificar despliegues en hardware concreto.
- El checkpoint k4 (vLLM/PyTorch) y el gru-k16 (MLX) tienen ventanas y cabezas distintas; no son intercambiables entre entornos sin revisar la integracion.
- Los resultados de throughput se han medido en GSM8K con vLLM y batching continuo; el rendimiento en otras cargas o con otra concurrencia puede diferir.

## Enlaces

- Hugging Face: https://huggingface.co/apple/dStreamer
- Paper (arXiv): https://arxiv.org/abs/2612.04814
- Codigo (GitHub): https://github.com/apple-aiml-research/ml-dStreamer
- Blog interactivo: https://apple-aiml-research.github.io/ml-dStreamer/
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3-4B
