# dendriteholdings/Affine-9B-head-r000303-GGUF

## Resumen

Affine-9B-head r000303 GGUF es la version convertida a formato GGUF en precision BF16 del modelo Affine-9B-head, publicado por dendriteholdings. Segun la model card, se trata del modelo "head" de Affine correspondiente a la ronda r000303, descrito como un "original (teacher)" dentro de una competicion denominada Ingot's Affine-9B. El modelo cuenta con 8.953.803.264 parametros (aproximadamente 9.000 millones) y el repositorio ocupa 17,9 GB.

La relevancia de esta publicacion es fundamentalmente practica: la conversion a un unico fichero GGUF en BF16 permite servir el modelo con llama.cpp para ejecutar benchmarks, sin modificar los pesos (no se aplica cuantizacion). Se trata, por tanto, de un artefacto de evaluacion mas que de un modelo con documentacion tecnica completa.

La informacion disponible es muy limitada: no se detallan arquitectura interna, datos de entrenamiento, idiomas soportados ni resultados de benchmarks. La licencia figura como "other" sin texto adicional en la model card, y el modelo no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre y el formato sugieren un transformer tipo Llama, sin confirmar) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (sin cuantizacion; conversion con `--outtype bf16`) |
| Idiomas soportados | no disponible |
| Licencia | other (sin texto de licencia en la model card) |
| Formato de pesos | GGUF (fichero unico) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo en la documentacion disponible. El identificador del modelo base (Affine-9B-head) y el uso de la herramienta `convert_hf_to_gguf.py` de DendriteLabs/llama.cpp indican que el modelo original esta en formato Hugging Face y que la conversion se realizo con el script estandar de llama.cpp, lo que es compatible con arquitecturas de la familia Llama, aunque no se confirma explicitamente.

Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La model card unicamente indica que los pesos no han sido modificados durante la conversion ("Weights unchanged: no quantization") y que la fuente es la revision `30923a5ca19ba30dbd7f0b0a6d9fdcbc7629127c` del repositorio dendriteholdings/Affine-9B-head.

## Capacidades

- Generacion de texto conversacional: la etiqueta del repositorio incluye "conversational", lo que sugiere uso en dialogos, aunque no se detallan capacidades concretas.
- Compatibilidad con endpoints: el repositorio incluye la etiqueta "endpoints_compatible".
- Razonamiento, codigo, matematicas, vision, tool calling, agentes y capacidades multilingues: no disponible; la informacion proporcionada no documenta ninguna de estas capacidades.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Evaluacion comparativa de modelos en llama.cpp: el proposito declarado del repositorio es servir el modelo en llama.cpp para ejecutar benchmarks, por lo que su uso principal es la evaluacion reproducible de un modelo de 9B en BF16 sin cuantizacion.
- Referencia como modelo "teacher" en la competicion Ingot's Affine-9B: la model card lo describe como "original (teacher)", de modo que puede emplearse como modelo de referencia frente al que comparar otros participantes.
- Reproduccion de resultados de la ronda r000303: al fijar la revision exacta del modelo base y el metodo de conversion, permite reproducir experimentos de esa ronda concreta.
- Inferencia local en estaciones de trabajo con GPU de 24 GB o mas: un modelo de 9B en BF16 ocupa aproximadamente 18 GB de pesos, lo que permite ejecutarlo sin cuantizacion en GPUs como RTX 4090 o A6000 para pruebas de calidad frente a versiones cuantizadas.
- Analisis de sensibilidad a la cuantizacion: al disponer de la version BF16 sin cuantizar, sirve como linea base para medir la degradacion de otros GGUF cuantizados del mismo modelo (Q4, Q5, Q8, etc.).
- Integracion en pipelines de evaluacion automatizada: la etiqueta "endpoints_compatible" sugiere que puede desplegarse detras de endpoints compatibles con la API de Hugging Face para pruebas automatizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB solo para los pesos (8,95B parametros x 2 bytes), mas overhead de contexto KV, lo que situa el requisito practico en torno a 20-24 GB para contextos moderados.
- GPU recomendadas: RTX 4090 (24 GB), RTX A6000 (48 GB), A100 (40/80 GB), H100 (80 GB). En GPUs de 24 GB puede ser ajustado segun la longitud de contexto.
- GPU de consumo: cabe en RTX 4090 y en GPUs de 24 GB con contexto moderado; no cabe en GPUs de 8-16 GB en BF16 sin cuantizar.
- Opciones de despliegue: llama.cpp (formato nativo GGUF, proposito declarado del repositorio); vLLM, Ollama y TGI no estan confirmados en la informacion disponible, aunque Ollama y llama.cpp comparten soporte de GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales frente a modelos de tamano similar de la familia Llama.

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento publicado |
|---|---|---|---|---|---|
| Affine-9B-head r000303 GGUF | 8,95B | no disponible | other | GGUF (BF16) | no disponible |
| Llama 3.1 8B | 8B | 128K | Llama 3.1 Community License | safetensors, GGUF | si (no incluido aqui) |
| Mistral 7B v0.3 | 7,2B | 32K | Apache 2.0 | safetensors, GGUF | si (no incluido aqui) |
| Gemma 2 9B | 9,2B | 8K | Gemma Terms of Use | safetensors, GGUF | si (no incluido aqui) |

La comparativa de rendimiento no es posible con la informacion disponible; los datos de los modelos alternativos se incluyen solo como referencia estructural de categoria.

## Limitaciones y advertencias

- Documentacion minima: no hay informacion sobre arquitectura, datos de entrenamiento, idiomas ni contexto, lo que impide evaluar su idoneidad para produccion.
- Licencia "other" sin texto: no se especifican los terminos de uso comercial; es imprescindible consultar el repositorio base antes de cualquier uso en produccion.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados.
- Sin cuantizacion: el fichero es BF16, por lo que el coste de memoria es el maximo para un modelo de 9B; no se ofrecen variantes cuantizadas en este repositorio.
- Uso previsto de evaluacion: la model card lo presenta como artefacto para benchmarks de una competicion, no como un modelo con garantias de calidad para aplicaciones finales.
- Sin adopcion registrada: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la evidencia externa sobre su comportamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dendriteholdings/Affine-9B-head-r000303-GGUF
- Modelo base: https://huggingface.co/dendriteholdings/Affine-9B-head
- Revision del modelo base citada: `30923a5ca19ba30dbd7f0b0a6d9fdcbc7629127c`
- Fork de llama.cpp usado para la conversion: DendriteLabs/llama.cpp (sin URL directa en la informacion disponible)
- Paper, blog o demo: no disponible
