# liodon-ai/MiniCPM5-15B-A2.5B-DSpark-FP8

## Resumen

MiniCPM5-15B-A2.5B-DSpark-FP8 es una cuantizacion en FP8 dinamico del modelo openbmb/MiniCPM5-15B-A2.5B-DSpark, publicada por Liodon AI. El modelo base, desarrollado por OpenBMB, pertenece a la familia MiniCPM5 y, por su nomenclatura (15B totales, A2.5B activos), se presenta como un transformer de mezcla de expertos (MoE) con aproximadamente 15.000 millones de parametros totales y unos 2.500 millones activos por token. El sufijo DSpark hace referencia a una variante concreta del modelo base que no se detalla en la informacion disponible.

La relevancia de esta publicacion es practica: ofrece una version cuantizada lista para servir con vLLM, TGI o SGLang, con pesos en FP8 (E4M3) por canal y activaciones cuantizadas dinamicamente por token. El esquema FP8_DYNAMIC de llm-compressor no requiere dataset de calibracion, por lo que los pesos cuantizados son un casteo directo del original sin sesgo de calibracion. La cabeza de salida (lm_head) se deja sin cuantizar para preservar calidad.

Conviene senalar una discrepancia importante en la informacion: la model card indica un tamano original de 0,9 GB y cuantizado de 1,4 GB, mientras que el recuento real de safetensors del repositorio arroja 875.584.768 parametros. Esos numeros no son coherentes con un modelo de 15B parametros y sugieren que los metadatos del repositorio no reflejan el modelo completo. Esta ficha documenta los datos disponibles y marca como no disponible todo lo que no se puede verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo MoE (inferida de la nomenclatura 15B-A2.5B; no confirmada en la informacion) |
| Parametros totales | 15B segun nomenclatura del modelo base; 875.584.768 segun safetensors del repo (dato inconsistente) |
| Parametros activos | ~2,5B (segun nomenclatura A2.5B; no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3) dinamico, esquema FP8_DYNAMIC de llm-compressor; pesos por canal, activaciones por token; lm_head sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base; terminos no especificados) |
| Formato de pesos | safetensors, compressed-tensors, compatible con transformers, vLLM, TGI y SGLang |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base en la documentacion proporcionada. La nomenclatura MiniCPM5-15B-A2.5B-DSpark sugiere un transformer con mezcla de expertos de aproximadamente 15.000 millones de parametros totales y 2.500 millones activos por token, pero este dato no aparece confirmado en la model card. Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

Lo que si esta documentado es el proceso de cuantizacion: se aplico llm-compressor con el esquema FP8_DYNAMIC, que convierte los pesos a FP8 (E4M3) por canal de forma anticipada y cuantiza las activaciones a FP8 dinamicamente por token en tiempo de inferencia. Al no necesitar calibracion, los pesos resultantes son un casteo directo de los originales. La lm_head se mantiene en precision original. No se documentan innovaciones tecnicas adicionales del modelo base (atencion lineal, decodificacion especulativa u otras).

## Capacidades

- Generacion de texto: el pipeline declarado es text-generation, con soporte en transformers, vLLM, TGI y SGLang.
- Razonamiento y codigo: no se documentan capacidades especificas en la informacion disponible.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (los idiomas no estan listados).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Inferencia acelerada en FP8 en GPUs con compute capability >= 8.9 (Ada, Hopper, Blackwell).

## Casos de uso

- Despliegue de inferencia de texto de alta concurrencia: al ser una variante FP8 pensada para vLLM, TGI y SGLang, encaja en servicios de generacion de texto con muchos usuarios simultaneos donde el ahorro de memoria y el mayor throughput de FP8 son relevantes.
- Sustitucion directa del modelo base en produccion: al mantener la misma interfaz de transformers y el mismo tokenizador, puede reemplazar al modelo original en pipelines existentes sin cambios de codigo, siempre que el hardware soporte FP8.
- Prototipado rapido con vLLM: el comando `vllm serve` permite levantar un endpoint compatible con la API de OpenAI en pocos minutos, util para evaluar el modelo antes de comprometerse con un despliegue mayor.
- Entornos con GPU Ada o Hopper: en L4, L40S, H100 o H200 se aprovecha la aceleracion nativa de FP8; util para equipos que ya disponen de esta generacion de hardware.
- Evaluacion comparativa de cuantizaciones: al ser un casteo directo sin calibracion, sirve como referencia para medir la perdida de calidad de FP8 frente al modelo original en tareas concretas del equipo.
- Investigacion sobre cuantizacion: el repositorio documenta el esquema y las herramientas usadas (llm-compressor, compressed-tensors), lo que facilita reproducir el proceso o adaptarlo a otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision, dada la inconsistencia entre el tamano declarado (15B) y los parametros del repo. Un modelo de 15B en FP8 requeriria del orden de 15 GB solo para pesos, mas overhead de activaciones y cache KV; el repo, sin embargo, ocupa 1,4 GB.
- GPU recomendadas: NVIDIA con compute capability >= 8.9 para ejecucion FP8 nativa: RTX 40-series, L4, L40S, H100, H200, B100, B200, GB10.
- GPU consumer: si, en RTX 40-series (Ada) y superiores, que soportan FP8. En GPUs anteriores, vLLM y TGI descomprimen a mayor precision y se pierde la ventaja de velocidad y memoria.
- Opciones de despliegue: vLLM, Text Generation Inference (TGI), SGLang y transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni de modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Inconsistencia de metadatos: el recuento de safetensors (875.584.768 parametros) y el tamano del repo (1,4 GB) no cuadran con un modelo de 15B; verificar el contenido real del repositorio antes de usarlo en produccion.
- Licencia "other": los terminos no estan detallados; es imprescindible revisar la licencia del modelo base (openbmb/MiniCPM5-15B-A2.5B-DSpark) antes de cualquier uso comercial.
- Dependencia de hardware: FP8 solo aporta ventajas en GPUs con compute capability >= 8.9; en hardware anterior se descomprime y se pierden los beneficios.
- Riesgo de alucinacion: no documentado para este modelo; aplica el riesgo general de los modelos de lenguaje.
- Sesgos: no documentados en la informacion disponible.
- Idiomas y contexto: no especificados, lo que impide garantizar un comportamiento multilingue o ventanas largas.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.
- Sin benchmarks publicados: no hay evidencia de calidad frente al modelo original ni frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/liodon-ai/MiniCPM5-15B-A2.5B-DSpark-FP8
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-DSpark
- Perfil del autor: https://huggingface.co/liodon-ai
- Herramienta de cuantizacion: https://github.com/vllm-project/llm-compressor
