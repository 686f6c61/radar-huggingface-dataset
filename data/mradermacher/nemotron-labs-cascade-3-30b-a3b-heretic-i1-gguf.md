# mradermacher/Nemotron-Labs-Cascade-3-30B-A3B-Heretic-i1-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-Heretic-i1-GGUF es una cuantizacion en formato GGUF, generada por mradermacher, del modelo base synthetic0x/Nemotron-Labs-Cascade-3-30B-A3B-Heretic. Se trata de un modelo de mezcla de expertos (MoE) de aproximadamente 31.580 millones de parametros totales, con arquitectura hibrida que combina atencion transformer con capas Mamba-2 (familia nemotron_h), derivado de la linea Nemotron de NVIDIA. La variante "Heretic" indica que el modelo ha sido sometido a un proceso de abliteracion, es decir, se han eliminado las direcciones de rechazo en el espacio de activaciones para reducir las restricciones de seguridad del modelo original.

El modelo esta orientado a razonamiento (reasoning) y uso de herramientas (tool-use), y se distribuye exclusivamente en ingles. Su relevancia actual radica en que ofrece una via para ejecutar un modelo MoE de ~30B con cuantizaciones desde ~18 GB en hardware de consumo, manteniendo la arquitectura hibrida Mamba-2/transformer que reduce el coste de atencion en contextos largos. La cuantizacion i1 emplea un fichero imatrix para ponderar los tensores durante la cuantizacion, lo que mejora la calidad respecto a cuantizaciones estaticas del mismo tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida transformer + Mamba-2 (familia nemotron_h) |
| Parametros totales | 31.577.940.288 (~31,6B) |
| Parametros activos | 3B (segun sufijo A3B del nombre; dato no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_XS, Q3_K_S, IQ4_XS, Q4_0, Q2_K_S, IQ3_M, Q3_K_M, Q4_1, Q3_K_L, Q4_K_S, Q5_K_S, Q4_K_M; versiones estaticas en el repo -GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | openmdw-1.1 (license: other) |
| Formato de pesos | GGUF (cuantizado); modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos hibrida de la familia nemotron_h, que combina capas de atencion transformer con capas Mamba-2 (state space models). Este diseno busca reducir el coste computacional de la atencion en secuencias largas manteniendo la capacidad expresiva de los transformers. El sufijo A3B del nombre indica que, de los ~31,6B parametros totales, aproximadamente 3B estarian activos por token, lo que explica que las cuantizaciones ocupen tan solo ~18-25 GB pese al tamano total.

La model card del repositorio de cuantizacion no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La variante "Heretic" hace referencia a un proceso de abliteracion sobre el modelo original, que modifica los pesos para eliminar las direcciones de rechazo; no se documenta en la informacion disponible el metodo exacto ni el impacto cuantitativo de dicho proceso. La cuantizacion i1 utiliza un fichero imatrix (0,2 GB) para ponderar la importancia de los tensores durante la cuantizacion.

## Capacidades

- Generacion de texto y razonamiento (tag "reasoning").
- Uso de herramientas y function calling (tag "tool-use").
- Razonamiento multi-paso orientado a agentes.
- Capacidades conversacionales (tag "conversational").
- Soporte de modo de razonamiento con etiquetas think (mencionado en los tags de la model card).
- Capacidades multilingues: limitadas al ingles (language: en).
- Vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes autonomos con uso de herramientas: el modelo soporta tool calling y razonamiento multi-paso, lo que permite integrarlo en bucles de agente que invocan APIs externas y encadenan llamadas.
- Asistente de codigo en local: con cuantizaciones Q4_K_M (~24,6 GB) puede ejecutarse en una GPU de 24 GB y usarse como copiloto de programacion sin dependencia de la nube.
- Razonamiento sobre documentos largos: la arquitectura hibrida Mamba-2 reduce el coste de atencion, adecuada para tareas de resumen y analisis de textos extensos (longitud de contexto exacta no disponible).
- Despliegue en hardware de consumo: las cuantizaciones IQ2/IQ3 (~18 GB) permiten ejecutar el modelo en GPUs de 24 GB o incluso en configuraciones con memoria unificada, algo inviable con el modelo en precision completa.
- Experimentacion en investigacion sobre abliteracion: al ser una variante "Heretic", sirve para estudiar el efecto de la eliminacion de direcciones de rechazo en el comportamiento del modelo.
- Pipelines de generacion de texto en ingles: para tareas de redaccion, clasificacion y extraccion de informacion en entornos donde solo se requiere ingles.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece mas de 20 variantes i1, util para medir el compromiso calidad/tamano en un MoE de ~30B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~18 GB con cuantizaciones IQ1/IQ2/IQ3; ~22-25 GB con Q4_K_S/Q4_K_M; ~24-30 GB con Q5/Q6.
- GPU recomendadas: A100 40/80 GB, H100, RTX 4090 (24 GB) para cuantizaciones Q4_K_M o inferiores.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con Q4_K_M (~24,6 GB, al limite) o con cuantizaciones IQ3/IQ2 (~18 GB) con margen.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers y endpoints.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-Heretic-i1-GGUF | ~31,6B (A3B) | no disponible | no disponible | openmdw-1.1 | GGUF en HF |
| Nemotron-Labs-Cascade-3-30B-A3B-Heretic (base) | ~31,6B (A3B) | no disponible | no disponible | openmdw-1.1 | safetensors en HF |
| Nemotron-Labs-Cascade-3-30B-A3B-Heretic-GGUF (estatico) | ~31,6B (A3B) | no disponible | no disponible | openmdw-1.1 | GGUF estatico en HF |

No se dispone de datos de benchmarks ni de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al estar entrenado solo en ingles, los sesgos culturales seran anglocentricos.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se aportan metricas de fidelidad.
- Limitaciones de contexto o idioma: solo ingles; longitud de contexto no disponible.
- Restricciones de licencia: openmdw-1.1 (license: other); es necesario revisar los terminos en https://openmdw.ai/license/1-1/ antes de uso comercial.
- La variante "Heretic" ha sido abliterada, lo que puede degradar la calidad en tareas que requieren rechazo o matices de seguridad; no se documenta el impacto.
- Las cuantizaciones de baja precision (IQ1, IQ2, Q2_K) tienen calidad reducida; la model card recomienda Q4_K_M como opcion rapida y recomendada.
- El repositorio ocupa 459,6 GB en total por incluir todas las variantes; descargar solo el fichero necesario.
- El modelo base es de terceros (synthetic0x), no directamente de NVIDIA; la procedencia del entrenamiento no esta verificada en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Nemotron-Labs-Cascade-3-30B-A3B-Heretic-i1-GGUF
- Modelo base: https://huggingface.co/synthetic0x/Nemotron-Labs-Cascade-3-30B-A3B-Heretic
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Nemotron-Labs-Cascade-3-30B-A3B-Heretic-GGUF
- Pagina de descargas: https://hf.tst.eu/model#Nemotron-Labs-Cascade-3-30B-A3B-Heretic-i1-GGUF
- Licencia: https://openmdw.ai/license/1-1/
