# artificiallouis/SYNTHSCAN-NO-v4.2-Micro

## Resumen

SYNTHSCAN-NO-v4.2-Micro es un modelo de clasificacion de texto derivado de FacebookAI/xlm-roberta-large, publicado por el usuario artificiallouis en Hugging Face y orientado a la deteccion de texto generado por IA. Su pipeline declarado es text-classification y su libreria asociada es MLX, lo que lo vincula al ecosistema de ejecucion de Apple Silicon. El identificador, las etiquetas `research` y `ai-text-detection` y el sufijo `NO` sugieren una variante centrada en noruego, coherente con los codigos de idioma declarados (`nb` y `nn`, bokmal y nynorsk).

El modelo es relevante ahora por su caracter de investigacion mas que por su uso productivo: el propio repositorio lo marca como `deprecated`, tiene cero descargas y cero likes, y esta sujeto a una licencia especifica llamada `synthscan-research` con acceso restringido. Aun asi, constituye un ejemplo de adaptacion de un encoder multilingue grande a una tarea concreta de forense textual, y su interes practico reside en evaluar su comportamiento como clasificador binario o multiclase sobre contenido sintetico en lenguas escandinavas.

El tamano del repositorio es de 0,5 GB, compatible con pesos de un modelo base de la familia XLM-RoBERTa large. Los parametros exactos, la longitud de contexto maxima y los tipos de cuantizacion no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa large, base declarada) |
| Parametros totales | No disponible (base XLM-RoBERTa large, aproximadamente 560 M; el repo ocupa 0,5 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (formato MLX y safetensors; no se listan cuantizaciones) |
| Idiomas soportados | Noruego bokmal (`nb`) y nynorsk (`nn`) |
| Licencia | synthscan-research (licencia personalizada, acceso restringido) |
| Formato de pesos | MLX y safetensors (segun etiquetas `mlx` y `safetensors`) |

## Arquitectura y entrenamiento

El modelo parte de FacebookAI/xlm-roberta-large, un encoder de tipo Transformer basado en RoBERTa con embedding de sentencias y tokenizacion SentencePiece entrenada sobre texto multilingue. Al ser una tarea de text-classification, el modelo sustituye la cabeza de enmascarado del lenguaje por una cabeza clasificadora orientada a distinguir texto humano de texto generado por IA, segun las etiquetas `ai-text-detection` y `synthscan`.

No se ha publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, el trato con ejemplos sinteticos, ni si se aplicaron tecnicas de ajuste como RLHF, DPO o calibracion de probabilidades. Tampoco se describe ninguna innovacion tecnica adicional al fine-tuning estandar. La model card no aporta detalles sobre la mayoria de la configuracion de la cabeza clasificadora ni sobre el numero de clases.

## Capacidades

- Clasificacion de texto orientada a deteccion de contenido generado por IA.
- Soporte de texto en noruego bokmal (`nb`) y noruego nynorsk (`nn`).
- Inferencia via MLX, orientada a Apple Silicon.
- Posible ejecucion en entornos PyTorch a traves de los pesos safetensors.
- No se indica soporte de tool calling ni function calling.
- No se indica soporte de agentes ni de razonamiento multi-paso.
- No se indican capacidades de vision, audio ni etiquetas think.

## Casos de uso

- Moderacion de contenidos en plataformas noruegas: clasificar articulos de usuario y comentarios para marcar posibles textos generados por LLM con fines de revision manual.
- Investigacion forense de texto: analizar corpus academicos u online para medir la prevalencia de texto sintetico en noruego bokmal y nynorsk.
- Verificacion editorial en medios de comunicacion en Noruega: filtrar borradores recibidos de colaboradores externos y marcar los que presenten probabilidad alta de generacion automatica.
- Estudios de deteccion de desinformacion: usar las puntuaciones del clasificador como senal auxiliar dentro de pipelines de fact-checking, combinada con tecnicas de atribucion textual.
- Auditoria de datasets: revisar conjuntos de datos de entrenamiento o bancos de pruebas para estimar cuanto texto generado artificialmente contienen antes de reutilizarlos.
- Prototipado en Apple Silicon: ejecutar el clasificador en modo local con MLX para pruebas de concepto en research sin depender de GPU remota.
- Comparativas de evaluacion: utilizarlo como modelo de referencia (aunque deprecado) al comparar nuevos detectores de IA sobre texto noruego.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con base XLM-RoBERTa large y 0,5 GB de pesos, la inferencia en fp32 se situa en torno a 2 a 3 GB de memoria, y en fp16 o 8 bits alrededor de 1 a 1,5 GB (estimacion orientativa, no confirmada por la model card).
- GPU recomendadas: no se especifican; el modelo esta empaquetado para MLX, lo que sugiere ejecucion en Apple Silicon (M1, M2, M3, M4) y no en GPU CUDA.
- Cabe en GPU de consumo: si, orientativamente en tarjetas con 4 GB o mas de VRAM si se ejecuta en formato PyTorch, aunque no hay pruebas publicadas de ello.
- Opciones de despliegue: MLX (libreria declarada), PyTorch con transformers y pesos safetensors. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SYNTHSCAN-NO-v4.2-Micro | ~560 M (base XLM-RoBERTa large) | No disponible | Deteccion de texto IA en noruego | synthscan-research | Acceso restringido, deprecado |
| FacebookAI/xlm-roberta-large | ~560 M | 512 tokens (configuracion tipica de XLM-R) | Representacion multilingue | MIT | Publico en HF |
| Detectores de texto IA genericos (p. ej. familias basadas en RoBERTa) | Variable | Variable | Deteccion bilingue o ingles | Variable | Publicos y no restringidos |

No se dispone de datos de rendimiento de SYNTHSCAN-NO-v4.2-Micro, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- El repositorio esta marcado como `deprecated`; no se garantiza mantenimiento ni soporte.
- Acceso restringido: requiere aceptar condiciones en Hugging Face antes de descargar.
- Licencia personalizada `synthscan-research`: el uso comercial probablemente requiera consulta al autor; no se detallan los terminos permitidos.
- Cobertura linguistica limitada a noruego bokmal y nynorsk; el comportamiento en otros idiomas no se ha documentado.
- Riesgo de alucinacion y de falsos positivos inherente a cualquier clasificador de deteccion de IA: textos humanos formales o muy estructurados pueden marcarse como sinteticos, y texto generado parafraseado puede clasificarse como humano.
- No hay benchmarks publicados que permitan estimar precision, recall o tasas de error en dominios concretos.
- Cero descargas y cero likes en el momento de la ficha: no hay evidencia de uso comunitario ni de validacion externa.
- Libreria MLX: el uso fuera de Apple Silicon puede requerir conversion o ejecucion en PyTorch, no documentada.
- No se indica si el modelo incorpora medidas de calibracion probabilistica, por lo que no conviene usar sus minimas directamente como decisiones automaticas en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/artificiallouis/SYNTHSCAN-NO-v4.2-Micro
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- Paper de XLM-RoBERTa (referencia del modelo base): https://arxiv.org/abs/1911.02116
- Documentacion de MLX: https://ml-explore.github.io/mlx/
- No se han encontrado otros enlaces (papers, blogs, demos o repositorios del proyecto SYNTHSCAN) en la informacion disponible.
