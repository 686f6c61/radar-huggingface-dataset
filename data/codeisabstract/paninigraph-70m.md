# CodeIsAbstract/PaniniGraph-70M

## Resumen

PaniniGraph-70M (v3) es un modelo neuro-simbolico de 84,26 millones de parametros desarrollado por CodeIsAbstract para el analisis sintactico-semantico del sanscrito segun la gramatica de Panini. Combina un Graph Transformer con decodificacion de candidatos factorizados y un decodificador simbolico determinista de restricciones paninianas (INV-01 a INV-24) sin parametros entrenables, que garantiza un 0,00 % de violaciones de invariantes gramaticales.

El modelo aborda la desambiguacion morfologica, la construccion de grafos de dependencias karaka-vibhakti, la clasificacion de compuestos (samasa), la deteccion de elipsis (adhyahara) y la cuantificacion calibrada de ambiguedad de clase III. Emplea el estandar de codificacion SLP1, compatible con la libreria vidyut.

Es relevante por su enfoque de division del trabajo: la gramatica determinista de Panini se delega a un motor simbolico sin parametros, mientras que la semantica contextual se resuelve con una red neuronal compacta. Su version cuantizada en INT8 ONNX ocupa 83,00 MB y procesa 4,15 ms por frase en CPU, lo que facilita su despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graph Transformer con grafo de candidatos factorizado, emparejado con un decodificador simbolico determinista de restricciones paninianas (INV-01 a INV-24, 0 parametros) |
| Parametros totales | 84.259.829 (84,26 M) entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (ONNX); pesos PyTorch sin cuantizar disponibles |
| Idiomas soportados | Sanscrito (codigo ISO: sa), en codificacion canonica SLP1 |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (libreria pytorch) y ONNX cuantizado INT8 |

## Arquitectura y entrenamiento

PaniniGraph-70M es un Graph Transformer de candidatos factorizados que opera sobre secuencias de padas segmentadas en SLP1. El modelo resuelve las fenomenos de ambiguedad clasificados en tres grupos: clase I (gramatica determinista), clase II (semantica contextual) y clase III (ambiguedad irreducible). Para la clase I, el decodificador simbolico sin parametros aplica restricciones derivadas de sutras de Panini (por ejemplo, 1.3.13, 2.3.1, 1.4.49) sobre conjuntos de candidatos legales generados con vidyut 0.4.0. Para la clase II, la red neuronal predice asignaciones karaka, adjuntos del DAG y clases de samasa. Para la clase III, una capa de incertidumbre calibrada con objetivos KL suaves multi-hot y un escalado post-hoc de temperatura (temp_c3) cuantifica la ambiguedad.

El entrenamiento se realizo sobre los siguientes conjuntos de datos: Digital-Corpus-of-Sanskrit, UD_Sanskrit-Vedic, UD_Sanskrit-UFAL, DepNeCTI, UoH-STBC y Amarakosha. No se dispone de informacion detallada sobre el numero total de tokens, la composicion del dataset, tecnicas de RLHF/DPO u otras innovaciones de entrenamiento en la informacion proporcionada. El modelo cubre 56 fenomenos formales de ambiguedad (AMB-01 a AMB-56). La segmentacion de sandhi y los limites de compuestos se delegan intencionalmente a modulos anteriores.

## Capacidades

- Analisis morfologico: desambiguacion unaria de candidatos morfologicos con una precision del 98,82 % en el conjunto de prueba bloqueado.
- Analisis sintactico de dependencias: generacion de grafos aciclicos dirigidos (DAG) con puntuaciones UAS F1 de 84,49 y LAS F1 de 79,32.
- Asignacion de roles karaka y vibhakti segun las reglas paninianas.
- Clasificacion de compuestos (samasa): puntuacion F1 completa de 75,10 y precision de macro-clase de 80,88.
- Deteccion de elipsis (adhyahara).
- Cuantificacion calibrada de la ambiguedad de clase III: recall top-2 del 99,95 % y ECE de 0,0029.
- Garantia gramatical: 0,00 % de violaciones de invariantes paninianas en todos los conjuntos de prueba bloqueados y OOD.
- No se dispone de informacion sobre tool calling, capacidad de agentes, modo thinking ni capacidades multimodales (vision/audio).

## Casos de uso

- Edicion digital de textos sanscritos: el modelo puede generar analisis morfosintacticos completos de corpus en SLP1, con desambiguacion de candidatos y asignacion de roles karaka, adecuado para pipelines editoriales que requieren rigor gramatical verificable.
- Ensenanza asistida de sanscrito: el analisis de dependencias con garantia de cero violaciones paninianas permite construir herramientas didacticas que explican la estructura de una frase segun Panini sin errores gramaticales.
- Analisis de poesia y shastra: a pesar de la degradacion OOD (LAS F1 de 57,46 en shloka kavya y 56,77 en shastra/bhashya), el modelo mantiene 0,00 % de violaciones de invariantes y precision unaria superior al 97 %, por lo que sirve para tareas de analisis preliminar en generos no vistos.
- Investigacion linguistica sobre compuestos: la clasificacion de samasa con F1 de 75,10 y macro-clase de 80,88 permite estudios sistematicos de formacion de compuestos en corpus amplios.
- Pipelines de bajo coste en CPU: con 83,00 MB en INT8 ONNX y 4,15 ms por frase en CPU, es apto para procesos por lotes masivos sobre corpus como el Digital Corpus of Sanskrit sin necesidad de GPUs.
- Deteccion de ambiguedad irreducible: la capa calibrada (ECE de 0,0029) permite filtrar casos genuinamente ambiguos (shlesha, shashthi aislada) en lugar de forzar una prediccion, util en anotaciones que deben marcar incertidumbre.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (model-index), no verificados.

Conjunto: PaniniGraph Locked Test Split (10.155 frases)

| Metrica | Resultado |
|---|---|
| Tasa de violacion de invariantes paninianas (INV-01..24) | 0,00 |
| Precision de desambiguacion morfologica unaria | 98,82 |
| DAG UAS F1 | 84,49 |
| DAG LAS F1 | 79,32 |
| Samasa F1 completo (macro + caso) | 75,10 |
| Precision de macro-clase samasa | 80,88 |
| Precision media de ambiguedad clase II | 81,37 |
| Precision del peor caso en subconjunto de ambiguedad clase II | 69,86 |
| Recall top-2 de clase III | 99,95 |
| ECE de clase III | 0,0029 |

Conjunto: PaniniGraph Locked OOD Shloka (893 frases, obras kavya no vistas)

| Metrica | Resultado |
|---|---|
| Tasa de violacion de invariantes paninianas | 0,00 |
| Precision unaria | 98,04 |
| DAG LAS F1 | 57,46 |
| Samasa F1 completo | 61,52 |
| ECE de clase III | 0,0163 |

Conjunto: PaniniGraph Locked OOD Shastra (894 frases, obras bhashya/shastra no vistas)

| Metrica | Resultado |
|---|---|
| Tasa de violacion de invariantes paninianas | 0,00 |
| Precision unaria | 97,76 |
| DAG LAS F1 | 56,77 |
| Samasa F1 completo | 64,87 |
| ECE de clase III | 0,0236 |

## Requisitos de hardware

- Inferencia en CPU: 4,15 ms por frase con el modelo ONNX INT8 de 83,00 MB; no requiere GPU.
- VRAM estimada en GPU: no disponible de forma explicita; con 84,26 M de parametros, los pesos en fp32 rondarian los 337 MB y en INT8 unos 84 MB, a lo que se suma el overhead de activaciones (no cuantificado en la informacion disponible).
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer (RTX 4090, RTX 3090) o inferior podria alojar los pesos.
- Cabe en GPU consumer: si, por el tamano de parametros indicado; no se dispone de mediciones de latencia en GPU.
- Opciones de despliegue: ONNX Runtime (formato INT8 provisto) y PyTorch; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que el modelo no es un LLM generativo.
- Rendimiento: 4,15 ms por frase en CPU para la version INT8 ONNX, segun el autor.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la misma categoria (parser neuro-simbolico del sanscrito segun Panini) dentro de la informacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PaniniGraph-70M v3 | 84,26 M | no disponible | LAS F1 79,32 en test bloqueado; 0 % violaciones de invariantes | Apache 2.0 | Hugging Face y GitHub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se informa de sesgos especificos en la model card.
- Riesgo de alucinacion estructural: las metricas de violacion de invariantes son del propio autor y aparecen como no verificadas en el model-index.
- Degradacion fuera de dominio: en shloka kavya y shastra/bhashya no vistos, LAS F1 cae a 57,46 y 56,77, y la ECE empeora hasta 0,0163 y 0,0236 respectivamente.
- Alcance limitado: el modelo opera sobre padas ya segmentadas; no realiza separacion de sandhi ni segmentacion de compuestos, por lo que requiere modulos previos.
- Idioma: soporta unicamente sanscrito (codigo sa) y en codificacion canonica SLP1; no hay soporte multilingue.
- Licencia: Apache 2.0, sin restricciones comerciales conocidas; se recomienda conservar los avisos de atribucion.
- Repo reciente y sin traccion: 0 descargas y 0 likes en el momento de la consulta; usar con validacion propia en produccion.
- No se dispone de informacion sobre requisitos de contexto, latencia en GPU ni throughput en lote.

## Enlaces

- Hugging Face: https://huggingface.co/CodeIsAbstract/PaniniGraph-70M
- Repositorio de especificacion y pipeline: https://github.com/samarthpusalkar/samskrit-datagen-meta
- Datasets referenciados: Digital-Corpus-of-Sanskrit, UD_Sanskrit-Vedic, UD_Sanskrit-UFAL, DepNeCTI, UoH-STBC, Amarakosha (disponibles en Hugging Face)
- Libreria vidyut 0.4.0: mencionada en la model card, sin enlace directo proporcionado
