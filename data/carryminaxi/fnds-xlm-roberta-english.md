# carryminaxi/fnds-xlm-roberta-english

## Resumen

FNDS XLM-RoBERTa English es un clasificador de texto experimental derivado de FacebookAI/xlm-roberta-base, publicado por el usuario carryminaxi. Resuelve dos tareas de clasificacion simultaneas sobre articulos en ingles: deteccion de noticias falsas (Real/Fake) y deteccion de sesgo mediatico (Neutral/Biased). Forma parte del proyecto VERITAS, una aplicacion de deteccion de desinformacion desarrollada como proyecto de equipo estudiantil.

El modelo cuenta con 278 millones de parametros y una ventana de contexto de 256 tokens, segun el codigo de ejemplo de la model card. Su relevancia es limitada: el propio autor advierte explicitamente que el modelo marca erroneamente la mayoria de noticias reales actuales como falsas y que se publica unicamente para documentar el proyecto, no para tomar decisiones reales. La arquitectura es un transformer encoder XLM-RoBERTa con dos cabezas de clasificacion personalizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con dos cabezas lineales de clasificacion |
| Parametros totales | 278.046.724 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (segun el ejemplo de inferencia de la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | FacebookAI/xlm-roberta-base |
| Pipeline | text-classification |
| Tamano del repositorio | 1.1 GB |

## Arquitectura y entrenamiento

El modelo se construye sobre el encoder XLM-RoBERTa base de Facebook AI, un transformer de tipo encoder preentrenado de forma multilingue. Sobre la representacion pooled del encoder se anaden dos cabezas lineales independientes: `fake_classifier` (2 clases: Real=0, Fake=1) y `bias_classifier` (2 clases: Neutral=0, Biased=1). Ambas cabezas operan sobre el `pooler_output` del encoder.

El entrenamiento se realizo sobre el dataset FakeNewsDataset con entradas truncadas a 256 tokens. El autor indica que las etiquetas provienen del sitio web de origen de las noticias, lo que probablemente llevo al modelo a aprender a reconocer fuentes y estilos de escritura en lugar de afirmaciones falsas. No se documentan tecnicas de RLHF, DPO ni datos adicionales de entrenamiento. El codigo de entrenamiento esta disponible en el repositorio del proyecto.

## Capacidades

- Clasificacion binaria de noticias como Real o Fake.
- Clasificacion binaria de sesgo mediatico como Neutral o Biased.
- Procesamiento de texto en ingles con entradas de hasta 256 tokens.
- Inferencia mediante transformers con una clase personalizada (`FakeBiasModel`).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues efectivas (solo ingles).
- No dispone de modo de razonamiento (thinking), vision ni audio.

## Casos de uso

- Documentacion academica de proyectos de deteccion de desinformacion: el modelo sirve como referencia reproducible del pipeline de entrenamiento del proyecto VERITAS, con codigo y dataset publicos.
- Prototipado de interfaces de clasificacion dual: permite experimentar con arquitecturas de dos cabezas sobre un encoder preentrenado para tareas de clasificacion multiple.
- Evaluacion de sesgos en datasets etiquetados por fuente: util para estudiar como los modelos aprenden atajos basados en el dominio de origen en lugar de contenido semantico.
- Base para reentrenamiento: su estructura de dos cabezas personalizadas puede servir como punto de partida para afinar sobre datasets propios con etiquetas mas fiables.
- Investigacion sobre generalizacion temporal: las pruebas del autor con articulos de 2026 muestran el fallo de generalizacion, lo que lo convierte en un caso de estudio sobre deriva de distribucion.
- Demostracion educativa de limitaciones de clasificadores de noticias falsas: el propio autor lo publica como ejemplo de por que no debe usarse para decisiones reales.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (muestras pequenas, primeros 256 tokens de cada texto):

| Prueba | Correctos |
|---|---|
| Fuente del dataset de entrenamiento, real | 29 de 30 |
| Fuente del dataset de entrenamiento, fake | 30 de 30 |
| Articulos no vistos de 2026, 200 palabras (todos reales) | 10 de 24 |
| Titulares no vistos de 2026 (todos reales) | 1 de 40 |

El autor advierte que las dos primeras filas probablemente incluyen datos de entrenamiento, por lo que no reflejan rendimiento real. El rendimiento sobre datos no vistos de 2026 es muy bajo: 10 de 24 articulos reales clasificados correctamente y solo 1 de 40 titulares reales.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB para los pesos mas overhead de activaciones.
- En fp16: aproximadamente 560 MB de pesos.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en cualquier RTX o GTX moderna, e incluso en CPU.
- Opciones de despliegue: transformers con la clase personalizada `FakeBiasModel`; el tag `text-embeddings-inference` y `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints, aunque el autor advierte que `pipeline` y `AutoModelForSequenceClassification` descartan las cabezas entrenadas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FNDS XLM-RoBERTa English | 278 M | 256 tokens | Clasificacion fake/bias | no disponible | Hugging Face |
| FacebookAI/xlm-roberta-base | 278 M | 512 tokens | Encoder base multilingue | MIT | Hugging Face |
| Modelos de deteccion de fake news especializados | no disponible | no disponible | Clasificacion binaria | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento frente a alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte explicitamente que el modelo marca erroneamente la mayoria de noticias reales actuales como falsas.
- No generaliza a noticias actuales: las etiquetas de entrenamiento provenian del sitio de origen, por lo que aprendio a reconocer fuentes y estilos en lugar de afirmaciones falsas.
- Las dos salidas (fake y bias) casi siempre coinciden, por lo que la puntuacion de sesgo aporta poca informacion.
- Clasifica casi cualquier texto corto como falso (1 de 40 titulares reales correctos).
- `AutoModelForSequenceClassification` y `pipeline` descartan ambas cabezas entrenadas y devuelven aproximadamente 50% para todo; es obligatorio usar la clase personalizada.
- La licencia no esta disponible, lo que impide confirmar si se permite uso comercial.
- Solo soporta ingles y entradas de hasta 256 tokens.
- No debe usarse para decisiones reales segun el propio autor.
- Riesgo de alucinacion no aplica directamente por ser un clasificador, pero el riesgo de falsos positivos en clasificacion es muy alto.

## Enlaces

- Hugging Face: https://huggingface.co/carryminaxi/fnds-xlm-roberta-english
- Repositorio del proyecto VERITAS: https://github.com/Manan005/FNDS_DE
- Codigo de entrenamiento: https://github.com/Manan005/FNDS_DE/tree/main/training
- Dataset FakeNewsDataset: https://github.com/AndyTheFactory/FakeNewsDataset
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
