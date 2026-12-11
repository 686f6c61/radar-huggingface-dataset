# MeganEFlynn/HSpec-Qwen27B-4m3a

## Resumen

HSpec-Qwen27B-4m3a es un drafter de decodificacion especulativa (speculative decoding) disenado para acelerar la inferencia del modelo Qwen/Qwen3.8-27B. Lo desarrolla MeganEFlynn y se publica bajo licencia Apache 2.0. No es un modelo de lenguaje autonomo: es un componente auxiliar que propone tokens candidatos que el modelo objetivo (verificador) valida, reduciendo el coste por token generado en despliegues de vLLM.

Tecnicamente se trata de un drafter hibrido Mamba-atencion denominado "4M3A" con 1,92 mil millones de parametros. Combina tres subcapas de atencion que leen la cache KV compartida del modelo objetivo en las capas 35, 51 y 63 (con ventana deslizante de 2048 tokens), junto con estado Mamba inicializado a partir de los estados ocultos fusionados del ultimo token de las capas 3, 19, 35, 51 y 63. El bloque de borrador es de tamano 8 y el vocabulario de borrado de 64k.

El checkpoint subido corresponde a un snapshot intermedio de entrenamiento (fin de la epoca 0), no a un modelo final. Es relevante ahora porque la decodificacion especulativa se ha convertido en la palanca principal para reducir latencia en serving de LLM, y este drafter explota una arquitectura hibrida poco habitual para leer directamente la cache del verificador en proceso, sin servidor de extraccion separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter hibrido Mamba-atencion ("4M3A"): 3 subcapas de atencion + estado Mamba |
| Parametros totales | 1,92 mil millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana deslizante de 2048 tokens en las subcapas de atencion; `--max-model-len` sugerido de 8196 en serving |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base (verificador) | Qwen/Qwen3.8-27B |
| Profundidad de borrado (block size) | 8 |
| Cabezas Mamba | 80 cabezas x 64 dim de cabeza, d-state 4, n-groups 4 |
| Vocabulario de borrado | 64k |
| Max-anchors | 512 |
| Markov-rank | 256 |
| Libreria | speculators |
| Tamano del repo | 42,3 GB |

## Arquitectura y entrenamiento

El drafter emplea una arquitectura hibrida Mamba-atencion. Las tres subcapas de atencion leen la cache KV compartida del verificador en las capas 35, 51 y 63 con una ventana deslizante de 2048 tokens, mientras que el estado Mamba se inicializa a partir de los estados ocultos fusionados del ultimo token de las capas 3, 19, 35, 51 y 63. El borrador opera con block size 8, 80 cabezas Mamba de 64 dimensiones, d-state 4, n-groups 4, vocabulario de borrado de 64k, max-anchors 512 y markov-rank 256. Se entreno desde inicializacion aleatoria, aunque copiando las proyecciones q/k/v/o del verificador.

El entrenamiento uso el dataset completo OpenPerfectBlend (regenerado con Qwen3.8-27B, aproximadamente 1,74 millones de muestras), durante 2 epocas con learning rate 6e-4 y schedule coseno, con una combinacion de perdidas `{"ce": 0.1, "tv": 0.9}`. Se ejecuto en 7 GPU H100 con extraccion de estados ocultos en linea. El codigo de entrenamiento procede de weifanjiang/speculators-qwen3.8-hspec (commit b45b99d, que incluye el arreglo de RoPE parcial y la inicializacion de q_proj desde la mitad gated query del objetivo) sobre la rama vllm-project/speculators:hspec_qwen_27B (commit 577a974). El serving y la extraccion de estados ocultos usan el fork de vLLM MeganEFlynn/vllm:hspec_qwen_27B (commit 18104949), que incorpora el `KVCacheHiddenStatesConnector`.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa sobre Qwen/Qwen3.8-27B.
- Lectura directa de la cache KV del verificador en proceso mediante el metodo `mamba_attn_hybrid`, sin servidor de extraccion ni conector KV en tiempo de inferencia.
- Profundidad de borrado configurable (`--spec-tokens`), con profundidad de serving prevista de 8.
- Inicializacion de estado Mamba a partir de estados ocultos multi-capa del verificador.
- Integracion con vLLM (fork especifico) y con el launcher de la libreria speculators.
- No es un modelo de proposito general: no genera texto autonomo, no hace tool calling, no soporta agentes ni capacidades multilingues por si mismo.

## Casos de uso

- Aceleracion de serving de Qwen3.8-27B en produccion: desplegar el drafter junto al verificador en vLLM para reducir la latencia por token generado, aprovechando la alta tasa de aceptacion en las primeras posiciones (0,822 en la posicion 0).
- Despliegue de chatbots de baja latencia: al disminuir el coste por token, mejora el tiempo hasta el primer token util en conversaciones multi-turno servidas con Qwen3.8-27B.
- Generacion de codigo interactiva: en asistentes de autocompletado o edicion de codigo donde la latencia percibida es critica, el drafter acelera la generacion manteniendo la calidad del verificador.
- Investigacion en decodificacion especulativa: sirve como referencia reproducible de un drafter hibrido Mamba-atencion que lee la cache KV del objetivo, util para estudiar tasas de aceptacion por posicion.
- Evaluacion de arquitecturas hibridas en serving: permite medir el rendimiento de un drafter de 1,92B frente a alternativas de tipo MLP o transformer pequeno sobre el mismo verificador.
- Pipelines de inferencia batch con requisitos de throughput: al reducir el numero de pasos de verificacion efectivos, mejora el throughput agregado en despliegues con H100.
- Banco de pruebas para integracion de vLLM con metodos de spec-decoding personalizados: valida el flujo del fork `hspec_qwen_27B` y del `KVCacheHiddenStatesConnector`.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la informacion disponible son las metricas de aceptacion del checkpoint `checkpoint-epoch0_end` (fin de la epoca 0):

| Metrica | Valor |
|---|---|
| Val loss | 0,489 |
| Accept rate (global) | 0,611 |
| EAL (expected accepted length) | 4,03 |
| Aceptacion posicion 0 | 0,822 |
| Aceptacion posicion 1 | 0,728 |
| Aceptacion posicion 2 | 0,659 |
| Aceptacion posicion 3 | 0,604 |
| Aceptacion posicion 4 | 0,559 |
| Aceptacion posicion 5 | 0,520 |
| Aceptacion posicion 6 | 0,486 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, lo cual es esperable al tratarse de un drafter y no de un modelo de lenguaje autonomo.

## Requisitos de hardware

- El drafter tiene 1,92B parametros; el repo ocupa 42,3 GB en total, aunque el peso efectivo del drafter es una fraccion de esa cifra (el repo incluye multiples snapshots de checkpoint cada 5 % de intervalo).
- Requiere ademas cargar el verificador Qwen/Qwen3.8-27B completo, que domina los requisitos de VRAM.
- GPU recomendadas: el entrenamiento se hizo en 7x H100; para serving se recomienda H100 o A100 por el coste del verificador de 27B.
- No cabe en GPU de consumo junto al verificador de 27B en configuracion completa; requeriria cuantizacion del verificador, no documentada para este drafter.
- Despliegue: obligatorio el fork de vLLM `MeganEFlynn/vllm:hspec_qwen_27B` (commit 18104949); vLLM estandar no incluye el metodo `mamba_attn_hybrid`. Tambien disponible el launcher `scripts/launch_vllm.py` de la libreria speculators.
- Backend de atencion: `FLASHINFER`.
- Latencia y throughput estimados: no disponibles como cifras absolutas; la ganancia depende de la tasa de aceptacion (0,611 global, EAL 4,03 en el checkpoint publicado).
- Nota operativa: si el sistema de ficheros home esta lleno, apuntar `HF_HOME` al directorio de cache con los pesos de Qwen3.8-27B ya descargados.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| HSpec-Qwen27B-4m3a | 1,92B | Drafter hibrido Mamba-atencion | ventana 2048 en atencion | Apache 2.0 | Checkpoint intermedio; requiere fork de vLLM |
| MeganEFlynn/HSpec-Qwen27B | no disponible | Drafter H-Spec (modelo de 50k, comparaciones a profundidad 5) | no disponible | no disponible | Version previa del mismo autor; referencia de comparacion en la model card |
| Drafter EAGLE / Medusa tipico | no disponible | Drafter MLP o transformer pequeno | no disponible | variable | Alternativas estandar de spec-decoding; no se aportan datos comparativos en la informacion disponible |

No se dispone de datos de rendimiento comparativos directos entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio de entrenamiento (fin de la epoca 0), no un modelo final; el autor indica que cada directorio `checkpoint-*` es un snapshot al 5 % de intervalo.
- No es un modelo autonomo: solo funciona como drafter de Qwen/Qwen3.8-27B y no genera respuestas por si mismo.
- Requiere un fork especifico de vLLM; no funciona con vLLM estandar, lo que limita su portabilidad y mantenimiento.
- Los datos de idiomas soportados no estan disponibles; al heredar el comportamiento del verificador, las capacidades linguisticas dependen de Qwen3.8-27B.
- La tasa de aceptacion decae con la posicion (de 0,822 a 0,486 en la posicion 6), por lo que la ganancia real de velocidad depende de la profundidad de borrado configurada.
- Riesgo de alucinacion: no aplica directamente al drafter, ya que el verificador valida cada token; el riesgo recae en el modelo objetivo.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia del fork de vLLM y del verificador Qwen3.8-27B anade condiciones propias de esos componentes.
- Repo de 42,3 GB con multiples snapshots; conviene seleccionar el checkpoint concreto para evitar descargas innecesarias.

## Enlaces

- Hugging Face: https://huggingface.co/MeganEFlynn/HSpec-Qwen27B-4m3a
- Modelo previo del autor: https://huggingface.co/MeganEFlynn/HSpec-Qwen27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repo de entrenamiento: https://github.com/weifanjiang/speculators-qwen3.8-hspec
- Rama de speculators: https://github.com/vllm-project/speculators/tree/hspec_qwen_27B
- Fork de vLLM para serving: https://github.com/MeganEFlynn/vllm/tree/hspec_qwen_27B
