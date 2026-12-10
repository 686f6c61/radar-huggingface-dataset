# mradermacher/Ta7ki-Tounsi-12B-i1-GGUF

## Resumen

Ta7ki-Tounsi-12B-i1-GGUF es una coleccion de cuantizaciones GGUF del modelo Ta7ki-Tounsi-12B, publicada por el usuario mradermacher. El modelo base lo desarrolla ESPRIT-Group, y por el nombre cabe inferir que esta orientado al dialecto tunecino del arabe (Tounsi), aunque la informacion disponible no confirma oficialmente el idioma ni el proposito. El repositorio contiene unicamente los pesos cuantizados en formato GGUF, no el modelo original en safetensors.

El modelo base cuenta con 11.907.350.576 parametros (aproximadamente 12B), lo que lo situa en la gama media de modelos densos, adecuada para despliegue en una sola GPU profesional o en configuraciones consumer de gama alta con cuantizacion agresiva. El repositorio ocupa 42,9 GB e incluye un amplio abanico de cuantizaciones, desde IQ1_S hasta Q6_K, generadas con el metodo imatrix (importance matrix), lo que suele preservar mejor la calidad en niveles de compresion bajos.

La relevancia de esta ficha es doble: por un lado, documenta una variante cuantizada de un modelo regional poco cubierto en la literatura; por otro, advierte de que la informacion publica es muy limitada (sin licencia, sin idiomas declarados, sin benchmarks), por lo que cualquier evaluacion seria requiere consultar el repositorio del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Ta7ki-Tounsi-12B de ESPRIT-Group; presumiblemente transformer denso, no confirmado) |
| Parametros totales | 11.907.350.576 |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, IQ4_XS, IQ4_NL (small), Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible (el nombre sugiere arabe tunecino, sin confirmar) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones generadas con imatrix) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base Ta7ki-Tounsi-12B en los datos proporcionados. El recuento de parametros (11.907.350.576) es coherente con un transformer denso de aproximadamente 12B, pero no se confirma si emplea atencion estandar, atencion lineal, SSM o una combinacion hibrida. Tampoco se conocen el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF, DPO o similares.

Lo unico documentado en este repositorio es el proceso de cuantizacion: las conversiones se han realizado con el metodo imatrix (importance matrix), que calcula la importancia de cada peso a partir de activaciones de calibracion para reducir el error en cuantizaciones de baja precision. El campo `convert_type: hf` indica que la conversion se hizo desde pesos en formato Hugging Face. No hay informacion sobre innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional: las etiquetas del repositorio incluyen `conversational`, lo que sugiere un ajuste para dialogos multi-turno.
- Posible especializacion en arabe tunecino (Tounsi): inferido del nombre del modelo, no confirmado en la model card.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que los GGUF pueden servirse mediante infraestructura compatible con la API de Hugging Face.
- No se confirma soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- No se confirman capacidades multilingues mas alla del idioma presumible.

## Casos de uso

- Procesamiento de lenguaje natural en arabe tunecino: si el modelo base esta efectivamente especializado en Tounsi, podria emplearse para transcripcion normalizada, resumen o reescritura de textos en ese dialecto, un registro poco cubierto por los modelos multilingues generalistas.
- Atencion al cliente regional: un asistente conversacional desplegado en local podria gestionar consultas de usuarios tunecinos en su variante linguistica, reduciendo la friccion frente al arabe estandar.
- Despliegue en hardware limitado: las cuantizaciones IQ2/IQ3 permiten ejecutar un modelo de 12B en GPUs consumer de 8-12 GB de VRAM, util para prototipos y entornos sin acceso a clúster.
- Investigacion linguistica: analisis de rendimiento de modelos densos de 12B en dialectos arabes, comparando cuantizaciones imatrix frente a cuantizaciones estandar.
- Generacion de contenido localizado: redaccion de textos divulgativos o publicitarios adaptados al registro tunecino, con revisión humana posterior.
- Experimentacion con llama.cpp/Ollama: validacion de pipelines de inferencia local y medicion de throughput en distintas cuantizaciones antes de invertir en infraestructura mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-4 GB para IQ1/IQ2, 4-6 GB para IQ3/Q3, 6-8 GB para Q4, 8-10 GB para Q5 y 10-12 GB para Q6, considerando pesos mas overhead de contexto y KV cache (estimaciones orientativas, no medidas).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090 para cuantizaciones altas; A100 o H100 si se busca maxima precision y throughput.
- Cabe en GPU consumer: si, en la mayoria de cuantizaciones; Q6_K requiere al menos 12 GB de VRAM libre.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, servidores compatibles con la API de Hugging Face (endpoints_compatible); vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput: no disponibles; dependeran de la GPU, la cuantizacion y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ta7ki-Tounsi-12B (este, cuantizado) | 11,9B | no disponible | no disponible | GGUF (multiples quants) | Especializacion presumible en arabe tunecino |
| Modelos densos de ~12B en GGUF (p. ej. variantes de la familia Mistral/Llama) | ~7-13B | 8k-128k segun modelo | Apache 2.0 / Llama segun modelo | GGUF | Alternativas genericas multilingues con benchmarks publicos |
| Modelos arabes especializados (p. ej. variantes Jais, AceGPT) | 7-13B | 4k-32k segun modelo | variable | safetensors/GGUF | Cobertura de arabe estandar, no necesariamente de dialectos |

No se dispone de datos suficientes para una comparativa cuantitativa; las alternativas citadas son orientativas y no se han verificado en la informacion proporcionada.

## Limitaciones y advertencias

- Informacion publica muy escasa: sin licencia declarada, sin idiomas oficiales, sin benchmarks ni model card detallada en este repositorio.
- Riesgo de alucinacion no cuantificado; al no haber evaluaciones publicadas, no puede descartarse un comportamiento degradado en dominios especializados.
- Las cuantizaciones IQ1/IQ2 pueden introducir perdida notable de calidad; se recomienda Q4_K_M o superior para uso en produccion.
- La licencia del modelo base es desconocida; antes de un uso comercial debe verificarse en el repositorio ESPRIT-Group/Ta7ki-Tounsi-12B.
- La especializacion dialectal, si existe, puede implicar un rendimiento inferior en arabe estandar o en otros idiomas.
- Sin garantias de soporte ni mantenimiento por parte del cuantizador; el repositorio registra 0 descargas y 1 like en el momento de la consulta.
- No se confirma compatibilidad con tool calling ni con flujos agenticos.

## Enlaces

- Repositorio Hugging Face (cuantizaciones): https://huggingface.co/mradermacher/Ta7ki-Tounsi-12B-i1-GGUF
- Modelo base: https://huggingface.co/ESPRIT-Group/Ta7ki-Tounsi-12B
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
