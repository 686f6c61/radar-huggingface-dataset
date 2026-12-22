# mradermacher/willay-r1-i1-GGUF

## Resumen

`mradermacher/willay-r1-i1-GGUF` es una coleccion de cuantizaciones GGUF generadas con metodo imatrix del modelo base `SZLHOLDINGS/willay-r1`, publicada por el usuario mradermacher. El modelo base cuenta con 494.032.768 parametros (aproximadamente 494 millones) y esta etiquetado como adaptador (`szl-kind:adapter`) en los metadatos del Hub, con licencia Apache 2.0 y soporte declarado unicamente para ingles.

La relevancia de esta publicacion es practica: ofrece el modelo en formatos cuantizados de entre 0,4 GB y 0,6 GB que permiten ejecutarlo en hardware de consumo mediante llama.cpp u Ollama, algo inviable con los pesos completos en precision original. El repositorio incluye 24 variantes de cuantizacion (desde IQ1_S hasta Q6_K) mas el fichero imatrix empleado para generarlas, lo que facilita ajustar el compromiso entre tamano, velocidad y calidad.

No se dispone de informacion sobre la arquitectura interna, el proceso de entrenamiento ni las capacidades especificas del modelo base en la documentacion proporcionada; la model card se limita a describir el proceso de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q3_K_S, IQ3_S, IQ3_XS, Q2_K, IQ3_M, IQ4_XS, IQ4_NL, Q4_0, Q3_K_M, Q3_K_L, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (todas con prefijo i1, es decir, imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo base `SZLHOLDINGS/willay-r1` en la documentacion disponible. Los metadatos indican que se trata de un adaptador (`szl-kind:adapter`) y que la cuantizacion se realizo con `convert_type: hf` y `quantize_version: 2`, lo que sugiere que los pesos originales estaban en formato Hugging Face y se convirtieron a GGUF antes de cuantizarlos.

El proceso de cuantizacion emplea ficheros imatrix (matrices de importancia) para ponderar los tensores durante la cuantizacion, una tecnica que reduce la perdida de calidad en cuantizaciones agresivas respecto a los metodos estaticos. El autor indica que las variantes IQ suelen ofrecer mejor calidad que las no-IQ de tamano similar. No hay datos sobre tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF, DPO u otras).

## Capacidades

- Generacion de texto conversacional: la etiqueta `conversational` en los metadatos del Hub indica que el modelo esta orientado a dialogos.
- Razonamiento, codigo, matematicas, vision, tool calling, agentes y modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language` de la model card.
- Capacidades especiales adicionales: no disponible.

## Casos de uso

- Prototipado local de asistentes conversacionales en ingles: con cuantizaciones de 0,5 GB (por ejemplo Q4_K_M) el modelo puede ejecutarse en portatiles sin GPU dedicada mediante llama.cpp u Ollama, lo que permite iterar sobre prompts y flujos conversacionales antes de escalar a modelos mayores.
- Evaluacion de adaptadores en pipelines de investigacion: al tratarse de un adaptador cuantizado de apenas 494 millones de parametros, es adecuado para validar tecnicas de cuantizacion imatrix y comparar la degradacion de calidad entre variantes IQ1 a Q6_K en un entorno controlado.
- Despliegue en dispositivos con memoria muy limitada: las variantes IQ1_S e IQ1_M (0,4 GB) permiten ejecutar el modelo en Raspberry Pi, moviles o contenedores con poca RAM, aunque el propio autor advierte que son opciones "para desesperados" y de baja calidad.
- Filtrado o clasificacion de texto en ingles en pipelines de bajo coste: un modelo de este tamano puede usarse como primera etapa de triaje (por ejemplo, descartar consultas irrelevantes) antes de invocar un modelo mayor, reduciendo coste y latencia.
- Generacion de respuestas en entornos air-gapped: al distribuirse como ficheros GGUF y no requerir conexion a servicios externos, encaja en escenarios con requisitos de privacidad donde no se pueden usar APIs en la nube.
- Banco de pruebas para comparativas de cuantizacion: el repositorio incluye el fichero imatrix y 24 variantes, lo que lo convierte en un caso practico para medir perplejidad y throughput de cada tipo de cuantizacion sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,4 GB y 0,6 GB segun la cuantizacion elegida (los pesos ocupan ese tamano; hay que sumar la memoria del contexto KV, cuyo tamano depende de la longitud de contexto, dato no disponible).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM puede alojar el modelo; no se requiere hardware de datacenter.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1060 6 GB, RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (koboldcpp, LM Studio, text-generation-webui). El repo esta marcado como `endpoints_compatible`.
- Latencia y throughput estimados: no disponible; al ser un modelo de ~494 millones de parametros, se espera inferencia muy rapida en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/willay-r1-i1-GGUF | 494 M | no disponible | Apache 2.0 | GGUF (cuantizado) | Cuantizaciones imatrix de un adaptador; solo ingles |
| SZLHOLDINGS/willay-r1 | 494 M | no disponible | Apache 2.0 | Hugging Face (original) | Modelo base sin cuantizar |
| mradermacher/willay-r1-GGUF | 494 M | no disponible | Apache 2.0 | GGUF (estatico) | Cuantizaciones estaticas del mismo modelo base |
| Alternativas de tamano similar (p. ej. Qwen2.5-0.5B, SmolLM2-360M) | 360-500 M | 4K-32K | Apache 2.0 / otras | GGUF, safetensors | No disponibles en la informacion proporcionada; se citan solo como referencia de categoria |

## Limitaciones y advertencias

- El modelo solo declara soporte para ingles; no hay evidencia de capacidades multilingues.
- El autor etiqueta las cuantizaciones IQ1 e IQ2 como "for the desperate" y "very low quality", por lo que las variantes mas pequenas degradan notablemente la calidad.
- Al ser un adaptador (`szl-kind:adapter`), no queda claro en la documentacion si los ficheros GGUF son autocontenidos o requieren el modelo base; conviene verificarlo antes de desplegar.
- No hay informacion sobre sesgos, riesgo de alucinacion, contexto maximo ni comportamiento en produccion; deben evaluarse empiricamente antes de usar en aplicaciones reales.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base podria tener condiciones adicionales no reflejadas en esta ficha; conviene revisar la model card de `SZLHOLDINGS/willay-r1`.
- El campo `szl-audit:2026-12-21` sugiere una auditoria interna del autor del adaptador; no hay detalles publicos sobre su alcance.

## Enlaces

- Repositorio GGUF imatrix: https://huggingface.co/mradermacher/willay-r1-i1-GGUF
- Modelo base: https://huggingface.co/SZLHOLDINGS/willay-r1
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/willay-r1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#willay-r1-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
