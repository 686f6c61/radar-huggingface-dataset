# MeganEFlynn/HSpec-Qwen27B-4m3a-epoch1

## Resumen

HSpec-Qwen27B-4m3a-epoch1 es un modelo borrador (drafter) de decodificacion especulativa para el modelo base Qwen/Qwen3.8-27B, desarrollado por MeganEFlynn. No es un modelo de lenguaje autonomo: su funcion es proponer tokens candidatos que el verificador Qwen3.8-27B valida en paralelo, acelerando la generacion sin alterar la distribucion de salida del modelo grande. Emplea una arquitectura hibrida Mamba + atencion (`mamba_attn_hybrid`) y se distribuye a traves de la libreria `speculators`.

El checkpoint corresponde al entrenamiento final (2 epocas, paso global 168.375) con unas metricas de validacion de loss 0,464, tasa de aceptacion 0,634 y longitud media aceptada (EAL) de 4,20. Con 3.522.087.233 parametros reales en safetensors y un repositorio de 28,2 GB, esta pensado para servirse con una horquilla de 8 tokens de borrador (`--spec-tokens 8`) sobre vLLM.

Su relevancia practica es que reduce la latencia de inferencia del verificador sin necesidad de un servidor de extraccion ni de conectores KV externos: el drafter lee la cache KV del verificador en proceso. Requiere, eso si, un fork especifico de vLLM y de `speculators`, ya que vLLM estandar no incluye el metodo `mamba_attn_hybrid` ni la ruta de configuracion de RoPE parcial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba + atencion (`mamba_attn_hybrid`), drafter de decodificacion especulativa |
| Parametros totales | 3.522.087.233 (segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 8196 tokens en el ejemplo de servicio (`--max-model-len 8196`); depende del verificador |
| Tipos de cuantizacion | no disponible (checkpoint en safetensors sin variantes GGUF/AWQ publicadas) |
| Idiomas soportados | no disponible (heredados del verificador Qwen/Qwen3.8-27B) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), con `config.json`/`config.py` y estado de scheduler/entrenamiento |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificacion especulativa con arquitectura hibrida que combina capas Mamba con atencion. Segun la model card, el checkpoint es el resultado de 2 epocas de entrenamiento (paso global 168.375) de la receta H-Spec `mamba_attn_hybrid` sobre Qwen/Qwen3.8-27B. La validacion final reporta loss 0,464, tasa de aceptacion 0,634 y EAL 4,20, con aceptacion por posicion de 0,838 / 0,749 / 0,681 / 0,627 / 0,582 / 0,543 / 0,509. Al final de la epoca 0 los valores eran 0,489 / 0,611 / 4,03, de modo que la epoca 1 mejoro todas las metricas.

Una innovacion tecnica destacable es que el drafter lee la cache KV del verificador en proceso mediante `mamba_attn_hybrid`, sin necesidad de servidor de extraccion, conector KV ni `kv-transfer-config` en inferencia. El conector `KVCacheHiddenStatesConnector` del fork de vLLM se reserva solo para la extraccion de estados ocultos durante el entrenamiento. El RoPE del drafter se reconstruye desde `config.json` (`rope_parameters`: theta 1e7, `partial_rotary_factor` 0.25, `head_dim` 256), lo que implica una ruta de configuracion de RoPE parcial no presente en vLLM estandar. La receta de entrenamiento incluye una inicializacion del verificador en `q_proj` (commit `b45b99d`). No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa sobre Qwen/Qwen3.8-27B (no genera texto de forma autonoma).
- Borrador a profundidad 8 (`--spec-tokens 8`); la validacion mide aceptacion hasta la posicion 7, con decaimiento suficientemente plano como para que merezca la pena.
- Lectura en proceso de la cache KV del verificador, sin infraestructura externa de transferencia KV.
- Integracion con vLLM mediante el fork `MeganEFlynn/vllm` (rama `hspec_qwen_27B`, commit `18104949`).
- Evaluacion y orquestacion mediante `vllm-project/speculators` (rama `hspec_qwen_27B`, commit `577a974`), con scripts de lanzamiento y de evaluacion de throughput.
- Capacidades multilingues, de codigo, matematicas, vision o tool calling: no disponibles como capacidades propias; dependen integramente del verificador Qwen3.8-27B.

## Casos de uso

- Aceleracion de inferencia en produccion sobre Qwen3.8-27B: desplegando el drafter junto al verificador en vLLM con `--spec-method mamba_attn_hybrid` y `--spec-tokens 8`, se reducen los pasos de decodificacion secuencial manteniendo la distribucion de salida del modelo grande.
- Generacion de codigo de baja latencia: la model card documenta evaluacion de throughput sobre HumanEval (`scripts/evaluate/evaluate.py throughput --subsets HumanEval`), escenario adecuado por la estructura repetitiva del codigo que favorece la aceptacion del borrador.
- Servicio de chat interactivo: con contexto de hasta 8196 tokens y tasa de aceptacion de 0,634, resulta adecuado para reducir el tiempo hasta el primer token efectivo en conversaciones multi-turno.
- Despliegue en pipelines de evaluacion comparativa: el launcher de `speculators` registra la procedencia y cablea los argumentos, lo que facilita reproducir experimentos de throughput entre configuraciones de profundidad de borrador.
- Investigacion en decodificacion especulativa: sirve como referencia reproducible de un drafter hibrido Mamba + atencion con metricas de aceptacion por posicion publicadas.
- Optimizacion de coste en clusters GPU: al aumentar los tokens aceptados por paso del verificador, se reduce el numero de pasos de decodificacion y, por tanto, el coste por token generado en cargas de trabajo de alto volumen.

## Benchmarks y rendimiento

| Metrica | Epoca 0 (fin) | Epoca 1 (final) |
|---|---|---|
| Loss de validacion | 0,489 | 0,464 |
| Tasa de aceptacion | 0,611 | 0,634 |
| EAL (longitud media aceptada) | 4,03 | 4,20 |
| Aceptacion posicion 0 | 0,822 | 0,838 |
| Aceptacion posicion 1 | 0,728 | 0,749 |
| Aceptacion posicion 2 | 0,659 | 0,681 |
| Aceptacion posicion 3 | 0,604 | 0,627 |
| Aceptacion posicion 4 | 0,559 | 0,582 |
| Aceptacion posicion 5 | 0,520 | 0,543 |
| Aceptacion posicion 6 | 0,486 | 0,509 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible; la model card solo menciona evaluaciones de throughput sobre HumanEval sin cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 28,2 GB, lo que sugiere pesos en precision alta; el estado del optimizador se excluyo por tamano.
- El drafter se sirve junto al verificador Qwen3.8-27B, por lo que la VRAM total debe cubrir ambos modelos mas la cache KV del verificador.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del verificador y del drafter, se requiere hardware de clase datacenter; no se confirma compatibilidad con GPU de consumo.
- Opciones de despliegue: vLLM mediante el fork `MeganEFlynn/vllm` (rama `hspec_qwen_27B`, commit `18104949`) y la libreria `speculators` (rama `hspec_qwen_27B`, commit `577a974`). Backend de atencion `FLASHINFER`. vLLM estandar no es compatible.
- Latencia y throughput estimados: no disponibles como cifras absolutas; las metricas de aceptacion (0,634 y EAL 4,20) son los unicos indicadores publicados.
- Nota operativa: si el sistema de ficheros del host esta lleno, se puede apuntar la cache de Hugging Face a los pesos existentes con `export HF_HOME=<dir que contenga Qwen/Qwen3.8-27B>`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metodo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HSpec-Qwen27B-4m3a-epoch1 | 3.522.087.233 | hasta 8196 en el ejemplo de servicio | `mamba_attn_hybrid`, profundidad 8 | apache-2.0 | Hugging Face, requiere fork de vLLM |
| MeganEFlynn/HSpec-Qwen27B | no disponible | no disponible | H-Spec, profundidad 5 en evaluacion | no disponible | Hugging Face |
| vLLM estandar (drafter nativo) | no aplica | no aplica | metodos de spec decoding incluidos en upstream | Apache-2.0 | vLLM upstream |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el verificador Qwen/Qwen3.8-27B no produce salida utilizable.
- Requiere forks especificos de vLLM y de `speculators` en commits concretos; vLLM estandar no incluye el metodo `mamba_attn_hybrid` ni la ruta de RoPE parcial.
- La tasa de aceptacion decae con la posicion (de 0,838 en la posicion 0 a 0,509 en la posicion 6), por lo que el beneficio real depende de la carga y de la profundidad configurada.
- Riesgo de alucinacion y sesgos: no aplicables de forma directa al drafter, pero heredados del verificador; el drafter no corrige sesgos del modelo grande.
- Idiomas soportados no documentados; dependen del verificador.
- No se publican cifras de benchmarks de calidad ni de latencia absoluta, lo que limita la evaluacion previa al despliegue.
- Aunque la licencia es apache-2.0, conviene verificar las condiciones del modelo base Qwen/Qwen3.8-27B para uso comercial combinado.
- El checkpoint excluye el estado del optimizador, por lo que no es directamente reanudable para entrenamiento sin reconstruirlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MeganEFlynn/HSpec-Qwen27B-4m3a-epoch1
- Repositorio de arquitectura y receta: https://huggingface.co/MeganEFlynn/HSpec-Qwen27B-4m3a
- Modelo previo de referencia: https://huggingface.co/MeganEFlynn/HSpec-Qwen27B
- Fork de vLLM: https://github.com/MeganEFlynn/vllm (rama `hspec_qwen_27B`, commit `18104949`)
- Libreria speculators: https://github.com/vllm-project/speculators (rama `hspec_qwen_27B`, commit `577a974`)
- Receta de entrenamiento: `weifanjiang/speculators-qwen3.8-hspec` (commit `b45b99d`)
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
