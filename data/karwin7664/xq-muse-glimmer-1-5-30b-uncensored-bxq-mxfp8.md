# karwin7664/XQ-Muse-Glimmer-1.5-30B-Uncensored-BXQ-MXFP8

## Resumen

XQ-Muse-Glimmer-1.5-30B-Uncensored-BXQ-MXFP8 es un checkpoint cuantizado en formato GGUF v3 del modelo OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicado por el autor karwin7664. Se trata de una cuantizacion de 8 bits con esquema MXFP8 (bloques de 32 elementos, escala UE8M0 y mantisa E4M3, identificador GGUF 70) generada con la herramienta XQ v4.0 y orientada al motor de inferencia CUDAXceed y sus forks por arquitectura de GPU.

El modelo base es un transformer denso de aproximadamente 27.855 millones de parametros (etiquetado como "30B" por el autor del modelo original), con licencia Apache-2.0 y soporte declarado para ingles, coreano, chino y japones. La variante cuantizada ocupa 28,8 GB en el repositorio y el archivo principal pesa 26,847 GiB, lo que permite cargarlo en torno a 25,5 GiB de VRAM sin contar los embeddings en RAM del host.

Su relevancia es acotada pero especifica: no es un modelo nuevo, sino una distribucion de pesos optimizada para desbloquear el rendimiento completo (2,00x) de las instrucciones MMA con escala por bloques en Blackwell de consumo (sm_120a, RTX 5090) y en Blackwell/Hopper de centro de datos. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no incluye benchmarks ni datos de entrenamiento propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (etiqueta "dense" en el repositorio; detalles internos de la arquitectura base no disponibles) |
| Parametros totales | 27.854.794.240 (~27,85 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP8: bloques de 32 elementos con escala UE8M0 y E4M3 (identificador GGUF 70); cuantizador XQ v4.0 / VTQ 1.0 GGUF v3 |
| Idiomas soportados | Ingles (en), coreano (ko), chino (zh), japones (ja) |
| Licencia | Apache-2.0 (LICENSE del modelo base conservada literalmente) |
| Formato de pesos | GGUF v3 (26,847 GiB el archivo; 28,8 GB el repositorio) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 27,85 mil millones de parametros. La model card del repositorio no documenta el numero de capas, dimensiones ocultas, mecanismo de atencion ni configuracion del tokenizador, por lo que esos datos no estan disponibles. Tampoco se proporciona informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni si se aplicaron tecnicas de RLHF o DPO en el modelo original.

La innovacion tecnica de esta ficha reside en la cuantizacion, no en la arquitectura. XQ v4.0 produce un formato MXFP8 con escala compartida por bloques de 32 elementos (formato de microescalado UE8M0 con valores E4M3), que corresponde al identificador 70 del estandar GGUF v3. Segun el autor, este formato esta disenado para aprovechar el doble de throughput (2,00x) de las instrucciones MMA con escala por bloques en GPU Blackwell de consumo (sm_120a) y en Blackwell/Hopper de centro de datos, manteniendo una perdida de precision calificada como "casi sin perdidas" frente al modelo de 8 bits de referencia. El modelo se distribuye con soporte para los motores CUDAXceed y sus forks especificos (BlackwellXceed-Dense, HopperXceed-Dense, AdaXceed-Dense, AmpereXceed-Dense, TuringXceed-Dense y VoltaXceed-Dense).

## Capacidades

- Generacion de texto en ingles, coreano, chino y japones, segun los metadatos del repositorio.
- Modelo de tipo "uncensored": el autor elimina o relaja las restricciones de contenido del modelo base (no se detalla la metodologia).
- Compatible con endpoints de inferencia (etiqueta "endpoints_compatible").
- No se documentan capacidades de razonamiento avanzado, codigo, matematicas, vision, audio, tool calling ni agentes. No disponibles.
- No se menciona modo de pensamiento ni etiquetas think en la model card.

## Casos de uso

- Despliegue en GPU Blackwell de consumo (RTX 5090): el checkpoint MXFP8 esta optimizado para el identificador GGUF 70 y las instrucciones MMA con escala por bloques de sm_120a, por lo que es el escenario para el que fue construido.
- Inferencia en centro de datos con Hopper o Blackwell (H100, H200, B200): el formato MXFP8 y los forks HopperXceed-Dense y BlackwellXceed-Dense permiten ejecutar el modelo a traves de CUDAXceed sin reconvertir pesos.
- Experimentacion con cuantizacion de 8 bits: util para investigadores que quieran evaluar la degradacion de calidad de MXFP8 frente al modelo base de 27,85 mil millones de parametros en tareas de generacion de texto.
- Generacion de texto multilingue (en, ko, zh, ja): el modelo declara esos cuatro idiomas, lo que lo hace candidato para prototipos de traduccion o generacion en esos idiomas, siempre que se valide la calidad empiricamente.
- Integracion en pipelines con la cadena de herramientas XQ/VTQ: el repositorio documenta el codec VTQ 1.0 GGUF v3 y los repositorios de motores, lo que facilita reproducir el flujo de cuantizacion sobre otros checkpoints.
- Pruebas de contenido sin filtros: dado el caracter "uncensored" declarado, puede usarse en entornos de investigacion controlados para estudiar comportamiento del modelo sin las salvaguardas del modelo original, con las advertencias legales y eticas correspondientes.
- Evaluacion comparativa de motores: el modelo sirve para medir rendimiento de CUDAXceed frente a otros runners (llama.cpp, vLLM) en el mismo checkpoint GGUF, aunque no hay datos publicados de latencia o throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor indica un rendimiento teorico de 2,00x en las instrucciones MMA con escala por bloques en sm_120a y en Blackwell/Hopper de centro de datos, pero se trata de una caracteristica del hardware y del formato, no de una medicion publicada sobre este checkpoint.

## Requisitos de hardware

- VRAM estimada: aproximadamente 25,5 GiB para cargar el archivo de 26,847 GiB sin colocar los embeddings en RAM del host, segun la model card.
- GPU objetivo nativo: Blackwell de consumo (RTX 5090, sm_120a) y Blackwell/Hopper de centro de datos (B200, B300 Ultra, RTX PRO 6000, H100 SXM5/PCIe/NVL, H200, GH200), a traves de los forks BlackwellXceed-Dense y HopperXceed-Dense.
- GPUs compatibles mediante ejecucion nativa o portable CUDA: Ada Lovelace (RTX 40, L40S, RTX 6000 Ada), Ampere (A100, CMP 170HX, RTX 30), Turing (Quadro RTX 6000/8000, 2080 Ti, T4) y Volta (V100, Titan V).
- GPU de consumo: con ~25,5 GiB de VRAM, no cabe en tarjetas consumer de 24 GB (RTX 4090, RTX 5090 de 32 GB si cabe; la RTX 5090 es el objetivo principal). La model card menciona una nota sobre GPU de 16 GB con cuantizacion 3-bit, pero el texto esta truncado y no se puede confirmar el detalle.
- Opciones de despliegue: motor CUDAXceed (repositorio principal y forks por arquitectura). No se documenta compatibilidad con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles.
- Opciones en la nube: el autor incluye enlaces de despliegue 1-click en Vast.ai y RunPod.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XQ-Muse-Glimmer-1.5-30B-Uncensored-BXQ-MXFP8 (este) | 27,85 mil millones (denso) | No disponible | GGUF v3, MXFP8 | Apache-2.0 | Hugging Face, 0 descargas |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (base) | ~30 mil millones (denso) | No disponible | Original del modelo base, no disponible en esta ficha | Apache-2.0 | Hugging Face |
| Modelos densos de ~27-30B en MXFP8 / 8 bits cuantizado en GGUF | Variable | No disponible | GGUF v3 | Variable | No disponible |

No hay datos de benchmarks publicados que permitan una comparativa de rendimiento con otros modelos. La comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. No se documenta el proceso de alineacion ni el dataset de entrenamiento del modelo base.
- Riesgo de alucinacion: no evaluado; sin benchmarks ni validacion publicada, el riesgo debe asumirse como el de un modelo denso de 27,85 mil millones de parametros sin datos de fiabilidad.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible; solo se declaran cuatro idiomas (en, ko, zh, ja) y no hay evaluacion de calidad por idioma.
- Restricciones de licencia: Apache-2.0 en el checkpoint y en el modelo base, por lo que el uso comercial esta permitido segun esa licencia, siempre que se conserven avisos y la LICENSE. Sin embargo, el caracter "uncensored" puede afectar al cumplimiento normativo en productos orientados al consumidor.
- El formato MXFP8 y el identificador GGUF 70 no son estandar en la mayoria de los runners de codigo abierto; el repositorio solo documenta ejecucion con CUDAXceed y sus forks. Esto limita la portabilidad.
- Repositorio de terceros: el autor (karwin7664) no es el autor del modelo base y el repositorio tiene 0 descargas y 0 likes, lo que refuerza la necesidad de validar el checkpoint antes de usarlo en produccion.
- La model card contiene contenido comercial y enlaces de afiliacion (Vast.ai, RunPod); no deben interpretarse como validacion tecnica.
- No hay datos de latencia, throughput, memoria exacta por cuantizacion ni benchmarks que permitan planificar un despliegue en produccion.
- La nota de la model card sobre GPU de 16 GB y 3-bit esta truncada; no se puede confirmar el requisito exacto en ese escenario.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/karwin7664/XQ-Muse-Glimmer-1.5-30B-Uncensored-BXQ-MXFP8
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Motor CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks de CUDAXceed: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta del autor en X: https://x.com/CudaXceed
- Sponsors del autor: https://github.com/sponsors/wjsghk7664
- Fork BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- Fork HopperXceed-Dense: https://github.com/wjsghk7664/HopperXceed-Dense
- Fork AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- Fork AmpereXceed-Dense: https://github.com/wjsghk7664/AmpereXceed-Dense
- Fork TuringXceed-Dense: https://github.com/wjsghk7664/TuringXceed-Dense
- Fork VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
- Forks MoE + Dense: https://github.com/wjsghk7664/BlackwellXceed , https://github.com/wjsghk7664/HopperXceed , https://github.com/wjsghk7664/AdaXceed , https://github.com/wjsghk7664/AmpereXceed , https://github.com/wjsghk7664/TuringXceed , https://github.com/wjsghk7664/VoltaXceed
- Cuantizador XQ / VTQ: https://github.com/wjsghk7664/XQ
- Plantilla de despliegue en la nube: https://github.com/wjsghk7664/cudaxceed-cloud
- Vast.ai (1-click): https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FXQ-Muse-Glimmer-1.5-30B-Uncensored-BXQ-MXFP8
- RunPod: https://runpod.io?ref=f5b5tjov
