# MudraForge/law2code-tax-t1-encoder

## Resumen

MudraForge law2code-tax-t1-encoder es un codificador (encoder) de lenguaje especializado en texto estatutario tributario, desarrollado por MudraForge como componente de la etapa 0 (representacion base) del pipeline law2code. No es un modelo generativo: su funcion es producir representaciones contextualizadas de 256 dimensiones para fragmentos de legislacion fiscal de India y Estados Unidos, que despues alimentan etapas posteriores de traduccion de ley a codigo.

Se trata de un modelo muy pequeno, con 3,41 millones de parametros en el backbone y 4,43 millones en total incluyendo la tabla de palabras del objetivo MLM. Combina cuatro vias de entrada (Character-CNN, hash de subwords, geometria de discurso de 36 dimensiones y un transformer) y se entrena con enmascaramiento saliente que prioriza numeros, porcentajes, referencias cruzadas y operadores deonticos.

Su relevancia es acotada pero concreta: demuestra un enfoque de bajo coste computacional para el preprocesado semantico de normativa fiscal, con pesos disponibles en PyTorch y ONNX (opset 17) y licencia Apache 2.0. La model card no especifica longitud de contexto, idiomas ni pipeline, y el repositorio no contiene pesos visibles en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder hibrido: Char-CNN + hash de subwords + geometria de discurso (36D) + transformer |
| Parametros totales | 4.433.456 (4,43M); backbone 3.414.064 (3,41M) + tabla de palabras MLM 1.019.392 (1,02M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos de 18,1 MB en PyTorch y 13,73 MB en ONNX) |
| Idiomas soportados | no disponible (entrenado sobre corpus tributario de India y EE. UU.) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`) y ONNX (opset 17) |

## Arquitectura y entrenamiento

El modelo es un encoder de cuatro vias que procesa cada token con representaciones complementarias: identificadores de vocabulario (`w_ids`), bytes UTF-8 acotados a 30 por token (`c_mat`) para capturar morfologia y cifras, hashes de 4-gramas de subwords en 8.192 cubos (`sw_ids`), y un vector de 36 dimensiones de geometria de discurso y puntuacion (`g_feat`). Ademas recibe un indice de clausula por token (`c_idx`). La salida es un tensor `float32[batch, seq_len, 256]` de estados ocultos contextualizados.

El entrenamiento usa modelado de lenguaje enmascarado saliente (salient MLM) durante 8.000 pasos sobre un corpus de 15.904 documentos estatutarios (64,7 MB) del subconjunto tributario. La mascara prioriza numeros, porcentajes, referencias cruzadas y operadores deonticos, lo que orienta la representacion hacia los elementos que determinan la aplicabilidad de una norma. No se mencionan RLHF, DPO ni ajuste por instrucciones; es un modelo puramente de representacion.

## Capacidades

- Generacion de texto: no. Es un encoder, no un modelo causal.
- Representacion contextual de texto juridico en 256 dimensiones por token.
- Codificacion robusta de cifras, porcentajes y referencias cruzadas gracias a la via de caracteres y al MLM saliente.
- Captura de estructura de discurso y puntuacion mediante el vector de geometria de 36 dimensiones.
- Segmentacion por clausulas mediante el indice `c_idx`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales: exportacion ONNX con diferencia maxima frente a ORT CPU de 2,62e-06.

## Casos de uso

- Preprocesado de pipelines de ley a codigo: el encoder transforma clausulas fiscales en vectores de 256 dimensiones que alimentan etapas posteriores de extraccion de reglas, manteniendo alineadas las referencias cruzadas.
- Extraccion de tipos impositivos y umbrales: la via de caracteres y el MLM saliente preservan cifras y porcentajes, lo que permite localizar bases imponibles y tramos en texto normativo.
- Deteccion de operadores deonticos: al priorizar terminos como "shall", "may" o "debe", facilita clasificar obligaciones y permisos en articulos tributarios.
- Indexacion semantica de corpus normativo: los embeddings de 256 dimensiones permiten construir busquedas por similitud sobre legislacion fiscal de India y EE. UU.
- Clasificacion de clausulas por seccion: el indice de clausula permite agrupar tokens por articulo y entrenar clasificadores ligeros sobre las representaciones.
- Despliegue en entornos con recursos limitados: con 13,73 MB en ONNX y ejecucion en CPU, cabe en servicios edge o contenedores sin GPU para tareas de preprocesado a gran escala.
- Validacion de citas normativas: comparar representaciones de referencias cruzadas para detectar citas rotas o inconsistentes en documentos tributarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta metricas internas de entrenamiento:

| Metrica | Valor |
|---|---|
| Pasos de entrenamiento | 8.000 |
| Perdida MLM final | 0,7644 |
| Perplejidad (PPL) | 2,15 |
| Precision top-1 de token | 80,27% |
| Precision top-5 de token | 94,03% |
| Diferencia maxima ONNX vs ORT CPU | 2,62e-06 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint PyTorch ocupa 18,1 MB y el ONNX 13,73 MB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; no requiere A100 ni H100.
- Cabe en GPU de consumo: si, en cualquier modelo consumer (GTX 1050, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: PyTorch nativo, ONNX Runtime (CPU verificado con diferencia de 2,62e-06); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Los encoders legales genericos de referencia (por ejemplo, variantes de Legal-BERT o Legal-RoBERTa) no aparecen citados en la model card, por lo que no se ofrece comparacion numerica.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| law2code-tax-t1-encoder | 4,43M | no disponible | Apache 2.0 | PyTorch y ONNX |
| Alternativas legales genericas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo solo de representacion: no genera texto ni responde instrucciones; requiere una cabeza o etapa posterior para cualquier tarea predictiva.
- Dominio restringido a legislacion fiscal de India y EE. UU.; el rendimiento fuera de ese dominio no esta documentado.
- Idiomas soportados no declarados; no se garantiza cobertura multilingue.
- Longitud de contexto no especificada, lo que impide planificar el troceado de documentos largos con precision.
- Riesgo de sesgo derivado del corpus: 15.904 documentos pueden no representar la diversidad de jurisdicciones o reformas normativas.
- Riesgo de alucinacion no aplica en sentido generativo, pero las representaciones pueden no capturar matices interpretativos ausentes en el corpus de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la procedencia del corpus de entrenamiento para descartar restricciones adicionales.
- El repositorio aparece con 0 GB y 0 descargas; los pesos pueden no estar publicados o accesibles en el momento de la evaluacion.
- No se documenta pipeline, por lo que la integracion requiere implementar manualmente el preprocesado de las cinco entradas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MudraForge/law2code-tax-t1-encoder
- Dataset del corpus: https://huggingface.co/datasets/MudraForge/law2code-corporate-f1-corpus
- Demo del pipeline law2code: https://huggingface.co/spaces/yamero999/law2code
