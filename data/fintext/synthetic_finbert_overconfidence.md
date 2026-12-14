# FinText/Synthetic_FinBERT_Overconfidence

## Resumen

FinBERTsyn-Overconfidence es un clasificador de texto basado en FinBERT, desarrollado por el equipo FinText, diseñado para detectar sobreconfianza gerencial (managerial overconfidence) en enunciados financieros en inglés. El modelo parte del encoder `yiyanghkust/finbert-pretrain`, preentrenado sobre comunicacion financiera, y se ajusta finamente sobre una muestra equilibrada de frases sinteticas etiquetadas por consenso que cubren las clases Non-overconfidence y Overconfidence.

La supervision sintetica se construye mediante el marco generate-tag-consensus presentado en el articulo *When Labels Are Scarce: Synthetic Supervision for Financial Text Analysis* (Rahimikia, Zhang y Poon, 2026). El modelo recibe una frase del dominio financiero y predice si refleja sobreconfianza de la direccion, una senal relevante en analisis de riesgo, gobierno corporativo y estudios de finanzas conductuales.

Es relevante porque aborda un problema clasico de las finanzas: la escasez de etiquetas anotadas por expertos para constructos psicologicos como la sobreconfianza. La propuesta sustituye la anotacion manual por supervision sintetica con etiquetado por consenso, lo que permite entrenar clasificadores especificos de dominio con menos coste de anotacion. El repositorio ocupa 1,3 GB y el modelo se publica en formato compatible con `transformers` y con text-embeddings-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT encoder (FinBERT, base `yiyanghkust/finbert-pretrain`) |
| Parametros totales | no disponible (repo de 1,3 GB; probablemente ~110 M por ser BERT-base, dato no confirmado en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no se especifica en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | pesos de `transformers` (repo de 1,3 GB; no se detalla si safetensors o binarios) |

## Arquitectura y entrenamiento

El modelo es un clasificador de secuencias basado en un encoder BERT inicializado desde `yiyanghkust/finbert-pretrain`, un modelo preentrenado sobre texto de comunicacion financiera. Sobre esa base se realiza un ajuste fino de clasificacion binaria con dos etiquetas: `LABEL_0` (Non-overconfidence) y `LABEL_1` (Overconfidence).

El entrenamiento utiliza una muestra equilibrada de frases financieras sinteticas etiquetadas mediante consenso, generadas con el marco generate-tag-consensus descrito en el articulo citado. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO (en un clasificador BERT no seria lo habitual). Tampoco se especifican hiperparametros, epocas ni estrategia de validacion.

## Capacidades

- Clasificacion binaria de texto financiero en ingles: distingue enunciados que reflejan sobreconfianza gerencial de los que no.
- Analisis de frases del dominio financiero (comunicacion corporativa, declaraciones de direccion, informes).
- Salida directa mediante `pipeline("text-classification")` de `transformers`, con mapeo de etiquetas `LABEL_0` / `LABEL_1`.
- Compatible con text-embeddings-inference y endpoints compatibles, segun las etiquetas del repositorio.
- No se documentan capacidades de generacion de texto, razonamiento multi-paso, tool calling, agentes, vision ni audio.
- Capacidad multilingue: solo ingles.

## Casos de uso

- Analisis de transcripciones de llamadas de resultados: clasificar automaticamente frases de la direccion para medir el grado de sobreconfianza y correlacionarlo con metricas financieras posteriores.
- Investigacion en finanzas conductuales: generar variables de sobreconfianza a escala sobre grandes corpus de informes anuales o notas de prensa, sustituyendo la anotacion manual por un clasificador entrenado con supervision sintetica.
- Senales de riesgo en analisis fundamental: incorporar la proporcion de enunciados sobreconfiados en un documento como feature adicional en modelos de prediccion de rendimiento o volatilidad.
- Filtrado y monitorizacion de comunicacion corporativa: detectar en tiempo casi real declaraciones excesivamente optimistas en comunicados y alertar a equipos de analisis.
- Evaluacion de gobierno corporativo: construir indicadores cuantitativos de estilo gerencial a partir de textos publicos para comparar empresas o sectores.
- Anotacion asistida para crear nuevos datasets: usar el clasificador como preetiquetador en un flujo de anotacion humana, reduciendo el coste de revision.
- Analisis de literatura financiera: clasificar resumenes o noticias para estudios de meta-analisis sobre sesgos gerenciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un encoder BERT de clasificacion, la inferencia cabe con holgura en GPU consumer (orden de pocos GB en fp32 y menos en fp16), aunque el dato no esta confirmado en la informacion.
- GPU recomendadas: no disponible; por tamano de encoder, cualquier GPU consumer moderna o acelerador de datacenter (A100, H100, RTX 4090) seria suficiente para inferencia.
- Cabe en GPU consumer: previsiblemente si, dado que es un encoder BERT; no confirmado en la informacion.
- Opciones de despliegue: `transformers` (pipeline de text-classification), text-embeddings-inference y endpoints compatibles, segun las etiquetas del repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FinBERTsyn-Overconfidence | Clasificador BERT financiero (sobreconfianza) | no disponible | no disponible | no disponible | no disponible | Hugging Face (FinText) |
| yiyanghkust/finbert-pretrain | Encoder BERT financiero preentrenado | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| FinBERT (ProsusAI) | Clasificador de sentimiento financiero | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone en la informacion proporcionada de datos comparativos de rendimiento, parametros ni contexto para estos modelos; la comparativa se limita a la relacion de dependencia (FinBERTsyn-Overconfidence parte de `yiyanghkust/finbert-pretrain`) y a la tarea distinta de cada uno.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos etiquetados por consenso: el rendimiento en texto financiero real puede diferir del obtenido en el dominio sintetico.
- Solo soporta ingles; no se ha validado en otros idiomas.
- Clasificador binario especifico de sobreconfianza: no cubre otras dimensiones psicologicas ni tareas de analisis financiero.
- Riesgo de falsos positivos y negativos en frases ambiguas o ironicas; no se documentan metricas de calibracion.
- Licencia no disponible: no puede asumirse uso comercial sin verificar los terminos del autor y del modelo base.
- No se especifican la longitud maxima de secuencia ni el comportamiento ante entradas largas.
- No hay informacion sobre sesgos demograficos, sectoriales o geograficos del dataset sintetico.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia publica de validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/FinText/Synthetic_FinBERT_Overconfidence
- Modelo base: https://huggingface.co/yiyanghkust/finbert-pretrain
- Articulo: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7825304
