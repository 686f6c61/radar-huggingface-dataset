# NadiaMansour/deberta-v3-base-fin-sent

## Resumen

deberta-v3-base-fin-sent es un modelo de clasificacion de texto derivado de microsoft/deberta-v3-base mediante fine-tuning, publicado por el usuario NadiaMansour en Hugging Face. Su proposito declarado es clasificar titulares de noticias financieras en tres polaridades: positiva, neutra o negativa. Se trata, por tanto, de un clasificador de sentimiento de dominio especifico orientado a informacion economica y bursatil, no de un modelo generativo.

El modelo hereda la arquitectura DeBERTa-v3 (transformer encoder con atencion desacoplada y embedding de posiciones relativas) del checkpoint base de Microsoft, que cuenta con 86 millones de parametros y fue preentrenado sobre un corpus de 160 GB de texto. Sobre esa base, el autor ha aplicado un ajuste supervisado para la tarea de clasificacion de polaridad en tres clases, segun se deduce de la model card.

La relevancia de esta ficha es limitada: el modelo registra 0 descargas y 0 likes en el momento de la consulta, la model card es minima (solo indica modelo base, licencia y una perdida de evaluacion de 0,42) y no se aportan datos sobre el conjunto de entrenamiento, el esquema de etiquetas exacto, la composicion del dataset ni resultados de benchmarks. Debe considerarse un artefacto experimental o de portafolio mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3, atencion desacoplada) |
| Parametros totales | 86 millones (heredados de microsoft/deberta-v3-base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card; el checkpoint base admite 512 tokens |
| Tipos de cuantizacion | no disponible (compatible con cuantizacion estandar de transformers, no documentada por el autor) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors / PyTorch (formato estandar de transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es DeBERTa-v3-base, un transformer encoder que introduce atencion desacoplada (calcula por separado los vectores de contenido y de posicion) y un mecanismo de embedding de posiciones relativas, ademas de sustituir el enmascaramiento de tokens por enmascaramiento de spans en el preentrenamiento. El checkpoint base fue preentrenado por Microsoft sobre 160 GB de texto en ingles y posteriormente ajustado por el autor para clasificacion de polaridad de titulares financieros en tres clases (positiva, neutra, negativa).

No se dispone de informacion sobre el volumen de datos de fine-tuning, la procedencia del corpus financiero, el esquema exacto de etiquetas, el numero de epocas, la tasa de aprendizaje ni si se aplicaron tecnicas de regularizacion o balanceo de clases. La unica metrica publicada es una perdida de evaluacion de 0,42, que no permite inferir accuracy, F1 ni la calidad real del clasificador. No consta que se haya aplicado RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo discriminativo de este tipo.

## Capacidades

- Clasificacion de texto en tres clases de polaridad (positiva, neutra, negativa) sobre titulares de noticias financieras.
- Inferencia mediante la pipeline `text-classification` de la libreria transformers.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- No soporta generacion de texto, razonamiento multi-paso, codigo ni matematicas: es un encoder discriminativo.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el checkpoint base es predominantemente ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Monitorizacion de sentimiento de titulares bursatiles: el modelo puede clasificar en tiempo real los titulares de un feed RSS financiero y agregar la polaridad por activo o sector, alimentando un panel de sentimiento de mercado.
- Filtrado previo en pipelines de analisis de noticias: usar el clasificador como primera etapa para descartar titulares neutros y dirigir solo los positivos y negativos a modelos generativos de analisis, reduciendo coste de inferencia.
- Senal auxiliar en estrategias cuantitativas: incorporar la polaridad de titulares como feature categorica en un modelo predictivo de retornos a corto plazo, siempre con validacion estadistica previa.
- Alertas de riesgo reputacional: detectar titulares negativos sobre una empresa o sector concreto y disparar avisos a los equipos de comunicacion o riesgo.
- Etiquetado asistido de corpus financieros: preanotar grandes volumenes de titulares para revision humana posterior, acelerando la construccion de datasets anotados en castellano o ingles.
- Investigacion academica en finanzas computacionales: servir como baseline DeBERTa-v3 ajustado para comparar contra modelos de sentimiento financiero mas grandes o especializados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica aportada por el autor es una perdida de evaluacion de 0,42, insuficiente para establecer comparaciones fiables con otros modelos.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,4-0,7 GB en fp32 para los 86 millones de parametros, y menos de 0,5 GB en fp16 o int8; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM, incluidas GTX 1650, RTX 3060, RTX 4090, A100 o H100; tambien es viable en CPU para lotes pequenos.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en hardware integrado.
- Opciones de despliegue: transformers con PyTorch, Hugging Face Inference Endpoints, ONNX Runtime, o conversion a GGUF para llama.cpp en caso de necesitar inferencia en CPU.
- Latencia y throughput estimados: no disponibles; para un modelo de este tamano se espera un throughput alto en GPU (miles de titulares por segundo en lote), pero el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| deberta-v3-base-fin-sent | 86 M | no disponible (base: 512) | Clasificacion de polaridad financiera (3 clases) | MIT | Hugging Face, 0 descargas |
| microsoft/deberta-v3-base | 86 M | 512 | Modelo base general | MIT | Hugging Face, ampliamente usado |
| ProsusAI/finbert | 110 M | 512 | Clasificacion de sentimiento financiero (3 clases) | Apache 2.0 | Hugging Face, muy extendido |
| yiyanghkust/finbert-tone | 110 M | 512 | Clasificacion de tono financiero (3 clases) | Apache 2.0 | Hugging Face, ampliamente usado |

La comparacion con FinBERT es la mas directa por tarea y esquema de etiquetas, pero no se dispone de datos de rendimiento del modelo de NadiaMansour que permitan establecer una jerarquia objetiva frente a esas alternativas.

## Limitaciones y advertencias

- La model card es minima: no documenta el dataset de entrenamiento, el esquema de etiquetas exacto, el idioma de los datos ni el proceso de evaluacion.
- La unica metrica publicada es una perdida de evaluacion de 0,42, sin accuracy, F1 ni matriz de confusion, por lo que no es posible valorar su calidad real.
- Riesgo elevado de alucinacion de etiquetas en dominios distintos al financiero o en textos largos, al ser un clasificador especializado.
- No se documentan sesgos conocidos, pero al derivar de un checkpoint preentrenado en ingles y ajustarse sobre un corpus no descrito, es probable un sesgo linguistico y de dominio.
- Limitacion de contexto: al heredar DeBERTa-v3-base, no procesa mas de 512 tokens; los titulares suelen encajar, pero noticias completas requeriran truncamiento.
- Estado del repositorio: 0 descargas y 0 likes, sin evidencia de uso o validacion por parte de la comunidad.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene auditar el modelo antes de integrarlo en produccion.
- No apto para generacion de texto ni para tareas fuera de la clasificacion de polaridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NadiaMansour/deberta-v3-base-fin-sent
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Paper de DeBERTa-v3: https://arxiv.org/abs/2111.09543
- Referencia de la tarea de clasificacion de sentimiento financiero (FinBERT): https://huggingface.co/ProsusAI/finbert
