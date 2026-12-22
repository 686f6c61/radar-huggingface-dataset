# kaitchup/NemoChonk-Nano-95B-A7B-Preview-dondon-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-dondon-GGUF es una cuantizacion GGUF de precision mixta del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano Preview), un modelo MoE de 95.192.439.567 parametros totales con aproximadamente 7.000 millones de parametros activos por token. La publica kaitchup, que tambien es autor de la herramienta de despliegue kaiLLM, en dos variantes: Q3_K_S (44,0 GB de VRAM en pesos) y Q2_K_S (36,0 GB de VRAM).

El objetivo de la cuantizacion es reducir el requisito de memoria del modelo base manteniendo alta fidelidad respecto al original. Para ello se conservan en alta precision las capas sensibles (atencion, expertos compartidos y embeddings) y se combinan tensores nativos MXFP4 con cuantizacion IQ3/IQ2 en los expertos enrutados del MoE. El resultado son checkpoints de un solo archivo ejecutables en llama.cpp y kaiLLM, con el embedding de tokens (1,61 GB) fijado en RAM del sistema en lugar de VRAM.

Es relevante porque permite ejecutar en local un modelo de 95.000 millones de parametros con contexto de 262.144 tokens en GPUs de 36-44 GB, algo impracticable con los pesos en precision completa. La evaluacion reportada por el autor muestra una fidelidad muy alta frente al modelo oficial: KL@10 de 0,0125 y EAR@10 del 96,43 % en Q3_K_S, y 89,4 % en GPQA Diamond.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), familia Mistral 5 |
| Parametros totales | 95.192.439.567 (segun metadatos del Hub) |
| Parametros activos | ~7.000 millones (denominacion A7B del modelo base) |
| Longitud de contexto | 262.144 tokens (segun configuracion de despliegue reportada) |
| Tipos de cuantizacion | GGUF Q3_K_S y Q2_K_S, con mezcla de MXFP4 nativo, IQ3 e IQ2 en expertos enrutados |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" con nombre propio) |
| Formato de pesos | GGUF (archivo unico, llama.cpp / kaiLLM) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mezcla de expertos (MoE) de la familia Mistral 5, con 95.192.439.567 parametros totales y ~7.000 millones activos por token. La model card de la cuantizacion no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden al modelo base y no estan disponibles en la informacion proporcionada.

La innovacion tecnica de esta ficha es el esquema de cuantizacion por capas. Las capas de atencion, los expertos compartidos y los embeddings se mantienen en alta precision, mientras que los 56 expertos enrutados se reparten entre MXFP4 nativo (con activaciones de 8 bits automaticas en GPU Blackwell) y cuantizacion IQ3/IQ2: 28 de 56 expertos en MXFP4 en Q3_K_S y 13 de 56 en Q2_K_S. El embedding de tokens (1,61 GB) se mantiene en RAM del sistema mediante la opcion `-ot token_embd.weight=CPU` de llama.cpp, de modo que no consume VRAM. La model card incluye mapas de calor de precision por capa para ambas variantes.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento de largo alcance y modo de razonamiento configurable (`reasoning_effort="high"` en la evaluacion de GPQA Diamond).
- Generacion de codigo, incluida programacion 3D (dominio voxel-dev evaluado).
- Contexto largo de hasta 262.144 tokens en el despliegue de kaiLLM.
- Soporte de tool calling y function calling mediante los parsers de Mistral en el servidor (flag `--enable-auto-tool-choice`).
- Capacidad de agente multi-paso mediante el parser de razonamiento y de llamadas a herramientas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Razonamiento cientifico y preguntas de dominio experto: el checkpoint Q3_K_S obtiene un 89,4 % en GPQA Diamond, por lo que es adecuado para asistentes de investigacion que necesitan responder preguntas de fisica, quimica y biologia con razonamiento explicito y contexto de 262.144 tokens.
- Generacion y revision de codigo en pipelines de CI/CD: el soporte de tool calling y los parsers de Mistral permiten integrarlo en flujos automatizados de revision de codigo, generacion de pruebas y correccion de errores, con la ventaja de ejecutarse en local sin enviar codigo propietario a la nube.
- Programacion 3D y entornos voxel: el dominio voxel-dev evaluado (EAR@10 del 97,19 % en Q3_K_S) lo hace util para generar codigo de motores 3D, edicion de mundos voxel y herramientas de modelado procedural.
- Asistente de desarrollo en estacion de trabajo con GPU de 48 GB: con Q3_K_S (44,0 GB de VRAM) cabe en una RTX A6000 o L40S, permitiendo un asistente de codigo y razonamiento completamente local con contexto largo.
- Analisis de documentos extensos: la ventana de 262.144 tokens permite procesar contratos, informes tecnicos o expedientes completos en una sola pasada sin troceado agresivo.
- Servicio de inferencia autoalojado con kaiLLM/vLLM: el checkpoint se puede servir con el plugin GGUF de Mistral 5 en kaiLLM, exponiendo una API compatible con OpenAI para equipos que necesitan control de datos y coste fijo.
- Despliegue en entornos con VRAM limitada: la variante Q2_K_S (36,0 GB de VRAM) permite ejecutar el modelo en GPUs de 40 GB o en configuraciones multi-GPU consumer con fidelidad aun alta (EAR@10 del 93,89 %).

## Benchmarks y rendimiento

La model card reporta evaluaciones held-out frente al modelo oficial Mistral 5 Nano Preview. KL@10 (menor es mejor) y EAR@10 (mayor es mejor) miden la fidelidad respecto al original en texto general (hc2), razonamiento largo y codigo (hc2-L) y codigo 3D (voxel-dev). Los tamanos de VRAM excluyen el embedding fijado en CPU.

| Checkpoint | VRAM (GB) | hc2 KL@10 | hc2 EAR@10 | hc2-L EAR@10 | voxel-dev EAR@10 | GPQA Diamond |
|---|---:|---:|---:|---:|---:|---:|
| dondon Q3_K_S | 44,0 | 0,0125 | 96,43 % | 96,40 % | 97,19 % | 89,4 % |
| dondon Q2_K_S | 36,0 | 0,0344 | 93,89 % | 93,87 % | 95,33 % | no disponible |
| chimachima 29,5 GB | 29,5 | 0,0393 | 93,69 % | 93,53 % | 95,07 % | 89,4 % |
| unsloth UD-IQ2_XXS | 26,3 | 0,1499 | 87,03 % | 86,72 % | 91,19 % | 84,3 % |
| unsloth UD-Q2_K_XL | 37,8 | 0,0366 | 93,67 % | 93,52 % | 95,70 % | no disponible |
| unsloth UD-IQ3_XXS | 40,8 | 0,0318 | 94,20 % | 94,11 % | 96,05 % | no disponible |
| ggml-org Q2_K | 43,4 | 0,0276 | 94,46 % | 94,34 % | 96,25 % | no disponible |
| AtomicChat Q3_K_M | 47,2 | 0,0789 | 90,64 % | 90,47 % | 93,67 % | 89,4 % |
| ggml-org MXFP4 | 52,5 | 0,0040 | 97,85 % | 97,78 % | 98,40 % | 90,4 % |
| Mistral 5 Nano Preview (oficial) | no disponible | no disponible | no disponible | no disponible | no disponible | 91,4 % |

Los GGUFs con tensores MXFP4 se midieron con activaciones de 8 bits. GPQA Diamond corresponde a 198 preguntas con `reasoning_effort="high"` y contexto de 262k. Diferencia pareada frente al oficial (± 1 EE): dondon Q3_K_S -2,0 ± 1,6 puntos; chimachima 29,5 GB -2,0 ± 1,9; ggml-org MXFP4 -1,0 ± 1,8; AtomicChat Q3_K_M -2,0 ± 2,0; unsloth UD-IQ2_XXS -7,1 ± 2,4.

## Requisitos de hardware

- VRAM estimada para inferencia: 44,0 GB en Q3_K_S y 36,0 GB en Q2_K_S (solo pesos; el embedding de 1,61 GB se fija en RAM del sistema).
- Tamanos de descarga: 45,6 GB (Q3_K_S) y 37,6 GB (Q2_K_S); el repositorio completo ocupa 83,2 GB.
- GPU recomendadas: RTX A6000, L40S, A100 80 GB o H100 para Q3_K_S; A100 40 GB, RTX 6000 Ada (48 GB) o configuraciones multi-GPU consumer para Q2_K_S.
- GPU consumer: no cabe en una RTX 4090 (24 GB) de forma individual; requiere al menos dos GPUs de 24 GB para Q3_K_S o combinaciones similares para Q2_K_S.
- Opciones de despliegue: llama.cpp (llama-server con `-ngl 999 -fa on --jinja -ot token_embd.weight=CPU`) y kaiLLM con el plugin GGUF de Mistral 5 sobre vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Ajustes de muestreo sugeridos por el autor: `--temp 1.0 --top-p 1.0 --min-p 0.005`.

## Comparativa con modelos similares

| Modelo | Parametros | VRAM pesos (GB) | Contexto | Fidelidad (hc2 EAR@10) | GPQA Diamond | Licencia |
|---|---|---:|---|---:|---:|---|
| dondon Q3_K_S | 95B totales / ~7B activos | 44,0 | 262.144 tokens | 96,43 % | 89,4 % | mistral-5-ecosystem-open-weight-license |
| dondon Q2_K_S | 95B totales / ~7B activos | 36,0 | 262.144 tokens | 93,89 % | no disponible | mistral-5-ecosystem-open-weight-license |
| chimachima 29,5 GB (kaiLLM) | 95B totales / ~7B activos | 29,5 | no disponible | 93,69 % | 89,4 % | mistral-5-ecosystem-open-weight-license |
| unsloth UD-Q2_K_XL | 95B totales / ~7B activos | 37,8 | no disponible | 93,67 % | no disponible | mistral-5-ecosystem-open-weight-license |
| ggml-org MXFP4 | 95B totales / ~7B activos | 52,5 | no disponible | 97,85 % | 90,4 % | mistral-5-ecosystem-open-weight-license |

Todas las alternativas son cuantizaciones del mismo modelo base, por lo que la comparacion se centra en el equilibrio entre VRAM y fidelidad. dondon Q3_K_S domina a alternativas de VRAM similar (unsloth UD-Q2_K_XL, ggml-org Q2_K) en EAR@10, mientras que ggml-org MXFP4 ofrece la mayor fidelidad a cambio de 52,5 GB de VRAM.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser una cuantizacion del modelo base, hereda los sesgos de este.
- Riesgo de alucinacion: no cuantificado en la model card; como todo modelo de lenguaje, puede generar contenido plausible pero incorrecto, especialmente en dominios especializados.
- Limitaciones de contexto o idioma: la lista de idiomas soportados no esta disponible; el contexto maximo documentado es de 262.144 tokens en kaiLLM, y el ejemplo de llama.cpp usa `-c 32768`.
- Restricciones de licencia: la licencia mistral-5-ecosystem-open-weight-license es de tipo "other" con terminos propios; es necesario revisar LICENSE.md antes de cualquier uso comercial.
- Caveat de produccion: la cuantizacion Q2_K_S no tiene resultado publicado en GPQA Diamond; para tareas de razonamiento cientifico se recomienda Q3_K_S.
- El autor advierte explicitamente de que los numeros de evaluacion son suyos y recomienda probar el modelo antes de confiar en ellos.
- Los tensores MXFP4 requieren activaciones de 8 bits para reproducir las mediciones; en hardware sin soporte nativo (por ejemplo, GPU no Blackwell) el rendimiento puede diferir.
- El checkpoint Q3_K_S necesita 44,0 GB de VRAM solo para pesos, por lo que el contexto largo en produccion exige GPUs de 80 GB o cuantizacion adicional de la cache KV.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kaitchup/NemoChonk-Nano-95B-A7B-Preview-dondon-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Checkpoint alternativo chimachima (kaiLLM): https://huggingface.co/kaitchup/NemoChonk-Nano-95B-A7B-Preview-chimachima-kaiPTQ
- llama.cpp: https://github.com/ggml-org/llama.cpp
- kaiLLM: https://github.com/the-kaitchup/kaiLLM
- Guia de Mistral 5 en kaiLLM: https://github.com/the-kaitchup/kaiLLM/blob/main/docs/mistral5.md#serving-a-gguf
- Newsletter del autor: https://kaitchup.substack.com/subscribe
- Apoyo al autor: https://buymeacoffee.com/kaitchup
- Papers referenciados en los tags: arXiv:2605.02404, arXiv:2505.22988, arXiv:2406.11235
