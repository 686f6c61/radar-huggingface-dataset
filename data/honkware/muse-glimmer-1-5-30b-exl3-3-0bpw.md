# Honkware/Muse-Glimmer-1.5-30B-exl3-3.0bpw

## Resumen

Muse-Glimmer-1.5-30B-exl3-3.0bpw es una cuantizacion en formato EXL3 a 3,0 bits por peso del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario Honkware. Se trata de un modelo de vision-lenguaje (pipeline image-text-to-text) convertido para su uso con la libreria ExLlamaV3, pensado para inferencia local en GPU de consumo con un consumo de VRAM estimado de 9,7 GiB y un tamano de repositorio de 14,6 GB.

El modelo base pertenece a la familia Muse-Glimmer 1.5 de meta-models, con 30.000 millones de parametros nominales, aunque los metadatos del Hub registran 7.300.811.136 parametros en los pesos del checkpoint cuantizado. La cuantizacion emplea un codebook mul1, 6 bits para la cabeza de salida y para la torre de vision, y escalas de salida de tipo yaqa, con 250 filas y 2048 columnas de calibracion.

Su relevancia practica radica en que permite ejecutar un modelo multimodal de 30B en GPUs de 12 a 16 GB con una perdida de perplejidad del +2,35 % frente a la referencia BF16 (PPL 6,72 frente a 6,56 en wiki2, 32x2048), y admite decodificacion especulativa mediante drafters DFlash-2 de la misma familia para reducir la latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal de vision-lenguaje; detalles de la arquitectura del modelo base no disponibles) |
| Parametros totales | 30B nominales en el modelo base; 7.300.811.136 parametros registrados en los pesos del checkpoint cuantizado |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 3,0 bpw (codebook mul1, head bits 6, vision tower 6 bits, out-scales yaqa); la coleccion del autor ofrece 2,5, 3,0, 3,25, 3,5, 4,0, 4,5, 5,0 y 6,0 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato EXL3 (libreria exllamav3) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base meta-models/Muse-Glimmer-1.5-30B en la informacion proporcionada: no se detalla si emplea transformer denso, MoE o una arquitectura hibrida, ni el numero de tokens de entrenamiento, la composicion del dataset o si hubo fases de RLHF o DPO. Lo unico verificable es que el modelo es multimodal (pipeline image-text-to-text) e incluye una torre de vision, que en esta cuantizacion se mantiene a 6 bits.

La innovacion tecnica destacable de esta publicacion es la propia receta de cuantizacion EXL3 a 3,0 bpw: codebook mul1, 6 bits para la cabeza de salida y para la torre de vision, escalas de salida yaqa y calibracion con 250 filas y 2048 columnas, generada con ExLlamaV3 1.7.5. El autor publica metricas de calidad de cuantizacion medidas con qbench sobre wiki2 (32x2048) frente a la referencia BF16 (PPL 6,56): KL mediana 0,0103, KL media 0,0331, PPL 6,72 y delta de PPL de +2,35 %. Ademas, el modelo admite decodificacion especulativa con drafters DFlash-2 en ExLlamaV3 >= 1.7.5 o TabbyAPI mediante el parametro draft_model.

## Capacidades

- Generacion de texto conversacional en formato chat multi-turno.
- Comprension de imagenes y texto combinados (image-text-to-text), con la torre de vision cuantizada a 6 bits.
- Razonamiento y generacion de codigo: no disponible como capacidad verificada en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas del Hub no esta informado).
- Decodificacion especulativa con drafters DFlash-2 de la familia Muse-Glimmer 1.5 (1,4 GB a 3,0 GB segun receta).
- Modo de razonamiento con etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal local en GPU de consumo: el modelo cabe en 9,7 GiB de VRAM a 3,0 bpw, por lo que puede ejecutarse en tarjetas de 12 a 16 GB para tareas de descripcion de imagenes y dialogo sobre ellas sin depender de la nube.
- Servidor compatible con OpenAI en infraestructura propia: mediante TabbyAPI se expone como endpoint HTTP compatible con clientes OpenAI, lo que permite sustituir llamadas a APIs externas en aplicaciones internas con requisitos de privacidad.
- Integracion en pipelines de Python: la API directa de ExLlamaV3 permite incrustar el modelo en scripts de procesamiento por lotes de documentos con imagenes (por ejemplo, extraccion de informacion de capturas o formularios escaneados).
- Chat local con interfaz grafica: text-generation-webui con el loader ExLlamaV3 ofrece una UI de chat para pruebas y evaluacion cualitativa del modelo antes de llevarlo a produccion.
- Reduccion de latencia en produccion con decodificacion especulativa: emparejando el modelo con el drafter de 6,0 bpw (2,4 GB, recomendado por el autor por igualar la aceptacion de BF16 con menos de la mitad de VRAM) se acelera la generacion en GPUs de 24 a 32 GB con margen.
- Despliegue con presupuesto de VRAM ajustado: la coleccion incluye variantes de 2,5 bpw (13,1 GB, 8,3 GiB de VRAM) y 3,25 bpw (15,4 GB, 10,5 GiB), lo que permite ajustar el equilibrio calidad/memoria segun la GPU disponible; la variante de 2,5 bpw degrada la PPL un +5,01 % frente a BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento publicados son las metricas de calidad de cuantizacion del autor, medidas con qbench sobre wiki2 (32x2048) frente a la referencia BF16 (PPL 6,56):

| BPW | Tamano | VRAM | KL mediana | KL media | PPL | Delta PPL |
|---|---:|---:|---:|---:|---:|---:|
| 2,5 | 13,1 GB | 8,3 GiB | 0,0208 | 0,0655 | 6,89 | +5,01 % |
| 3,0 (este repo) | 14,6 GB | 9,7 GiB | 0,0103 | 0,0331 | 6,72 | +2,35 % |
| 3,25 | 15,4 GB | 10,5 GiB | 0,0091 | 0,0297 | 6,71 | +2,18 % |
| 3,5 | 16,5 GB | 11,5 GiB | 0,0058 | 0,0187 | 6,65 | +1,30 % |
| 4,0 | 18,1 GB | 13,0 GiB | 0,0032 | 0,0103 | 6,61 | +0,68 % |
| 4,5 | 19,3 GB | 14,1 GiB | 0,0026 | 0,0080 | 6,59 | +0,47 % |
| 5,0 | 20,9 GB | 15,6 GiB | 0,0013 | 0,0042 | 6,58 | +0,22 % |
| 6,0 | 24,1 GB | 18,5 GiB | 3,24e-04 | 0,0011 | 6,57 | +0,09 % |

## Requisitos de hardware

- VRAM estimada para inferencia: 9,7 GiB a 3,0 bpw segun el autor; el repositorio ocupa 14,6 GB en disco.
- GPU recomendadas: el autor orienta las recetas de drafter a GPUs de 12 a 16 GB (receta compacta), 16 GB (receta mixta), 24 a 32 GB o superiores con margen (drafter de 8,0 bpw). No se especifican modelos concretos de GPU (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: si, en tarjetas de 12 a 16 GB de VRAM con el modelo a 3,0 bpw; la variante de 2,5 bpw baja a 8,3 GiB. Con drafter de decodificacion especulativa hay que sumar entre 1,4 GB y 3,0 GB de VRAM.
- Opciones de despliegue: TabbyAPI (servidor HTTP compatible con OpenAI), text-generation-webui (loader ExLlamaV3) y la API Python directa de ExLlamaV3. No se mencionan vLLM, llama.cpp, Ollama ni TGI; el formato EXL3 requiere ExLlamaV3 >= 1.7.5.
- Latencia y throughput: no disponibles. El autor solo indica que el drafter de 6,0 bpw iguala la aceptacion de BF16 en decodificacion especulativa, sin cifras de tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (ni de parametros, contexto, rendimiento o licencia de alternativas). La unica comparativa disponible es interna a la coleccion del mismo autor, entre niveles de cuantizacion del mismo modelo:

| Variante | BPW | Tamano | VRAM | Delta PPL vs BF16 | Licencia |
|---|---:|---:|---:|---:|---|
| Muse-Glimmer-1.5-30B-exl3-2.5bpw | 2,5 | 13,1 GB | 8,3 GiB | +5,01 % | Apache 2.0 |
| Muse-Glimmer-1.5-30B-exl3-3.0bpw (este repo) | 3,0 | 14,6 GB | 9,7 GiB | +2,35 % | Apache 2.0 |
| Muse-Glimmer-1.5-30B-exl3-4.0bpw | 4,0 | 18,1 GB | 13,0 GiB | +0,68 % | Apache 2.0 |
| Muse-Glimmer-1.5-30B-exl3-6.0bpw | 6,0 | 24,1 GB | 18,5 GiB | +0,09 % | Apache 2.0 |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documentan en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado por el autor; la cuantizacion a 3,0 bpw introduce una degradacion medible de perplejidad (+2,35 % frente a BF16), que puede afectar a tareas sensibles a la precision.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan informados en el Hub ni en la model card.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, con las obligaciones habituales de atribucion y aviso de licencia. La licencia se hereda del modelo base.
- Compatibilidad restringida: el formato EXL3 solo es utilizable con ExLlamaV3 (>= 1.7.5), TabbyAPI o text-generation-webui con el loader ExLlamaV3; no es portable a otros motores de inferencia como llama.cpp, vLLM u Ollama.
- La model card marca `inference: false` en los metadatos, aunque incluye instrucciones de inferencia; conviene verificar la carga real en el entorno antes de desplegar.
- El modelo es un checkpoint cuantizado, no un modelo entrenado desde cero: cualquier limitacion del modelo base meta-models/Muse-Glimmer-1.5-30B se hereda, y no se documentan en la informacion disponible.
- El repositorio tiene un uso muy bajo (318 descargas y 2 likes en el momento de la consulta), por lo que la validacion comunitaria es escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-3.0bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion de cuantizaciones EXL3 de Muse-Glimmer 1.5 30B: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-6b25bb4c2d51fcef685abb9c
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- Drafter 3,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw
- Drafter 4,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw
- Drafter 6,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw
- Drafter 8,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw
- Drafter de referencia BF16: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Variante 2,5 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-2.5bpw
- Variante 3,25 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-3.25bpw
- Variante 3,5 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-3.5bpw
- Variante 4,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-4.0bpw
- Variante 4,5 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-4.5bpw
- Variante 5,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-5.0bpw
- Variante 6,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-6.0bpw
