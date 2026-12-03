# nasa-compbio/NASA-BridgeRNA-Foundation-Model

## Resumen

BridgeRNA es un modelo fundacional de extracción de características para datos de secuenciación de ARN en bruto (bulk RNA-seq), desarrollado en el Centro de Investigación Ames de la NASA con financiación de la División de Ciencias Biológicas y Físicas (BPS) de la agencia. El modelo transforma perfiles de expresión génica de muestras biológicas en representaciones vectoriales densas, lo que permite reutilizar una única red preentrenada para tareas downstream como clasificación de tejidos, reconstrucción de expresión o predicción de programas biológicos, en lugar de entrenar un modelo específico por experimento.

Se trata de un transformer denso de 45.593.601 parámetros, con 12 capas, 512 dimensiones de modelo y ocho cabezas de atención, que opera sobre 15.165 genes canónicos. Emplea atención SDPA densa y una codificación que combina identidad génica aprendida con codificación sinusoidal del nivel de expresión, sobre entradas en log1p(TPM) normalizado. Su relevancia actual radica en que cubre un hueco poco poblado: modelos fundacionales de expresión génica abiertos, con pesos publicados, licencia permisiva y un paquete de inferencia reproducible.

El checkpoint publicado (r7hnr92k) incluye los tensores de estado extraídos sin modificar del entrenamiento original, junto con la configuración, la tabla ordenada de genes canónicos y los metadatos de preprocesamiento necesarios para la inferencia. El repositorio ocupa 0,2 GB e incorpora además una cabeza opcional congelada (Hallmark) para lectura downstream sobre datos GTEx.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención SDPA, 12 capas, 512 features, 8 cabezas |
| Parametros totales | 45.593.601 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (opera sobre un vector fijo de 15.165 genes canónicos) |
| Tipos de cuantizacion | no disponible (pesos nativos PyTorch en `model.pt`) |
| Idiomas soportados | en (inglés; el modelo procesa datos biológicos, no texto) |
| Licencia | Apache 2.0 (código, pesos del backbone y cabeza Hallmark congelada) |
| Formato de pesos | PyTorch nativo (`model.pt`, `model_state_dict`) |
| Genes de entrada | 15.165 genes canónicos |
| Token de máscara | -10 (máscara explícita) |
| Entrada numérica | log1p(TPM) natural |
| Checkpoint | r7hnr92k |
| Tamaño del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

BridgeRNA es un transformer denso de 12 capas y 512 dimensiones con ocho cabezas de atención y atención SDPA estándar. La entrada no es texto sino un vector de expresión sobre 15.165 genes canónicos: cada gen recibe una codificación de identidad aprendida y una codificación sinusoidal de su nivel de expresión en log1p(TPM). No se utiliza embedding de especie; el modelo es agnóstico al organismo a nivel de arquitectura, y el mapeo de ortólogos y las longitudes de exón específicas de especie se resuelven en el preprocesamiento. Los estados finales se agregan mediante mean-pooling para producir el embedding de muestra, y un decodificador escalar reconstruye el nivel de expresión.

El entrenamiento registrado en la configuración comprende 640.000 muestras de entrenamiento y 160.000 de validación, con un 15 % de enmascaramiento, 20 épocas y optimizador AdamW con tasa de aprendizaje 1e-4. No se documenta en la información disponible el número total de tokens ni la composición exacta del corpus, más allá de la referencia a la colección ARCHS4 para los embeddings de ejemplo. Tampoco se especifica si hubo RLHF, DPO u otra fase de alineación, algo esperable en un modelo biológico de este tipo. La innovación técnica principal es el esquema de enmascaramiento y reconstrucción sobre perfiles de expresión, que fuerza al modelo a aprender representaciones útiles de la biología subyacente sin supervisión de etiquetas.

## Capacidades

- Extracción de características (feature extraction) de muestras de bulk RNA-seq en forma de embeddings de muestra.
- Reconstrucción de perfiles de expresión génica a partir de los estados internos (decodificador escalar).
- Predicciones downstream sobre representaciones: clasificación de tejido, estado biológico o condición experimental.
- Lectura opcional mediante la cabeza Hallmark congelada, que predice medias de rango estandarizadas de GTEx en humanos.
- Procesamiento de datos de humano y ratón, con calibración de puntuaciones potencialmente distinta entre ambas especies.
- Manejo de genes ausentes mediante máscara explícita (-10).
- Soporte de mapeo de ortólogos y longitudes de exón específicas de especie en el preprocesamiento.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento; no es un modelo de lenguaje.

## Casos de uso

- Búsqueda y recuperación de muestras biológicas: generar embeddings de una colección de perfiles RNA-seq (por ejemplo, ARCHS4) y usar similitud vectorial para localizar muestras con perfiles de expresión parecidos, útil en exploración de cohortes y control de calidad.
- Clasificación de tejido o condición experimental: entrenar una cabeza ligera sobre los embeddings congelados de BridgeRNA en lugar de un modelo ad hoc por estudio, reduciendo el coste de anotación y el riesgo de sobreajuste en cohortes pequeñas.
- Reconstrucción e imputación de expresión: emplear el decodificador escalar para estimar niveles de expresión de genes enmascarados o ausentes, lo que sirve para validar la coherencia interna del perfil y detectar artefactos de preprocesamiento.
- Análisis de datos de misiones espaciales: procesar muestras biológicas de experimentos en microgravedad o radiación con un modelo entrenado de forma agnóstica al organismo y con pesos abiertos, facilitando la reproducibilidad en entornos con recursos limitados.
- Preentrenamiento y ajuste fino en investigación traslacional: usar el backbone como inicialización para tareas de biología computacional (predicción de respuesta a fármacos, clasificación de subtipos) cuando el volumen de datos etiquetados es reducido.
- Integración en pipelines de análisis transcriptómico: cargar los pesos con el paquete AI4LS/BridgeRNA y encadenar la extracción de embeddings dentro de flujos existentes de RNA-seq, siempre con el preprocesamiento de longitudes de exón y denominador TPM declarado.
- Evaluación de la cabeza Hallmark en estudios GTEx: obtener predicciones de medias de rango estandarizadas como lectura exploratoria, sin interpretarlas como probabilidades ni como actividad de rutas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la suite de evaluación del repositorio de GitHub (AI4LS/BridgeRNA/benchmarks) y a un manuscrito en preparación, pero no incluye cifras comparativas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 45,6 millones de parámetros; en FP32 los pesos ocupan aproximadamente 182 MB, y en FP16 unos 91 MB, por lo que la VRAM necesaria es mínima y el cuello de botella es el tamaño del lote de muestras, no el modelo.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; se citan como referencia RTX 3060/4090, A100 o H100 para procesar lotes grandes en paralelo.
- Cabe holgadamente en GPU de consumo: sí, en cualquier GPU consumer moderna, e incluso en CPU para inferencia de una sola muestra.
- Opciones de despliegue: el paquete oficial AI4LS/BridgeRNA con `from_pretrained` sobre `model.pt`; al ser PyTorch nativo, puede servirse con TorchServe o integrarse en scripts propios. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; con 45,6 M de parámetros y secuencias de 15.165 posiciones, la inferencia por muestra es del orden de milisegundos en GPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| BridgeRNA (NASA) | 45,6 M | 15.165 genes canónicos | Apache 2.0 | Pesos y código abiertos |
| Alternativas de modelos fundacionales de expresión génica | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos verificables sobre modelos comparables de la misma categoría (modelos fundacionales de bulk RNA-seq) que permitan una comparación rigurosa de parámetros, contexto, rendimiento y licencia. Se indica "no disponible" en lugar de estimar cifras.

## Limitaciones y advertencias

- Uso previsto exclusivamente para investigación: representaciones, reconstrucción y predicciones downstream; no es un diagnóstico clínico, ni un sistema de corrección de lote validado, ni un ensayo causal de rutas.
- La calibración de puntuaciones entre humano y ratón puede diferir, lo que limita la comparación directa entre especies.
- Las salidas de la cabeza Hallmark predicen medias de rango estandarizadas de GTEx en humanos, no probabilidades de ruta, enriquecimiento ni actividad; interpretarlas de otro modo es un error conceptual.
- Los genes ausentes, los cambios de ensayo (assay shifts) y la exposición previa pueden degradar el rendimiento.
- El modelo está entrenado sobre datos en inglés en el sentido de que la documentación y los recursos son en inglés; no procesa texto.
- Riesgo de alucinación en sentido estricto no aplica (no genera lenguaje), pero sí existe riesgo de reconstrucciones o predicciones plausibles pero biológicamente incorrectas, especialmente fuera de la distribución de entrenamiento.
- Restricciones de licencia: el código, los pesos del backbone y la cabeza Hallmark congelada son Apache 2.0, pero las tablas de anotación de terceros conservan sus propios términos (ver ANNOTATION_RESOURCES.md); es necesario revisarlos antes de uso comercial.
- El preprocesamiento debe respetar el orden canónico de genes, las longitudes de exón específicas de especie y el denominador TPM declarado; un error en estos pasos invalida la inferencia.
- No hay resultados de benchmarks publicados en la información disponible, por lo que las afirmaciones de calidad relativa deben tomarse con cautela hasta la publicación del manuscrito.
- El modelo se publica con fecha de creación de diciembre de 2026 en el repositorio, dato que conviene verificar en la fuente original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nasa-compbio/NASA-BridgeRNA-Foundation-Model
- Código, ejemplos y benchmarks (AI4LS/BridgeRNA): https://github.com/nasa/AI4LS/tree/main/BridgeRNA
- Suite de benchmarks: https://github.com/nasa/AI4LS/tree/main/BridgeRNA/benchmarks
- NASA (sitio oficial): https://www.nasa.gov/
- NASA Science: https://science.nasa.gov/
