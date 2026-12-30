# gatilin/magi-2-dit-io-adapters

## Resumen
`gatilin/magi-2-dit-io-adapters` es un componente del modelo multimodal base `sand-ai/MAGI-2`, desarrollado por el autor independiente gatilin y distribuido bajo la MAGI Model Community License. No es un modelo generativo completo, sino un subconjunto extraido del checkpoint: agrupa los ocho tensores de pre-adaptador y post-adaptador del primer shard del Diffusion Transformer (DiT) de MAGI-2, que gestionan la entrada y salida de las modalidades video, audio y texto.

El modulo incluye las proyecciones de embedding de 48 canales de video, 64 canales de audio y 5.120 canales de texto, las cabezas de salida de video y audio, y el auxiliar Fourier RoPE sin parametros. Con 131.407.872 parametros en `torch.float32` (profundidad de proyeccion 24.576, resultado de cuatro streams residuales de 6.144), el objetivo es permitir inspeccionar, reutilizar o verificar la interfaz de entrada y salida de MAGI-2 sin cargar los 41 shards del checkpoint completo.

La relevancia practica es acotada pero util: sirve como pieza aislada para experimentar con adaptadores de modalidad en un pipeline DiT, hacer pruebas unitarias de la interfaz de embeddings y validar compatibilidad de pesos. El autor advierte que no se ha realizado ninguna evaluacion de calidad generativa de extremo a extremo; solo se han hecho comprobaciones deterministas de tensores y forward.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT); subconjunto de adaptadores de entrada/salida del primer shard de MAGI-2 |
| Parametros totales | 131.407.872 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (almacenamiento en torch.float32) |
| Idiomas soportados | no disponible |
| Licencia | MAGI Model Community License (licencia "other"; uso no comercial sin autorizacion previa) |
| Formato de pesos | safetensors (8 tensores, 0,5 GB de repo) |

## Arquitectura y entrenamiento
El componente contiene los ocho tensores de entrada y salida del DiT de MAGI-2, con los que se construye la interfaz de adaptadores de modalidad: embeddings de video (48 canales), audio (64 canales) y texto (5.120 canales), junto con cabezas de salida para video y audio y un auxiliar Fourier RoPE sin parametros (con la media y desviacion estandar del audio incluidas por separado). Los canales latentes siguen el layout `[L, 64]` y los IDs de modalidad 0, 1 y 2 corresponden a video, audio y texto, respectivamente.

La anchura de proyeccion es de 24.576, resultado de cuatro streams residuales de 6.144. Los pesos se extrajeron del primer shard del checkpoint `sand-ai/MAGI-2`, manteniendo las claves de tensor originales y los bytes de shard sin modificar. No se incluyen las 40 capas de transformer, ni los encoders upstream, ni los codecs. No hay informacion sobre datos de entrenamiento, procesos de RLHF/DPO ni innovaciones de entrenamiento del modelo base en la informacion disponible; debe consultarse la documentacion de `sand-ai/MAGI-2`. El ejemplo de uso es unicamente una comprobacion de interfaz: `model.embed(...)` y `model.project(...)` sobre tensores en CPU, con `torch.inference_mode()`.

## Capacidades
- Proyeccion de embeddings multimodales de entrada para video (48 canales), audio (64 canales) y texto (5.120 canales) en un espacio comun de 24.576 dimensiones.
- Proyeccion de salida hacia cabezas de video y audio.
- Soporte de IDs de modalidad (0=video, 1=audio, 2=texto) y de caracteristicas de texto ordenadas.
- Argumento opcional de tiempo que sobreescribe los primeros 64 canales ocultos, replicando el forward original.
- Auxiliar Fourier RoPE sin parametros.
- Verificaciones deterministas de tensores y forward mediante `verify.py` (sin calidad generativa evaluada).
- No es un modelo generativo autonomo: no genera texto, imagen ni audio por si mismo.

## Casos de uso
- Integracion manual en pipelines DiT experimentales: el modulo permite conectar los embeddings de video, audio y texto a un cuerpo de transformer personalizado con una interfaz de 24.576 dimensiones, util para prototipar variantes de MAGI-2 sin cargar los 41 shards.
- Auditoria y verificacion de pesos: los archivos `manifest.json`, `tensors.json` y `extraction.json` permiten comprobar checksums y la procedencia exacta de cada tensor respecto al checkpoint original.
- Pruebas unitarias de interfaz: `verify.py` ejecuta comprobaciones deterministas de tensores y forward, util en CI/CD de un repositorio de investigacion.
- Analisis de embeddings multimodales: permite extraer representaciones normalizadas de cada modalidad con `model.embed` para estudios comparativos de espacios latentes.
- Anclaje de experimentos de adaptacion: el modulo sirve como referencia fija para comparar adaptadores propios frente a los pesos originales de MAGI-2.
- Formacion y validacion de codificadores de modalidad: puede emplearse como cabezas de salida preentrenadas al entrenar variantes ligeras con congelacion de pesos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que solo se han realizado comprobaciones deterministas de tensores y forward, y que no se ha realizado muestreo difusivo completo ni evaluacion de calidad generativa de extremo a extremo.

## Requisitos de hardware
- VRAM estimada: los 131,4 M de parametros en float32 ocupan aproximadamente 0,5 GB; en float16 o bfloat16, alrededor de 0,26 GB. El repo ocupa 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre; tambien funciona en CPU, como muestra el ejemplo del autor (`device="cpu"`).
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (RTX 40/30/20, GTX 16xx) y en multiples integradas.
- Opciones de despliegue: carga directa con PyTorch mediante `component.load_model`; no se documenta soporte con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje ni un formato GGUF.
- Latencia y throughput: no disponible; el componente solo ejecuta operaciones de embedding y proyeccion sobre tensores pequenos.
- Dependencias: las indicadas en `requirements.txt` del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `gatilin/magi-2-dit-io-adapters` | 131,4 M | no disponible | MAGI Model Community License | Hugging Face (repo de 0,5 GB) | Subconjunto de adaptadores I/O del DiT de MAGI-2 |
| `sand-ai/MAGI-2` | no disponible en la informacion | no disponible | MAGI Model Community License | Hugging Face (41 shards) | Modelo completo del que se extrae el componente |
| `sand-ai/MAGI-2-TurboVAED` | no disponible | no disponible | no disponible | Hugging Face | Decodificador de video por defecto de MAGI-2 |
| `gatilin/lance_wan22_vae` | no disponible | no disponible | no disponible | Hugging Face | VAE Wan2.2 verificado identico a la especificacion de MAGI-2 |

## Limitaciones y advertencias
- Licencia: MAGI Model Community License es de uso no comercial; la seccion III, la seccion V.2 y el anexo 1 aplican a los receptores. El uso comercial, incluido el uso interno por organizaciones comerciales, requiere autorizacion escrita previa y separada.
- No usar los materiales licenciados ni sus salidas para entrenar o mejorar otros modelos de IA sin autorizacion escrita previa, salvo la excepcion de derivados no comerciales de la seccion V.2.
- No es un modelo completo: no incluye las 40 capas de transformer, encoders upstream ni codecs; no puede usarse para generacion de extremo a extremo por si mismo.
- No hay evaluacion de calidad generativa; las pruebas son solo de interfaz y deterministas.
- Alucinacion: no aplica en el sentido habitual, pero el componente no genera texto y no debe evaluarse como LLM.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Idioma y contexto: no disponible; el componente no gestiona idiomas ni ventana de contexto.
- El autor no esta afiliado a Sand AI; no hay respaldo implicito de la empresa.
- Revisar `LICENSE`, `NOTICE` y `THIRD_PARTY_LICENSES.md` antes de descargar o usar.

## Enlaces
- Repositorio del componente: https://huggingface.co/gatilin/magi-2-dit-io-adapters
- Modelo base MAGI-2: https://huggingface.co/sand-ai/MAGI-2
- Checkpoint fuente (shard 1): https://huggingface.co/sand-ai/MAGI-2/blob/b2622a9d6c127c66ca73d28a73fdd7050f9e171c/model-00001-of-00041.safetensors
- Release upstream de MAGI-2: https://huggingface.co/sand-ai/MAGI-2/tree/b2622a9d6c127c66ca73d28a73fdd7050f9e171c
- Implementacion de referencia fijada: https://github.com/SandAI-org/MAGI-2/blob/7d76568cc97cae2c9788b4173a9a31cbf7e2f91c/inference/model/magi2.py
- Decodificador de video por defecto MAGI-2-TurboVAED: https://huggingface.co/sand-ai/MAGI-2-TurboVAED
- VAE Wan2.2 verificado: https://huggingface.co/gatilin/lance_wan22_vae
- Codec de audio EAR: https://huggingface.co/earlab/EAR_VAE
- Vision tower Qwen3.5-27B: https://huggingface.co/gatilin/qwen3-5-27b-vision-encoder
- Encoder de condicionamiento Qwen3.5-27B: https://huggingface.co/Qwen/Qwen3.5-27B
