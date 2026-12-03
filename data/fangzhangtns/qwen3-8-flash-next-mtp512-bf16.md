# FangZhangTNS/Qwen3.8-Flash-Next-MTP512-BF16

## Resumen

Qwen3.8-Flash-Next-MTP512-BF16 es un checkpoint independiente de pesos borrador (draft) para decodificacion especulativa multi-token prediction (MTP), extraido de forma nativa y sin perdida del modelo Qwen3.8-Flash-Next. Lo publica el usuario FangZhangTNS y no es un modelo completo, sino un subconjunto de 33 tensores (31 tensores `mtp.*` mas `embed_tokens` y `lm_head`) que se acopla a una troncal principal podada de Qwen3.8-Flash-Next para acelerar la inferencia sobre `vllm==0.34.0` sin modificar el codigo de vLLM.

El problema que resuelve es concreto: al podar los expertos de la troncal (por ejemplo variantes `k192` o `k128`), se pierde el modulo MTP nativo que vLLM usa para decodificacion especulativa. Este repositorio restaura ese modulo MTP con sus 512 expertos originales intactos, desacoplados del numero de expertos de la troncal, de modo que la aceleracion funciona con troncales heterogeneas y cuantizadas (W4A16_NVFP4 Marlin o W3A16 Humming).

Su relevancia es practica para despliegues locales: permite mantener la aceleracion MTP sobre modelos podados y cuantizados en GPUs de consumo, con verificacion en hardware real (RTX 5070 Ti de 16 GiB) y una auditoria de consistencia byte a byte frente a los pesos BF16 de origen. El checkpoint pesa 7,8 GB en repositorio (7,224 GiB de tensores netos) y esta bajo licencia Qwen Community 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modulo MTP (multi-token prediction) de un transformer MoE, extraido como draft para decodificacion especulativa |
| Parametros totales | 3.878.549.248 (dato real de safetensors) |
| Parametros activos | No disponible (el checkpoint contiene 512 expertos enrutados del modulo MTP; no se especifica el numero activo por token) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos en BF16 puro; compatible con troncales W4A16_NVFP4 (Marlin) y W3A16 (Humming) |
| Idiomas soportados | Multilingue (el autor indica que no esta vinculado a un idioma concreto) |
| Licencia | qwen-community-1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors (2 shards, 7,224 GiB netos; 7,246 GiB de directorio) |

## Arquitectura y entrenamiento

El checkpoint no es un modelo entrenado de cero, sino una extraccion de pesos del modulo MTP de Qwen3.8-Flash-Next. Contiene exactamente 33 tensores: los 31 tensores `mtp.*` del modulo de prediccion multi-token, mas `model.language_model.embed_tokens.weight` y `lm_head.weight`. Los tensores son byte a byte identicos a los del modelo BF16 de origen, segun la auditoria del autor, y los hashes SHA-256 de todos los shards se registran en `sha256_manifest.json`.

La innovacion tecnica esta en el mecanismo de compatibilidad sin parches. El `config.json` incluye un `quantization_config` con `exclude_modules: ["*"]`, lo que mantiene los 33 tensores en BF16 puro (backend `TRITON Unquantized MoE backend`) y, al mismo tiempo, evita el error estricto `pop_missing_shards()` que lanza `vllm==0.34.0` al cargar el shard de relleno de 12 filas de `GatedResidual` en la ruta no cuantizada. El modulo MTP conserva sus 512 expertos enrutados sin podar, independientemente del numero de expertos de la troncal. Se integra mediante `--speculative-config` con `method: mtp` y `num_speculative_tokens: 1`. No se documentan datos de entrenamiento, tokens vistos ni etapas de RLHF o DPO, dado que el checkpoint es una extraccion, no un entrenamiento.

## Capacidades

- Decodificacion especulativa MTP: actua como modelo borrador para predecir tokens adicionales y acelerar la generacion de la troncal.
- Acoplamiento a troncales podadas: funciona con troncales que han eliminado los tensores `mtp.*` pero conservan `text_config.mtp_num_hidden_layers=1`.
- Compatibilidad heterogenea: opera con troncales cuantizadas en W4A16_NVFP4 (Marlin) y W3A16 (Humming).
- Independencia de idioma: el autor lo declara apto para versiones podadas en chino, ingles y multilingues.
- Integracion sin parches: funciona sobre `vllm==0.34.0` sin modificar el codigo de vLLM.
- No es un modelo generativo autonomo: no realiza generacion de texto, razonamiento, codigo, vision ni tool calling por si mismo; su funcion es exclusivamente acelerar la inferencia de la troncal.

## Casos de uso

- Aceleracion de inferencia local sobre modelos podados: se carga junto a una troncal `k192` o `k128` cuantizada para recuperar la decodificacion especulativa MTP que se perdio al eliminar los tensores `mtp.*`, con ganancias medidas en hardware real.
- Despliegue en GPU de consumo: en una RTX 5070 Ti de 16 GiB con WSL2, el autor reporta 34,68 tok/s con troncal W4A16_NVFP4 Marlin y 84,73 tok/s con troncal W3A16 Humming, lo que lo hace viable para estaciones de trabajo modestas.
- Escritura creativa y role-play en chino: el autor lo orienta a creacion literaria local y role-playing, donde la latencia de generacion importa y el modelo borrador acelera la respuesta sin alterar la calidad de la troncal.
- Servicio de inferencia con vLLM: se integra en un servidor `vllm serve` mediante `--speculative-config`, util para entornos que ya usan vLLM y quieren anadir especulacion sin tocar el codigo.
- Investigacion en decodificacion especulativa: sirve como pieza controlada (512 expertos fijos, BF16 exacto) para estudiar el efecto del desacoplamiento entre expertos del borrador y de la troncal.
- Pruebas de compatibilidad de cuantizacion: permite validar combinaciones de troncal cuantizada con borrador BF16 en pipelines de evaluacion antes de pasar a produccion.
- Versionado multilingue: al no estar atado a un idioma, se reutiliza con futuras troncales podadas en chino, ingles y otros idiomas sin regenerar el borrador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor unicamente reporta mediciones de rendimiento de inferencia en hardware real:

| Escenario | Troncal | Backend MoE | Throughput |
|---|---|---|---|
| RTX 5070 Ti 16 GiB WSL2, 3 capas | W4A16_NVFP4 Marlin | marlin | 34,68 tok/s |
| RTX 5070 Ti 16 GiB WSL2, 3 capas | W3A16 Humming | Humming | 84,73 tok/s |

## Requisitos de hardware

- VRAM del borrador: los tensores netos ocupan 7,224 GiB en BF16; hay que sumar la VRAM de la troncal cuantizada. El conjunto debe caber en la GPU objetivo.
- Verificacion real: RTX 5070 Ti de 16 GiB bajo WSL2 con una troncal de 3 capas homogenea, tanto con W4A16_NVFP4 Marlin como con W3A16 Humming.
- GPU recomendadas: RTX 5070 Ti (verificada); por tamano del borrador, GPUs consumer de 16 GiB o mas son el objetivo; GPUs de datacenter (A100, H100) no se mencionan en la informacion disponible.
- Opciones de despliegue: `vllm==0.34.0` sin modificar, con `--speculative-config '{"method":"mtp","model":"...","num_speculative_tokens":1}'`. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: 34,68 tok/s (Marlin) y 84,73 tok/s (Humming) en la configuracion de prueba descrita.
- Nota ROCm: la ruta de fusion de ROCm puede verse limitada porque `maybe_fuse_shared_experts` lee `num_experts` de la troncal; en NVIDIA CUDA no se activa por defecto.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros checkpoints borrador MTP comparables ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- No es un modelo autonomo: sin una troncal Qwen3.8-Flash-Next compatible no genera texto; requiere `text_config.mtp_num_hidden_layers=1` en la troncal.
- Dependencia de version: disenado y verificado para `vllm==0.34.0`; otras versiones pueden cambiar el comportamiento de `pop_missing_shards()` o del backend MTP.
- Restriccion en ROCm: la fusion de expertos compartidos puede fallar o limitarse por la lectura de `num_experts` de la troncal.
- Licencia Qwen Community 1.0: uso personal y local permitido con conservacion de copyright; el uso comercial como MaaS y en productos comerciales de asistencia a la programacion u ofimatica con IA requiere autorizacion adicional de Qwen.
- Uso previsto restringido por el autor: local, escritura creativa en chino, role-play e investigacion; el usuario debe cumplir la legislacion aplicable.
- Riesgo de deriva respecto al original: aunque la auditoria es byte a byte, la combinacion con troncales podadas y cuantizadas puede alterar la tasa de aceptacion de tokens especulativos; no se publican metricas de aceptacion.
- Sin datos de sesgo ni de alucinacion: al no ser un modelo generativo autonomo, esas propiedades dependen de la troncal, no del borrador.
- Adopcion muy baja: 64 descargas y 0 likes en el momento de la consulta, sin validacion independiente de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/FangZhangTNS/Qwen3.8-Flash-Next-MTP512-BF16
- GitHub del autor: https://github.com/FangZhangTNS/Qwen3.8-Flash-Next-ZH-Writing-RP
- ModelScope (espejo): https://modelscope.cn/models/FangZhangTNS/Qwen3.8-Flash-Next-MTP512-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Modelo derivado citado por el autor: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated-v2
- Licencia: archivo LICENSE en el repositorio de Hugging Face
