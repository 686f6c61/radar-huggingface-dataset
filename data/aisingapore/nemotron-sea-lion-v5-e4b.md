# aisingapore/Nemotron-SEA-LION-v5-E4B

## Resumen

Nemotron-SEA-LION-v5-E4B es un modelo de lenguaje pequeno desarrollado por AI Singapore (AI Products Pillar) y financiado por el National Research Foundation de Singapur. Se trata de un ajuste posterior (post-training) del modelo nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16, que a su vez deriva de google/gemma-4-E4B-it. El objetivo es adaptar un modelo compacto de proposito general al ecosistema linguistico del sudeste asiatico, cubriendo birmano, chino, ingles, indonesio, filipino, malayo, tamil, tailandes y vietnamita.

El modelo combina 8.000 millones de parametros totales con 4.000 millones efectivos, lo que lo situa en la categoria de modelos pequenos con coste de inferencia reducido. Mantiene la ventana de contexto de 64K tokens heredada del modelo base, junto con su tokenizador, plantilla de chat y valores de muestreo por defecto. La unica modificacion estructural declarada es que el modo de razonamiento (thinking) queda activado por defecto.

Su relevancia actual reside en dos factores: por un lado, la licencia MIT permite uso comercial sin restricciones practicas; por otro, el ajuste especifico sobre datos de instruccion del sudeste asiatico (dataset aisingapore/SEA-Instruct-2602) cubre idiomas habitualmente infrarrepresentados en los modelos occidentales. El modelo se distribuye tambien en variantes FP8, INT4, GGUF y un decoder especulativo para acelerar la generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de gemma4 (modelo base: nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16, a su vez sobre google/gemma-4-E4B-it) |
| Parametros totales | 7.996.156.490 (~8B) |
| Parametros activos | 4B efectivos (segun model card; el modelo se describe como "8B parametros, 4B efectivos") |
| Longitud de contexto | 64K tokens |
| Tipos de cuantizacion | BF16 (original), FP8, INT4, GGUF (llama.cpp) |
| Idiomas soportados | Birmano, chino, ingles, indonesio, filipino, malayo, tamil, tailandes, vietnamita |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers); GGUF en variante separada |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Nemotron-3.5-Bolt-E4B, un transformer derivado de la familia Gemma 4 con 8B parametros totales y 4B efectivos. AI Singapore no modifica la arquitectura, el tokenizador, la plantilla de chat ni los valores de muestreo; el trabajo se concentra en el post-entrenamiento sobre el dataset aisingapore/SEA-Instruct-2602, orientado a instrucciones en ingles y lenguas del sudeste asiatico. No se especifica en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion detallada del dataset.

Entre las capacidades tecnicas heredadas del modelo base destacan el razonamiento activado por defecto con un presupuesto de pensamiento configurable en tiempo de ejecucion, un modo de respuesta directa sin razonamiento, un modo conversacional para respuestas breves de estilo hablado con menos formato, y mejoras en uso de herramientas multi-turno, seguimiento de instrucciones y anclaje de la entrada (input grounding). El modelo esta optimizado para bajo consumo de memoria y bajo time-to-first-token, lo que lo hace adecuado para asistentes de voz y de dispositivo. Se ofrece ademas un modelo draft (SpecDecoder) para decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en nueve idiomas, con especial enfasis en lenguas del sudeste asiatico.
- Razonamiento con modo thinking activado por defecto, desactivable mediante `enable_thinking=False`, y presupuesto de pensamiento configurable en tiempo de ejecucion.
- Modo de respuesta directa sin cadena de razonamiento para latencia reducida.
- Modo conversacional (`conversational_mode`) para respuestas concisas de estilo hablado con menos formato.
- Tool calling y function calling, con soporte de eleccion automatica de herramienta en vLLM (`--enable-auto-tool-choice`, parser `gemma4`).
- Uso de herramientas multi-turno y razonamiento en varios pasos, orientado a agentes.
- Procesamiento de entrada multimodal imagen-texto segun los tags del repositorio (`image-text-to-text`, carga mediante `AutoModelForMultimodalLM`), aunque la model card describe la entrada como texto.
- Seguimiento de instrucciones y anclaje de la entrada mejorados respecto al modelo base.
- Capacidad de ejecucion en entornos de baja memoria, pensada para asistentes locales.

## Casos de uso

- Atencion al cliente en lenguas del sudeste asiatico: el modelo puede mantener conversaciones multi-turno en indonesio, malayo, tailandes o vietnamita con hasta 64K tokens de contexto, lo que permite incluir historial extenso y documentacion de producto en el mismo prompt.
- Asistentes de voz y de dispositivo: el bajo time-to-first-token y el bajo consumo de memoria declarados lo hacen adecuado para interfaces embebidas; el modo conversacional reduce el formato y produce respuestas mas naturales para sintesis de voz.
- Agentes con tool calling: integrable en vLLM con parser `gemma4` para encadenar llamadas a funciones (clima, reservas, consultas a bases de datos) en flujos multi-paso.
- Procesamiento de documentacion transfronteriza: el ejemplo de la model card (exportacion de durian congelado de Medan a Singapur) ilustra su uso para explicar requisitos documentales y riesgos logisticos en indonesio, con salida estructurada en puntos.
- Generacion de codigo y soporte tecnico: aunque no es su foco principal, hereda capacidades de codigo del modelo base y puede usarse en pipelines de CI/CD para revisiones o generacion de fragmentos, con la ventaja de la licencia MIT.
- Despliegue en hardware de gama media: las variantes INT4 y GGUF permiten ejecucion en GPU de consumo y en CPU, habilitando prototipos y demos locales sin infraestructura dedicada.
- Traduccion y localizacion: cobertura de nueve idiomas con enfasis en el sudeste asiatico para tareas de traduccion asistida y adaptacion de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 20-24 GB para contextos moderados.
- VRAM estimada en FP8: alrededor de 8-9 GB para pesos.
- VRAM estimada en INT4: alrededor de 4-5 GB para pesos, con margen adicional para cache KV en contextos largos.
- GPU recomendadas: A100 o H100 para produccion con contexto completo de 64K; RTX 4090 (24 GB) para BF16 en contextos moderados; RTX 3090/4080 o inferiores para FP8/INT4.
- Cabe en GPU de consumo: si, en cualquiera con 8 GB o mas usando INT4 o GGUF, y en 24 GB con BF16.
- Opciones de despliegue: transformers (`AutoModelForMultimodalLM`), vLLM (con `--reasoning-parser gemma4`, `--tool-call-parser gemma4`, `--language-model-only`), SGLang y llama.cpp mediante la variante GGUF; Ollama y TGI no se mencionan explicitamente en la informacion disponible.
- Latencia y throughput: no disponibles. La model card indica bajo time-to-first-token y bajo consumo de memoria como objetivos de diseno, y ofrece un modelo SpecDecoder para acelerar la generacion mediante decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas foco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-SEA-LION-v5-E4B | 8B totales / 4B efectivos | 64K | Sudeste asiatico + ingles + chino | MIT | Hugging Face (BF16, FP8, INT4, GGUF) |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 | 8B totales / 4B efectivos | 64K | Ingles principalmente | no disponible en la informacion | Hugging Face |
| google/gemma-4-E4B-it | 8B totales / 4B efectivos | no disponible en la informacion | Multilingue general | no disponible en la informacion | Hugging Face |

Los tres modelos comparten la misma base arquitectonica; la diferencia principal de la variante SEA-LION es el ajuste sobre lenguas del sudeste asiatico y la licencia MIT. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgo en la informacion disponible; como modelo ajustado sobre datos de instruccion, puede reflejar sesgos presentes en el dataset SEA-Instruct-2602 y en el modelo base.
- Riesgo de alucinacion inherente a los modelos de 8B parametros, especialmente en tareas de conocimiento factual y en idiomas de bajos recursos como el birmano o el tamil.
- El modo thinking activado por defecto incrementa la latencia y el consumo de tokens si no se desactiva explicitamente; en produccion conviene evaluar `enable_thinking=False` para tareas simples.
- Aunque los tags del repositorio incluyen `image-text-to-text`, la model card describe entrada de texto; la capacidad multimodal real no esta confirmada en la informacion disponible.
- La cobertura linguistica se limita a los nueve idiomas declarados; el rendimiento fuera de ese conjunto no esta documentado.
- La licencia MIT permite uso comercial sin restricciones adicionales, pero se recomienda verificar las condiciones del modelo base NVIDIA y de Gemma 4 en la cadena de derivacion.
- El modelo tiene solo 480 descargas y 1 like en el momento de la consulta, lo que indica una validacion comunitaria todavia limitada.
- No se dispone de datos de throughput ni de latencia medidos, por lo que las estimaciones de hardware son orientativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aisingapore/Nemotron-SEA-LION-v5-E4B
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Modelo original Gemma 4: https://huggingface.co/google/gemma-4-E4B-it
- Variante FP8: https://huggingface.co/aisingapore/Nemotron-SEA-LION-v5-E4B-FP8
- Variante INT4: https://huggingface.co/aisingapore/Nemotron-SEA-LION-v5-E4B-INT4
- Variante GGUF: https://huggingface.co/aisingapore/Nemotron-SEA-LION-v5-E4B-GGUF
- Modelo draft para decodificacion especulativa: https://huggingface.co/aisingapore/Nemotron-SEA-LION-v5-E4B-SpecDecoder
- Coleccion SEA-LION v5: https://huggingface.co/collections/aisingapore/sea-lion-v5
- Dataset de instruccion: https://huggingface.co/datasets/aisingapore/SEA-Instruct-2602
- Sitio del proyecto SEA-LION: https://sea-lion.ai
- Licencia MIT: https://mit-license.org/
