# Hygaard/NemoChonk-Nano-95B-A7B-OBLITERATED-oQ4e-MLX

## Resumen

NemoChonk-Nano-95B-A7B-OBLITERATED-oQ4e-MLX es una cuantizacion en formato MLX del modelo NemoChonk Nano 95B A7B en su variante OBLITERATED, una version "abliterada" (sin las capas de rechazo habituales) preparada por Pliny a partir del modelo original de Mistral AI. La ficha corresponde al repositorio publicado por Hygaard, que convierte los pesos a MLX para ejecucion en Apple Silicon y aplica cuantizacion mixta: pesos BF16 seleccionados a 8 bits y expertos MXFP4 sin modificar.

El modelo es un MoE (mixture of experts) con 95B de parametros totales y unos 7B activos por token, disenado para tareas de imagen-texto a texto (pipeline `image-text-to-text`) y con soporte de MTP (multi-token prediction). Su relevancia practica radica en que permite ejecutar un modelo de esa escala en un Mac con memoria unificada grande (96 GB en las pruebas del autor), manteniendo velocidades de generacion utilizables incluso con contextos de 128K.

Los pesos cuantizados suman 54,42 GiB. La licencia es la Mistral 5 Ecosystem Open-Weight License, con aviso de atribucion a Mistral (2026). El repositorio tiene 241 descargas y 2 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con MTP; etiqueta `mistral_large5` |
| Parametros totales | 95B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | 7B (segun el nombre del modelo; recuento no verificado) |
| Longitud de contexto | No disponible de forma explicita; el autor reporta pruebas con entradas de hasta 128K |
| Tipos de cuantizacion | oQ4e (pesos BF16 seleccionados a 8 bits y expertos MXFP4 sin modificar) |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`other`) |
| Formato de pesos | MLX, safetensors |
| Tamano de pesos | 54,42 GiB |
| Tamano del repositorio | 58,5 GB |
| Modalidad | Imagen-texto a texto (`image-text-to-text`) |
| Libreria | MLX (oMLX 0.8.6rc2 con soporte Mistral 5) |
| Modelo base | OBLITERATUS/NemoChonk-Nano-95B-A7B-OBLITERATED |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) con 95B de parametros totales y aproximadamente 7B activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. Incluye soporte de MTP (multi-token prediction), una tecnica que predice varios tokens por paso de decodificacion para aumentar el throughput; en las pruebas del autor se configura con una profundidad maxima adaptativa de 3.

La variante OBLITERATED es una "abliteration" realizada por Pliny sobre el modelo original de Mistral AI: se eliminan o atenuan las direcciones de activacion asociadas al rechazo, de modo que el modelo responde a peticiones que el modelo base rechazaria. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La cuantizacion de Hygaard no reentrena el modelo: convierte a MLX y cuantiza pesos BF16 seleccionados a 8 bits dejando intactos los expertos MXFP4.

## Capacidades

- Generacion de texto conversacional en un pipeline multimodal de imagen-texto a texto.
- Razonamiento con tokens de razonamiento incluidos en el recuento de velocidad (etiquetas think).
- Procesamiento de imagenes junto a texto de entrada, segun el pipeline `image-text-to-text`.
- Prediccion multi-token (MTP) para acelerar la generacion.
- Comportamiento "abliterado": menor tendencia a rechazar peticiones que el modelo base.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo esta cuantizado en MLX y cabe en un Mac con 96 GB de memoria unificada (54,42 GiB de pesos), lo que permite ejecutar un MoE de 95B sin GPU dedicada.
- Asistente multimodal en escritorio: al aceptar entrada de imagen y texto, puede usarse para describir imagenes, extraer informacion de capturas o responder preguntas sobre documentos escaneados en un flujo local.
- Procesamiento de documentos largos: las pruebas del autor con entradas de 128K muestran que el modelo mantiene generacion a 58,5 tokens/s en un solo flujo, adecuado para resumir o consultar documentos extensos.
- Servicio con dos flujos concurrentes: el autor reporta 88,3 tokens/s combinados a 128K con dos flujos, lo que permite atender a dos usuarios simultaneos en un mismo Mac.
- Investigacion sobre alineacion y seguridad: la variante abliterada es util para estudiar el efecto de eliminar capas de rechazo en modelos MoE de gran escala.
- Evaluacion de cuantizacion mixta: el esquema oQ4e (BF16 a 8 bits, expertos MXFP4 intactos) sirve como referencia para medir el impacto de cuantizar selectivamente en modelos MoE.
- Generacion de texto con razonamiento: el autor incluye tokens de razonamiento en las tasas reportadas, por lo que el modelo es apto para tareas que requieren cadenas de pensamiento.

## Benchmarks y rendimiento

El autor publica tasas de prefill y generacion en un Mac con M3 Ultra de 96 GB, usando oMLX 0.8.6rc2 con soporte Mistral 5 y MTP adaptativo con profundidad maxima de 3. Todas las tasas estan en tokens/s e incluyen tokens de razonamiento.

| Entrada por flujo | Prefill (1 flujo) | Prefill (2 combinados) | Generacion (1 flujo) | Generacion (2, cada uno) | Generacion (2 combinados) |
|---|---:|---:|---:|---:|---:|
| 8K | 1.114 | 930 | 74,2 | 53,0 | 106,1 |
| 32K | 1.022 | 848 | 69,2 | 49,8 | 99,5 |
| 128K | 808 | 683 | 58,5 | 44,1 | 88,3 |

El autor genero 2.048 tokens por flujo, o 4.096 para el par de 128K. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria: los pesos cuantizados ocupan 54,42 GiB; se necesita un equipo con memoria unificada o VRAM suficiente para cargarlos mas el overhead de contexto (el autor uso 96 GB).
- GPU recomendadas: Apple Silicon con memoria unificada grande (M3 Ultra de 96 GB en las pruebas del autor). No hay datos para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: no hay informacion; 54,42 GiB supera la VRAM de cualquier GPU de consumo actual (RTX 4090 con 24 GB, por ejemplo).
- Despliegue: MLX con oMLX 0.8.6rc2 (soporte Mistral 5 backportado). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; prefill de 808 a 1.114 tokens/s y generacion de 58,5 a 74,2 tokens/s por flujo en un M3 Ultra de 96 GB.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base OBLITERATUS/NemoChonk-Nano-95B-A7B-OBLITERATED comparte arquitectura y parametros, pero no se han publicado sus cifras de rendimiento en esta ficha. No disponible.

## Limitaciones y advertencias

- Modelo abliterado: la eliminacion de capas de rechazo reduce las salvaguardas del modelo base, lo que aumenta el riesgo de generar contenido inapropiado o danino y exige filtros adicionales en produccion.
- Riesgo de alucinacion: no hay datos especificos; como cualquier LLM, puede inventar hechos, especialmente en contextos largos.
- Idiomas soportados: no disponibles; no se puede garantizar calidad multilingue.
- Licencia: Mistral 5 Ecosystem Open-Weight License; requiere revisar `LICENSE.md` para conocer las restricciones de uso comercial y la obligacion de atribucion (2026 - Mistral).
- Contexto: no se especifica la longitud maxima oficial; las pruebas llegan a 128K, pero no se garantiza que sea el limite del modelo.
- Hardware: los pesos en MLX estan pensados para Apple Silicon; no son directamente utilizables en ecosistemas CUDA sin reconversion.
- Recuento de parametros no verificado: el tamano de 95B totales y 7B activos proviene del nombre del modelo, no de una verificacion independiente.
- Dependencia de oMLX 0.8.6rc2 con soporte Mistral 5 backportado: versiones distintas de la libreria pueden no cargar el modelo correctamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Hygaard/NemoChonk-Nano-95B-A7B-OBLITERATED-oQ4e-MLX
- Modelo base: https://huggingface.co/OBLITERATUS/NemoChonk-Nano-95B-A7B-OBLITERATED
- Revision concreta del modelo base citada por el autor: https://huggingface.co/OBLITERATUS/NemoChonk-Nano-95B-A7B-OBLITERATED/tree/6478ea4cb8974d67b5e43b1d3aaba4da92720ce4
- Licencia: `LICENSE.md` en el repositorio
