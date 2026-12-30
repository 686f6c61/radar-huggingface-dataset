# adpretko/celerity-504m-8k-103b-ad0p4-ild

## Resumen

Celerity 504M 8K es un modelo de lenguaje de aproximadamente 504 millones de parametros desarrollado por el usuario adpretko y publicado en Hugging Face. Se trata de un experimento de entrenamiento (identificador interno `cp_504_msl8k_103b/ad_0.4_ild_cbcore2.6.0`) cuya model card indica que se entreno sobre un dataset corregido de 103.000 millones de tokens, con una longitud maxima de secuencia de 8K (8.192 tokens) y una fase de ajuste con dropout maxima de 0,4.

El checkpoint final (`checkpoint_18608.mdl`) se ha convertido a bfloat16 para inferencia y requiere cargar el modelo con `trust_remote_code=True`, ya que utiliza codigo personalizado (`custom_code`) del framework propio «celerity». El repositorio ocupa 1,0 GB, coherente con un modelo denso de 504M de parametros en bfloat16 (unos 2 bytes por parametro mas metadatos).

Su relevancia es limitada y experimental: se publico el 30 de diciembre de 2026, cuenta con 0 descargas y 0 likes, no declara licencia ni idiomas soportados, y no incluye pipeline asignado ni resultados de evaluacion. Es util principalmente como referencia para quien quiera reproducir el experimento o inspeccionar la arquitectura y del pipeline de entrenamiento «celerity».

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer personalizada del framework «celerity» (detalles de capas y atencion no disponibles) |
| Parametros totales | 504M (segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8.192 tokens (MSL 8K) |
| Tipos de cuantizacion | Solo pesos en bfloat16 en el repo; no se publican variantes GGUF/AWQ/GPTQ |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Pesos propios «celerity» (`.mdl`), convertidos a bfloat16; no hay safetensors ni GGUF publicado |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de que pertenece al framework «celerity» (tag `celerity`, `custom_code`). El nombre del experimento (`cp_504_msl8k_103b/ad_0.4_ild_cbcore2.6.0`) indica: 504 millones de parametros, longitud maxima de secuencia de 8K, y entrenamiento sobre un dataset «corregido» de 103.000 millones de tokens. El sufijo `ad_0.4_ild` se describe en la card como valores de dropout maxima (AD 0.4; el autor aclara que los valores ILD denotan probabilidades maximas de dropout). El componente `cbcore2.6.0` sugiere una version concreta del nucleo de entrenamiento, aunque no se documenta en la card.

El checkpoint publicado corresponde al paso 18.608 (`checkpoint_18608.mdl`), convertido a bfloat16 usando la revision del conversor `0e3d5d375695293479df9d2a3717f05f71a345b4`. No se informa de si hubo RLHF, DPO, SFT posterior ni de la composicion del dataset de 103B tokens; el autor remite a `training_provenance.json` (presente en el repo) para los detalles de procedencia del entrenamiento.

## Capacidades

- Generacion de texto autoregresiva, segun el uso implicito de un modelo causal del framework «celerity» (no confirmado explicitamente en la card).
- Longitud de contexto nominal de 8.192 tokens para prompts y generacion.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta capacidad multilingue ni idiomas soportados.
- No se documenta modo razonamiento, etiquetas think, vision, audio ni otras modalidades.
- Requiere `trust_remote_code=True` y ejecutar `model.eval()` para inferencia, lo que implica cargar codigo Python arbitrario del repositorio.

## Casos de uso

- Reproduccion de experimentos de entrenamiento: el repositorio incluye `training_provenance.json` y el identificador de experimento, lo que permite auditar hiperparametros y verificar resultados de investigacion sobre modelos de ~500M de parametros.
- Investigacion en tecnicas de regularizacion: con dropout maxima 0,4 y longitud 8K, el modelo sirve como punto de partida para estudiar el efecto del dropout en secuencias largas sobre modelos pequenos.
- Base para fine-tuning en tareas acotadas: al ser denso de 504M, cabe en una GPU de consumo para ajuste con LoRA en tareas de clasificacion o generacion de dominio especifico, siempre que se valide la licencia (no declarada).
- Generacion de texto local en entornos con recursos limitados: los 1,0 GB del repo en bfloat16 permiten cargarlo en GPU de 4-8 GB, aunque la falta de cuantizaciones oficiales obliga a convertir a GGUF por cuenta propia.
- Evaluacion comparativa de frameworks: el modelo permite medir el rendimiento del sistema «celerity» frente a implementaciones estandar de transformers de igual tamano.
- Docencia y prototipado: por el tamano y la simplicidad del pipeline de inferencia (`model.eval()` con `trust_remote_code=True`), resulta util en entornos de aprendizaje, siempre en sandbox por el riesgo del codigo remoto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 1,0-1,2 GB para los pesos, mas overhead de activaciones y cache KV para 8K de contexto (estimacion orientativa de 1-3 GB adicionales segun batch).
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB o mas (RTX 3060 8 GB, RTX 4060, RTX 4070, RTX 4090).
- GPU de datacenter compatibles: A100, H100 y similares; el modelo es lo bastante pequeno para ejecutarse en CPU con RAM, aunque con mayor latencia.
- Opciones de despliegue: no hay integracion documentada con vLLM, llama.cpp, Ollama o TGI. La unica via indicada es cargar con `trust_remote_code=True` desde PyTorch y usar `model.eval()`. Para llama.cpp/Ollama seria necesario escribir un conversor a GGUF propio.
- Latencia y throughput estimados: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Celerity 504M 8K | 504M | 8.192 tokens | no disponible | no disponible | Repo de 1,0 GB en Hugging Face, 0 descargas |
| Qwen2.5-0.5B | 0,5B | 32.768 tokens | amplia bateria publicada | Apache 2.0 (segun familia Qwen2.5) | Amplia, safetensors y GGUF |
| Llama 3.2 1B | 1,2B | 128.000 tokens | amplia bateria publicada | Llama 3.2 Community License | Amplia, safetensors y GGUF |
| SmolLM2-360M | 360M | 8.192 tokens | amplia bateria publicada | Apache 2.0 (segun familia SmolLM2) | Amplia, safetensors y GGUF |

La comparativa refleja la diferencia de madurez: modelos como Qwen2.5-0.5B o SmolLM2-360M ofrecen licencias explicitas, formatos estandar y evaluaciones publicadas, mientras que Celerity 504M 8K no declara ninguno de estos elementos.

## Limitaciones y advertencias

- Licencia no declarada: no hay autorizacion explicita de uso comercial; debe tratarse como sin licencia hasta confirmacion del autor.
- Carga con `trust_remote_code=True`: implica ejecutar codigo Python arbitrario del repositorio; use un entorno aislado y revise el codigo antes de cargar.
- Formato propietario `.mdl` y ausencia de safetensors/GGUF: complica la portabilidad y el despliegue en stacks estandar.
- Sin datos de idiomas: no se garantiza soporte de castellano ni de ningun idioma concreto.
- Sin benchmarks publicados: imposible comparar rendimiento real frente a alternativas.
- Modelo experimental sin validacion externa: 0 descargas y 0 likes, creado y actualizado el mismo dia (30 de diciembre de 2026), lo que indica ausencia de uso comunitario y de pruebas independientes.
- Riesgo de alucinacion no evaluado: al no haber datos de evaluacion, el riesgo de generacion factual incorrecta es desconocido.
- Sin informacion sobre datos de entrenamiento (composicion, filtrado, sesgos): no se pueden cuantificar sesgos conocidos.
- El modelo card menciona valores ILD como probabilitidades maximas de dropout; nombres de hiperparametros poco estandar que dificultan la reproduccion sin revisar `training_provenance.json`.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-504m-8k-103b-ad0p4-ild
- Revision del conversor citada en la card: `0e3d5d375695293479df9d2a3717f05f71a345b4` (no se proporciona URL)
- `training_provenance.json`: dentro del repositorio de Hugging Face (no se proporciona URL directa)
- Otros enlaces (papers, blogs, repos, demos): no disponibles
