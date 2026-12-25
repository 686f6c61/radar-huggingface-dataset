# instavm/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse Glimmer 1.5 30B GGUF es una cuantizacion en formato GGUF del modelo multimodal Muse Glimmer 1.5 30B de Meta, realizada por InstaVM para inferencia local de texto y vision en GPUs con 12 GB de VRAM o mas. El modelo base es un modelo de imagen-texto-a-texto con capacidades conversacionales y de tool calling, y esta cuantizacion emplea precision mixta con una media de 2,72 bits por peso, lo que reduce el peso total de los 27.854.794.240 parametros del modelo a 9,47 GB para el modelo de lenguaje mas 1,66 GB para el proyector de vision.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 30B con vision en hardware de consumo mediante llama.cpp, con soporte CUDA y Apple Silicon. La cuantizacion IQ2_XS identifica la cuantizacion base, con proyecciones feed-forward y de atencion en precisiones superiores (IQ3_XXS y Q4_K) para preservar precision en capas criticas. El repo ocupa 11,1 GB en total y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal de Meta; cuantizacion GGUF para llama.cpp) |
| Parametros totales | 27.854.794.240 |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens en la configuracion de ejemplo de llama-server |
| Tipos de cuantizacion | IQ2_XS (modelo de lenguaje, media de 2,72 bits por peso), Q4_K_M (proyector de vision), IQ3_XXS (52 proyecciones down y gate/up de los ultimos seis bloques), Q4_K (claves y valores de atencion) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en esta cuantizacion) |

## Arquitectura y entrenamiento

La informacion disponible corresponde a la cuantizacion, no al entrenamiento del modelo base. El modelo base es Muse Glimmer 1.5 30B de Meta, con pipeline image-text-to-text, lo que indica una arquitectura multimodal que combina un modelo de lenguaje con un proyector de vision. La cuantizacion de InstaVM se genero a partir del BF16 GGUF y la importance matrix de Unsloth, usando precision mixta: el archivo IQ2_XS identifica la cuantizacion base, las 52 proyecciones feed-forward down y las proyecciones gate y up de los ultimos seis bloques usan IQ3_XXS, y las claves y valores de atencion usan Q4_K. El proyector de vision Q4_K_M proviene de Unsloth sin cambios y los proyectores de versiones anteriores de Glimmer son incompatibles con Glimmer 1.5.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que la cuantizacion de bajo bit puede reducir la precision y remite a la model card de Meta para usos previstos y limitaciones.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagenes: el pipeline es image-text-to-text y requiere el proyector mmproj para entradas de imagen.
- Tool calling y function calling, segun los tags de la model card.
- Razonamiento multimodal (texto e imagen combinados).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de contexto de hasta 8.192 tokens en la configuracion de ejemplo.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente conversacional local con vision: el modelo puede gestionar conversaciones multi-turno con imagenes adjuntas usando llama-server con el proyector mmproj, adecuado para entornos donde no se quiere enviar datos a la nube.
- Analisis de documentos e imagenes en estaciones de trabajo: con 12 GB de VRAM, se puede procesar capturas, diagramas o fotos junto con preguntas de texto, limitando cada imagen a 512 tokens.
- Integracion en pipelines de agentes con tool calling: el soporte de function calling permite conectar el modelo a herramientas externas en flujos multi-paso.
- Prototipado de aplicaciones multimodales en Apple Silicon: la cuantizacion esta probada con CUDA y Apple Silicon, lo que facilita el desarrollo en portatiles Mac.
- Atencion al cliente automatizada con contexto de 8.192 tokens: suficiente para historiales de conversacion moderados y documentos de referencia cortos.
- Inferencia en servidor local con API compatible: llama-server expone un endpoint HTTP en 127.0.0.1:8080, util para integrar el modelo en aplicaciones internas sin GPU de datacenter.
- Evaluacion de modelos de 30B en hardware de consumo: util para investigadores que quieren comparar el comportamiento de un modelo de 30B cuantizado a 2,72 bits por peso frente a versiones de mayor precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 12 GB o mas segun la model card; los archivos suman 11,13 GB (9,47 GB el modelo de lenguaje IQ2_XS y 1,66 GB el proyector de vision Q4_K_M), mas memoria adicional para contexto, procesamiento de imagen y buffers de runtime.
- GPU recomendadas: no se especifican modelos concretos; la model card indica GPUs con 12 GB o mas de VRAM.
- Cabe en GPU de consumo: si, en GPUs con 12 GB o mas de VRAM; tambien en Apple Silicon.
- Opciones de despliegue: llama.cpp (llama-server), con build CUDA con soporte de vision para Glimmer 1.5; el comando de ejemplo usa `-ngl 99`, Flash Attention, KV cache en 8 bits (`-ctk q8_0 -ctv q8_0`), `-b 512 -ub 128` y `--image-max-tokens 512`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion de bajo bit (media de 2,72 bits por peso) puede reducir la precision del modelo, segun advierte la propia model card.
- Los proyectores de vision de versiones anteriores de Glimmer son incompatibles con Glimmer 1.5; hay que usar el mmproj Q4_K_M incluido.
- El contexto de ejemplo es de 8.192 tokens; no se especifica si el modelo base soporta contextos mayores.
- Idiomas soportados: no disponible.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplica la advertencia general de modelos de lenguaje.
- Licencia Apache 2.0: permite uso comercial con atribucion y aviso de modificaciones; el repo incluye NOTICE con el aviso de modificacion.
- El comando de ejemplo usa `--fit off` y una colocacion manual de pesos; si hay problemas de memoria, la model card sugiere dejar que llama.cpp elija la colocacion automatica.
- La configuracion de generacion de Meta usa temperature 1.0, top-p 0.95 y top-k 64.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/instavm/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Configuracion de generacion de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/generation_config.json
- BF16 GGUF e importance matrix de Unsloth: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF/tree/3fd47b689ebdc2e160b537717cae869a85e1811a
- PR de llama.cpp con soporte de vision para Glimmer 1.5: https://github.com/ggml-org/llama.cpp/pull/35153
- Licencia: https://huggingface.co/instavm/Muse-Glimmer-1.5-30B-GGUF/blob/main/LICENSE
- Aviso de modificacion: https://huggingface.co/instavm/Muse-Glimmer-1.5-30B-GGUF/blob/main/NOTICE
- Checksums SHA-256: https://huggingface.co/instavm/Muse-Glimmer-1.5-30B-GGUF/blob/main/SHA256SUMS
