# mradermacher/GotongRoyong-MixtralMoE-7Bx4-v1.0-i1-GGUF

## Resumen

GotongRoyong-MixtralMoE-7Bx4-v1.0-i1-GGUF es la version cuantizada en formato GGUF del modelo base azale-ai/GotongRoyong-MixtralMoE-7Bx4-v1.0, publicada por el usuario mradermacher. Se trata de una mezcla de expertos (MoE) de tipo Mixtral con 24.153.690.112 parametros totales (segun los safetensors del modelo base) y una estructura de 4 expertos de aproximadamente 7B cada uno, lo que da nombre al modelo (7Bx4). Esta version concreta utiliza cuantizacion con imatrix (i1), lo que permite generar archivos GGUF de menor tamano con una perdida de calidad mas controlada que la cuantizacion estatica convencional.

El modelo esta pensado para inferencia local y despliegue en entornos con recursos limitados mediante llama.cpp y herramientas compatibles con GGUF. La coleccion incluye un amplio abanico de cuantizaciones, desde IQ1_S (5,1 GB) hasta Q6_K (19,9 GB), lo que permite ajustar el equilibrio entre calidad y requisitos de memoria. Es relevante ahora porque ofrece una via practica de ejecutar un MoE de ~24B en hardware de consumo, algo imposible con los pesos en precision completa.

La informacion disponible sobre el modelo base es limitada: la model card del repositorio cuantizado no detalla el contexto, el dataset de entrenamiento ni los idiomas soportados mas alla de la etiqueta "en". Esta ficha se limita a los datos verificables de la informacion proporcionada y marca explicitamente como "no disponible" todo aquello que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de tipo Mixtral, 4 expertos de ~7B (7Bx4) |
| Parametros totales | 24.153.690.112 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (variantes i1 con imatrix) |
| Idiomas soportados | en (segun etiqueta de la model card); resto no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura de mezcla de expertos (MoE) de tipo Mixtral con 4 expertos de aproximadamente 7B parametros cada uno, sumando 24.153.690.112 parametros totales. En una MoE de este tipo, cada token activa un subconjunto de expertos mediante un mecanismo de enrutamiento (router), de modo que el coste computacional por token es inferior al de un modelo denso del mismo tamano total. No se dispone de informacion sobre el numero exacto de expertos activos por token ni sobre la funcion de enrutamiento en la informacion proporcionada.

Respecto al entrenamiento, no consta en la informacion disponible el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste fino supervisado. La model card del repositorio cuantizado es una plantilla generada por mradermacher centrada en el proceso de cuantizacion, no en el entrenamiento del modelo base. La innovacion tecnica destacable de esta publicacion concreta es el uso de cuantizacion con imatrix (importancia matrix), que calcula una matriz de importancia a partir de datos de calibracion para preservar mejor los pesos relevantes en cuantizaciones agresivas (IQ1, IQ2, IQ3).

## Capacidades

- Generacion de texto autoregresiva en ingles (unico idioma etiquetado).
- Razonamiento y generacion de codigo: capacidades esperables de un MoE de este tamano, aunque no se documentan explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a "en" segun la etiqueta de la model card; no se documentan otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Inferencia local eficiente gracias a las cuantizaciones GGUF con imatrix.

## Casos de uso

- Inferencia local en estaciones de trabajo: la cuantizacion Q4_K_M (14,7 GB) permite ejecutar el modelo en una GPU de consumo con 16 GB de VRAM o en CPU con suficiente RAM, habilitando prototipado sin depender de la nube.
- Despliegue en portatiles y equipos modestos: las cuantizaciones IQ2/IQ3 (6,5-12,6 GB) permiten ejecutar el modelo en equipos con 8-16 GB de RAM, utiles para pruebas de concepto y entornos de desarrollo.
- Generacion de texto en ingles para asistentes internos: al estar etiquetado solo en ingles, encaja en herramientas de redaccion, resumen o clasificacion de documentos en ese idioma.
- Experimentacion con arquitecturas MoE: sirve para estudiar el comportamiento de un MoE de 4 expertos en inferencia local y comparar el rendimiento de distintas cuantizaciones.
- Servicio de inferencia ligero con llama.cpp: puede exponerse mediante el servidor integrado de llama.cpp para aplicaciones que requieran una API compatible con OpenAI en entornos sin GPU dedicada.
- Evaluacion comparativa de cuantizaciones: el amplio catalogo de cuantizaciones (de IQ1_S a Q6_K) permite medir el impacto de la compresion en la calidad de salida para un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (tamano del archivo GGUF como referencia minima de memoria):
  - IQ1_S: 5,1 GB; IQ2_XXS: 6,5 GB; IQ2_M: 8,1 GB; Q2_K: 8,9 GB.
  - IQ3_XXS: 9,4 GB; IQ3_M: 10,7 GB; Q3_K_M: 11,7 GB; Q3_K_L: 12,6 GB.
  - IQ4_XS: 13,0 GB; Q4_K_S: 13,8 GB; Q4_K_M: 14,7 GB; Q4_1: 15,2 GB.
  - Q5_K_M: 17,2 GB; Q6_K: 19,9 GB.
- GPU recomendadas: no disponibles de forma oficial. Por tamano, una RTX 4090 (24 GB) puede alojar hasta Q6_K; una RTX 4080/4070 Ti (16 GB) admite Q4_K_M con margen ajustado; GPUs de 12 GB admiten IQ3/IQ4_XS.
- Cabe en GPU de consumo: si, en modelos con 12-24 GB de VRAM para cuantizaciones IQ3 a Q6_K; las cuantizaciones IQ1/IQ2 caben incluso en equipos con 8 GB.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), y servidores compatibles con GGUF. El repositorio esta etiquetado como "endpoints_compatible".
- Latencia y throughput: no disponibles. Al ser un MoE, el throughput depende del numero de expertos activos por token, dato no proporcionado.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| GotongRoyong-MixtralMoE-7Bx4-v1.0 (i1-GGUF) | 24,15B | no disponible | no disponible | GGUF | MoE de 4 expertos, cuantizacion imatrix |
| mradermacher/GotongRoyong-MixtralMoE-7Bx4-v1.0-GGUF (estatico) | 24,15B | no disponible | no disponible | GGUF | Misma base, cuantizacion estatica sin imatrix |
| azale-ai/GotongRoyong-MixtralMoE-7Bx4-v1.0 (base) | 24,15B | no disponible | no disponible | safetensors | Pesos originales sin cuantizar |

No se dispone de datos de rendimiento ni de benchmarks que permitan comparar cualitativamente con alternativas de la misma categoria. La comparativa se limita a parametros, formato y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al no conocerse el dataset de entrenamiento, no es posible evaluar sesgos.
- Riesgo de alucinacion: inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad para este modelo.
- Limitaciones de idioma: la unica etiqueta de idioma es "en"; el rendimiento en castellano u otros idiomas no esta garantizado.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede confirmar el uso comercial. Es imprescindible verificar la licencia del modelo base antes de un despliegue en produccion.
- Cuantizaciones agresivas: las variantes IQ1 e IQ2 (5,1-8,1 GB) degradan notablemente la calidad; la propia model card las describe como "for the desperate" o "mostly desperate". Para produccion se recomienda Q4_K_M o superior.
- Contexto desconocido: al no documentarse la longitud de contexto, no se debe asumir una ventana larga en produccion.
- Modelo base poco documentado: la ausencia de datos sobre entrenamiento, evaluacion y licencia limita la confianza para uso critico.

## Enlaces

- Repositorio GGUF con imatrix: https://huggingface.co/mradermacher/GotongRoyong-MixtralMoE-7Bx4-v1.0-i1-GGUF
- Repositorio GGUF estatico: https://huggingface.co/mradermacher/GotongRoyong-MixtralMoE-7Bx4-v1.0-GGUF
- Modelo base: https://huggingface.co/azale-ai/GotongRoyong-MixtralMoE-7Bx4-v1.0
- Pagina de descargas del autor: https://hf.tst.eu/model#GotongRoyong-MixtralMoE-7Bx4-v1.0-i1-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
