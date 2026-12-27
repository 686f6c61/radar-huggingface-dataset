# BaiwanWang/SeqMoE-Predictor

## Resumen

SeqMoE-Predictor es un repositorio de modelos predictores de activación de expertos para el sistema de inferencia SeqMoE, publicado por BaiwanWang (equipo de Zihan Wang y colaboradores). No es un modelo generativo de texto, sino un componente auxiliar de enrutamiento: modelos pequenos basados en Mamba que pronostican, varios pasos y capas por delante, que expertos de un modelo MoE se activaran, con el fin de precargarlos (prefetching) o desalojarlos (eviction) de la memoria de la GPU.

El sistema SeqMoE ejecuta modelos MoE grandes manteniendo solo una fraccion de sus expertos en VRAM, lo que reduce drasticamente los requisitos de memoria. Los predictores, de 24,5M a 26,1M de parametros y entre 98 y 104 MB por fichero, permiten anticipar la demanda de expertos y minimizar las cargas bajo demanda. El repositorio cubre dos modelos objetivo: Qwen3-30B-A3B-Thinking-2507 (FP8 y BF16) y GPT-OSS-120B (MXFP4), con dos predictores por modelo (uno por mitad de capas).

Su relevancia radica en que ofrece una via practica para servir modelos MoE de 30B a 120B en hardware con VRAM limitada sin renunciar al rendimiento de carga completa, al convertir la gestion de memoria en un problema de prediccion secuencial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | 3 capas Mamba2, hidden size 1024 (salida: scores por experto) |
| Parametros totales | 26,1M (predictores de Qwen3-30B-A3B); 24,5M (predictores de GPT-OSS-120B) |
| Parametros activos | no disponible (es un modelo denso pequeno, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (almacenado en FP32, ejecutado en BF16 por defecto) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch), FP32 en disco |

## Arquitectura y entrenamiento

Cada predictor es una red de 3 capas Mamba2 con dimension oculta de 1024. La entrada son las salidas del router de las capas cubiertas en cada paso de generacion, y la salida es una puntuacion para cada experto de esas capas en el paso siguiente. Realimentando las predicciones se extiende el pronostico a mas pasos futuros. Los nombres de fichero indican la configuracion (por ejemplo, `mamba2.3072.1024.3.128.True.s32` o `mamba2.2304.1024.3.128.True.s32`), consistente con estado de 3072 o 2304 dimensiones, hidden 1024, 3 capas, expansion 128.

Los datos de entrenamiento se detallan en el campo `train_info` de cada fichero `.pt`; los nombres de fichero referencian Codeforces (4500), GSM8K (4500), MATH (4500), OpenOrca (27000) y ShareGPT (4500) como mezcla de entrenamiento. La informacion disponible no indica si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Prediccion de activacion de expertos en modelos MoE, varios pasos y capas por delante.
- Soporte de prefetching: carga anticipada de los expertos mas relevantes antes de que se necesiten.
- Soporte de eviction: expulsion de los expertos con menor probabilidad de uso proximo.
- Extensible a horizontes largos mediante realimentacion de sus propias predicciones.
- Compatible con dos modelos objetivo distintos: Qwen3-30B-A3B-Thinking-2507 (FP8 y BF16) y GPT-OSS-120B (MXFP4).
- No es un modelo generativo: no produce texto, codigo, vision ni audio.
- No soporta tool calling ni agentes por si mismo (esa capacidad pertenece al modelo MoE servido).

## Casos de uso

- Servicio de modelos MoE de 30B en GPU con VRAM reducida: usar los predictores de Qwen3-30B-A3B-Thinking-2507 para precargar expertos y mantener un subconjunto en VRAM, acelerando el enrutamiento frente a fallos de pagina de disco.
- Inferencia de GPT-OSS-120B en un unico nodo: emplear los predictores de 18-36 capas para planificar eviction y prefetch, reduciendo las cargas bajo demanda en un modelo de 120B parametros.
- Despliegue en entornos con memoria limitada: integrar SeqMoE en un servidor con una o dos GPU consumer o profesionales, gestionando los expertos fuera de VRAM.
- Optimizacion de latencia en aplicaciones interactivas (chat o asistentes): minimizar las cargas bajo demanda que introducen pausas perceptibles durante la generacion.
- Investigacion en sistemas: evaluar politicas de offloading viendo como cambia el rendimiento segun el horizonte de prediccion y la tasa de acierto de los predictores.
- Integracion en pipelines de inferencia propios: la API de Python de SeqMoE permite pasar los predictores al motor manualmente, lo que facilita incorporarlo a frameworks personalizados con control de scheduling de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio hace referencia a un dataset de evaluacion y logs en `BaiwanWang/SeqMoE-Eval`.

## Requisitos de hardware

- Cada predictor ocupa 98-104 MB en disco; al ejecutarse en BF16 el requisito en VRAM es de aproximadamente 0,05 GB (50 MB) por predictor, despreciable frente al modelo MoE servido.
- Cada modelo objetivo requiere dos predictores, uno por mitad de capas.
- Al ser tan pequenos, caben con holgura en cualquier GPU consumer o profesional; el cuello de botella real es la VRAM necesaria para el modelo MoE y sus expertos activos.
- El requisito de despliegue es el sistema SeqMoE (repositorio `ZhW-loop/SeqMoE`), no llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Uso | Licencia |
|---|---|---|---|---|
| SeqMoE-Predictor | Predictor de activacion de expertos (Mamba2) | 24,5M-26,1M | Offloading/prediccion para MoE | Apache 2.0 |
| Modelos de prediccion de expertos previos (p. ej. MoE-Prefetch / props) | Predictores de enrutamiento | no disponible | Prefetch de expertos | no disponible |
| Mooncake / LLM Prefetch frameworks | Sistemas de offloading | no disponible | Offloading MoE/LLM | no disponible |

No se dispone de comparativas numericas publicadas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: solo predice activaciones de expertos; carece de capacidades de texto, codigo o vision.
- Los fallos de prediccion degradan solo la velocidad (SeqMoE carga el experto faltante bajo demanda), pero pueden reducir sustancialmente el rendimiento si la tasa de acierto es baja.
- Depende del framework SeqMoE y de la coincidencia exacta de nombres de fichero para asociar predictor y modelo.
- El entrenamiento se realizo sobre una mezcla de datasets (Codeforces, GSM8K, MATH, OpenOrca, ShareGPT); su generalizacion a otros dominios no esta documentada.
- No se especifican sesgos conocidos ni idiomas soportados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas.

## Enlaces

- Hugging Face: https://huggingface.co/BaiwanWang/SeqMoE-Predictor
- Paper: https://arxiv.org/pdf/2609.12978
- Codigo: https://github.com/ZhW-loop/SeqMoE
- Dataset y logs: https://huggingface.co/datasets/BaiwanWang/SeqMoE-Eval
- Modelo objetivo Qwen3-30B-A3B-Thinking-2507: https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507
- Modelo objetivo Qwen3-30B-A3B-Thinking-2507 FP8: https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507-FP8
- Modelo objetivo GPT-OSS-120B: https://huggingface.co/openai/gpt-oss-120b
