# AdaptiveChunking/beetle-hnet125m-monolingual-fineweb-2b-tur-b-s2

## Resumen

`beetle-hnet125m-monolingual-fineweb-2b-tur-b-s2` es un modelo de lenguaje de 124,98 millones de parametros desarrollado por AdaptiveChunking dentro del proyecto beetle-hnet. Se trata de un experimento de investigacion centrado en tokenizacion a nivel de byte con chunking dinamico, construido sobre la arquitectura H-Net y entrenado con un objetivo de paridad sobre el corpus FineWeb de 2.000 millones de tokens. El sufijo del identificador indica que corresponde a la variante monolingue turca (`tur`), con planificacion de fase B, decodificacion por media movil exponencial (`ema`) y semilla 2.

El modelo no es un asistente conversacional ni un modelo de proposito general: es un artefacto de investigacion cuya relevancia reside en la metodologia. El repositorio publica ramas por paso de entrenamiento (`step-N`) con el estado completo y reanudable del entrenador, lo que permite reproducir y analizar la dinamica de entrenamiento. Su licencia Apache 2.0 y el formato safetensors lo hacen inspeccionable, pero no existe informacion sobre capacidades conversacionales, tool calling o evaluaciones de calidad.

El contexto de uso es, por tanto, la investigacion en tokenizacion sin vocabulario fijo y en arquitecturas hibridas de chunking, no el despliegue en produccion de aplicaciones de usuario final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | H-Net (hnet) con chunking dinamico y tokenizacion byte-level |
| Parametros totales | 124.979.328 (124,98 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el entrenamiento usa secuencias de 2048 bytes |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican versiones GGUF) |
| Idiomas soportados | El run declara 12 idiomas: en, de, vi, tr, fi, ru, el, hi, ta, th, zh, my; el identificador apunta a la variante turca (`tur`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con pesos atados almacenados una sola vez segun `config.json["tied_weights"]`); estado del entrenador en checkpoint.pt |

## Arquitectura y entrenamiento

El modelo pertenece a la familia H-Net, una arquitectura que combina representaciones a nivel de byte con un mecanismo de chunking dinamico: en lugar de depender de un vocabulario fijo de subpalabras, agrupa bytes en unidades de longitud variable mediante un modulo de segmentacion aprendido. El objetivo de entrenamiento declarado es `parity`, con planificacion de fase `B` y decodificacion de chunks mediante media movil exponencial (`ema`). Los pesos estan atados (tied weights), de modo que `model.safetensors` omite los tensores duplicados y `config.json["tied_weights"]` mapea los nombres eliminados a los almacenados.

El entrenamiento se ejecuto durante 19.481 pasos con un tamano de lote de 32 y secuencias de 2.048 bytes, sobre el corpus FineWeb de 2.000 millones de tokens. El repositorio conserva ramas `step-N` en una planificacion log2 consciente de fases (0, 1, 2, 4, 6, 8, 16, ... hasta 2^k desde el inicio de cada fase del objetivo, mas el paso final), cada una con `model.safetensors`, `config.json`, `training_config.yaml` y el estado completo del entrenador en `training_state/checkpoint.pt`. La rama `main` contiene los pesos y la configuracion del ultimo paso, ademas de `log.jsonl`, `final.json` y las sondas de frontera FLORES+ en `probe/` una vez finalizado el run.

## Capacidades

- Generacion de texto a nivel de byte: el modelo opera sobre bytes sin tokenizador externo, lo que elimina el vocabulario fijo y las limitaciones de cobertura de caracteres.
- Procesamiento multilingue potencial: el run declara 12 idiomas de entrenamiento (ingles, aleman, vietnamita, turco, finlandes, ruso, griego, hindi, tamil, tailandes, chino y birmano), aunque no se publican evaluaciones por idioma.
- Segmentacion dinamica de chunks: la arquitectura H-Net aprende a agrupar bytes en unidades de longitud variable, una capacidad relevante para investigacion en tokenizacion.
- Reproducibilidad del entrenamiento: las ramas `step-N` permiten reanudar el entrenamiento desde cualquier checkpoint conservado.
- Sondas de frontera: la rama `main` incluye sondas FLORES+ (`probe/`) para analizar el comportamiento en fronteras de secuencia.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento extendido, vision, audio ni capacidades conversacionales.

## Casos de uso

- Investigacion en tokenizacion sin vocabulario: el modelo sirve como banco de pruebas para comparar chunking dinamico frente a BPE o SentencePiece en tareas controladas, gracias a que los pesos y la configuracion de cada paso estan publicados.
- Analisis de dinamica de entrenamiento: las ramas `step-N` con `training_state/checkpoint.pt` permiten estudiar la evolucion de las representaciones por fase del objetivo y reproducir exactamente el run con semilla 2.
- Experimentos de adaptacion multilingue: con 12 idiomas en el corpus de entrenamiento y una representacion byte-level, es adecuado para probar tecnicas de transferencia entre idiomas sin reentrenar el tokenizador.
- Evaluacion de sondas de frontera: las sondas FLORES+ en `probe/` permiten medir el comportamiento del modelo en los limites de chunk y de secuencia, util para validar el mecanismo de dechunking `ema`.
- Prototipado de modelos compactos en entornos con restricciones: con 124,98 M de parametros, cabe en una unica GPU de consumo para inferencia en precision completa o media, lo que facilita ciclos rapidos de experimentacion.
- Base para estudios de destilacion o escalado: el checkpoint final puede servir como punto de partida para comparar variantes de tamano o de planificacion de fases dentro de la misma familia beetle-hnet.
- Referencia metodologica en articulos tecnicos: el repositorio documenta configuracion, pasos, tamano de lote y planificacion, lo que lo convierte en una fuente citable para replicar resultados de chunking dinamico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio menciona sondas FLORES+ en `probe/` para la rama `main`, pero no se proporcionan cifras de MMLU, HumanEval, GSM8K ni de perplejidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 124,98 M de parametros, aproximadamente 0,5 GB en FP32 y 0,25 GB en FP16/BF16, mas el estado de activaciones y el coste del mecanismo de chunking dinamico, que no se detalla.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para inferencia; para entrenamiento o reanudacion desde checkpoint se recomienda una GPU con 16 GB o mas (RTX 4090, A100, H100), dado que el estado del entrenador incluye optimizador y el repo completo ocupa 21,0 GB.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores; incluso en GPUs integradas con suficiente memoria compartida para inferencia en precision reducida.
- Opciones de despliegue: al estar en formato safetensors y libreria PyTorch, la via natural es cargar el modelo con `transformers` o con codigo propio del proyecto beetle-hnet; no se publican versiones GGUF, por lo que llama.cpp y Ollama no estan soportados de forma directa sin conversion. vLLM y TGI no estan documentados para esta arquitectura.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beetle-hnet125m-monolingual-fineweb-2b-tur-b-s2 | 124,98 M | no disponible (entrenado con 2048 bytes) | H-Net byte-level con chunking dinamico | Apache 2.0 | Hugging Face (AdaptiveChunking) |
| GPT-2 small | 124 M | 1.024 tokens | Transformer decoder con BPE | MIT | Hugging Face (openai-community) |
| Pythia-160M | 162 M | 2.048 tokens | Transformer decoder con tokenizador GPT-NeoX | Apache 2.0 | Hugging Face (EleutherAI) |
| SmolLM-135M | 135 M | 2.048 tokens | Transformer decoder con tokenizador propio | Apache 2.0 | Hugging Face (HuggingFaceTB) |

La comparativa es estructural: los tres modelos de referencia son transformers decoder con tokenizador subword y evaluaciones publicadas, mientras que beetle-hnet125m es un experimento de tokenizacion byte-level con chunking dinamico sin benchmarks publicados. No se dispone de datos de rendimiento que permitan comparar calidad de forma cuantitativa.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia de calidad en tareas estandar, por lo que no debe asumirse un rendimiento equiparable a modelos de tamano similar con evaluaciones.
- Modelo de investigacion, no de produccion: el pipeline no esta definido en el Hub y no se documentan interfaces de chat, plantillas de prompt ni soporte de tool calling.
- Cobertura idiomatica incierta: aunque el run declara 12 idiomas, el identificador apunta a una variante turca y no se publican evaluaciones por idioma; el comportamiento en castellano no esta verificado.
- Riesgo de alucinacion: inherente a un modelo de 125 M de parametros entrenado con 2.000 millones de tokens, sin datos de RLHF ni DPO que indiquen alineacion.
- Sesgos: el corpus FineWeb refleja los sesgos de la web; no se documentan medidas de mitigacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion, pero el modelo no incluye garantias ni evaluaciones de seguridad.
- Coste de almacenamiento: el repositorio ocupa 21,0 GB por las ramas `step-N` y los estados del entrenador, lo que puede ser inviable en entornos con cuota de disco limitada.
- Complejidad de carga: los pesos atados requieren aplicar `config.json["tied_weights"]` al cargar; ignorarlo produce tensores faltantes.
- Sin soporte documentado en ecosistemas de inferencia optimizada (vLLM, TGI, llama.cpp), lo que limita el despliegue a codigo PyTorch propio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdaptiveChunking/beetle-hnet125m-monolingual-fineweb-2b-tur-b-s2
- Repositorio beetle-hnet: https://github.com/suchirsalhan/beetle-hnet
