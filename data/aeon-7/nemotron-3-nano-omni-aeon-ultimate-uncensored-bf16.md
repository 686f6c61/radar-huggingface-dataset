# AEON-7/Nemotron-3-Nano-Omni-AEON-Ultimate-Uncensored-BF16

## Resumen

Nemotron-3-Nano-Omni-AEON-Ultimate-Uncensored-BF16 es una variante "abliterated" (eliminacion de la direccion de rechazo en el espacio residual) del modelo multimodal de NVIDIA Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16, publicada por el usuario independiente AEON-7. El modelo base combina una arquitectura hibrida NemotronH (Mamba2 + atencion + mezcla de expertos con 128 expertos), una torre de vision C-RADIOv2-H y un codificador de audio Parakeet, lo que le permite procesar texto, imagen y audio de forma nativa (pipeline any-to-any). El autor aplica una ortogonalizacion de subespacio de rechazo de 12 dimensiones sobre 5 capas, 3 posiciones de token y 2 modos de razonamiento, preservando intactos los tensores multimodales.

La relevancia de esta publicacion es doble: por un lado demuestra que la tecnica de abliteration es aplicable a arquitecturas hibridas Mamba+MoE, algo que el autor presenta como el primer caso publico conocido en esta familia; por otro lado, el propio autor la etiqueta como version alpha experimental y advierte de degradaciones reales en conversacion multi-turno y en la generacion de bloques de razonamiento que no cierran. Con 33.015.632.214 parametros totales y un repo de 66,1 GB en BF16, esta pensada para experimentacion e investigacion mas que para produccion.

El modelo se distribuye bajo el NVIDIA Open Model Agreement (no es una licencia open source permisiva) y esta orientado principalmente al ingles. Su interes practico esta en entornos donde se necesita un modelo multimodal con razonamiento y tool calling sin las restricciones de rechazo del modelo original, aceptando el riesgo de artefactos de generacion documentados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NemotronH hibrida: Mamba2 + atencion + MoE de 128 expertos; torre de vision C-RADIOv2-H; codificador de audio Parakeet |
| Parametros totales | 33.015.632.214 (33,0 B) |
| Parametros activos | no disponible (modelo MoE con 128 expertos; el autor no publica el numero exacto de parametros activos) |
| Longitud de contexto | no disponible (la model card etiqueta long-context pero no especifica el valor) |
| Tipos de cuantizacion | BF16 (esta variante); NVFP4 (variante hermana `-NVFP4`); otras no disponibles |
| Idiomas soportados | en (ingles) |
| Licencia | nvidia-open-model-agreement (etiquetada como `other`) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es NemotronH, un diseno hibrido que intercala capas de espacio de estados Mamba2 con capas de atencion clasica y una mezcla de expertos de 128 expertos, complementado con una torre de vision C-RADIOv2-H y un codificador de audio Parakeet. Esta combinacion permite un pipeline any-to-any (texto, imagen, audio) con un coste de atencion reducido en secuencias largas gracias a las capas Mamba2. La model card menciona tambien soporte de chunked-prefill y prefix-caching, lo que apunta a un diseno pensado para servir en produccion con vLLM.

Sobre el entrenamiento del modelo base no se aportan datos en la informacion disponible: no se especifica el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. Lo que si se detalla es el proceso de abliteration aplicado por AEON-7: identificacion de una direccion dominante de rechazo en el flujo residual en las capas 17, 24, 31, 38 y 45, con puntuaciones de separacion entre 3,9 y 4,9 (estadistico tipo d de Cohen) entre distribuciones de prompts daninos e inofensivos; el pico se localiza en la capa 24, posicion -4 de la secuencia. La ortogonalizacion se aplica en 12 dimensiones sobre 5 capas, 3 posiciones de token y 2 modos de pensamiento (thinking activado y desactivado). El autor reporta que los 1.106 tensores de vision, audio, conectores y proyecciones son byte-identicos al checkpoint base, por lo que las rutas de inferencia multimodal quedan garantizadas sin cambios.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento (etiquetas think) activable o desactivable.
- Generacion y depuracion de codigo, aritmetica multi-paso y recall factual.
- Vision: comprension de imagenes mediante la torre C-RADIOv2-H (preservada bit-exacta respecto al base).
- Audio: transcripcion y comprension de audio mediante el codificador Parakeet (preservado bit-exacto).
- Tool calling y function calling, con etiquetas de la model card que lo declaran compatible con flujos agenticos.
- Capacidades agenticas y razonamiento multi-paso dentro de un mismo turno.
- Multilingue limitado al ingles segun el campo `language` del repo.
- Eliminacion de rechazos: el autor reporta ~0 % de rechazo residual con thinking activado y ~3 % con thinking desactivado sobre una muestra de 100 prompts daninos.

## Casos de uso

- Investigacion sobre alineacion y abliteration: el modelo sirve como artefacto de estudio para medir como la eliminacion de la direccion de rechazo afecta al razonamiento y a la coherencia en arquitecturas hibridas Mamba+MoE.
- Procesamiento multimodal de documentos con audio e imagen: al conservar intactos los encoders de vision y audio, se puede usar para extraer informacion de capturas, graficos o transcripciones en un mismo pipeline.
- Generacion de codigo en entornos controlados: el soporte de tool calling y las capacidades de codigo permiten integrarlo en asistentes de desarrollo internos, siempre que se valide la salida por los artefactos de generacion documentados.
- Prototipado de agentes autonomos: la combinacion de razonamiento multi-paso, tool calling y contexto largo (etiquetado como long-context) lo hace util para cadenas de acciones en laboratorio, no para produccion sin supervision.
- Analisis de contenido sin filtros de rechazo: util en investigacion de seguridad, red teaming o analisis de textos sensibles donde el modelo base rechazaria la peticion.
- Despliegue en hardware Blackwell/DGX Spark: el autor publica una imagen de contenedor vLLM especifica para sm_121a, lo que facilita probar el modelo en ese hardware concreto.
- Experimentacion con cuantizacion NVFP4: la variante hermana permite comparar el impacto de FP4 en la calidad de generacion frente a BF16 en GPUs Blackwell.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta metricas internas de rechazo (~0 % con thinking activado, ~3 % sin thinking sobre 100 prompts daninos) y afirma que las comprobaciones puntuales de aritmetica, codigo, traduccion, analogias, recall factual y escritura creativa coinciden token a token con el modelo base, sin aportar cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 66 GB solo para pesos (33,0 B parametros x 2 bytes), mas overhead de KV cache y activaciones; en la practica se necesita un nodo con 80 GB o mas por GPU.
- La variante NVFP4 del mismo autor reduce el peso a aproximadamente un tercio (~22 GB), lo que la hace viable en GPUs Blackwell de gama alta con menos memoria.
- GPUs recomendadas: H100 80 GB, A100 80 GB, y especificamente Grace Blackwell / DGX Spark (sm_121a) para la que el autor publica imagen de contenedor.
- En GPU de consumo: no cabe en BF16 en ninguna consumer GPU actual (RTX 4090 con 24 GB queda muy lejos); la variante NVFP4 podria intentarse en Blackwell de consumo con memoria suficiente, sin garantia del autor.
- Opciones de despliegue: vLLM (soporte declarado, con chunked-prefill y prefix-caching), imagen Docker `ghcr.io/aeon-7/vllm-nemotron-omni-aeon-ultimate:v1` para DGX Spark; transformers como libreria base. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Estado |
|---|---|---|---|---|---|
| AEON-7/Nemotron-3-Nano-Omni-AEON-Ultimate-Uncensored-BF16 | 33,0 B (MoE, 128 expertos) | no disponible | texto, imagen, audio | nvidia-open-model-agreement | alpha experimental |
| nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16 (base) | 33,0 B (MoE, 128 expertos) | no disponible | texto, imagen, audio | nvidia-open-model-agreement | estable |
| AEON-7/Nemotron-3-Nano-Omni-AEON-Ultimate-Uncensored-NVFP4 | 33,0 B (MoE, 128 expertos) | no disponible | texto, imagen, audio | nvidia-open-model-agreement | alpha experimental, cuantizado |

No se dispone de datos de benchmarks para establecer una comparacion de rendimiento con alternativas de otros fabricantes; la comparacion se limita a parametros, modalidades y licencia.

## Limitaciones y advertencias

- Version alpha experimental: el propio autor advierte que el rendimiento en chat real puede degradarse notablemente respecto al modelo base.
- Bucles de razonamiento: aproximadamente 10 de cada 100 prompts en el banco interno producen frases repetidas dentro de bloques think que nunca se cierran, generando respuestas vacias o repetitivas.
- Degradacion en conversacion multi-turno: las pruebas de un solo turno pasan limpiamente, pero el autor reconoce que el chat sostenido muestra fallos que sus bancos automatizados no detectan.
- Artefactos amplificados por cuantizacion: la variante NVFP4 anade ruido FP4 que agrava los problemas anteriores; el autor recomienda usar primero la variante BF16.
- Sesgos: no documentados en la informacion disponible; al derivar de un modelo entrenado principalmente en ingles, es esperable un sesgo linguistico y cultural hacia ese idioma.
- Riesgo de alucinacion: no cuantificado; la eliminacion de la direccion de rechazo no elimina la tendencia a inventar hechos.
- Idioma: solo ingles declarado; el rendimiento en castellano no esta evaluado.
- Licencia: NVIDIA Open Model Agreement, no es una licencia open source permisiva; el uso comercial esta sujeto a los terminos de NVIDIA y a la naturaleza derivada del modelo base.
- La eliminacion de rechazos implica que el modelo puede generar contenido danino sin filtros; su uso en produccion requiere supervision y filtros externos.
- No se especifica la longitud de contexto real, lo que impide planificar cargas de trabajo de contexto largo con precision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AEON-7/Nemotron-3-Nano-Omni-AEON-Ultimate-Uncensored-BF16
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16
- Repositorio GitHub del autor (guia de despliegue): https://github.com/AEON-7/Nemotron-3-Nano-Omni-AEON-Ultimate-Uncensored
- Runbook DGX Spark: https://github.com/AEON-7/Nemotron-3-Nano-Omni-AEON-Ultimate-Uncensored/blob/main/docs/dgx-spark-setup.md
- Imagen de contenedor vLLM: ghcr.io/aeon-7/vllm-nemotron-omni-aeon-ultimate:v1
- Licencia NVIDIA Open Model Agreement: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
- Paper de referencia citado en los tags (arXiv:2406.11717): https://arxiv.org/abs/2406.11717
- Discusiones del modelo (reporte de fallos): https://huggingface.co/AEON-7/Nemotron-3-Nano-Omni-AEON-Ultimate-Uncensored-BF16/discussions
