# kjarni-ai/distilbart-cnn-12-6

## Resumen

distilbart-cnn-12-6 es un modelo de resumen abstractivo en ingles empaquetado por kjarni-ai para su uso dentro de Kjarni, una libreria nativa que ejecuta modelos de lenguaje sin runtime de Python, servidor ni servicio en la nube. Se trata de una destilacion de BART (12 capas en el codificador, 6 en el decodificador) afinada sobre el corpus CNN/Daily Mail para generar resumenes de noticias de pocas frases, principalmente seleccionando y acortando oraciones del texto de entrada.

El modelo base es sshleifer/distilbart-cnn-12-6, un trabajo de destilacion ampliamente utilizado en la comunidad, y esta ficha corresponde al reempaquetado de kjarni-ai en formato safetensors con la libreria `kjarni`. Cuenta con 305.560.664 parametros, ocupa 1.2 GB en el repositorio y esta pensado como modelo por defecto de resumencion dentro de Kjarni.

Su relevancia actual es practica: ofrece resumen de noticias en ingles de forma local y sin dependencias pesadas, integrable desde linea de comandos, Python, Rust, C#, C++, Go y otros lenguajes, con licencia Apache 2.0 que permite uso comercial. No es un modelo de proposito general ni compite con LLMs modernos; es una herramienta acotada y eficiente para una tarea concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo BART (destilado, 12 capas encoder / 6 capas decoder) |
| Parametros totales | 305.560.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (BART base admite hasta 1024 tokens posicionales; no confirmado para esta ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria de inferencia | kjarni (version probada: 0.8.2) |
| Modelo base | sshleifer/distilbart-cnn-12-6 |
| Dataset de entrenamiento | cnn_dailymail |
| Tamano del repositorio | 1.2 GB |
| Pipeline | summarization |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura BART: un transformer encoder-decoder con atencion bidireccional en el codificador y autorregresiva en el decodificador, entrenado originalmente con un objetivo de denoising. La variante "12-6" indica 12 capas en el codificador y 6 en el decodificador, resultado de un proceso de destilacion del BART grande (12+12) supervisado por el modelo profesor. La destilacion reduce el tamano y el coste de inferencia manteniendo buena parte de la calidad en la tarea de resumen.

El afinamiento se realizo sobre el dataset CNN/Daily Mail, compuesto por articulos de noticias en ingles y sus resumenes de referencia. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si hubo fases de RLHF o DPO; para un modelo de resumen de esta generacion lo habitual es un ajuste supervisado puro, sin alineamiento por preferencias. La innovacion practica de este reempaquetado no esta en el algoritmo sino en el formato de distribucion: pesos safetensors y una libreria nativa multiplataforma que evita Python en produccion.

## Capacidades

- Resumen abstractivo de textos de noticias en ingles, generando resumenes de pocas frases.
- Tendencia a extractar y acortar oraciones del texto original en lugar de parafrasear de forma libre.
- Ejecucion local sin servidor ni servicios en la nube, mediante la libreria Kjarni.
- Interfaz desde linea de comandos (`kjarni summarize`) y desde bibliotecas en Python, Rust, C#, C++ y Go.
- Modelo por defecto de resumencion dentro de Kjarni.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, vision, audio ni otras capacidades multimodales.
- No es multilingue: solo ingles.

## Casos de uso

- Resumen de articulos de noticias en pipelines editoriales: el modelo toma un texto en ingles y devuelve un resumen de pocas frases, adecuado para generar entradillas o resumenes automaticos en un CMS.
- Procesamiento por lotes de boletines y comunicados: al ejecutarse localmente sin dependencias de Python, se puede integrar en un servicio Rust o Go que recorra una cola de documentos y produzca resumenes sin coste por token.
- Herramientas de escritorio y aplicaciones nativas: la disponibilidad de bindings en C#, C++ y Go permite incorporar resumen de noticias en aplicaciones de escritorio o moviles sin embeber un runtime de Python.
- Filtrado y triaje de correos o alertas informativas: resumir mensajes largos en ingles para que un operador decida rapidamente si requiere atencion.
- Generacion de resumenes para boletines internos: condensar articulos o informes de prensa en ingles antes de su distribucion.
- Prototipado rapido de funcionalidades de resumen: al ser el modelo por defecto de Kjarni y descargarse automaticamente en el primer uso, sirve para validar una idea de producto sin infraestructura adicional.
- Preprocesado para otros sistemas: producir resumenes compactos que alimenten buscadores, indices o clasificadores posteriores, reduciendo la longitud del texto de entrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 305 millones de parametros en precision completa (fp32) el modelo ronda 1.2 GB de pesos, y en fp16 aproximadamente 0.6 GB, a lo que hay que sumar memoria para activaciones.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, con margen amplio, incluidas GPUs de gama baja y portatiles.
- Opciones de despliegue: la via documentada es la libreria Kjarni (CLI, Python, Rust, C#, C++, Go). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kjarni-ai/distilbart-cnn-12-6 | 305.560.664 | no disponible | Resumen en ingles | Apache 2.0 | Hugging Face, via Kjarni |
| sshleifer/distilbart-cnn-12-6 (modelo base) | ~305 M (misma arquitectura) | no disponible | Resumen en ingles | Apache 2.0 | Hugging Face, via Transformers |
| facebook/bart-large-cnn | ~406 M | no disponible | Resumen en ingles | Apache 2.0 (segun modelo original) | Hugging Face, via Transformers |

La comparacion con alternativas de la misma categoria se limita a los datos disponibles; no se dispone de resultados de benchmarks comparativos para esta ficha.

## Limitaciones y advertencias

- Solo procesa texto en ingles; no es util para resumen en castellano ni otros idiomas.
- Tiende a extractar y acortar oraciones del original, por lo que puede producir resumenes poco fluidos o con repeticiones.
- El espacio antes del punto final es un artefacto heredado del entrenamiento en CNN/Daily Mail y aparece en las salidas; conviene normalizarlo en produccion.
- Riesgo de alucinacion y de omitir informacion relevante, especialmente en textos largos o fuera del dominio de noticias.
- Puede heredar sesgos presentes en el corpus CNN/Daily Mail, tanto tematicos como de estilo periodistico.
- No soporta tool calling, agentes ni razonamiento multi-paso; no debe usarse como sustituto de un LLM de proposito general.
- La longitud de contexto efectiva no esta documentada en la informacion disponible; textos muy largos pueden truncarse.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y del dataset de origen antes de un uso comercial a gran escala.
- La libreria Kjarni es la via de despliegue documentada; no hay garantias de compatibilidad con otros runtimes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kjarni-ai/distilbart-cnn-12-6
- Modelo base: https://huggingface.co/sshleifer/distilbart-cnn-12-6
- Sitio de Kjarni: https://kjarni.ai
- Paper de referencia (BART): https://arxiv.org/abs/2010.13002
