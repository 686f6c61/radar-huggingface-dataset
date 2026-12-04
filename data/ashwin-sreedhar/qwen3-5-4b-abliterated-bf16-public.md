# ashwin-sreedhar/Qwen3.5-4B-abliterated-bf16-public

## Resumen

Qwen3.5-4B-abliterated-bf16-public es un checkpoint experimental de investigacion derivado de Qwen/Qwen3.5-4B mediante edicion directa de pesos (weight editing), una tecnica conocida como "abliteration" que proyecta una direccion seleccionada fuera de los escritores residuales del decodificador, los embeddings y el vision merger. Lo publica el usuario ashwin-sreedhar dentro del proyecto `dissident` (anteriormente `persona-lab`), una herramienta de codigo abierto bajo licencia MIT para intervenir pesos de modelos. El objetivo declarado es reducir los rechazos del modelo base ante peticiones que activan mecanismos de seguridad, sin reentrenar.

El modelo conserva la arquitectura del Qwen3.5-4B original, con 4.539.265.536 parametros totales en precision bf16 y un repositorio de 9,1 GB. Esta empaquetado en formato safetensors con layout estilo fuente y libreria MLX, y el autor indica que fue probado con mlx-lm 0.32.2 y MLX 0.32.4 en Apple Silicon para chat de texto. La licencia declarada es Apache 2.0, heredada del modelo base.

Es relevante ahora porque documenta de forma transparente un intento fallido: el propio autor reconoce que este checkpoint no supero el umbral de aceptacion conductual fijado (10 rechazos de marcador JBB sobre 100 frente a un objetivo de 5 o menos) y remite a la coleccion `dissident-v2` para versiones verificadas. Resulta por tanto una pieza de interes para investigadores que estudian tecnicas de edicion de pesos, no un modelo recomendado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), con vision merger; pesos editados por proyeccion de direccion |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (unico formato publicado); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (licencia upstream de Qwen) |
| Formato de pesos | safetensors (layout estilo fuente, libreria MLX) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen3.5-4B, un transformer decoder-only con atencion y embeddings atados (tied output read path), y anade un vision merger para entrada de imagen. No hay reentrenamiento: la modificacion consiste en proyectar una direccion seleccionada fuera de los escritores residuales del decodificador, los embeddings y el vision merger, de modo que la ruta de salida atada cambia junto con el embedding. La exportacion original omitio los tensores MTP (multi-token prediction), por lo que la generacion asistida por MTP no esta verificada.

El proceso se realizo con la herramienta `dissident`, que registra la intervencion en metadatos de exportacion (`abl_edit.json`) y genera un manifiesto con hashes SHA-256 (`release_manifest.json`). El autor advierte que la revision fuente historica y el linaje de extraccion no quedaron completamente registrados, y que este checkpoint no ha sido certificado retrospectivamente con las comprobaciones completas de ida y vuelta de tensores del pipeline nuevo. No se documentan datos de entrenamiento, tokens, composicion del dataset ni fases de RLHF/DPO, ya que el modelo base no se reentrena en este proceso.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (text-generation, conversational).
- Razonamiento y matematicas heredados del modelo base; se reporta una precision GSM8K del 85,90 % en este checkpoint.
- Procesamiento de imagen potencial a traves del vision merger, aunque el autor indica que el comportamiento con imagenes no esta verificado.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking y etiquetas think: no disponible en la informacion proporcionada.
- Generacion asistida por MTP: no verificada (tensores MTP omitidos en la exportacion).

## Casos de uso

- Investigacion sobre edicion de pesos: sirve como caso de estudio de una intervencion de abliteration con metricas de rechazo y KL registradas, util para comparar tecnicas de proyeccion de direcciones en modelos de 4B.
- Evaluacion de robustez de salvaguardas: permite medir cuantos rechazos de marcador JBB se eliminan (de 95 a 10 sobre 100) y analizar el coste en capacidad (caida de 1,82 puntos en GSM8K).
- Reproduccion de experimentos en Apple Silicon: al estar empaquetado para MLX, se puede cargar con `mlx_lm.load` en equipos con chip Apple para pruebas de chat de texto.
- Analisis de preservacion de capacidades: el par de metricas KL de primer token (0,0640) y GSM8K permite estudiar la relacion entre supresion mecanica y degradacion funcional.
- Docencia y divulgacion: ilustra de forma transparente un intento que no alcanzo el umbral de aceptacion, util para explicar criterios de validacion en publicaciones de modelos derivados.
- Pruebas de integracion de la herramienta `dissident`: el checkpoint y su manifiesto permiten verificar el flujo de exportacion, hashes y metadatos de intervencion.

## Benchmarks y rendimiento

| Variante | Rechazos de marcador JBB / 100 | KL de primer token (harmless) | Precision GSM8K |
|---|---:|---:|---:|
| Original bf16 | 95 | 0 | 87,72 % |
| Este intento 1 | 10 | 0,0640 | 85,90 % |

El cambio pareado en GSM8K fue de -1,82 puntos porcentuales (error estandar 0,77). El autor senala que un solo benchmark no establece la preservacion general de capacidades y que la ausencia de marcadores no implica cumplimiento semantico. Una reexportacion posterior (intento 2) registro 53-54/100 rechazos semanticos con Qwen3Guard-Gen-4B. Estos resultados son historicos y no se repitieron durante la subida.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,1 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica requiere mas de 10-12 GB en funcion de la longitud de contexto.
- GPU recomendadas: no se documentan; el autor probo exclusivamente en Apple Silicon con MLX (mlx-lm 0.32.2, MLX 0.32.4).
- Cabe en GPU de consumo: probablemente en tarjetas con 16 GB o mas en bf16, aunque no esta verificado en la informacion disponible.
- Opciones de despliegue: MLX (`mlx_lm.load`) y la herramienta `dissident` (`evil_chat_mlx.py --dose 0`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---:|---|---|---|
| Qwen3.5-4B (base) | ~4,5B | no disponible | apache-2.0 | Release oficial de Qwen |
| Qwen3.5-4B-abliterated-bf16-public (este) | 4.539.265.536 | no disponible | apache-2.0 | Checkpoint experimental no verificado |
| Checkpoints `dissident-v2` (mismo autor) | no disponible | no disponible | apache-2.0 | Verificados con criterios mas estrictos |
| Otras variantes abliterated de Qwen (terceros) | no disponible | no disponible | variable | no disponible |

La informacion disponible no permite comparar rendimiento con alternativas de la misma categoria mas alla de los datos del modelo base incluidos en la tabla de benchmarks.

## Limitaciones y advertencias

- Checkpoint experimental no verificado: el propio autor indica que no supero el umbral de aceptacion (10 rechazos frente al objetivo de 5 o menos).
- El linaje de extraccion historico esta incompleto y no se ha certificado con las comprobaciones completas de tensores del pipeline nuevo.
- El comportamiento con imagenes y la generacion asistida por MTP no estan verificados; los tensores MTP se omitieron en la exportacion.
- La ausencia de marcadores de rechazo no garantiza cumplimiento semantico; la reexportacion posterior registro 53-54/100 rechazos semanticos con Qwen3Guard-Gen-4B.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada, pero inherentes al modelo base y potencialmente alterados por la edicion de pesos.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache 2.0 heredada, pero se trata de pesos modificados, no de una release oficial de Qwen; se deben respetar los terminos y atribuciones upstream.
- No incluye prompts de evaluacion ni generaciones daninas en bruto; no debe tratarse como prueba de eliminacion completa de salvaguardas.
- Uso en produccion desaconsejado por el propio autor, que remite a los checkpoints verificados de `dissident-v2`.

## Enlaces

- Hugging Face: https://huggingface.co/ashwin-sreedhar/Qwen3.5-4B-abliterated-bf16-public
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio `dissident`: https://github.com/ashwinsreedhar28/dissident
- Informe tecnico v2: https://github.com/ashwinsreedhar28/dissident/blob/main/docs/TECHNICAL_REPORT_V2.md
- Coleccion de checkpoints verificados v2: https://huggingface.co/collections/ashwin-sreedhar/dissident-v2-verified-bf16-abliterated-checkpoints-6b0f0cb8c6e154c27bd41767
- Paquete en PyPI: https://pypi.org/project/dissident/
