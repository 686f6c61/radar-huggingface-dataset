# AMAImediacom/Alpie_seed-9B-FP16-MLX-4bit

## Resumen

Alpie_seed-9B-FP16-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo Alpie_seed, publicado por AMAImediacom a partir del repositorio original 169Pi/Alpie_seed. Se distribuye como un paquete listo para ejecutar en macOS sobre Apple Silicon (M1 y posteriores) mediante MLX/Metal, con pesos cuantizados en grupos de 128 y descompresion al vuelo durante la inferencia. El modelo base corresponde a la arquitectura Qwen3_5ForConditionalGeneration, segun se indica en la model card.

La relevancia de esta publicacion es practica: permite ejecutar un modelo de la familia de 9B parametros en memoria unificada de equipos Apple sin necesidad de convertirlo a GGUF ni mantener una segunda copia de los pesos. El paquete ocupa 5,3 GB en dos shards de safetensors y conserva en FP16 los tensores no cuantizados, escalas y sesgos, lo que reduce la perdida de calidad respecto a una conversion generica a BF16.

La informacion disponible es escasa en cuanto a rendimiento, idiomas y datos de entrenamiento: la model card se centra en el proceso de empaquetado y en la procedencia del modelo original, sin detallar los datos de entrenamiento ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer condicional, segun config.json) |
| Parametros totales | no disponible (el nombre del repositorio indica 9B, sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine, group_size=128 (formato MLX) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (heredada del repositorio original 169Pi/Alpie_seed) |
| Formato de pesos | safetensors (MLX), 2 shards; dtypes: F16=986, U32=250, BF16=24 |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como Qwen3_5ForConditionalGeneration, lo que sugiere un modelo de la familia Qwen 3.5 con capacidad condicional (posiblemente multimodal, dado que el paquete incluye `video_preprocessor_config.json` y `preprocessor_config.json`). No se proporcionan detalles sobre el numero de capas, dimensiones de atencion, mecanismo de atencion ni si emplea mezcla de expertos.

Respecto al entrenamiento, la informacion disponible no incluye numero de tokens, composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similar. La model card solo documenta el proceso de cuantizacion: los pesos cuantizados usan almacenamiento affine de 4 bits con grupo de 128 y descompresion al vuelo en MLX; los tensores no cuantizados, escalas y sesgos se mantienen en FP16 (con 24 tensores en BF16 y 250 en U32, probablemente indices o metadatos). No se realizo conversion silenciosa de dtypes.

## Capacidades

- Generacion de texto autoregresiva mediante `mlx_lm.load` y `generate`.
- Capacidad condicional (Qwen3_5ForConditionalGeneration) con preprocesadores de imagen y video incluidos en el paquete, lo que apunta a soporte multimodal (vision y video), aunque no se detalla en la model card.
- Ejecucion local en Apple Silicon mediante MLX/Metal, con descompresion de pesos 4-bit al vuelo.
- No se documentan capacidades de tool calling, agentes, modo de razonamiento ni multilingueismo en la informacion disponible.

## Casos de uso

- Inferencia local en Mac con memoria unificada: cargar el paquete directamente con `mlx_lm.load` en un M1 Max o posterior para generar texto sin convertir a GGUF ni duplicar pesos, aprovechando los 5,3 GB del paquete.
- Prototipado de pipelines multimodales en macOS: los preprocesadores de imagen y video incluidos permiten experimentar con entradas visuales en local antes de desplegar en servidor.
- Doblaje y automatizacion de audio: la model card vincula el modelo a la plataforma NOESIS Professional Multilingual Dubbing Automation Platform, por lo que el caso natural es la generacion de texto asociado a flujos de doblaje.
- Evaluacion de cuantizaciones: util como referencia para comparar la calidad de una cuantizacion 4-bit MLX frente al modelo original en FP16/BF16.
- Investigacion reproducible en equipos de sobremesa: al conservar FP16 en tensores no cuantizados y documentar los dtypes reales, facilita auditorias de precision en experimentos academicos.
- Despliegue en entornos sin GPU dedicada: equipos Apple con memoria unificada de 16 GB o superior pueden ejecutar el modelo sin depender de CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el paquete de pesos ocupa 5,3 GB; con overhead de runtime MLX y cache KV, se recomienda al menos 8-10 GB de memoria unificada para inferencia basica, y 16 GB para contextos largos o entradas multimodales.
- GPU recomendadas: Apple Silicon M1 Max y posteriores (M2/M3/M4 Max o Ultra) segun la model card; el autor menciona pruebas en M1 Max.
- Compatibilidad con GPU consumer: si, en equipos Apple Silicon con memoria unificada suficiente; no esta pensado para GPU NVIDIA porque el formato es MLX, no GGUF ni safetensors estandar de PyTorch.
- Opciones de despliegue: `mlx_lm` para modelos causales y `mlx_audio` para pipelines de audio/voz, segun la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alpie_seed-9B-FP16-MLX-4bit | 9B (segun nombre, sin verificar) | no disponible | MLX safetensors 4-bit | apache-2.0 | Hugging Face (AMAImediacom) |
| 169Pi/Alpie_seed (original) | no disponible | no disponible | safetensors (upstream) | apache-2.0 | Hugging Face (169Pi) |
| Qwen3.5 (familia base) | no disponible | no disponible | safetensors | no disponible | Hugging Face (Qwen) |

La comparativa se limita al modelo original y a la familia Qwen 3.5 referenciada en la arquitectura; no se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- La model card no documenta sesgos, idiomas soportados ni evaluaciones de seguridad; no hay garantia de comportamiento en produccion.
- Riesgo de alucinacion no evaluado: no se han publicado benchmarks ni analisis de fidelidad.
- La cuantizacion 4-bit introduce perdida de precision frente al modelo original; aunque se conservan escalas y sesgos en FP16, no se cuantifica la degradacion.
- El paquete incluye archivos no relacionados con la inferencia (`.DS_Store`, un `.mhtml` de la pagina de Hugging Face), lo que indica un empaquetado manual y no un pipeline automatizado.
- La licencia apache-2.0 se hereda del repositorio original; conviene verificar el archivo `LICENSE` incluido y los terminos del modelo base Qwen 3.5 antes de uso comercial.
- El formato MLX limita el despliegue a macOS/Apple Silicon; no es portable a CUDA sin reconversion.
- El recuento de parametros del nombre del repositorio (9B) no esta verificado y no debe usarse para estimar VRAM.
- La model card incluye llamadas a donaciones y enlaces externos; no afectan al uso tecnico pero conviene ignorarlos como fuente de especificaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AMAImediacom/Alpie_seed-9B-FP16-MLX-4bit
- Repositorio original: https://huggingface.co/169Pi/Alpie_seed
- Organizacion: https://www.amaimedia.com
- X (Twitter): https://x.com/AMAImediacom
- LinkedIn: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram: https://t.me/AMAImediacom
