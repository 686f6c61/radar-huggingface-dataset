# dendriteholdings/Affine-9B-head-r000295-GGUF

## Resumen

Affine-9B-head-r000295-GGUF es una conversion a formato GGUF en precision BF16 (sin cuantizacion) del modelo base dendriteholdings/Affine-9B-head, en su revision correspondiente a la ronda r000295. El modelo pertenece a Dendrite Holdings y, segun la model card, actua como el "modelo cabeza" (teacher) de la competicion Affine-9B de Ingot celebrada el 14 de diciembre de 2026. Su proposito declarado en la model card es servir el modelo a traves de llama.cpp para la ejecucion de benchmarks.

El repositorio contiene 8.953.803.264 parametros (aproximadamente 8,95 mil millones) en un unico archivo GGUF de 17,9 GB, lo que concuerda con pesos en BF16 (2 bytes por parametro). No se proporciona informacion sobre arquitectura interna, datos de entrenamiento, contexto maximo ni idiomas soportados; la model card se limita a documentar el proceso de conversion desde el checkpoint original.

La relevancia de esta publicacion es acotada: se trata de un artefacto de evaluacion derivado de un modelo base, con cero descargas y cero likes en el momento de la consulta, y con una licencia generica "other" sin terminos detallados. Es util principalmente para reproducir los benchmarks de la competicion mencionada en llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 sin cuantizacion (unico archivo GGUF); no se listan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (BF16) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo (tipo de transformer, atencion, normalizacion, etc.) en la model card ni en los metadatos del Hub. El unico dato estructural es el numero de parametros, 8.953.803.264, que sugiere un modelo denso de aproximadamente 9B, coherente con el nombre "Affine-9B".

Respecto al entrenamiento, la model card no documenta numero de tokens, composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La informacion disponible se limita al proceso de conversion: el modelo se genero con `convert_hf_to_gguf.py --outtype bf16` desde el fork DendriteLabs/llama.cpp en el commit `40e201887`, partiendo del checkpoint dendriteholdings/Affine-9B-head en la revision `841d5c803c974e9d7e1cb387317258e68c9fa696`. Los pesos no se modificaron ni cuantizaron. La model card menciona que este checkpoint es el "teacher" original de la competicion Affine-9B de Ingot del 14 de diciembre de 2026, lo que indica que el modelo se uso como referencia para evaluar o destilar otros modelos, pero no aporta detalles sobre su propio entrenamiento.

## Capacidades

- Generacion de texto conversacional: la etiqueta `conversational` del Hub sugiere uso en dialogos, aunque no se detallan capacidades especificas.
- Razonamiento, codigo, matematicas y vision: no disponible; no hay documentacion al respecto.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el campo de idiomas del Hub esta vacio.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Evaluacion comparativa en llama.cpp: el proposito explicito de esta publicacion es servir el modelo con llama.cpp para ejecutar benchmarks. Se usaria como referencia (teacher) frente a los modelos participantes en la competicion Affine-9B de Ingot, cargando el GGUF BF16 con `llama-server` o `llama-cli` para obtener puntuaciones reproducibles.
- Reproduccion de resultados de la competicion: investigadores que quieran verificar las puntuaciones publicadas de la ronda r000295 pueden descargar este archivo y ejecutar los mismos prompts y parametros de muestreo, ya que los pesos son identicos al checkpoint original sin cuantizacion.
- Analisis de calidad de cuantizacion: al ser un GGUF BF16 sin perdida, sirve como linea base para medir la degradacion de variantes cuantizadas (Q4_K_M, Q8_0, etc.) que se generen a partir del mismo checkpoint.
- Pruebas de integracion de llama.cpp: el archivo permite validar el soporte de llama.cpp (fork DendriteLabs) para la arquitectura del modelo base en un entorno de servidor compatible con endpoints.
- Generacion de texto conversacional en entornos locales: con 8,95B parametros en BF16, el modelo puede ejecutarse en estaciones de trabajo con GPU de 24 GB o superiores para tareas de chat, aunque sin garantias documentadas de calidad.
- Investigacion sobre destilacion: al identificarse como modelo teacher de una competicion, puede emplearse para generar datos sinteticos o evaluar la fidelidad de modelos student derivados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo se convirtio para ejecutar benchmarks en llama.cpp, sin incluir puntuaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: al estar en BF16 sin cuantizar, los pesos ocupan aproximadamente 17,9 GB. Con cache KV y overhead de llama.cpp, se recomienda al menos 20-24 GB de VRAM para contexto moderado; el requisito exacto depende de la longitud de contexto, que no esta documentada.
- GPU recomendadas: A100 40GB/80GB, H100, L40S o RTX 4090 (24 GB) para carga completa en GPU. En GPUs de 16 GB no cabe en BF16 sin offload a CPU.
- Compatibilidad con GPU de consumo: si cabe en RTX 4090 (24 GB) y RTX 5090 si se dispone de ella; no cabe en RTX 4080 (16 GB) ni inferiores en BF16. Para GPUs menores seria necesario cuantizar a partir del checkpoint original, ya que este repo solo ofrece BF16.
- Opciones de despliegue: llama.cpp (objetivo declarado, con el fork DendriteLabs/llama.cpp), y cualquier runtime compatible con GGUF como Ollama o llama-cpp-python. vLLM y TGI no consumen GGUF directamente sin conversion adicional.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales frente a modelos densos de tamano equivalente en formato GGUF.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Affine-9B-head-r000295-GGUF | ~8,95B | no disponible | other | GGUF BF16 | Modelo teacher de competicion; sin benchmarks publicados |
| Llama 3.1 8B Instruct (GGUF) | ~8,03B | 128K | Llama 3.1 Community | GGUF (multiples cuantizaciones) | Ampliamente evaluado, ecosistema maduro |
| Qwen2.5 7B Instruct (GGUF) | ~7,6B | 128K | Apache 2.0 | GGUF (multiples cuantizaciones) | Buen rendimiento en codigo y multilingue |
| Mistral 7B Instruct v0.3 (GGUF) | ~7,2B | 32K | Apache 2.0 | GGUF (multiples cuantizaciones) | Referencia clasica en 7B |

La comparativa de rendimiento no esta disponible porque Affine-9B no publica puntuaciones. En terminos de disponibilidad, los tres modelos alternativos ofrecen licencias permisivas y cuantizaciones listas para usar, mientras que Affine-9B solo distribuye BF16 y con licencia "other" sin detalle.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no hay documentacion sobre datos de entrenamiento ni evaluaciones de sesgo.
- Riesgo de alucinacion: no cuantificado; al no haber benchmarks ni evaluaciones publicadas, no se puede estimar su fiabilidad factual.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados, lo que impide garantizar su uso en tareas multilingues o de contexto largo.
- Restricciones de licencia: la licencia es "other" sin terminos publicados en la informacion disponible; antes de cualquier uso comercial es necesario consultar el repositorio del modelo base para conocer las condiciones reales.
- Caveat para produccion: el repositorio tiene cero descargas y cero likes, y su model card lo describe como un artefacto de evaluacion para una competicion concreta, no como un modelo listo para produccion. Solo se ofrece BF16 (17,9 GB), sin cuantizaciones ligeras, lo que limita su despliegue en hardware de consumo.
- Dependencia de un fork: la conversion se realizo con DendriteLabs/llama.cpp en un commit especifico; puede requerir ese fork o una version de llama.cpp que soporte la arquitectura del modelo base.
- Trazabilidad: la model card no incluye informacion sobre el entrenamiento, la arquitectura ni evaluaciones de seguridad, por lo que no es adecuado como base para decisiones de despliegue sin validacion adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dendriteholdings/Affine-9B-head-r000295-GGUF
- Modelo base: https://huggingface.co/dendriteholdings/Affine-9B-head
- Revision del modelo base: `841d5c803c974e9d7e1cb387317258e68c9fa696`
- Fork de llama.cpp usado en la conversion: DendriteLabs/llama.cpp, commit `40e201887` (no se proporciona URL directa en la informacion disponible)
