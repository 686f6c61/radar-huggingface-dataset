# alphaedge-ai/mbart-large-50-spa-32768

## Resumen

`alphaedge-ai/mbart-large-50-spa-32768` es una version recortada (trimmed) de `facebook/mbart-large-50`, el modelo seq2seq multilingue de Meta AI basado en la arquitectura mBART-50. El autor, alphaedge-ai, ha aplicado la tecnica de reduccion de vocabulario ("trimming") para especializar el modelo en espanol, pasando de un vocabulario de 250.054 tokens a 32.768 tokens y reduciendo el numero de parametros un 36,44% (de 611.129.542 a 388.411.392).

El modelo conserva los 52 codigos de idioma de mBART-50 y el token `<mask>`, manteniendo el formato original del tokenizer (`[lang_code] X [eos]`), por lo que sigue siendo tecnicamente compatible con el flujo de trabajo de mBART-50 aunque su rendimiento fuera del espanol sera previsiblemente peor. Su interes principal es el ahorro de memoria y tamano (repo de 1,6 GB) manteniendo un rendimiento cercano al original en espanol, con licencia MIT.

Al tratarse de un modelo de generacion texto-a-texto (text2text-generation) orientado a traduccion y tareas seq2seq, resulta relevante para despliegues con recursos limitados que necesiten procesamiento de texto en espanol sin cargar el modelo completo de 611 millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART-50, seq2seq) |
| Parametros totales | 388.411.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no detalla cuantizaciones) |
| Idiomas soportados | es (especializado); conserva los 52 codigos de idioma de mBART-50 |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `facebook/mbart-large-50`, un transformer encoder-decoder preentrenado de forma multilingue sobre 50 idiomas (paper arXiv:2008.00401, "Multilingual Translation with Extensible Multilingual Pretraining and Finetuning"). Sobre esa base, alphaedge-ai aplica trimming de vocabulario: reduce el vocabulario de 250.054 a 32.768 tokens (una reduccion del 86,90%), lo que elimina los tokens poco frecuentes en espanol y reduce el tamano del modelo un 36,44%.

El proceso de minado de vocabulario utilizo 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. No se indica en la informacion disponible si hubo un reentrenamiento adicional tras el recorte, ni detalles sobre RLHF, DPO o ajuste fino; la model card describe el resultado como un modelo que "deberia comportarse de forma similar al original" con una huella de memoria mucho menor. Se conservan los 52 codigos de idioma y el token `<mask>`, manteniendo el formato de tokenizer `[lang_code] X [eos]`.

## Capacidades

- Generacion de texto texto-a-texto (seq2seq) mediante encoder-decoder.
- Traduccion y tareas de transformacion de texto en espanol, aprovechando el formato de codigos de idioma de mBART-50.
- Soporte tecnico de los 52 codigos de idioma de mBART-50 (aunque el rendimiento fuera del espanol sera inferior por la reduccion de vocabulario).
- Compatibilidad con la libreria `transformers` (AutoModel, AutoTokenizer).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- No se documenta soporte explicito de etiquetas think.

## Casos de uso

- Traduccion espanol a otros idiomas en entornos con memoria limitada: el modelo conserva los codigos de idioma de mBART-50 y un tamano reducido (1,6 GB de repo), lo que permite desplegarlo en infraestructura modesta para traduccion con el espanol como idioma fuente o destino.
- Resumen y reescritura de documentos en espanol: al ser un modelo seq2seq, puede emplearse en pipelines de generacion condicionada (resumen, parafraseo) sobre textos en espanol.
- Procesamiento por lotes en CPU o GPU de gama media: la reduccion del 36,44% en parametros facilita el despliegue en servidores sin GPU dedicada para tareas de transformacion de texto.
- Fine-tuning especifico en espanol: al tener un vocabulario mas compacto y licencia MIT, es una base practica para ajustar modelos de clasificacion o generacion seq2seq en dominios concretos (legal, sanitario, atencion al cliente).
- Generacion aumentada por recuperacion (RAG) en espanol: puede actuar como generador en pipelines RAG donde el contexto se pasa como entrada al encoder, aunque la longitud de contexto no esta documentada.
- Prototipado e investigacion: util como punto de partida para experimentos de trimming de vocabulario o para comparar el impacto del recorte en tareas downstream en espanol.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estadisticas de tamano y vocabulario:

| Metrica | Original | Trimmed | Reduccion |
|---|---|---|---|
| Vocabulario | 250.054 tokens | 32.768 tokens | 86,90% |
| Parametros | 611.129.542 | 388.411.392 | 36,44% |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,55 GB solo para pesos (388,4 M de parametros x 4 bytes); en fp16/bf16, unos 0,78 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para fp16 con margen para activaciones; tarjetas como RTX 3060, RTX 4070 o superiores son mas que suficientes. Tambien es viable en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de consumo con 4 GB o mas de VRAM.
- Opciones de despliegue: `transformers` (libreria indicada en la model card); no se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI, y el formato safetensors no es directamente compatible con llama.cpp sin conversion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-spa-32768 | 388,4 M | 32.768 | no disponible | MIT | Version trimmed especializada en espanol |
| facebook/mbart-large-50 | 611,1 M | 250.054 | no disponible | MIT | Modelo base multilingue completo |
| facebook/mbart-large-50-many-to-many-mmt | no disponible en la informacion | no disponible | no disponible | MIT | Variante de traduccion many-to-many de la familia mBART-50 |

La comparativa se limita a la familia mBART-50 porque la informacion proporcionada no incluye datos de otros modelos seq2seq comparables.

## Limitaciones y advertencias

- Rendimiento degradado fuera del espanol: la model card advierte explicitamente que el modelo puede no funcionar bien en otros idiomas porque se eliminaron tokens poco usados en el idioma seleccionado.
- Riesgo de alucinacion: no se documenta evaluacion especifica; como todo modelo generativo seq2seq, puede producir salidas incorrectas o incoherentes.
- Longitud de contexto no documentada: no se especifica el maximo de tokens de entrada/salida, lo que dificulta planificar despliegues con textos largos.
- Sin benchmarks publicados: no hay evidencia cuantitativa del impacto del trimming en calidad respecto al modelo original.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base (`facebook/mbart-large-50`, tambien MIT) y del dataset de minado.
- Uso en produccion: al ser un modelo con pocas descargas (26) y sin evaluaciones publicadas, se recomienda validacion propia antes de adoptarlo en produccion.
- No se documentan capacidades de tool calling, agentes ni modos de razonamiento extendido, por lo que no es adecuado para flujos agenticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-spa-32768
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mBART: https://arxiv.org/abs/2008.00401
