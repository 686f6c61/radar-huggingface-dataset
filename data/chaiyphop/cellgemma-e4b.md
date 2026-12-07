# Chaiyphop/cellgemma-e4b

## Resumen

CellGemma E4B es un modelo de lenguaje especializado en biología computacional, desarrollado por Google DeepMind y distribuido a través del repositorio de Chaiyphop en Hugging Face. Se construye sobre la arquitectura Gemma 4 E4B y se ha afinado para predecir respuestas celulares a perturbaciones experimentales (tratamientos con pequeñas moléculas, perturbaciones CRISPR, citocinas y estudios clínicos) a partir de datos de expresión génica basal de células individuales (scRNA-seq). El modelo no es conversacional: su entrada es un prompt textual con la perturbación, las condiciones experimentales y una lista ordenada de los 1.000 genes más expresados de la célula basal, y su salida es una lista ordenada de genes diferencialmente expresados residuales (`+GENE` / `-GENE`).

La innovación principal es el uso de un vocabulario nativo de genes: el tokenizador base se amplía con 20.000 símbolos de proteínas codificantes humanas, de modo que cada gen se codifica como un único token en lugar de fragmentarse en subpalabras. El sistema es de dos etapas: CellGemma genera la lista de genes residuales y un ExpressionDecoder específico por dataset (MLP ligero) la convierte en vectores continuos de expresión y log-fold change (LFC). Un único checkpoint de CellGemma cubre todos los datasets y tipos de perturbación, mientras que los decodificadores son específicos de cada conjunto de datos.

El modelo es relevante porque aborda la predicción de respuestas a perturbaciones genéticas y farmacológicas, una tarea central en descubrimiento de fármacos y biología de sistemas, con un enfoque que separa la respuesta compartida (mean-shift baseline) de la respuesta específica de la perturbación. Con 7.730.531.370 parámetros totales en safetensors (8B con embeddings, 4,5B efectivos), contexto de 16K tokens y licencia Apache 2.0, se posiciona como una alternativa abierta y ligera frente a modelos propietarios de biología computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Gemma 4 E4B) con atención híbrida (sliding window local + global) y Per-Layer Embeddings (PLE) |
| Parametros totales | 7.730.531.370 (8B con embeddings) |
| Parametros activos | No aplica (modelo denso); 4,5B parámetros efectivos |
| Longitud de contexto | 16K tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo no conversacional, orientado a texto técnico en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

CellGemma se basa en Gemma 4 E4B, un transformer decoder-only denso de 42 capas con atención híbrida que intercala atención local de ventana deslizante (512 tokens) con atención global. Las capas globales utilizan Keys y Values unificados y aplican Proportional RoPE (p-RoPE) para optimizar memoria en contextos largos. La "E" de E4B significa parámetros efectivos: el modelo emplea Per-Layer Embeddings (PLE), que asigna a cada capa del decoder su propia embedding pequeña por token; estas tablas son grandes pero solo se usan para búsquedas rápidas, por lo que el recuento efectivo (4,5B) es mucho menor que el total (8B). El vocabulario es de 282K tokens, ampliado con 20.000 símbolos de genes codificantes humanos.

El entrenamiento se realizó en dos fases: preentrenamiento sobre datos de scRNA-seq no perturbados de scBaseCount, HCA y CellxGene en tareas como anotación de tipos celulares, seguido de fine-tuning sobre 10 datasets públicos de perturbación que cubren tratamientos con pequeñas moléculas, perturbaciones CRISPR simples y combinatorias, citocinas y estudios clínicos. El modelo predice el residual respecto a una línea base de mean-shift: la media captura las respuestas compartidas entre perturbaciones y CellGemma solo predice las respuestas específicas no compartidas. No se especifica en la información disponible si hubo RLHF o DPO; dado que el modelo no es conversacional, es probable que el ajuste se centrara en la tarea de predicción, pero este dato no está confirmado.

## Capacidades

- Predicción de genes diferencialmente expresados residuales (`+GENE` para upregulated, `-GENE` para downregulated) ante una perturbación dada.
- Procesamiento de expresión génica basal: acepta listas ordenadas de los 1.000 genes más expresados de una célula.
- Manejo de múltiples tipos de perturbación: pequeñas moléculas (nombre, SMILES, concentración), CRISPR simple y combinatorio, citocinas y estudios clínicos.
- Codificación gen-nativa: cada gen humano codificante se representa como un token único, lo que evita la fragmentación subword.
- Sistema de dos etapas con ExpressionDecoders específicos por dataset que generan vectores continuos de expresión y LFC.
- Generalización a perturbaciones no vistas, mecanismos de acción no vistos, donantes no vistos, líneas celulares no vistas y combinaciones no vistas (validado en 32 splits de 10 benchmarks).
- No es un modelo conversacional ni soporta tool calling, function calling, agentes ni razonamiento multi-step general; su alcance es la predicción de respuestas celulares.
- Capacidades multilingües: no disponible.

## Casos de uso

- Descubrimiento de fármacos: predecir la firma transcriptómica de un compuesto candidato a partir de su SMILES y concentración, permitiendo priorizar moléculas antes de ensayos húmedos. El modelo es adecuado porque cubre pequeñas moléculas en varios datasets (tahoe, l1000, emeraldbay, sciplex) y generaliza a mecanismos de acción no vistos.
- Diseño de experimentos CRISPR: estimar la respuesta transcripcional de una célula ante un knockout génico simple o combinatorio, útil para planificar cribados genéticos. Los decodificadores de nadig/replogle, vcc y norman cubren este escenario.
- Priorización de dianas terapéuticas: comparar la respuesta predicha de distintos tipos celulares a una perturbación para identificar dependencias específicas de linaje, aprovechando la generalización a líneas celulares no vistas.
- Análisis de estudios clínicos y citocinas: modelar respuestas a citocinas y condiciones clínicas con los decodificadores parse, dong y tisch, para interpretar datos de pacientes o cultivos primarios.
- Firma transcriptómica de compuestos: generar vectores de LFC continuos que alimenten pipelines de conectividad (p. ej., comparación con firmas de referencia) para reposicionamiento de fármacos.
- Filtrado en cribados virtuales: usar la predicción de genes residuales como señal previa para descartar compuestos con firmas triviales o redundantes respecto a la línea base de mean-shift.
- Investigación en biología de sistemas: estudiar qué parte de la respuesta a una perturbación es compartida (mean-shift) y qué parte es específica, cuantificando la heterogeneidad de respuestas.
- Docencia y reproducibilidad: al ser Apache 2.0 y ligero (4,5B efectivos), permite reproducir experimentos de predicción de perturbaciones en entornos académicos con recursos limitados.

## Benchmarks y rendimiento

Los benchmarks reportados usan la métrica Pearson Δ sobre 32 splits de generalización en 10 datasets. La tabla siguiente recoge los resultados disponibles en la model card (se muestran los datasets con datos completos o parciales; los valores truncados en la información disponible se indican como tales):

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
| SciPlex | Unseen Mechanism | No disponible (truncado en la información) | No disponible |

No se han publicado en la información disponible resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K) ni comparativas con otros modelos de predicción de perturbaciones; el modelo no está orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: con 7,73B parámetros totales en safetensors (15,6 GB en el repo), la inferencia en precisión completa requiere aproximadamente 16 GB de VRAM; en cuantización de 8 bits se estima en torno a 8-9 GB, y en 4 bits alrededor de 5-6 GB (estimaciones, no confirmadas en la información disponible).
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 6000 Ada para despliegue sin cuantizar; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para precisión completa o 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) sin cuantizar; en GPUs de 12-16 GB (RTX 4080, 4070 Ti) probablemente requiera cuantización de 8 o 4 bits.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI para serving; llama.cpp/Ollama solo si se generan pesos GGUF, que no se distribuyen en el repo. Los ExpressionDecoders son MLPs ligeros que se ejecutan en CPU o GPU sin requisitos significativos.
- Latencia y throughput: no disponibles en la información proporcionada. La atención híbrida con ventana deslizante de 512 tokens y p-RoPE está diseñada para mantener la inferencia rápida y eficiente en memoria en contextos de 16K.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de benchmarks ni especificaciones de modelos comparables de predicción de perturbaciones celulares (p. ej., scGPT, Geneformer, GEARS, scFoundation). La comparativa se limita a los aspectos estructurales conocidos:

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CellGemma E4B | 7,73B totales (4,5B efectivos) | 16K | Predicción de respuesta a perturbaciones | Apache 2.0 | Hugging Face |
| Modelos comparables de biología celular | No disponible | No disponible | No disponible | No disponible | No disponible |

No disponible para una comparativa cuantitativa de rendimiento.

## Limitaciones y advertencias

- Modelo no conversacional: no debe usarse como chatbot ni para generación de texto libre; su salida está restringida a listas de genes residuales.
- Dependencia de los ExpressionDecoders: la salida de CellGemma es una lista de genes; para obtener expresión continua o LFC se requiere el decodificador específico del dataset, y no hay decodificadores para datasets fuera de los 10 cubiertos.
- Cobertura limitada a genes codificantes humanos: el vocabulario ampliado cubre 20.000 símbolos de proteínas codificantes; genes no codificantes, ARN no codificantes u organismos no humanos quedan fuera del diseño.
- Riesgo de alucinación: como modelo generativo, puede producir listas de genes plausibles pero incorrectas; los benchmarks muestran correlaciones moderadas (p. ej., 0,23-0,28 en SciPlex), por lo que las predicciones deben validarse experimentalmente.
- Sesgos de los datos: entrenado con datasets públicos concretos (tahoe, l1000, emeraldbay, sciplex, nadig/replogle, vcc, norman, parse, dong, tisch), lo que puede introducir sesgos hacia tipos celulares, linajes o mecanismos sobrerrepresentados.
- Limitación de contexto: 16K tokens; la entrada incluye los 1.000 genes más expresados y el mean-shift, por lo que prompts más largos pueden truncarse.
- Idiomas: no se declaran idiomas soportados; el modelo no está pensado para interacción multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los términos del modelo base Gemma 4 E4B y las licencias de los datasets de entrenamiento para uso en producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validación comunitaria independiente.
- El autor del repositorio (Chaiyphop) no es Google DeepMind; la model card indica que el modelo fue construido por Google DeepMind y el repo parece una redistribución, por lo que conviene verificar la procedencia de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/Chaiyphop/cellgemma-e4b
- Hugging Face (modelo original referenciado): https://huggingface.co/google/cellgemma-e4b
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/
- Documentación / model card: https://gemma.ai/models/cellgemma/model-card/
- Licencia Apache 2.0 (Gemma): https://gemma.ai/resources/apache-2/
- Página de modelos Gemma: https://deepmind.google/models/gemma/
