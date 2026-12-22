# instavm/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse-Glimmer-1.5-30B-GGUF es la version cuantizada en formato GGUF del modelo multimodal Muse Glimmer 1.5 30B de Meta, publicada por el usuario instavm. El modelo original es un modelo de imagen-texto a texto (pipeline image-text-to-text) orientado a inferencia conversacional local con soporte de tool calling. Esta cuantizacion concreta emplea precision mixta con una media de 2,72 bits por peso, lo que permite ejecutar un modelo de aproximadamente 27,85 mil millones de parametros en GPUs con 12 GB o mas de VRAM.

La relevancia de esta ficha radica en que reduce el peso del modelo a 9,47 GB (IQ2_XS) mas 1,66 GB del proyector de vision (Q4_K_M), con un total de 11,13 GB, haciendo viable la inferencia multimodal en hardware de consumo. La cuantizacion fue producida con la matriz de importancia (imatrix) y el BF16 GGUF de Unsloth, y se ha probado con CUDA mediante llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal de imagen-texto a texto; arquitectura interna no detallada en la informacion proporcionada) |
| Parametros totales | 27.854.794.240 (aproximadamente 30B segun la nomenclatura del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens en los comandos de ejemplo de la model card (contexto maximo del modelo base no disponible) |
| Tipos de cuantizacion | IQ2_XS (base, media de 2,72 bits por peso), IQ3_XXS (52 proyecciones down de feed-forward y proyecciones gate/up de los ultimos seis bloques), Q4_K (claves y valores de atencion), Q4_K_M (proyector de vision mmproj) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors no disponible en este repositorio |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (tipo de transformer, atencion, composicion del dataset o proceso de entrenamiento). Si se indica que Muse Glimmer 1.5 30B es un modelo multimodal de imagen-texto a texto con capacidades conversacionales y de tool calling, y que el proyector de vision se distribuye como archivo mmproj independiente en formato GGUF (Q4_K_M), lo que confirma una arquitectura con un modulo de proyeccion visual acoplado al modelo de lenguaje.

En cuanto a la cuantizacion, instavm utilizo el BF16 GGUF y la matriz de importancia de Unsloth para generar los pesos. La precision es mixta: el archivo IQ2_XS identifica la cuantizacion base, pero 52 proyecciones down de feed-forward y las proyecciones gate y up de los ultimos seis bloques se elevan a IQ3_XXS, y las claves y valores de atencion usan Q4_K. El proyector de vision Q4_K_M se toma sin cambios de Unsloth; se advierte que los proyectores de versiones anteriores de Glimmer son incompatibles con Glimmer 1.5. No se dispone de datos sobre tokens de entrenamiento, RLHF, DPO ni innovaciones tecnicas del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes (image-text-to-text) mediante el proyector de vision mmproj.
- Soporte de tool calling / function calling (segun las etiquetas de la model card).
- Capacidades multimodales: entrada de imagen y texto, salida de texto.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Soporte de plantilla de chat Jinja en llama.cpp (flag `--jinja`).
- No se documentan capacidades de audio, generacion de imagen ni modo de razonamiento explicito (etiquetas think no mencionadas).

## Casos de uso

- Asistente conversacional local con vision: ejecutar un chatbot que recibe imagenes y texto en un equipo con GPU de 12 GB o mas, usando llama-server con el proyector mmproj y un contexto de 8.192 tokens.
- Analisis de documentos escaneados o capturas de pantalla: el modelo puede describir o extraer informacion de imagenes adjuntas, limitando cada imagen a 512 tokens con `--image-max-tokens 512`.
- Automatizacion con tool calling: integrar el modelo en un agente que invoque funciones externas gracias a su soporte de function calling y a la plantilla Jinja de llama.cpp.
- Prototipado en estaciones de trabajo sin GPU de datacenter: la cuantizacion IQ2_XS cabe en GPUs de consumo de 12 GB, permitiendo pruebas de modelos de 30B en local.
- Inferencia en entornos con restricciones de memoria: al ocupar 11,13 GB en disco y usar KV cache de 8 bits (`-ctk q8_0 -ctv q8_0`), es adecuado para portatiles con GPU dedicada o servidores pequenos.
- Despliegue mediante API compatible con endpoints: el servidor de llama.cpp expone una interfaz HTTP en `http://127.0.0.1:8080` que puede consumirse desde aplicaciones cliente.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir el impacto de la precision mixta (2,72 bits por peso) frente al modelo base en tareas de texto y vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 12 GB o mas para el modelo de lenguaje (IQ2_XS, 9,47 GB) mas el proyector de vision (1,66 GB); se recomienda margen adicional para contexto, procesamiento de imagen y buffers de ejecucion.
- GPU recomendadas: no se especifican modelos concretos; la model card indica GPUs con 12 GB o mas de VRAM y pruebas con CUDA.
- Cabe en GPU de consumo: si, en GPUs con al menos 12 GB de VRAM (categoria de RTX 3060 12 GB, RTX 4070 y superiores, segun el requisito declarado).
- Opciones de despliegue: llama.cpp (llama-server, con soporte CUDA y vision para Glimmer 1.5), descarga via `hf download` o `llama-server -hf`; no se mencionan vLLM, Ollama ni TGI.
- Configuracion recomendada: `-ngl 99 -fa on -ctk q8_0 -ctv q8_0 -b 512 -ub 128 --image-max-tokens 512 --mmproj-offload`, con `-ot '^token_embd\.weight$=CUDA0' --fit off` para colocacion optimizada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| instavm/Muse-Glimmer-1.5-30B-GGUF | 27,85B | 8.192 (ejemplo) | GGUF IQ2_XS + mmproj Q4_K_M | Apache 2.0 | Cuantizacion de 2,72 bits por peso; multimodal |
| meta-models/Muse-Glimmer-1.5-30B | 30B (nomenclatura) | no disponible | no disponible | Apache 2.0 (segun el repositorio cuantizado) | Modelo base sin cuantizar |
| unsloth/Muse-Glimmer-1.5-30B-GGUF | no disponible | no disponible | GGUF BF16 | no disponible | Fuente del BF16 y de la imatrix usados por instavm |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de bajo bit (media de 2,72 bits por peso) puede reducir la precision respecto al modelo original; la propia model card lo advierte.
- Los proyectores de vision de versiones anteriores de Glimmer son incompatibles con Glimmer 1.5; debe usarse el mmproj Q4_K_M incluido.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validacion comunitaria es minima.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE de modificaciones incluido en el repositorio.
- El contexto de 8.192 tokens aparece en los comandos de ejemplo, no como limite maximo confirmado del modelo base.
- La inferencia con vision requiere compilar llama.cpp con soporte especifico para Glimmer 1.5 (PR 35153), lo que puede limitar la compatibilidad con versiones estandar.
- No se dispone de informacion sobre el rendimiento en produccion, latencia ni estabilidad bajo carga.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/instavm/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Configuracion de generacion de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/generation_config.json
- Perfil del autor: https://huggingface.co/instavm
- BF16 GGUF e imatrix de Unsloth: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF/tree/3fd47b689ebdc2e160b537717cae869a85e1811a
- Pull request de llama.cpp con soporte de vision para Glimmer 1.5: https://github.com/ggml-org/llama.cpp/pull/35153
- Licencia: https://huggingface.co/instavm/Muse-Glimmer-1.5-30B-GGUF/blob/main/LICENSE
- Aviso de modificaciones: https://huggingface.co/instavm/Muse-Glimmer-1.5-30B-GGUF/blob/main/NOTICE
- Checksums SHA-256: https://huggingface.co/instavm/Muse-Glimmer-1.5-30B-GGUF/blob/main/SHA256SUMS
