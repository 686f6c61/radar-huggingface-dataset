# artificiallouis/SYNTHSCAN-US-v1

## Resumen

SYNTHSCAN-US-v1 es un modelo clasificador de texto desarrollado por el usuario artificiallouis, orientado a la deteccion de texto generado por IA en ingles. Esta construido como un fine-tuning del modelo base FacebookAI/xlm-roberta-base y se distribuye a traves de Hugging Face con la tarea de pipeline text-classification. El modelo esta marcado como deprecated en sus propios tags, lo que indica que su autor lo considera obsoleto o sustituido por versiones posteriores.

Con un tamano de repositorio de 0,1 GB y pesos en formato safetensors/PyTorch, el modelo se plantea como una pieza ligera de investigacion para pipelines de clasificacion binaria o de deteccion de contenido sintetico. Su relevancia actual es limitada: se trata de un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta, creado y actualizado en diciembre de 2026, y sujeto a acceso restringido en Hugging Face.

La licencia personalizada "synthscan-research" y la etiqueta deprecated implican que cualquier uso en produccion debe evaluarse con cautela y que el modelo probablemente no reciba mantenimiento activo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (fine-tuning de FacebookAI/xlm-roberta-base) |
| Parametros totales | no disponible (heredados del modelo base XLM-RoBERTa base; cifra exacta no publicada en la informacion disponible) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | synthscan-research (licencia personalizada; acceso restringido/gated) |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo parte de XLM-RoBERTa base, un encoder transformer multilingue preentrenado por Facebook AI. Sobre esa base se ha realizado un fine-tuning de clasificacion de texto, tal y como indica el tag `base_model:finetune:FacebookAI/xlm-roberta-base` y el pipeline `text-classification`. El objetivo declarado por los tags es la deteccion de texto generado por IA (ai-text-detection) en ingles.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas de alineacion como RLHF o DPO ni innovaciones tecnicas especificas. El unico dato estructural relevante es que el modelo es un encoder denso orientado a clasificacion, no un modelo generativo, por lo que no aplica decodificacion especulativa ni modos de razonamiento extendido.

## Capacidades

- Clasificacion de texto en ingles, presumiblemente para distinguir texto humano de texto generado por IA segun los tags del modelo.
- Salida propia de un pipeline de text-classification (etiquetas y probabilidades asociadas).
- Capacidades multilingues limitadas: el tag de idioma es unicamente `en`, pese a que el modelo base XLM-RoBERTa es multilingue.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, tool calling, function calling, agentes o razonamiento multi-paso.
- No se documenta modo de pensamiento (thinking) ni etiquetas think.

## Casos de uso

- Filtrado de contenido en plataformas: el modelo puede integrarse en un pipeline de moderacion para marcar textos en ingles sospechosos de ser generados por IA, como paso previo a revision humana.
- Investigacion academica sobre deteccion de texto sintetico: sirve como baseline reproducible para comparar tecnicas de deteccion de IA frente a otros clasificadores.
- Analisis de datos para estudios de autoria: permite etiquetar corpus en ingles en funcion de la probabilidad de generacion automatica, por ejemplo en estudios sobre la prevalencia de contenido sintetico en redes.
- Prototipos de control de calidad editorial: puede emplearse para señalar articulos o resenas en ingles que podrian haber sido redactados por un modelo, antes de aplicar politicas editoriales.
- Evaluacion comparativa de clasificadores: al estar construido sobre XLM-RoBERTa base, resulta util como punto de referencia en benchmarks internos de deteccion de texto IA.
- Docencia y formacion en NLP: permite ilustrar el flujo de fine-tuning de un encoder para una tarea de clasificacion binaria sobre un dataset especifico de deteccion de texto sintetico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con un repositorio de 0,1 GB y pesos en safetensors de un modelo derivado de XLM-RoBERTa base, una estimacion orientativa es de 1 a 2 GB de VRAM en precision completa y menos de 1 GB en cuantizacion de 8 o 4 bits, si el modelo admite dichas cuantizaciones (no documentadas).
- GPU recomendadas: cualquier GPU consumer moderna con 4 GB o mas de VRAM deberia ser suficiente para inferencia en precision completa; no se especifican GPU de datacenter recomendadas.
- Cabe en GPU consumer: si, previsiblemente, en tarjetas como RTX 3060, RTX 4060 o superiores, aunque no hay confirmacion en la informacion disponible.
- Opciones de despliegue: al ser un modelo de Hugging Face con formato safetensors, es compatible con la libreria `transformers`. No se documenta soporte especifico de vLLM, llama.cpp, Ollama o TGI, y al ser un clasificador y no un modelo generativo, las herramientas de inferencia generativa no aplican de forma directa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SYNTHSCAN-US-v1 | no disponible (base XLM-RoBERTa) | no disponible | Clasificacion de texto (deteccion de texto IA) | synthscan-research (gated) | Acceso restringido en HF |
| FacebookAI/xlm-roberta-base | no disponible en la informacion | no disponible | Modelo base multilingue | MIT (segun el modelo base, no verificado en la ficha) | Publico |
| Clasificadores de deteccion de texto IA en ingles | no disponible | no disponible | Clasificacion binaria | Variables | No disponible en la informacion |

No se dispone de datos de rendimiento del modelo ni de comparativas publicadas frente a alternativas concretas de deteccion de texto generado por IA, por lo que la comparativa se limita a la dependencia del modelo base XLM-RoBERTa.

## Limitaciones y advertencias

- Modelo marcado como deprecated por el propio autor: no se espera mantenimiento ni mejoras.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar los pesos, lo que limita su uso automatizado y su reproducibilidad inmediata.
- Licencia personalizada "synthscan-research": las condiciones exactas de uso comercial, redistribucion y modificacion no se detallan en la informacion disponible; debe revisarse el texto de la licencia antes de cualquier uso en produccion.
- Solo ingles: el tag de idioma es `en`, pese a que el modelo base es multilingue, por lo que su comportamiento en castellano u otros idiomas no esta garantizado.
- Riesgo de sesgo y de falsos positivos o negativos propio de los clasificadores de deteccion de texto IA, especialmente en textos formales, tecnicos o no nativos; no se documentan evaluaciones de sesgo.
- Riesgo de alucinacion no aplica de forma directa al ser un clasificador, pero si existe riesgo de clasificaciones erroneas con alta confianza.
- No se dispone de datos de evaluacion, benchmarks ni contexto maximo, lo que impide estimar su calidad real.
- Cero descargas y cero likes en el momento de la consulta, lo que sugiere baja validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/artificiallouis/SYNTHSCAN-US-v1
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
