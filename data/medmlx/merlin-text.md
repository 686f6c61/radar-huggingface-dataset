# MedMLX/merlin-text

## Resumen

Merlin text es el codificador de texto del modelo multimodal Merlin, desarrollado por Louis Blankemeier, Ashwin Kumar y colegas en Stanford, y redistribuido en formato MLX por MedMLX para ejecutarse en Apple Silicon. Su funcion no es generar texto, sino proyectar informes radiologicos y frases clinicas a un espacio vectorial compartido de 512 dimensiones junto con las caracteristicas de imagen de tomografia computarizada (TC) del modelo Merlin, de modo que texto e imagen puedan compararse directamente por similitud coseno.

La pieza clave es que permite recuperar y puntuar hallazgos radiologicos (por ejemplo, "cirrhosis", "normal liver", "ascites") contra un estudio de TC concreto sin entrenar ningun clasificador especifico. Es relevante ahora porque el articulo original se publico en Nature en 2026 y esta conversion abre la inferencia local en Mac con chip de Apple, sin GPU dedicada ni servicios en la nube, algo poco habitual en modelos medicos de este tipo.

El repositorio ocupa 0,5 GB e incluye el encoder FP32 en `text.safetensors` (507 MB de tensores Longformer), las proyecciones de imagen y texto en `projection.safetensors`, el tokenizador BPE byte-level de Longformer base y la configuracion con el limite de 1.024 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Longformer (encoder con atencion de ventana deslizante) |
| Parametros totales | no disponible (el repo pesa 0,5 GB en FP32; el encoder ocupa 507 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (limite indicado en `config.json`) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en FP32) |
| Idiomas soportados | no disponible (tokenizador BPE byte-level de Longformer base) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), FP32 |

## Arquitectura y entrenamiento

El modelo es un encoder Longformer en su variante base, con tokenizador BPE byte-level identico al de `allenai/longformer-base-4096` (licencia Apache 2.0) y vocabulario y merges equivalentes a los del tokenizador Clinical-Longformer que carga Merlin. La atencion es de ventana deslizante, lo que explica el limite practico de 1.024 tokens en esta conversion. La salida del encoder se pasa por una proyeccion lineal entrenada de forma contrastiva para alinearla con la proyeccion de imagen en un espacio comun de 512 valores.

El entrenamiento procede del checkpoint original de Stanford MIMI, `i3_resnet_clinical_longformer_best_clip_04-02-2024_23-21-36_epoch_99.pt`, que empareja cada TC con su informe radiologico mediante un objetivo contrastivo tipo CLIP. La conversion a MLX selecciona el encoder `encode_text` y ambas proyecciones contrastivas, y adapta el layout de los tensores. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; al ser un modelo contrastivo de representaciones, no aplica un ajuste por preferencias en el sentido habitual de los LLM.

## Capacidades

- Extraccion de embeddings de texto clinico y frases radiologicas en un espacio de 512 dimensiones.
- Similitud coseno entre texto y caracteristicas de imagen de TC del modelo Merlin, para puntuar hallazgos contra un estudio concreto.
- Procesamiento de informes y frases en ingles clinico (los ejemplos de la model card son terminos en ingles).
- Funcionamiento como extractor de caracteristicas (`pipeline_tag: feature-extraction`), no como modelo generativo: no produce texto libre.
- Ejecucion local en Apple Silicon mediante MLX, con descarga de pesos en el primer uso.
- Integracion con el paquete `merlin-mlx` (version >= 0.2.0) y con `medmlx[mcp]` (>= 0.13.1) para flujos de trabajo con servidor MCP.
- Entrada de imagen 3D en unidades Hounsfield con metadatos de modalidad, intensidad y unidades espaciales (`ct.json`).

## Casos de uso

- Recuperacion de hallazgos en TC: dado un estudio de TC y una lista de terminos ("cirrhosis", "normal liver", "ascites"), el modelo devuelve una puntuacion de similitud por termino que permite priorizar hallazgos candidatos para revision radiologica.
- Triaje de informes: comparar el texto de un informe con las caracteristicas de imagen para detectar discrepancias entre lo descrito y lo observado, usando la similitud coseno como senal de alerta.
- Anotacion asistida de datasets: ordenar automaticamente estudios por relevancia frente a una patologia concreta antes de que un radiologo los revise, reduciendo el tiempo de seleccion de casos.
- Busqueda semantica en archivos radiologicos: indexar los embeddings de texto de miles de informes y recuperar los mas proximos a una consulta clinica o a las caracteristicas de una imagen de referencia.
- Investigacion retrospectiva: construir cohortes por similitud texto-imagen sobre conjuntos publicos como HCC-TACE-Seg (TCIA), sin reentrenar el modelo.
- Validacion de pipelines multimodales: usar el encoder de texto como referencia para comprobar que las caracteristicas de imagen de Merlin se alinean correctamente con descripciones clinicas conocidas.
- Prototipado en portatil: desarrollar y depurar flujos de analisis de TC en un Mac con chip de Apple antes de escalar a infraestructura con GPU.

## Benchmarks y rendimiento

La model card incluye una tabla de similitud coseno entre texto y el estudio de TC HCC_063 del conjunto HCC-TACE-Seg (TCIA, CC BY 4.0), calculada con `merlin-mlx`:

| Texto | Similitud coseno con el estudio |
|---|---:|
| cirrhosis | 0,49 |
| normal liver | 0,33 |
| ascites | 0,32 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card advierte que una similitud mas alta indica mayor acuerdo en el espacio aprendido por Merlin, que los textos deben compararse contra un mismo estudio y que un valor aislado no es una probabilidad.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el encoder FP32 ocupa 507 MB y el repositorio completo 0,5 GB; con las proyecciones y el tokenizador, la inferencia cabe holgadamente en menos de 2 GB de memoria.
- GPU recomendadas: no se especifican; el modelo esta pensado para Apple Silicon via MLX, por lo que el hardware objetivo son chips M1, M2, M3 o M4 en adelante.
- Cabe en GPU de consumo: si, en cualquier Mac con chip de Apple; no se documenta soporte para GPU NVIDIA o AMD en esta conversion.
- Opciones de despliegue: MLX (`merlin-mlx` >= 0.2.0), CLI `medmlx run merlin-text`, API de Python `merlin_mlx.text.run`, y flujo MCP con `medmlx[mcp]` >= 0.13.1. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Merlin text (MedMLX) | Encoder contrastivo texto-imagen medica | 1.024 tokens | no disponible (0,5 GB en FP32) | MIT | Hugging Face, MLX |
| Merlin original (Stanford MIMI) | Modelo multimodal TC + texto | no disponible | no disponible | MIT | Hugging Face, PyTorch |
| Clinical-Longformer | Encoder de texto clinico | 4.096 tokens | no disponible | Apache 2.0 (tokenizador) | Hugging Face |
| Longformer base | Encoder de texto general | 4.096 tokens | no disponible | Apache 2.0 | Hugging Face |

La diferencia principal frente a Clinical-Longformer y Longformer base es que Merlin text no es un encoder de texto generico: su proyeccion esta entrenada de forma contrastiva contra caracteristicas de imagen de TC, lo que le permite puntuar texto frente a un estudio concreto. Frente al Merlin original, esta version es una conversion a MLX que solo incluye el encoder de texto y las proyecciones, no el encoder de imagen completo (que esta en el repositorio hermano `MedMLX/merlin`).

## Limitaciones y advertencias

- No es un modelo generativo: no produce informes ni respuestas en lenguaje natural, solo embeddings.
- Las similitudes coseno no son probabilidades ni diagnosticos; la propia model card indica que un valor aislado no debe interpretarse como tal.
- Limite de 1.024 tokens en esta conversion, inferior a los 4.096 tokens del Longformer base original, lo que restringe informes largos.
- Idioma: no se documentan idiomas soportados; los ejemplos y el entrenamiento original son en ingles clinico, por lo que el rendimiento en castellano no esta verificado.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible, pero el modelo se entrena con datos clinicos reales y hereda los sesgos de la poblacion de esos datasets.
- Riesgo de falsos positivos o negativos al usar la similitud como criterio de triaje; requiere validacion local antes de uso asistencial.
- Uso previsto de investigacion: los tags incluyen `research`; no se declara validacion regulatoria ni uso clinico directo.
- Licencia MIT en el modelo y en el codigo original; el tokenizador procede de Longformer base bajo Apache 2.0, por lo que hay que respetar ambas licencias.
- Dependencia de Apple Silicon: la conversion MLX no funciona en GPU NVIDIA sin reconvertir los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/merlin-text
- Repositorio de imagen Merlin: https://huggingface.co/MedMLX/merlin
- Guia del modelo: https://medmlx.org/models/merlin-mlx/
- Empezar con MedMLX: https://medmlx.org/get-started/
- Repositorio GitHub: https://github.com/MedMLX/merlin-mlx
- Archivos del modelo: https://huggingface.co/MedMLX/merlin-text/tree/main
- Articulo de MedMLX: https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
- Articulo original (Nature, 2026): https://doi.org/10.1038/s41586-026-10181-8
- Checkpoint original de Stanford MIMI: https://huggingface.co/stanfordmimi/Merlin/tree/66dd07585de79e4d8d70d67806da88f3ccaa5a0c
- Codigo original de Stanford MIMI: https://github.com/StanfordMIMI/Merlin
- Tokenizador de origen (Longformer base): https://huggingface.co/allenai/longformer-base-4096
- Dataset HCC-TACE-Seg (TCIA): https://doi.org/10.7937/TCIA.5FNA-0924
- Licencia MIT: https://huggingface.co/MedMLX/merlin-text/blob/main/LICENSE
- Licencia Apache 2.0 del tokenizador: https://huggingface.co/MedMLX/merlin-text/blob/main/LICENSE-APACHE
