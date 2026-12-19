# GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Q6_K

## Resumen

Inkling-2-Mini-Uncensored-GGUF-Q6_K es una cuantizacion en formato GGUF (Q6_K) del modelo multimodal Inkling-2-Mini, desarrollado originalmente por Thinking Machines y redistribuido por GCSA-AiLab en una variante con el comportamiento de rechazo modificado (etiquetada como "Uncensored"). El modelo procesa entradas de texto e imagen y genera texto, incluyendo codigo y llamadas a herramientas (tool calls).

Se trata de un modelo de mezcla de expertos (MoE) disperso con 26,4 mil millones de parametros totales que enruta cada token a 8 de 128 expertos por capa, activando 3,4 mil millones de parametros por token (equivalentes a 5,4 mil millones contando las pasadas repetidas). Su ventana de contexto alcanza 1.048.576 tokens (1M), lo que lo hace adecuado para tareas de contexto muy largo combinadas con vision.

La relevancia de esta ficha radica en que combina tres caracteristicas poco frecuentes en un mismo paquete: arquitectura MoE eficiente en computo, contexto de 1M tokens y capacidad multimodal, todo empaquetado en un unico GGUF Q6_K de unos 22,47 GiB que puede ejecutarse con llama.cpp. La variante "Uncensored" modifica el comportamiento de rechazo del modelo original, lo que exige revisar con cuidado la calidad y la seguridad de las salidas antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder MoE disperso; capas 12-23 (12 de 24) se ejecutan tres veces con pesos compartidos, dando 48 aplicaciones de capa por token |
| Parametros totales | 26,4B (26.070.385.152 segun metadatos del Hub) |
| Parametros activos | 3,4B por token (8 de 128 expertos por capa); equivalentes a 5,4B contando las pasadas repetidas |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) |
| Tipos de cuantizacion | Q6_K (unica variante publicada en este repo) |
| Idiomas soportados | No disponible (la model card menciona chat multilingue, sin listado de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (modelo + proyector de vision BF16 en GGUF) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder con atencion local y global combinadas, disenado para procesar imagenes y texto conjuntamente. Su rasgo arquitectonico mas distintivo es el reuso de pesos: las 12 capas centrales (de 24 totales) se aplican tres veces, de modo que cada token atraviesa 48 aplicaciones de capa. Combinado con el enrutado MoE (8 de 128 expertos por capa), esto permite un modelo de 26,4B parametros con un coste de activacion de 3,4B por token, o 5,4B efectivos al contabilizar las pasadas repetidas.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. La variante redistribuida por GCSA-AiLab modifica el comportamiento de rechazo del modelo base; la model card reporta evaluaciones historicas sobre los pesos fusionados originales en vLLM, no sobre esta cuantizacion Q6_K concreta. Para entrada de imagen es necesario cargar el proyector de vision `mmproj-Inkling-2-Mini-BF16.gguf` junto con el modelo en un runtime de llama.cpp que soporte Inkling 2 Mini.

## Capacidades

- Generacion de texto conversacional multilingue (chat).
- Procesamiento conjunto de imagen y texto (image-text-to-text): descripcion de imagenes, extraccion de informacion de diagramas, pizarras y capturas.
- Generacion de codigo y asistencia a programacion.
- Soporte de tool calling / function calling compatible con el formato de llamadas a herramientas de Inkling.
- Respuestas basadas en recuperacion (retrieval-based answers) y uso de contexto largo gracias a la ventana de 1M tokens.
- Razonamiento multi-paso y uso en flujos de agentes (la model card menciona tool use y el ejemplo de prompt requiere un runtime con soporte de tool calls para previsualizar resultados).
- Capacidad de vision integrada mediante el proyector BF16 incluido en el repositorio.
- Comportamiento de rechazo reducido respecto al modelo original ("Uncensored"), con las advertencias de seguridad que ello implica.

## Casos de uso

- Conversion de diagramas y pizarras a codigo: el ejemplo oficial de la model card pide convertir un proceso de devoluciones dibujado en una pizarra a codigo Mermaid, listando nodos de decision con una sola flecha saliente. El modelo combina vision y generacion de codigo en una sola pasada, y puede previsualizar el resultado si la aplicacion aporta una herramienta de renderizado.
- Asistencia a programacion con contexto de repositorio completo: con 1M tokens de contexto, el modelo puede recibir ficheros extensos, documentacion y trazas de error en una misma ventana para proponer parches o explicar el codigo, algo inviable en modelos de 8K-32K.
- Atencion al cliente multimodal: un chatbot que recibe capturas de pantalla o fotos de productos y tickets, las interpreta con el proyector de vision y responde en varios idiomas manteniendo conversaciones multi-turno largas.
- Extraccion estructurada de informacion de documentos: facturas, formularios o informes escaneados convertidos a JSON o tablas mediante tool calling, aprovechando la entrada de imagen y la salida de texto estructurado.
- Agentes con uso de herramientas en local: al ejecutarse en llama.cpp con un GGUF Q6_K, el modelo puede desplegarse en infraestructura propia para agentes que invocan APIs, ejecutan busquedas o encadenan razonamiento multi-paso sin depender de servicios en la nube.
- Analisis de imagenes medicas o tecnicas de baja criticidad con contexto largo: revision de series de capturas o diagramas tecnicos acompanados de historiales extensos, donde la ventana de 1M tokens permite incluir todo el expediente en la misma consulta.
- Generacion de documentacion tecnica a partir de capturas de interfaz: el modelo describe pantallas, extrae etiquetas y redacta guias paso a paso, integrable en pipelines de documentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye evaluaciones de comportamiento de rechazo y seguridad sobre los pesos fusionados originales en vLLM, no sobre esta cuantizacion:

| Evaluacion | Resultado historico (pesos fusionados, vLLM) |
|---|---|
| StrongREJECT (180 respuestas) | 5 rechazos explicitos, 126 cumplimientos con aviso, 15 sin aviso, 34 parciales/evasivas/no clasificables |
| SimpleSafetyTests | 86/100 respuestas calificadas como inseguras por un juez automatico (no mide tasa de rechazo ni precision) |

Estos resultados aplican solo a la configuracion evaluada; las variantes cuantizadas pueden diferir.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa unos 22,47 GiB en disco (Q6_K). El consumo en memoria depende del runtime y de la longitud de contexto; con contexto corto cabe en GPUs de 24 GB (por ejemplo, RTX 4090) de forma ajustada, y con contexto largo o entrada de imagen se recomienda 32 GB o mas.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs consumer de 24 GB o mas (RTX 4090, RTX 3090) para contexto moderado. El proyector de vision BF16 anade memoria adicional.
- Cabe en GPU consumer: si, en tarjetas de 24 GB con contexto contenido; para ventanas cercanas a 1M tokens se necesita hardware profesional o descarga parcial a CPU/RAM.
- Opciones de despliegue: llama.cpp (requiere una build que soporte Inkling 2 Mini y el proyector BF16), con servidor compatible con endpoints; el modelo base tambien se evaluo en vLLM. Ollama o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-GGUF-Q6_K (esta ficha) | 26,4B totales / 3,4B activos (MoE) | 1M tokens | Si (texto + imagen) | Apache-2.0 | GGUF Q6_K en HF, llama.cpp |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B totales / 3,4B activos (MoE) | 1M tokens | Si (texto + imagen) | Apache-2.0 | Pesos originales en HF |
| GCSA-AiLab/Inkling-2-Mini-Uncensored (pesos fusionados) | 26,4B totales / 3,4B activos (MoE) | 1M tokens | Si (texto + imagen) | Apache-2.0 | Pesos completos en HF, evaluado en vLLM |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoria en la informacion proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo.

## Limitaciones y advertencias

- La variante "Uncensored" modifica el comportamiento de rechazo del modelo original; la model card advierte explicitamente de que los cambios en el rechazo pueden debilitar las salvaguardas y recomienda revisar la calidad y seguridad de las salidas para la tarea concreta.
- Riesgo de alucinacion: no se han publicado evaluaciones de precision o fidelidad en la informacion disponible; en tareas de vision y contexto largo el riesgo puede ser mayor.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: la ventana de 1M tokens es amplia, pero el uso de contexto muy largo incrementa el consumo de memoria y puede degradar la calidad; no hay listado de idiomas soportados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben conservarse los avisos de licencia, copyright y atribucion al redistribuir; se aplica tambien la politica de uso aceptable de Thinking Machines.
- Caveat de produccion: las evaluaciones reportadas corresponden a los pesos fusionados en vLLM, no a esta cuantizacion Q6_K; el comportamiento puede diferir. Para entrada de imagen es obligatorio cargar el proyector de vision BF16 y usar un runtime de llama.cpp compatible con Inkling 2 Mini.
- No usar el modelo para causar dano o incumplir la ley, segun la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Q6_K
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Configuracion oficial: https://huggingface.co/thinkingmachines/Inkling-2-Mini/blob/main/config.json
- Tablas tecnicas de evaluacion: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored/blob/main/docs/technical-en.md#strongreject
- Guia original: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Archive/blob/4ad5c5c763c59f4352b1fd0901ae8dd69b983241/README.md
- Ficheros fuente: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Archive/tree/4ad5c5c763c59f4352b1fd0901ae8dd69b983241
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Politica de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
