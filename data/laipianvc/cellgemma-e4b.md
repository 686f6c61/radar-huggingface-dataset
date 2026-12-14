# LaipianVc/cellgemma-e4b

## Resumen

CellGemma es un modelo de lenguaje especializado en biología computacional desarrollado por Google DeepMind sobre la arquitectura Gemma 4 E4B. Su propósito es predecir la respuesta transcripcional de células humanas frente a perturbaciones experimentales, como tratamientos con moléculas pequeñas, edición génica CRISPR (simple y combinada), citoquinas y estudios clínicos. El modelo procesa una línea base de expresión génica junto con la descripción de la perturbación y genera una lista rankeada de genes diferencialmente expresados.

A diferencia de un modelo conversacional, CellGemma es un modelo de predicción no conversacional que extiende el vocabulario del tokenizador base con 20.000 símbolos de genes codificantes de proteínas humanas, de modo que cada gen se codifica como un único token. El sistema funciona en dos etapas: el modelo de lenguaje predice genes residuales respecto a una línea base de desplazamiento medio, y un decodificador MLP específico por dataset convierte esa salida en vectores continuos de expresión y log-fold change.

La relevancia del modelo reside en su enfoque de predecir el residuo sobre una línea base de mean-shift, lo que permite que un único checkpoint cubra todos los datasets y tipos de perturbación, mientras que los decodificadores de expresión son específicos por dataset. Esto reduce el coste computacional y facilita la generalización a perturbaciones no vistas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gemma 4 E4B (dense, decoder-only, atención híbrida con sliding window local y atención global) |
| Parámetros totales | 8B con embeddings (7.730.531.370 según metadatos del Hub) |
| Parámetros activos | 4,5B efectivos (usa Per-Layer Embeddings, PLE) |
| Longitud de contexto | 16K tokens |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo no conversacional orientado a texto biológico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Capas | 42 |
| Ventana deslizante | 512 tokens |
| Tamaño de vocabulario | 282K (incluye 20K símbolos génicos humanos) |
| Modalidades | Texto |

## Arquitectura y entrenamiento

CellGemma se construye sobre Gemma 4 E4B, un transformer decoder-only denso de 42 capas. La "E" de E4B significa parámetros efectivos: el modelo emplea Per-Layer Embeddings (PLE), que asigna a cada capa del decodificador una pequeña embedding propia por token. Estas tablas son grandes pero solo se usan para búsquedas rápidas, por lo que el recuento efectivo de parámetros (4,5B) es mucho menor que el total (8B). Hereda además la atención híbrida de E4B, que intercala atención local con ventana deslizante de 512 tokens y atención global; las capas globales usan claves y valores unificados y Proportional RoPE (p-RoPE) para optimizar memoria en contextos largos.

El entrenamiento se realizó en dos fases. Primero, un preentrenamiento sobre datos de scRNA-seq no perturbados de scBaseCount, HCA y CellxGene, con tareas como anotación de tipos celulares. Después, un fine-tuning sobre 10 datasets públicos de perturbación que abarcan moléculas pequeñas, CRISPR simple y combinado, citoquinas y estudios clínicos. El modelo predice el residuo respecto a una línea base de mean-shift, de modo que solo necesita aprender las respuestas específicas de cada perturbación y no las compartidas. Un único checkpoint cubre todos los datasets, mientras que los ExpressionDecoders (MLP ligeros) son específicos por dataset.

## Capacidades

- Predicción de genes diferencialmente expresados: genera listas rankeadas de genes con signo (+GENE para sobreexpresados, -GENE para infraexpresados) respecto a una línea base de mean-shift.
- Procesamiento de perturbaciones químicas: acepta nombre de fármaco, SMILES y concentración para moléculas pequeñas.
- Procesamiento de perturbaciones genéticas: soporta CRISPR simple y combinado.
- Procesamiento de citoquinas y estudios clínicos.
- Codificación génica nativa: cada símbolo génico humano es un único token, lo que evita la fragmentación en subpalabras.
- Predicción de expresión continua: mediante los ExpressionDecoders específicos por dataset, convierte la salida rankeada en vectores de expresión y log-fold change.
- Cobertura multi-dataset con un solo checkpoint: un único modelo cubre 10 datasets y múltiples tipos de perturbación.
- No soporta tool calling ni function calling (modelo no conversacional).
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el modelo está orientado a texto biológico en inglés técnico.

## Casos de uso

- Descubrimiento de fármacos: dado un compuesto candidato descrito por su SMILES y concentración, CellGemma predice qué genes se sobreexpresan o infraexpresan, lo que permite priorizar compuestos con perfiles transcripcionales deseados antes de ensayos húmedos.
- Diseño de experimentos CRISPR: para una edición génica simple o combinada, el modelo predice la respuesta transcripcional residual, ayudando a seleccionar combinaciones de genes diana con efectos sinérgicos o compensatorios.
- Priorización de mecanismos de acción: al evaluar perturbaciones con mecanismos no vistos, el modelo estima la respuesta génica específica más allá del desplazamiento medio compartido, útil para identificar mecanismos novedosos.
- Estudios de citoquinas e inmunología: permite predecir la respuesta de líneas celulares a estímulos con citoquinas, apoyando el diseño de experimentos de señalización inmune.
- Validación in silico de líneas celulares: para líneas celulares no vistas, el modelo generaliza la predicción de respuesta, lo que permite evaluar la relevancia de un modelo celular antes de experimentar con él.
- Análisis de estudios clínicos: con datos de estudios clínicos, el modelo puede predecir respuestas transcripcionales a tratamientos, apoyando el análisis de cohorts y la identificación de biomarcadores.
- Integración en pipelines bioinformáticos: la salida rankeada de genes y los vectores de expresión del ExpressionDecoder pueden integrarse en flujos de análisis diferencial, enriquecimiento funcional o modelado de redes génicas.

## Benchmarks y rendimiento

Los resultados publicados usan la métrica Pearson Δ sobre 10 datasets de perturbación y 32 splits de generalización (perturbaciones no vistas, mecanismos de acción no vistos, donantes no vistos, líneas celulares no vistas y combinaciones no vistas). Se compara con la línea base de mean-shift.

| Dataset | Split | CellGemma | Mean Shift Baseline |
|---|---|---|---|
| Tahoe | Unseen Pert./Cell | 0,76 ± 0,01 | 0,56 ± 0,02 |
| Tahoe | Unseen Perturbation | 0,56 ± 0,02 | 0,26 ± 0,02 |
| Tahoe | Unseen Mechanism | 0,56 ± 0,01 | 0,30 ± 0,02 |
| Tahoe | Unseen Cell Line | 0,73 ± 0,01 | 0,59 ± 0,02 |
| EmeraldBay | Unseen Pert./Cell | 0,48 ± 0,02 | 0,30 ± 0,02 |
| EmeraldBay | Unseen Perturbation | 0,25 ± 0,01 | 0,05 ± 0,01 |
| EmeraldBay | Unseen Mechanism | 0,34 ± 0,02 | 0,08 ± 0,01 |
| EmeraldBay | Unseen Cell Line | 0,43 ± 0,02 | 0,25 ± 0,02 |
| SciPlex | Unseen Pert./Cell | 0,23 ± 0,02 | 0,09 ± 0,02 |
| SciPlex | Unseen Perturbation | 0,28 ± 0,02 | 0,10 ± 0,01 |
| SciPlex | Unseen Mechanism | no disponible (truncado en la información proporcionada) | no disponible |

El modelo supera consistentemente a la línea base de mean-shift en todos los splits reportados, con mejoras especialmente marcadas en perturbaciones y mecanismos no vistos.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 15,6 GB en safetensors, lo que corresponde a pesos en precisión completa (probablemente bf16). En bf16 se necesitan aproximadamente 16 GB de VRAM solo para los pesos, más overhead de activaciones y KV cache para contexto de 16K tokens.
- Cuantización: no se han publicado tipos de cuantización soportados; al ser un modelo de transformers con safetensors, podría cuantizarse con herramientas estándar (bitsandbytes, GPTQ), pero no está documentado.
- GPU recomendadas: para bf16 sin cuantizar, una GPU con 24 GB o más (RTX 4090, A100 40GB, H100). Para cuantización a 8 bits, podría caber en GPUs de 16-24 GB; a 4 bits, en GPUs de 12-16 GB, aunque no está validado.
- Cabe en consumer GPU: probablemente en RTX 4090 (24 GB) en bf16; en GPUs de 16 GB requeriría cuantización.
- Opciones de despliegue: al usar transformers y safetensors, es compatible con el ecosistema Hugging Face (transformers, TGI, vLLM previsiblemente). No se documentan opciones específicas como llama.cpp u Ollama, y al no ser un modelo conversacional estándar, la integración requiere el pipeline de dos etapas (modelo + ExpressionDecoder).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. CellGemma es un modelo especializado en predicción de respuesta a perturbaciones en single-cell, una categoría con pocos modelos abiertos comparables. Se indica "no disponible" para una comparativa rigurosa.

## Limitaciones y advertencias

- Modelo no conversacional: no está diseñado para diálogo ni instrucciones generales; su uso está restringido a la tarea de predicción de perturbaciones.
- Dependencia de decodificadores específicos por dataset: la salida del modelo de lenguaje debe pasar por un ExpressionDecoder del dataset correspondiente; no hay un decodificador universal.
- Cobertura limitada a 10 datasets: aunque cubre múltiples tipos de perturbación, la generalización fuera de esos dominios (nuevos tejidos, especies no humanas, tipos celulares atípicos) no está validada.
- Contexto de 16K tokens: suficiente para las listas de 1.000 genes de entrada más la perturbación, pero limita entradas más largas.
- Idiomas: no se documentan capacidades multilingües; el texto de entrada es técnico en inglés.
- Riesgo de alucinación: como modelo generativo, puede producir listas de genes plausibles pero incorrectas; los benchmarks muestran correlaciones moderadas (Pearson Δ de 0,23 a 0,76), lo que indica que las predicciones son aproximadas y no deben usarse como sustituto de validación experimental.
- Sesgos: los datasets de entrenamiento pueden sobrerrepresentar ciertos tipos celulares, linajes o mecanismos, lo que puede sesgar las predicciones hacia esos dominios.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los términos de la licencia Gemma enlazada (ai.google.dev/gemma/apache_2) y las licencias de los datasets de entrenamiento.
- Para producción: requiere validación contra datos experimentales; no debe usarse como única fuente de decisión en descubrimiento de fármacos.

## Enlaces

- Hugging Face: https://huggingface.co/LaipianVc/cellgemma-e4b
- Hugging Face (modelo original de Google): https://huggingface.co/google/cellgemma-e4b
- GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/
- Documentación: https://gemma.ai/models/cellgemma/model-card/
- Licencia: https://gemma.ai/resources/apache-2/
- Autores (Google DeepMind): https://deepmind.google/models/gemma/
- Modelo base: https://huggingface.co/google/gemma-4-E4B
