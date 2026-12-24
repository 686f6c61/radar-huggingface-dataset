# kachappillygeorgepeter/lexiq-distilbert

## Resumen

Lexiq DistilBERT es un modelo de clasificacion de tokens (token-classification) afinado a partir de `distilbert-base-uncased` para deteccion contextual de errores gramaticales en ingles a nivel de palabra, con etiquetas binarias `O` (correcto) y `ERROR`. Lo publica el usuario de Hugging Face kachappillygeorgepeter bajo licencia MIT y forma parte del proyecto Lexiq, orientado a senalar tokens erroneos en texto en ingles.

El modelo tiene 66.364.418 parametros y una longitud maxima de secuencia de 128 tokens, lo que lo situa en el segmento liguero de deteccion de errores: cabe en CPU y en GPUs de consumo, y su inferencia es de baja latencia. Se entreno sobre una particion limpia de FCE v2.1 (36.867 frases de entrenamiento, con 762.694 tokens de los cuales 84.644 son `ERROR`).

Su relevancia practica radica en que no corrige, sino que localiza tokens sospechosos, lo que permite encadenarlo a un corrector o a un revisor humano. En la validacion alcanza un F1 de 0,5246 para la clase `ERROR` en la epoca 2, con recall 0,6886 y precision 0,4236, un perfil claramente orientado a no dejar pasar errores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (`DistilBertForTokenClassification`), transformer encoder destilado de BERT |
| Parametros totales | 66.364.418 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (maximo de secuencia configurado) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0,3 GB) |

## Arquitectura y entrenamiento

`DistilBertForTokenClassification` con dos etiquetas (`O` = 0, `ERROR` = 1), construido sobre `distilbert-base-uncased` y ejecutado con PyTorch y `transformers`. La cabeza de clasificacion opera sobre las representaciones del encoder de DistilBERT y se evalua token a token, agregando predicciones a nivel de palabra mediante `word_ids` con `is_split_into_words=True`.

El entrenamiento usa la particion a nivel de frase de FCE v2.1: 36.867 frases de entrenamiento (762.694 tokens: 678.050 `O` y 84.644 `ERROR`), 4.608 frases de validacion y 4.609 de test. Para compensar el desequilibrio de clases se aplico `CrossEntropyLoss` ponderada por clase con pesos `O`: 1,0 y `ERROR`: 8,0106. Hiperparametros: learning rate 2e-5, batch size 16, 3 epocas, weight decay 0,01, warmup ratio 0,1 y semilla 42; el mejor checkpoint se selecciono por F1 de `ERROR` en validacion. No se documenta RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Deteccion de errores gramaticales y contextuales en ingles a nivel de token, con probabilidad asociada por token (salida softmax de 2 clases).
- Salida compatible con `token-classification` de `transformers`, incluyendo probabilidades para umbralado personalizado.
- Etiquetado binario `O`/`ERROR`: identifica tokens sospechosos, no propone la correccion.
- Procesamiento de entradas con tokenizacion por palabras (`is_split_into_words=True`), lo que preserva la alineacion token-palabra.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, vision ni audio.
- Capacidad multilingue limitada al ingles, por el modelo base (`uncased`) y los datos de entrenamiento.
- Entrada maxima de 128 tokens: textos mas largos deben trocearse.

## Casos de uso

- Revision ortografica y gramatical en editores y correctores en linea: el modelo marca tokens con probabilidad de error y deja la correccion a un segundo modulo o al usuario, con umbral ajustable segun la tolerancia a falsos positivos.
- Preprocesado de datos de entrenamiento para modelos de lenguaje: filtrar o marcar frases de un corpus en ingles con errores gramaticales antes de incluirlas en un pipeline de entrenamiento o fine-tuning.
- Control de calidad de textos generados por modelos: pasar las salidas por Lexiq DistilBERT como filtro rapido de errores gramaticales a nivel de palabra, con coste de inferencia muy bajo.
- Analisis pedagogico en ensenanza de ingles: listar y resaltar los tokens erroneos de redacciones de estudiantes junto con la probabilidad estimada, para apoyar la calificacion o el feedback automatico.
- Deteccion de errores en formularios y contenidos enviados por usuarios: prevalidar cadenas cortas (maximo 128 tokens) antes de almacenarlas o procesarlas, como filtro ligero en backend.
- Etiquetado asistido de corpus de errores gramaticales: preetiquetar automaticamente candidatos `ERROR` en textos en ingles para reducir el coste de anotacion manual en nuevos datasets.
- Clasificacion de calidad de contenido en investigacion educativa o de PLN: agregar las probabilidades por token para obtener una puntuacion de densidad de error por frase o documento corto.

## Benchmarks y rendimiento

Resultados de validacion publicados por el autor en la model card:

| Epoca | Train loss | Val loss | Precision (`ERROR`) | Recall (`ERROR`) | F1 (`ERROR`) | Accuracy (`ERROR`) |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 0,5142 | 0,4054 | 0,3665 | 0,7202 | 0,4858 | 0,8265 |
| 2 (mejor) | 0,4068 | 0,3350 | 0,4236 | 0,6886 | 0,5246 | 0,8580 |
| 3 | 0,3484 | 0,3499 | 0,4051 | 0,7170 | 0,5177 | 0,8442 |

No se han publicado resultados sobre el split de test ni comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 265 MB solo de pesos (66,4 M de parametros), con picos de activacion que dependen del batch y de la longitud de 128 tokens; en la practica cabe holgadamente en una GPU de 2 GB o incluso en CPU.
- GPU recomendadas: cualquiera para inferencia; A100, H100, RTX 4090 o GPUs integradas son sobredimensionadas. El cuello de botella es el preprocesado, no el calculo.
- Cabe en GPUs de consumo: si, desde GPUs basicas como RTX 3050/3060 hacia arriba, y tambien en CPU y Apple Silicon.
- Opciones de despliegue: `transformers` con PyTorch (ejemplo documentado por el autor), Inferencia por lotes con `DataLoader`, y exportacion a ONNX disponible por la comunidad (no documentada por el autor). vLLM, llama.cpp y Ollama no estan indicados para este modelo en la informacion disponible.
- Latencia y throughput estimados: no publicados. Por el tamano y la ventana de 128 tokens, se espera inferencia en el orden de milisegundos por texto en GPU moderna y de decenas de milisegundos en CPU, aunque no hay cifras del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lexiq DistilBERT | 66,4 M | 128 tokens | Deteccion de errores gramaticales (token-classification, binaria) | MIT | Hugging Face |
| DistilBERT base uncased (modelo base) | 66 M | 512 tokens | Encoder generico, sin cabeza de clasificacion | Apache 2.0 | Hugging Face |
| BERT base uncased | 110 M | 512 tokens | Encoder generico y clasificacion | Apache 2.0 | Hugging Face |
| GECToR / modelos de correccion gramatical | no disponible en la informacion proporcionada | no disponible | Correccion de errores gramaticales | no disponible | no disponible |

Nota: la comparativa en calidad de deteccion de errores frente a otros modelos (FCE, CoNLL-2014) no esta publicada en la informacion disponible.

## Limitaciones y advertencias

- El modelo solo marca tokens sospechosos; no genera correcciones.
- Desequilibrio deliberado: el peso 8,0106 sobre la clase `ERROR` privilegia el recall sobre la precision (0,6886 frente a 0,4236). En produccion conviene ajustar el umbral sobre la probabilidad de `ERROR` para reducir falsos positivos.
- Ventana maxima de 128 tokens: los textos largos requieren fragmentacion, y el contexto fuera del fragmento se pierde.
- Entrenado solo en ingles y sobre la distribucion de FCE (textos de aprendices de ingles), por lo que puede degradarse en registros distintos (tecnico, juridico, coloquial no nativo).
- Riesgo de alucinacion en el sentido de marcar como errores tokens correctos en dominios no vistos; el accuracy global de 0,8580 esta dominado por la clase mayoritaria `O` y no debe leerse como calidad de deteccion.
- Licencia MIT: permite uso comercial sin restricciones adicionales documentadas, sin obligacion de atribucion mas alla del aviso de copyright y licencia.
- Al ser un modelo con 0 descargas y 0 likes en el momento de la ficha, el soporte y la validacion por la comunidad son inexistentes; se recomienda validar sobre un test propio antes de produccion.
- La informacion de cuantizacion y de rendimiento en test no esta disponible.

## Enlaces

- Hugging Face: https://huggingface.co/kachappillygeorgepeter/lexiq-distilbert
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset FCE v2.1 (referenciado en la model card): no disponible como enlace directo en la informacion proporcionada
- Paper de DistilBERT: no disponible como enlace en la informacion proporcionada
