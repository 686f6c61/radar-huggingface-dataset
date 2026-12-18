# Deku21/RegFM

## Resumen

RegFM (Regulatory Foundation Model) es un modelo fundacional de regulacion genica desarrollado por Zijing Gao (Deku21) que predice la expresion genica modelando conjuntamente secuencias cis-DNA de largo alcance y contexto celular trans. El modelo combina un codificador de DNA a escala de megabases mediante atencion dilatada con un modulo de contexto trans que integra senales de factores de transcripcion (TF) y de expresion, fusionandolas mediante cross-attention para obtener predicciones de expresion sensibles al tipo celular.

El modelo se publica bajo licencia MIT, esta implementado en PyTorch y se distribuye a traves de Hugging Face con un repositorio de 35,7 GB. Su relevancia actual reside en su capacidad para predecir la expresion genica de forma interpretable, anotar elementos reguladores cis (CRE), predecir respuestas a perturbaciones regulatorias y ofrecer una vista interpretable de las interacciones cis-trans. El checkpoint se carga desde el Hub con `RegFM.from_pretrained("Deku21/RegFM")` y la inferencia de una sola consulta tarda del orden de unos pocos segundos en una GPU NVIDIA convencional una vez cacheados los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion dilatada (cis-DNA) + transformer de contexto trans, fusionados mediante cross-attention |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | DNA: hasta 71.680 tokens (`--max_dna_seq_length`); TF/expresion: hasta 2.112 tokens (`--max_seq_length`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles; el dominio es secuencia genomica, no texto natural) |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch cargados via `from_pretrained` (libreria `regfm` / `transformers` vendorizado) |

## Arquitectura y entrenamiento

RegFM es un modelo fundacional de dos torres. La torre cis procesa secuencias de DNA de hasta 71.680 tokens mediante atencion dilatada, lo que le permite capturar dependencias reguladoras de largo alcance a escala de megabases. La torre trans procesa senales de factores de transcripcion y expresion (secuencias de hasta 2.112 tokens, con un vector de expresion de longitud 2.103 en el orden `model.tfcr_order`) mediante un transformer de contexto. Ambas representaciones se combinan mediante cross-attention para producir una prediccion de expresion condicionada al tipo celular.

El entrenamiento se realiza con el script `scripts/run_train.sh` y el modo `--task_name genepred`, con soporte para entrenamiento, evaluacion y prediccion (`--do_train`, `--do_eval`, `--do_predict`). El modelo dispone de variantes de checkpoint (`variant="HVG"` o `"AllProtein"`, con PBMC por defecto) y tokenizadores especificos para TF (`vocab.txt`), expresion (`vocab.txt`) y DNA (`.json`). No se detallan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Prediccion de expresion genica acoplando secuencias reguladoras cis de largo alcance con reguladores trans (TF/CR) de forma dependiente del contexto celular.
- Anotacion funcional del genoma: anotacion y caracterizacion de elementos reguladores cis (CRE) a partir de las representaciones regulatorias aprendidas.
- Prediccion de respuesta a perturbaciones: prediccion de respuestas transcripcionales bajo perturbaciones regulatorias.
- Interpretabilidad: vista interpretable de las interacciones regulatorias cis-trans.
- Soporte de variantes de checkpoint (`HVG`, `AllProtein`, PBMC por defecto).
- Inferencia de una sola consulta y prediccion por lotes (salida en `pred_results_{save_name}.npy`).
- No se mencionan capacidades de generacion de texto, codigo, matematicas, vision, tool calling ni agentes, propias de modelos de lenguaje generales.

## Casos de uso

- Prediccion de expresion genica por tipo celular: dado un gen, su secuencia de DNA cis y la matriz de expresion TF/CR de un tipo celular, RegFM predice la expresion de ese gen. Es adecuado porque modela explicitamente el contexto trans celular, lo que permite generalizar a tipos celulares no vistos (el demo incluye un tipo celular held-out, CD8 TEM 1).
- Anotacion de elementos reguladores cis: a partir de las representaciones aprendidas, el modelo permite caracterizar CREs en regiones genomicas de hasta 71.680 tokens, util para priorizar variantes no codificantes.
- Prediccion de respuesta a perturbaciones regulatorias: simular el efecto transcripcional de alterar factores de transcripcion o elementos reguladores, util en estudios de perturbacion in silico.
- Analisis de interpretabilidad cis-trans: inspeccionar que señales trans y que regiones cis contribuyen a la prediccion de un gen concreto, para generar hipotesis mecanisticas.
- Prediccion por lotes a escala de genoma: mediante `scripts/run_predict.sh` y el modo `--do_predict`, generar predicciones de expresion para muchos genes y condiciones en un solo pipeline, con salida en `.npy`.
- Investigacion en genomica funcional: usar el modelo como backbone fundacional para tareas downstream de regulacion genica, aprovechando los checkpoints preentrenados y la licencia MIT para adaptacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU NVIDIA convencional con soporte CUDA; el autor indica que no se requiere hardware no estandar.
- Entorno probado: Ubuntu 26.04 LTS, Python 3.11.8, PyTorch 2.2.2, CUDA 11.8, cuDNN 12, transformers 4.36.0.
- Checkpoint de aproximadamente 1,2 GB descargado en la primera llamada a `RegFM.from_pretrained`; el repositorio completo ocupa 35,7 GB.
- VRAM estimada para inferencia: no disponible de forma explicita; el modelo se ejecuta con `device="cuda"` en una GPU NVIDIA estandar.
- Latencia: una consulta individual o un batch de uno tarda del orden de unos pocos segundos una vez cacheados los pesos; la primera llamada es mas lenta por la descarga y el calentamiento de CUDA.
- Opciones de despliegue: libreria `regfm` instalada con `pip install -e .` (incluye `transformers` vendorizado en `src/transformers`) o `pip install git+https://github.com/ZjGaothu/RegFM.git`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (ni parametros, ni contexto, ni rendimiento de alternativas como Enformer, Borzoi o Geneformer). No disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto; el modelo es predictivo sobre secuencias genomicas, pero sus predicciones deben validarse experimentalmente.
- Limitaciones de contexto: la secuencia de DNA esta acotada a `--max_dna_seq_length` (por ejemplo, 71.680 tokens) y las senales TF/expresion a `--max_seq_length` (por ejemplo, 2.112 tokens); las predicciones fuera de esos rangos no estan soportadas.
- Idioma: el modelo esta orientado a secuencia genomica y datos en ingles; no es un modelo multilingue de texto natural.
- Restricciones de licencia: MIT, permite uso comercial con atribucion; el autor solicita citar el preprint de bioRxiv si se usa en investigacion.
- Caveats de produccion: el entorno esta probado en Ubuntu 26.04 LTS con CUDA 11.8 y PyTorch 2.2.2; la instalacion vendoriza `transformers` en `src/transformers`, lo que puede entrar en conflicto con instalaciones existentes de `transformers`. La entrada trans requiere respetar el orden exacto `model.tfcr_order` (longitud 2.103). Los scripts de entrenamiento y prediccion requieren rellenar rutas manualmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Deku21/RegFM
- Directorio de datos (ejemplo CD8 TEM 1): https://huggingface.co/Deku21/RegFM/tree/main/data
- Repositorio de codigo: https://github.com/ZjGaothu/RegFM
- Preprint (bioRxiv): https://doi.org/10.64898/2026.08.17.744355
- Contacto: gzj21@mails.tsinghua.edu.cn
