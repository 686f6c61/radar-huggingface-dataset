# FinText/Synthetic_FinText_Base_Overconfidence

## Resumen

FinText/Synthetic_FinText_Base_Overconfidence es un clasificador de texto en ingles especializado en detectar sobreconfianza directiva (managerial overconfidence) en frases del ambito financiero. Lo desarrolla FinText y se construye a partir de FinText-Base-2023, un modelo de lenguaje de dominio financiero basado en RoBERTa y preentrenado sobre texto financiero, que se afina sobre una muestra equilibrada de frases sinteticas etiquetadas por consenso.

La supervision sintetica se genera mediante el marco generate-tag-consensus descrito en el articulo *When Labels Are Scarce: Synthetic Supervision for Financial Text Analysis* (Rahimikia, Zhang y Poon, 2026). El modelo recibe una frase financiera y devuelve una etiqueta binaria: LABEL_0 (no sobreconfianza) o LABEL_1 (sobreconfianza). La designacion 2023 corresponde al backbone preentrenado, no a los datos de ajuste sintetico, y forma parte de la estrategia de FinText de publicar modelos anuales (2007-2023) para mitigar el sesgo de anticipacion (look-ahead bias) en investigacion financiera.

Es relevante porque aborda un problema clasico de escasez de etiquetas en analisis de texto financiero: en lugar de depender de anotacion humana costosa, utiliza supervision sintetica con etiquetado por consenso, lo que permite entrenar clasificadores especificos sobre fenomenos dificiles de medir como la sobreconfianza directiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (transformer encoder) |
| Parametros totales | no disponible (repo de 1,5 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors / pytorch (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un clasificador de secuencias basado en RoBERTa. Se inicializa desde FinText-Base-2023, un modelo de lenguaje financiero preentrenado sobre texto del dominio financiero, y se ajusta (fine-tuning) sobre una muestra equilibrada de frases financieras sinteticas etiquetadas por consenso que cubren dos clases: no sobreconfianza y sobreconfianza.

La innovacion principal esta en el metodo de supervision: el marco generate-tag-consensus genera frases sinteticas, las etiqueta y resuelve las etiquetas por consenso, produciendo datos de entrenamiento sin necesidad de anotacion humana masiva. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO (poco habituales en un encoder de clasificacion).

## Capacidades

- Clasificacion binaria de texto financiero en dos clases: no sobreconfianza (LABEL_0) y sobreconfianza (LABEL_1).
- Procesamiento de frases en ingles del dominio financiero y empresarial.
- Integracion directa con la libreria `transformers` mediante el pipeline `text-classification`.
- Compatible con text-embeddings-inference y endpoints compatibles segun las etiquetas del repositorio.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni capacidades de agente: es un encoder de clasificacion, no un modelo generativo.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Analisis de transcripciones de llamadas de resultados: clasificar automaticamente frases de directivos para medir el nivel de sobreconfianza en comunicaciones trimestrales y construir indicadores por empresa y periodo.
- Investigacion academica en finanzas conductuales: generar variables de sobreconfianza directiva a escala sobre grandes corpus de informes anuales, notas de prensa y presentaciones, sustituyendo la codificacion manual.
- Senal en modelos cuantitativos: incorporar la proporcion de frases sobreconfiadas como caracteristica en modelos de prediccion de rendimiento, volatilidad o riesgo corporativo.
- Filtrado y monitorizacion de comunicacion corporativa: detectar lenguaje excesivamente optimista en comunicados antes de su difusion publica.
- Analisis de riesgo reputacional: revisar comunicaciones de una empresa para identificar patrones de sobreconfianza que puedan preceder a revisiones a la baja o escandalos.
- Construccion de datasets etiquetados: usar el modelo como etiquetador debil (weak labeler) para preanotar grandes volumenes de texto financiero que luego se revisan manualmente.
- Auditoria de sesgo en comunicacion: comparar la frecuencia de sobreconfianza entre sectores, regiones o generos de directivos en corpus historicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con un backbone RoBERTa-base (del orden de cientos de millones de parametros) la inferencia en precision completa suele requerir entre 1 y 2 GB de VRAM, aunque el tamano exacto del modelo no se confirma en la informacion.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM es suficiente para inferencia; para procesamiento por lotes de grandes corpus se recomienda una GPU de datacenter (A100, H100) o una RTX 4090.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas consumer con 4-8 GB de VRAM (GTX 1660, RTX 3060, RTX 4090), dado el tamano tipico de un encoder RoBERTa.
- Opciones de despliegue: `transformers` (pipeline text-classification), text-embeddings-inference y endpoints compatibles; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo pertenece a la categoria de clasificadores financieros basados en RoBERTa, pero no se ofrecen metricas que permitan una comparacion cuantitativa con alternativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FinText/Synthetic_FinText_Base_Overconfidence | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al entrenarse con datos sinteticos, puede heredar sesgos del generador y del proceso de consenso.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion de sobreconfianza.
- Limitaciones de contexto o idioma: solo ingles; la longitud maxima de contexto no esta documentada.
- Restricciones de licencia: la licencia no esta disponible en la informacion, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- Caveat para produccion: el modelo se entrena con supervision sintetica, por lo que su validez en texto financiero real debe validarse con datos etiquetados propios antes de desplegarlo. La designacion 2023 del backbone implica que el modelo esta alineado temporalmente con ese ano; usar modelos de otros anos puede ser necesario para evitar look-ahead bias en estudios historicos.
- El modelo es un clasificador binario y no debe usarse para tareas generativas o de razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FinText/Synthetic_FinText_Base_Overconfidence
- Articulo *When Labels Are Scarce: Synthetic Supervision for Financial Text Analysis*: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7825304
- Articulo *Re(Visiting) Large Language Models in Finance*: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4963618
- Sitio de FinText: https://fintext.ai/
- Dataset FinText/Synthetic_Overconfidence: https://huggingface.co/datasets/FinText/Synthetic_Overconfidence (referenciado en las etiquetas del modelo)
