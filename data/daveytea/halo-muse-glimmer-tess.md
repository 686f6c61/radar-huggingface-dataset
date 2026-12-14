# daveytea/halo-muse-glimmer-tess

## Resumen

Halo Muse Glimmer Tess es un adaptador LoRA de tipo PEFT construido sobre el modelo multimodal Meta Muse Glimmer 30B, desarrollado por el usuario daveytea para la competicion White Circle Halo. El adaptador esta especializado en la revision de transitos estelares detectados por el telescopio TESS: recibe descripciones numericas de curvas de luz y produce una puntuacion orientada a distinguir transitos planetarios reales de falsos positivos. No es un modelo independiente, sino un ajuste fino que requiere el modelo base de 30 000 millones de parametros para funcionar.

El entrenamiento fue deliberadamente minimo: cuatro actualizaciones supervisadas con rango 64, alpha 128, tasa de aprendizaje 0,0001, tamano de lote dos y limite de longitud 4096, ejecutadas en una sola GPU B300. El modelo vio unicamente ocho ejemplos de un fichero de entrenamiento de 85 filas y ninguna imagen de transito, lo que lo convierte en un experimento de ajuste de bajo coste mas que en un sistema de produccion. Su relevancia actual es metodologica: demuestra que un adaptador pequeno sobre un modelo multimodal grande puede mejorar de forma medible la clasificacion de curvas de luz frente al modelo base.

La evaluacion publicada se limita a 64 estrellas reservadas, con un ROC AUC de 0,7573 en graficos frente a 0,5479 del modelo base, mientras que en el control numerico puro el adaptador no supera al base (0,5000 frente a 0,5332). El autor advierte explicitamente de que las capacidades generales del modelo no se han probado y de que el uso previsto es exclusivamente de investigacion con tiempos de evento proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Meta Muse Glimmer 30B |
| Parametros totales | 30 000 millones (modelo base; el adaptador LoRA anade un numero no especificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens (limite de entrenamiento configurado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT; requiere el modelo base) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Meta Muse Glimmer 30B, un modelo multimodal de tipo image-text-to-text, mediante PEFT con rango 64 y alpha 128. El entrenamiento consistio en cuatro pasos supervisados con semilla 42, tasa de aprendizaje 0,0001, tamano de lote dos, sin empaquetado de secuencias y con limite de longitud 4096. Se ejecuto en una unica GPU B300 y el entrenador registro 25,81 segundos dentro de un trabajo de 305 segundos. El conjunto de entrenamiento tenia 85 filas, de las cuales el modelo solo vio ocho ejemplos, y no incluyo imagenes de transito: la entrada fueron descripciones numericas de transitos conocidos.

La innovacion principal no esta en la arquitectura sino en el enfoque de evaluacion: el autor compara el adaptador con el modelo base usando ROC AUC sobre 64 estrellas reservadas, con tres semillas independientes (43, 44 y 45) y un intervalo de confianza bootstrap pareado del 95 % para la mejora en graficos (+0,0742 a +0,3501). La puntuacion se obtiene ordenando por la diferencia de logits entre la respuesta A y la B en el primer token de respuesta. El autor reconoce que el analisis se selecciono tras examinar varios modelos, lo que introduce un sesgo de seleccion relevante.

## Capacidades

- Clasificacion de curvas de luz de TESS: puntua si una descripcion numerica de un transito corresponde a un planeta real o a un falso positivo.
- Procesamiento image-text-to-text heredado del modelo base Muse Glimmer 30B, aunque el adaptador no se entreno con imagenes de transito.
- Razonamiento sobre descripciones numericas de eventos astronomicos.
- Generacion de texto y capacidades generales del modelo base, no verificadas por el autor.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingues: no disponibles.
- No se documenta modo thinking, vision especializada, audio ni otras capacidades adicionales.

## Casos de uso

- Revision asistida de candidatos a transito: el adaptador puede puntuar descripciones numericas de curvas de luz TESS y priorizar que candidatos requieren inspeccion humana, gracias a la mejora de ROC AUC en graficos (0,7573 frente a 0,5479 del base).
- Triaje en pipelines de deteccion de exoplanetas: integrado como clasificador auxiliar tras la etapa de deteccion, reduce el volumen de candidatos que llegan al analisis manual, aunque el autor advierte de que en el control numerico puro no supera al base.
- Investigacion metodologica sobre ajuste eficiente: sirve como referencia reproducible de como un LoRA de cuatro pasos y ocho ejemplos puede modificar el comportamiento de un modelo de 30 000 millones de parametros.
- Experimentos de evaluacion con bootstrap: el codigo y la receta publicados permiten replicar el analisis estadistico pareado con distintas semillas y conjuntos de estrellas.
- Docencia y divulgacion: el espacio interactivo y el dataset permiten ilustrar el flujo completo de deteccion de transitos con modelos multimodales.
- Pruebas de robustez de clasificadores astronomicos: util para comparar el comportamiento de un adaptador especializado frente a un modelo base generalista en tareas de senal/ruido.
- No se recomienda su uso en produccion ni como unico criterio de decision: el autor exige seguimiento humano en todos los casos.

## Benchmarks y rendimiento

| Entrada (64 estrellas reservadas) | ROC AUC modelo base | ROC AUC adaptador |
|---|---:|---:|
| Graficos, media de tres semillas | 0,5479 | 0,7573 |
| Numeros | 0,5332 | 0,5000 |

El autor indica que el scorer de la release produjo margenes identicos en graficos en tres ejecuciones independientes por modelo con semillas 43, 44 y 45 sobre las mismas 64 estrellas. La ejecucion exploratoria original de graficos dio 0,5479 y 0,7607. En el control numerico se uso una sola pasada y todas las puntuaciones ajustadas empataron. En otras 197 estrellas, el clasificador numerico solo mantuvo mas planetas en 20 revisiones. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo base tiene 30 000 millones de parametros, por lo que en precision completa requiere del orden de 60 GB o mas, y en cuantizacion de 8 bits alrededor de 30 GB, aunque el autor no publica cifras.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA B300; para inferencia se puede usar cualquier GPU con VRAM suficiente para el modelo base, como A100 80 GB o H100.
- Cabe en GPU de consumo: no disponible; un modelo de 30 000 millones de parametros no cabe en GPUs de 24 GB sin cuantizacion agresiva, que el autor no documenta.
- Opciones de despliegue: el adaptador se carga con la libreria PEFT sobre el modelo base; el autor proporciona un script de evaluacion (`competition/muse-review/score.py`) en la rama de competicion de su repositorio. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se registra un tiempo de entrenamiento de 25,81 segundos para cuatro pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo Muse Glimmer Tess (este) | 30 000 M (base) + LoRA | 4096 | Adaptador astronomico sobre Muse Glimmer 30B | Apache-2.0 | Hugging Face |
| Meta Muse Glimmer 30B (base) | 30 000 M | no disponible | Modelo multimodal image-text-to-text generalista | Apache-2.0 | Hugging Face |
| Clasificadores especializados de transitos TESS | no disponible | no disponible | Modelos tabulares o de series temporales | variable | no disponible |

No se dispone de datos de benchmarks de clasificadores alternativos de transitos en la informacion proporcionada, por lo que la comparacion cuantitativa con otras herramientas del dominio no esta disponible.

## Limitaciones y advertencias

- El adaptador se entreno con solo ocho ejemplos y cuatro pasos, por lo que su generalizacion es muy limitada.
- No se entreno con imagenes de transito; el rendimiento en graficos depende de la representacion textual o numerica de las mismas.
- En el control numerico puro el adaptador no mejora al modelo base (0,5000 frente a 0,5332).
- El analisis se selecciono tras examinar varios modelos, lo que puede inflar la mejora reportada.
- Las capacidades generales del modelo no se han probado; no hay garantia de que el ajuste no degrade otras tareas.
- Riesgo de alucinacion no evaluado en el dominio astronomico.
- Sesgos conocidos: no documentados.
- Limitaciones de idioma: no documentadas; los idiomas soportados no estan disponibles.
- Uso previsto exclusivamente de investigacion y con tiempos de evento proporcionados; el autor exige seguimiento humano en todas las revisiones.
- La licencia Apache-2.0 permite uso comercial del adaptador y del modelo base, pero el autor no valida su uso en produccion.
- El adaptador requiere descargar el modelo base de 30 000 millones de parametros, con el coste de almacenamiento y computo asociado.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/daveytea/halo-muse-glimmer-tess
- Modelo base Meta Muse Glimmer 30B: https://huggingface.co/meta-models/Muse-Glimmer-30B/tree/1297fd7dfeac4598948a5d15886968435c81c2b7
- Dataset: https://huggingface.co/datasets/daveytea/halo-muse-tess
- Demo interactiva: https://huggingface.co/spaces/daveytea/halo-muse-tess
- Codigo y receta: https://github.com/mrdavey/halo/tree/codex/muse-release/competition/muse-review
