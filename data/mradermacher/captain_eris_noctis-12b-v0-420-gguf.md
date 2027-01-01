# mradermacher/Captain_Eris_Noctis-12B-v0.420-GGUF

## Resumen

Captain_Eris_Noctis-12B-v0.420 es un modelo de lenguaje conversacional de aproximadamente 12.250 millones de parametros, publicado por Nitral-AI y obtenido mediante tecnicas de fusion de modelos (mergekit). Esta ficha corresponde a la version cuantizada en formato GGUF publicada por mradermacher (usuario conocido por distribuir cuantizaciones en formatos de bajo consumo de memoria), que facilita su ejecucion local con herramientas como llama.cpp u Ollama sin necesidad de GPUs de gran capacidad.

El modelo esta disponible en multiples niveles de cuantizacion (desde Q2_K hasta Q8_0), lo que permite adaptar el uso a distintos presupuestos de VRAM o RAM, desde equipos de consumo hasta estaciones de trabajo. Su foco declarado es conversacional y en idioma ingles, aunque el contenido tecnico detallado (arquitectura interna, datos de entrenamiento o resultados de benchmarks) no esta documentado en la informacion disponible.

Este lanzamiento resulta relevante para desarrolladores que desean probar modelos de ~12B en local, ya que las cuantizaciones GGUF precalculadas reducen la barrera de entrada al permitir inferencia en CPUs o GPUs con 8-16 GB de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (se indica merge mediante mergekit; la arquitectura base del modelo fusionado no se detalla) |
| Parametros totales | 12.247.782.400 (segun metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (y variantes i1/weighted en el repo companion) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (transformers compatible con GGUF) |

## Arquitectura y entrenamiento

El modelo base fue creado por Nitral-AI mediante mergekit, una herramienta de fusion de modelos que combina pesos de uno o varios modelos preentrenados. No se especifica en la informacion disponible la arquitectura subyacente, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO.

mradermacher ha generado cuantizaciones estaticas (GGUF) a partir del modelo original, preservando los pesos en distintos niveles de precision. Ademas del repositorio principal (static quants), existe un repositorio companion con cuantizaciones ponderadas/imatrix (i1) que suelen ofrecer mejor relacion calidad-tamano a niveles bajos de bits.

## Capacidades

- Generacion de texto conversacional (uso declarado principal).
- Soporte de contexto conversacional multi-turno (longitud de contexto no disponible).
- Idiomas: Ingles (no se declaran otros idiomas).
- Compatibilidad con endpoints y herramientas que consumen GGUF (llama.cpp, Ollama, servidores compatibles).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Capacidades de agentes o multi-step reasoning: no disponible.
- Capacidades multimodales (vision, audio): no disponible.

## Casos de uso

- Chat local en estaciones de trabajo: ejecutar el modelo en Q4_K_M (7,6 GB) con llama.cpp u Ollama para conversaciones en ingles sin conexion a Internet, adecuado para prototipado rapido en desarrollo.
- Evaluacion de modelos fusionados en investigacion: comparar el comportamiento de una fusion de mergekit frente a modelos base en tareas conversacionales, gracias a las cuantizaciones de distintos niveles que permiten experimentar con calidad vs. tamano.
- Puesta en marcha de asistentes personales: integrar un asistente conversacional en ingles para uso individual (ej. redaccion, resumenes) con 8 GB de VRAM en una GPU de consumo.
- Pruebas A/B de cuantizaciones: usar los diferentes niveles (Q2_K a Q8_0) para medir degradacion de calidad en tareas concretas (por ejemplo, generacion de texto libre o respuesta a preguntas) y elegir el nivel optimo.
- Servidia de demo en entornos sin GPU: ejecutar los quants en CPU con Q4_K_S (7,2 GB) para validar el comportamiento antes de invertir en infraestructura GPU.
- Investigacion sobre fusion de modelos conversacionales: analizar cualitativamente las caracteristicas heredadas de los modelos combinados, util para experimentos academicos sobre tecnicas de merge.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia segun cuantizacion:
  - Q2_K: ~4,9 GB.
  - Q3_K_S: ~5,6 GB.
  - Q3_K_M: ~6,2 GB.
  - Q3_K_L: ~6,7 GB.
  - IQ4_XS: ~6,9 GB.
  - Q4_K_S: ~7,2 GB.
  - Q4_K_M: ~7,6 GB.
  - Q5_K_S: ~8,6 GB.
  - Q5_K_M: ~8,8 GB.
  - Q6_K: ~10,2 GB.
  - Q8_0: ~13,1 GB.
- GPUs recomendadas: no se especifican en la informacion. Por tamano, cabria en GPUs de consumo como RTX 3060 12 GB (con Q4_K_M), RTX 4070 12 GB, RTX 4090 24 GB (hasta Q8_0), y GPUs de datacenter como A100 o H100 (si bien el modelo no requiere ese nivel para su tamano).
- Cabida en GPU de consumo: si, en Q4_K_M (~7,6 GB) cabe en GPUs de 8-12 GB; en Q8_0 (~13,1 GB) requiere 16 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el repo tambien es consumible desde transformers con backend GGUF.
- Latencia y throughput: no disponibles en la informacion.

## Comparativa con modelos similares

No disponible: no se proporcionan datos de rendimiento ni se indican modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial permitido; revisar la licencia del modelo base antes de su uso en produccion.
- Solo ingles: el modelo declara unico idioma soportado (en), por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- Fusión mediante mergekit: al ser un modelo fusionado, sus capacidades concretas pueden variar y no estan documentadas con detalle.
- Sin benchmarks publicados: no se puede garantizar calidad frente a alternativas del mismo tamano.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano; no hay evaluaciones publicadas que lo acoten.
- Cuantizaciones de baja precision (Q2_K, Q3_*) pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso real.
- No se detalla la longitud de contexto: en conversaciones largas puede fallar si se excede el contexto efectivo no documentado.
- Sesgos desconocidos: no se documentan; deben asumirse sesgos derivados del dataset de entrenamiento original.

## Enlaces

- Hugging Face (esta version GGUF): https://huggingface.co/mradermacher/Captain_Eris_Noctis-12B-v0.420-GGUF
- Modelo base: https://huggingface.co/Nitral-AI/Captain_Eris_Noctis-12B-v0.420
- Cuantizaciones i1/weighted: https://huggingface.co/mradermacher/Captain_Eris_Noctis-12B-v0.420-i1-GGUF
- Vista general de descargas: https://hf.tst.eu/model#Captain_Eris_Noctis-12B-v0.420-GGUF
- Guia de uso de GGUF (README de ejemplo): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Reflexiones sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
