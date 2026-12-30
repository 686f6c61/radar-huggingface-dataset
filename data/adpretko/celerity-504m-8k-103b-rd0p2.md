# adpretko/celerity-504m-8k-103b-rd0p2

## Resumen

Celerity 504M 8K es un modelo de lenguaje experimental de tipo transformer pequeno (504 millones de parametros, segun los identificadores del nombre del repositorio) desarrollado por el usuario de Hugging Face `adpretko`. El checkpoint publicado, bautizado como "corrected 103B dataset", corresponde al experimento `cp_504_msl8k_103b/rd_0.2_cbcore2.6.0`, entrenado con un regimen de dropout (`RD 0.2`) y con una longitud maxima de secuencia inferida de 8 192 tokens a partir del identificador `msl8k`.

El modelo resuelve, en su ambito, la necesidad de contar con un transformer compacto de uso probablemente educativo o de investigacion, entrenado sobre un dataset de aproximadamente 103 000 millones de tokens corregido. Su relevancia es limitada fuera de entornos experimentales: no hay datos publicados de benchmarks, licencia, idiomas ni pipeline, y el repositorio acumula 0 descargas y 0 likes en el momento de redactar esta ficha.

El checkpoint final es `checkpoint_18608.mdl`, convertido a bfloat16 para inferencia y distribuido con codigo personalizado (`trust_remote_code=True`). Por tanto, cualquier uso requiere ejecutar codigo arbitrario del autor, lo que debe tenerse en cuenta antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer "celerity" (custom_code, no disponible en detalle) |
| Parametros totales | 504 millones (inferido del ID del repo; no confirmado explicitamente) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8 192 tokens (inferido del identificador `msl8k`; no confirmado explicitamente) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos propios `.mdl`, convertidos a bfloat16 (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La model card solo indica que se trata de un modelo de la familia "celerity" (tag `celerity` junto con `custom_code` en los metadatos), lo que implica una implementacion propia de arquitectura transformer cargada via `trust_remote_code=True`. No se detalla si se emplea atencion lineal, GQA, RoPE u otra innovacion. El identificador de experimento `cbcore2.6.0` sugiere una version concreta de un codigo base interno del autor, sin documentacion publica.

El entrenamiento se realizo sobre un dataset de aproximadamente 103 000 millones de tokens (`103b`) que el autor marca como "corregido" (probablemente una repeticion del entrenamiento tras corregir errores en los datos). Se aplico regularizacion por dropout con una probabilidad maxima de 0.2 (`RD 0.2`), y el checkpoint final corresponde al paso 18 608 (`checkpoint_18608.mdl`). No hay informacion sobre composicion del dataset, uso de RLHF/DPO, ni tecnicas de decodificacion especulativa o attention linear. La revision del convertidor es `0e3d5d375695293479df9d2a3717f05f71a345b4`, y se remite a `training_provenance.json` para detalles adicionales que no se han incluido en esta ficha.

## Capacidades

- Generacion de texto autoregresiva (unica capacidad implicitamente documentada).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; no se enuncian idiomas soportados.
- Capacidad de "thinking mode", vision ni audio: no disponible.
- Uso como modelo de chat con plantilla de conversacion: no disponible (no se documenta chat template).

## Casos de uso

- Investigacion academica sobre regularizacion por dropout en transiciones de dataset: el checkpoint con `RD 0.2` y dataset corregido permite reproducir o analizar el efecto de distintas tasas de dropout sobre modelos de 504M.
- Experimentos de scaling laws de bajo presupuesto: con 504M de parametros y 8K de contexto, es un punto de referencia utilisable en entornos de una sola GPU para estudiar relaciones entre tokens de entrenamiento y perdida.
- Pruebas de integracion de codigo `trust_remote_code`: sirve como banco de pruebas para validar pipelines de carga con codigo remoto y formatos de pesos propios (`.mdl`).
- Fine-tuning experimental: si se dispone de la licencia (no disponible en la ficha), el tamano de 504M permite fine-tuning completo en una GPU de consumo con precision mixta, util para validar metodologias antes de escalar.
- Generacion de texto de contexto medio (hasta 8 192 tokens, inferido): prototipos de completado de documentos o summarizacion en entornos de investigacion donde no se requiere produccion.
- Comparacion de checkpoints intermedios y finales: el autor publica el paso 18 608, lo que permite estudiar la evolucion del aprendizaje frente a checkpoints anteriores de la misma familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 1 GB para los pesos (504M x 2 bytes) mas overhead de activaciones y cache KV (el repo ocupa 1.0 GB en disco). Con cuantizacion a 8 bits o 4 bits (no publicada) podria reducirse por debajo de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia en bfloat16; no se documenta soporte para aceleradores especificos.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070, RTX 4090 y similares, siempre que exista implementacion compatible con el codigo custom.
- Opciones de despliegue: no disponible para vLLM, llama.cpp, Ollama o TGI (formato de pesos propietario `.mdl`, sin GGUF ni safetensors documentados; requiere `trust_remote_code=True`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Celerity 504M 8K | ~504M | ~8K (inferido) | no disponible | HF, `trust_remote_code` |
| GPT-2 (OpenAI) | 124M-1.5B | 1024 | MIT (segun variante) | Ampliamente disponible |
| Qwen2.5-0.5B | 494M | 32K | Apache 2.0 / Qwen | HF, GGUF, soporte en vLLM |
| SmolLM2-135M / 360M | 135M / 360M | 8K | Apache 2.0 | HF, GGUF, llama.cpp |
| TinyLlama-1.1B | 1.1B | 2048 | Apache 2.0 | HF, GGUF, amplio ecosistema |

La comparacion detallada de rendimiento no es posible porque Celerity 504M no publica benchmarks. Frente a alternativas como Qwen2.5-0.5B o SmolLM2, la diferencia principal esta en el ecosistema (Celerity requiere codigo custom y no ofrece GGUF, chat template ni licencia declarada) y en la ausencia de evaluaciones publicas.

## Limitaciones y advertencias

- Licencia no declarada: uso comercial y redistribucion no garantizados; contactar con el autor antes de cualquier despliegue.
- Requiere `trust_remote_code=True`: ejecucion de codigo arbitrario del autor; revisar el script antes de cargar el modelo.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a modelos comparables.
- Sin idiomas declarados: no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion no caracterizado: al ser un modelo de 504M sin evaluacion publicada, la fiabilidad factual es incierta.
- Dataset de entrenamiento no documentado en la ficha publica: composicion, filtrado y posibles sesgos desconocidos.
- Formato de pesos propietario `.mdl` y ausencia de GGUF/safetensors: dificulta el despliegue en servidores estandar (vLLM, TGI, llama.cpp).
- Repositorio con 0 descargas y 0 likes: sin comunidad que haya reportado incidencias o validado el checkpoint.
- Modelo experimental de investigacion: no recomendado para produccion sin evaluacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-504m-8k-103b-rd0p2
- No se han encontrado otros enlaces (paper, blog, repositorio) en la informacion disponible.
