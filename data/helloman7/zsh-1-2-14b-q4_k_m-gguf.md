# helloman7/ZSH-1.2-14B-Q4_K_M-GGUF

## Resumen

ZSH-1.2-14B-Q4_K_M-GGUF es la version cuantizada a formato GGUF del modelo ZSH-1.2-14B, publicada por el usuario helloman7 en Hugging Face. Se trata de una conversion automatica realizada con la herramienta GGUF-my-repo de ggml.ai a partir del checkpoint original en safetensors, con el objetivo de permitir la inferencia en CPU y GPU de consumo mediante llama.cpp. El modelo base es un transformer denso de aproximadamente 14.770 millones de parametros, etiquetado por el autor como derivado de la familia Qwen2.5 y marcado como "abliterated" y "uncensored", lo que indica que se ha aplicado una tecnica de ablacion de direcciones de rechazo para reducir las negativas del modelo.

La relevancia de esta publicacion es limitada pero practica: ofrece un artefacto listo para ejecutar en hardware modesto mediante cuantizacion de 4 bits (Q4_K_M), sin necesidad de descargar el checkpoint completo en precision alta. El repositorio ocupa 9,0 GB y esta bajo licencia Apache 2.0, lo que facilita su uso comercial, aunque el autor no aporta documentacion tecnica propia mas alla de las instrucciones de uso con llama.cpp.

No se dispone de informacion sobre el proceso de entrenamiento, la composicion del dataset ni los resultados de evaluacion. La model card se limita a reproducir la plantilla generada automaticamente por GGUF-my-repo, remitiendo al modelo original para mas detalles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5, segun tags del autor) |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (el ejemplo de la model card usa -c 2048) |
| Tipos de cuantizacion | Q4_K_M (esta publicacion); otras variantes no disponibles en este repo |
| Idiomas soportados | en (segun metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico fichero zsh-1.2-14b-q4_k_m.gguf) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la etiqueta "qwen2.5" incluida por el autor, lo que sugiere una estructura de transformer decoder-only con atencion causal, probablemente con RoPE y normalizacion RMSNorm, coherente con la familia Qwen2.5. El modelo base ZSH-1.2-14B ha sido sometido a un proceso de "abliteration", una tecnica que identifica y elimina las direcciones de activacion asociadas al rechazo de peticiones, de modo que el modelo resultante responde con menor frecuencia con negativas. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste supervisado.

La publicacion que nos ocupa es exclusivamente una conversion de formato: el checkpoint original en safetensors se ha transformado a GGUF y cuantizado a Q4_K_M mediante llama.cpp. No se aporta informacion sobre innovaciones tecnicas adicionales, decodificacion especulativa, atencion lineal ni mecanismos de razonamiento extendido.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Generacion de codigo, segun la etiqueta "code" del autor (sin datos que cuantifiquen su rendimiento).
- Respuestas con menor tasa de rechazo gracias a la ablacion aplicada al modelo base.
- Inferencia en CPU y GPU mediante llama.cpp, con soporte para servidor compatible con la API de OpenAI a traves de llama-server.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues: solo se declara ingles; no hay evidencia de soporte fiable de otros idiomas.

## Casos de uso

- Prototipado local de asistentes conversacionales: el fichero GGUF Q4_K_M permite ejecutar un modelo de 14B en un portatil o estacion de trabajo con GPU de consumo, usando llama-server como backend compatible con la API de OpenAI para integrarlo en aplicaciones existentes.
- Generacion de codigo en entornos sin conectividad: al estar etiquetado como modelo de codigo y poder ejecutarse completamente en local, sirve para autocompletar o explicar fragmentos en maquinas aisladas o con requisitos de privacidad estrictos.
- Experimentacion con tecnicas de abliteration: investigadores que estudien el efecto de la ablacion de direcciones de rechazo pueden usar este checkpoint cuantizado para comparar tasas de negativa frente al modelo original sin necesidad de infraestructura de gran escala.
- Despliegue en contenedores ligeros: el formato GGUF y el binario llama-server facilitan empaquetar el modelo en imagenes Docker pequenas para demos o entornos de pruebas internos.
- Filtrado y reescritura de texto en ingles: tareas de resumen, reformulacion o clasificacion simple pueden ejecutarse por lotes en CPU con latencia aceptable para volumenes moderados.
- Base para ajuste fino ligero posterior: aunque este artefacto es de inferencia, el modelo base en safetensors puede servir de punto de partida para LoRA o QLoRA; la version GGUF es util para validar rapidamente el comportamiento antes de invertir en entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 9-10 GB con Q4_K_M (el repositorio pesa 9,0 GB); se recomienda reservar margen adicional para el contexto KV cache.
- GPU recomendadas: RTX 3090, RTX 4090, RTX 4080, A100 o H100 para mayor throughput; tambien funciona en GPU con 12 GB o mas segun longitud de contexto.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas de VRAM; en configuraciones de 8 GB puede requerir offloading parcial a CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (importando el GGUF), y cualquier frontend compatible con GGUF; no se documenta soporte directo de vLLM o TGI para este formato.
- Latencia y throughput: no disponibles; dependen del hardware y de la longitud de contexto configurada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ZSH-1.2-14B-Q4_K_M-GGUF | 14,77B | no disponible | GGUF Q4_K_M | Apache 2.0 | Abliterated, solo ingles declarado |
| Qwen2.5-14B-Instruct (referencia de familia) | 14,7B | 32.768 tokens (segun documentacion publica de Qwen) | safetensors, GGUF | Apache 2.0 | Modelo original con alineacion estandar |
| Modelos abliterated de 13-14B de la comunidad | ~13-14B | variable | GGUF | variable | Sin evaluacion estandarizada publicada |

La comparacion con Qwen2.5-14B-Instruct se basa en la etiqueta de familia indicada por el autor; no se dispone de datos que confirmen equivalencia exacta de arquitectura ni de rendimiento tras la ablacion.

## Limitaciones y advertencias

- La ablacion de rechazo puede degradar la coherencia y aumentar respuestas inapropiadas; no se han publicado evaluaciones que midan este efecto.
- Riesgo elevado de alucinacion: no hay benchmarks ni documentacion de alineacion que respalden la fiabilidad factual.
- Idiomas: solo se declara ingles; el uso en castellano no esta soportado oficialmente.
- Longitud de contexto no documentada; el ejemplo de la model card usa 2048 tokens, muy por debajo de lo habitual en la familia Qwen2.5, por lo que conviene validar el comportamiento en contextos largos antes de usarlo en produccion.
- Ausencia total de evaluaciones de seguridad: al ser un modelo "uncensored", puede generar contenido no apto para aplicaciones dirigidas al publico general.
- Aunque la licencia es Apache 2.0, el autor no ofrece garantias sobre el origen de los datos de entrenamiento del modelo base; conviene revisar la model card original antes de un uso comercial.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/helloman7/ZSH-1.2-14B-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/helloman7/ZSH-1.2-14B
- Herramienta de conversion GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
