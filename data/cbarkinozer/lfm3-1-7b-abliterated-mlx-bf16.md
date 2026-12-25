# cbarkinozer/LFM3-1.7B-abliterated-MLX-bf16

## Resumen

LFM3-1.7B-abliterated-MLX-bf16 es una conversion a formato MLX en bf16 del modelo orcarouter/LFM3-1.7B-abliterated, un LFM3 de 1.728 millones de parametros sometido a abliteracion (eliminacion de direcciones de rechazo en el espacio de activaciones). La publica el usuario cbarkinozer en Hugging Face y esta pensada para ejecucion nativa en Apple Silicon mediante la libreria MLX.

El modelo resuelve el problema de desplegar un LFM3 abliterado en equipos Mac con chips de la serie M, empleando pesos bf16 sin cuantizar (3,5 GB de repositorio) y el runtime de MLX. Es relevante porque combina el tamano reducido de un modelo de 1,7 B con soporte multilingue en 17 idiomas y una licencia propia de LFM. El acceso al repositorio esta restringido (gated) y requiere aceptar las condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (LFM3), pesos convertidos a runtime MLX |
| Parametros totales | 1.728.801.536 (1,73 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (pesos completos); no disponible otro tipo en este repo |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm-open-license-v1.0 |
| Formato de pesos | safetensors para MLX (libreria: mlx) |

Otros datos del repositorio: tamano de 3,5 GB, pipeline text-generation, acceso gated, creado el 24 de diciembre de 2026 y actualizado el mismo dia.

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura con detalle mas alla de la etiqueta "lfm3" y de que se trata de un transformer de 1,73 B de parametros. El modelo es una conversion a registro MLX en precision bf16 del modelo base orcarouter/LFM3-1.7B-abliterated, que a su vez es un finetune/derivado abliterado de un LFM3 de 1,7 B. No se han publicado datos sobre tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni sobre la receta de abliteracion empleada (tipo de direcciones, capas intervenidas, impacto medido).

Se desconocen innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal o hibrida) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en 17 idiomas (ingles, arabe, chino, frances, aleman, italiano, japones, coreano, portugues, espanol, vietnamita, tailandes, indonesio, hindi, ruso y polaco).
- Modelo abliterado: se ha reducido el comportamiento de rechazo, lo que amplia el rango de respuestas generadas en consultas penalizadas por seguridad en el modelo original.
- Ejecucion nativa en Apple Silicon mediante MLX, con carga directa de safetensors bf16.
- Uso general de generacion de texto y conversacion de un turno o varios turnos (pipeline text-generation).
- Soporte de tool calling: no disponible en la informacion.
- Soporte de agentes o razonamiento multi-paso: no disponible en la informacion.
- Vision, audio o modo de razonamiento explicito: no disponible en la informacion.

## Casos de uso

- Prototipado local en Mac: ejecucion en un portatil con Apple Silicon usando MLX sin necesidad de servidor GPU, gracias a que los 1,73 B en bf16 ocupan 3,5 GB de disco.
- Asistentes conversacionales personales sin restricciones fuertes de rechazo: el modelo abliterado responde a peticiones que el modelo original filtraria, utiles en entornos de investigacion o pruebas de red teaming.
- Traduccion y generacion multilingue ligera: con soporte para 17 idiomas, puede cubrir tareas de resumen o reescritura en espanol, frances, aleman e italiano en despliegues de baja latencia.
- Evaluacion de seguridad y comportamiento: util como linea base para comparar la tasa de rechazo y la calidad tras la abliteracion frente al LFM3 original.
- Generacion de texto en pipelines offline: al no requerir conexion a un proveedor, sirve para clasificacion, etiquetado o redaccion en lotes sobre documentos locales.
- Investigacion de conversiones MLX: el repo sirve de plantilla para convertir modelos safetensors de Hugging Face a MLX en bf16 y medir diferencia de perplejidad respecto al original.
- Aplicaciones embebidas en macOS: con integracion directa en Swift o Python via MLX, puede alimentar asistentes de escritorio sin coste de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: en bf16, 1,73 B de parametros ocupan aproximadamente 3,5 GB de pesos; con la memoria de trabajo de KV cache y activaciones, reservar entre 5 y 6 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple M1, M2, M3 y M4 con al menos 8 GB de memoria unificada; 16 GB o mas es lo recomendado para contextos largos y generacion en paralelo.
- Cabe en consumer GPU: si, en cualquiera con 8 GB o mas, ejecutando MLX en macOS o convirtiendo a otros runtimes.
- Opciones de despliegue: MLX (libreria declarada en el repositorio) como opcion principal en Apple Silicon; llama.cpp, Ollama, vLLM o TGI requeririan conversion de los pesos a GGUF u otro formato, no disponible en este repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| cbarkinozer/LFM3-1.7B-abliterated-MLX-bf16 | 1,73 B | no disponible | lfm-open-license-v1.0 | safetensors MLX bf16 | Conversion MLX del modelo abliterado, acceso gated |
| orcarouter/LFM3-1.7B-abliterated | 1,73 B | no disponible | no disponible | safetensors | Modelo base abliterado del que deriva esta conversion |
| LFM3 1.7 B original | 1,7 B | no disponible | lfm-open-license-v1.0 | safetensors | Version sin abliterar, comportamiento de rechazo estandar |

No se dispone de datos de rendimiento para comparar benchmarks entre estas variantes.

## Limitaciones y advertencias

- La abliteracion elimina direcciones de rechazo y aumenta la probabilidad de generar contenido perjudicial o sensible; no debe desplegarse en produccion publica sin filtros externos.
- Riesgo de alucinacion propio de un modelo de 1,7 B: la capacidad factual y el razonamiento de varias etapas son limitados.
- La conversion a bf16 y a runtime MLX puede introducir diferencias numericas respecto al modelo original en safetensors, no evaluadas en la informacion disponible.
- La licencia lfm-open-license-v1.0 impone condiciones adicionales; conviene revisar sus terminos antes de un uso comercial.
- El acceso al repositorio esta restringido (gated) y requiere aceptar las condiciones en Hugging Face.
- La longitud de contexto no esta documentada, por lo que no se recomienda asumir ventanas largas.
- El soporte multilingue esta declarado por metadatos, sin evaluacion publicada de calidad por idioma.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cbarkinozer/LFM3-1.7B-abliterated-MLX-bf16
- Modelo base: https://huggingface.co/orcarouter/LFM3-1.7B-abliterated
