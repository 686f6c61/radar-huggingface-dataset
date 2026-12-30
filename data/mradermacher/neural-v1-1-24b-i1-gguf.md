# mradermacher/Neural-v1.1-24B-i1-GGUF

## Resumen

Neural-v1.1-24B-i1-GGUF es la distribucion en formato GGUF con cuantizacion ponderada por imatrix del modelo NeuR0mancR/Neural-v1.1-24B, un modelo de lenguaje de 24.000 millones de parametros de la familia Mistral orientado a generacion creativa, roleplay y texto conversacional. La publica mradermacher, autor habitual de cuantizaciones GGUF para llama.cpp, y cubre un rango amplio de niveles de compresion desde IQ1_S (5,4 GB) hasta Q6_K (19,4 GB).

El modelo base ha sido sometido a ajuste fino con LoRA y a optimizacion preferencial mediante DPO (Direct Preference Optimization), segun la etiquetacion de la model card, lo que indica un entrenamiento alineado hacia respuestas creativas y coherentes en conversacion. La model card declara soporte solo para ingles y frances, y ninguna capacidad multimodal.

Su relevancia radica en que permite ejecutar un modelo de 24B con calidad de conversacion creativa en hardware de consumo, eligiendo el nivel de cuantizacion segun la VRAM disponible, gracias al trabajo de calibracion imatrix de mradermacher, que suele ofrecer mejor relacion calidad/tamano que las cuantizaciones estaticas en rangos bajos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Mistral (base del modelo NeuR0mancR/Neural-v1.1-24B), no especificada en detalle en la model card |
| Parametros totales | 24B (segun el nombre del modelo; no verificado en la ficha) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K, todas con calibracion imatrix (i1) |
| Idiomas soportados | Ingles y frances (segun la model card del autor base) |
| Licencia | mixed-lineage (etiqueta `other` con enlace a LICENSE) |
| Formato de pesos | GGUF (el modelo base y las variantes estaticas en safetensors/transformers) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base, pero las etiquetas indican una base Mistral de tipo transformer, solo texto y sin componente multimodal. No se publican datos sobre tamano del dataset de entrenamiento, numero de tokens vistos ni composicion del corpus.

La informacion disponible indica dos etapas de ajuste: adaptacion con LoRA sobre el modelo base y posterior alineamiento con DPO (Direct Preference Optimization) para favorecer respuestas preferidas en contextos creativos y de roleplay. "Neural-v1.1" sugiere una iteracion 1.1 del proyecto, pero la model card no documenta los cambios respecto a versiones previas. La cuantizacion i1 se realizo con un fichero imatrix generado especificamente para este modelo (0,1 GB) y el procedimiento estandar de conversion de Hugging Face a GGUF.

## Capacidades

- Generacion de texto conversacional y creativo, con enfasis en roleplay segun las etiquetas del repositorio.
- Dialogo multi-turno orientado a personajes y escritura de ficcion (etiquetas `creative`, `roleplay`, `conversational`).
- Alineamiento por preferencias (DPO), orientado a respuestas mejor valoradas en interacciones creativas.
- Multilinguee limitado: ingles y frances.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo de pensamiento, vision, audio ni matemáticas o codigo como capacidades destacadas.
- Solo texto: el modelo no procesa imagenes ni audio.

## Casos de uso

- Escritura creativa y generacion de ficcion: el modelo ha sido ajustado con DPO hacia textos creativos, por lo que encaja en generacion de relatos, dialogos y prospecciones narrativas en ingles o frances.
- Roleplay conversacional: las etiquetas `roleplay` y `conversational` indican un entrenamiento especifico para mantener personajes consistentes en chats multi-turno.
- Asistente de escritura para autores: puede usarse como backend local en herramientas de continuacion de texto o reescritura estilistica, eligiendo una cuantizacion Q4_K_M o Q5_K_M para equilibrar calidad y velocidad.
- Simulacion de conversaciones para guiones o videojuegos: permite desplegar personajes NPC con un modelo 24B cuantizado en una GPU de consumo, evitando dependencia de APIs externas.
- Chat de practica de idiomas en ingles y frances: el soporte bilingue declarado permite conversaciones de practica en ambos idiomas en un entorno local.
- Evaluacion comparativa de cuantizaciones: el fichero imatrix y la matriz de variantes lo hacen util para experimentos de calidad frente a tamano en pipelines de investigacion con llama.cpp u Ollama.
- Generacion de prompts y variaciones creativas en lotes: puede ejecutarse con llama.cpp en un servidor modesto para generar grandes volumenes de borradores literarios en ingles y frances.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 5,4 GB con IQ1_S hasta 19,4 GB con Q6_K, segun los tamanos de fichero publicados (con overhead adicional de contexto KV cache).
- Cuantizaciones recomendadas por el autor: Q4_K_M (14,4 GB) como opcion rapida y recomendada, Q4_K_S (13,6 GB) con relacion optima tamano/velocidad/calidad e IQ4_XS (12,9 GB) para VRAM algo menor.
- GPU de gama alta: A100, H100 o RTX 4090 (24 GB) pueden ejecutar Q4_K_M, Q5_K_M (16,9 GB) y Q6_K (19,4 GB) con margen para contexto.
- GPU de gama media: tarjetas de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) admiten hasta Q5_K_S (16,4 GB) de forma ajustada; con 12 GB es viable IQ4_XS o Q4_K_S.
- Cabe en GPU de consumo: si, desde aproximadamente 8-12 GB para cuantizaciones bajas (IQ3_M, IQ4_XS); con 24 GB se ejecuta en cuantizaciones de alta calidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros clientes compatibles con GGUF; los endpoints compatibles estan indicados en las etiquetas.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de contexto del modelo base para realizar una comparativa cuantitativa fiable. A modo de referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Neural-v1.1-24B (i1-GGUF) | 24B (segun nombre) | No disponible | mixed-lineage | GGUF | Base Mistral, DPO, EN/FR, roleplay |
| Modelo comparable | No disponible | No disponible | No disponible | No disponible | No se identifican alternativas equivalentes en la informacion proporcionada |

## Limitaciones y advertencias

- La licencia `mixed-lineage` con etiqueta `other` puede imponer restricciones adicionales que deben revisarse en el fichero LICENSE antes de cualquier uso comercial.
- Solo ingles y frances; no se garantiza calidad en castellano ni en otros idiomas.
- No hay benchmarks publicados que acrediten capacidades de razonamiento, codigo, matematicas o tool calling; no conviene asumirlas.
- Al estar ajustado para roleplay y escritura creativa con DPO, puede mostrar sesgos hacia estilos narrativos y personajes, y no es adecuado para tareas de precision factual.
- La cuantizacion a baja precision (IQ1/IQ2) degrada notablemente la calidad, como advierte el propio autor ("for the desperate", "lower quality").
- El repositorio ocupa 253,6 GB por acumular todas las variantes; la descarga debe seleccionarse por fichero individual.
- El modelo base no documenta longitud de contexto, datos de entrenamiento ni sesgos conocidos, por lo que la evaluacion previa a produccion es imprescindible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Neural-v1.1-24B-i1-GGUF
- Modelo base: https://huggingface.co/NeuR0mancR/Neural-v1.1-24B
- Variantes estaticas GGUF: https://huggingface.co/mradermacher/Neural-v1.1-24B-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#Neural-v1.1-24B-i1-GGUF
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
- Perfil de nicoboss: https://huggingface.co/nicoboss
