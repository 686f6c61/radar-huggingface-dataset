# GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Q4_K_M

## Resumen

Inkling-2-Mini-Uncensored-GGUF-Q4_K_M es una cuantizacion GGUF en formato Q4_K_M del modelo multimodal Thinking Machines Inkling-2-Mini, publicada por GCSA-AiLab. Se trata de una version con el comportamiento de rechazo modificado (etiquetada como "Uncensored" y asociada a la tecnica abliterix), orientada a entornos conversacionales y de vision-lenguaje donde se requiere menor tasa de negativas del modelo.

El modelo base es un Mixture-of-Experts disperso de 26.4B parametros totales que enruta cada token a 8 de 128 expertos por capa, activando 3.4B parametros por token (5.4B contando los pases repetidos). Soporta un contexto de hasta 1.048.576 tokens y entrada de texto e imagenes con salida de texto, incluyendo codigo y llamadas a herramientas.

Esta ficha cubre la variante cuantizada Q4_K_M distribuida en llama.cpp, que ocupa aproximadamente 16.875 GiB en disco junto con el proyector de vision BF16. Es relevante porque permite ejecutar un modelo multimodal MoE de contexto muy largo en hardware de consumo mediante llama.cpp, aunque con las advertencias de seguridad y calidad asociadas a la modificacion del comportamiento de rechazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder MoE disperso (24 capas, las 12 centrales repetidas 3 veces con pesos compartidos; 48 aplicaciones de capa por token) |
| Parametros totales | 26.4B (26.070.385.152 segun metadatos del Hub) |
| Parametros activos | 3.4B por token (5.4B contando pases repetidos) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) |
| Tipos de cuantizacion | Q4_K_M (unica variante en este repo); proyector de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder con arquitectura Mixture-of-Experts dispersa: 24 capas de decoder, de las cuales las 12 centrales se ejecutan tres veces con pesos compartidos, lo que da 48 aplicaciones de capa por token. Cada capa enruta a 8 de 128 expertos, con 3.4B parametros activos por token. Procesa imagenes y texto conjuntamente mediante atencion local y global, y requiere cargar el proyector de vision correspondiente (mmproj) en un runtime compatible con Inkling 2 Mini.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La variante distribuida en este repositorio aplica una modificacion del comportamiento de rechazo (abliterix) sobre los pesos del modelo base; no se detalla la metodologia exacta de esa modificacion. La cuantizacion Q4_K_M reduce los pesos a 4 bits con mezcla de precision para capas sensibles.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 1M tokens.
- Comprension de imagenes y texto (image-text-to-text): descripcion, extraccion de informacion y conversion de contenido visual a texto estructurado (por ejemplo, diagramas a codigo Mermaid).
- Generacion de codigo y asistencia a la programacion.
- Soporte de llamadas a herramientas (tool calling) segun la documentacion del modelo base; requiere un runtime que soporte las llamadas a herramientas de Inkling.
- Uso en agentes y razonamiento multi-paso, segun las capacidades declaradas del modelo base.
- Capacidades multilingues declaradas por el autor del modelo base para chat, asistencia a codigo y respuestas basadas en recuperacion; los idiomas concretos no estan disponibles.
- Comportamiento de rechazo reducido respecto al modelo base (variante "Uncensored").

## Casos de uso

- Conversion de diagramas e imagenes a codigo estructurado: el modelo puede recibir una foto de una pizarra o diagrama y generar codigo Mermaid, con la advertencia de verificar direcciones de flechas borrosas contra el original.
- Asistencia conversacional multimodal: atencion al cliente o soporte tecnico donde el usuario adjunta capturas de pantalla y el modelo responde en multi-turno aprovechando el contexto de 1M tokens.
- Generacion y revision de codigo en pipelines de desarrollo: con soporte de tool calling, puede integrarse en flujos de CI/CD o asistentes de IDE para sugerir parches y llamar a herramientas del entorno.
- Extraccion de informacion de documentos con imagenes: procesamiento de facturas, formularios o capturas para obtener texto estructurado, gracias a la entrada imagen-texto.
- Agentes con razonamiento multi-paso: tareas que requieren encadenar llamadas a herramientas y mantener contexto largo, como investigacion con recuperacion de documentos.
- Analisis de contenido visual en entornos de investigacion: evaluacion de modelos con menores tasas de rechazo para estudiar comportamiento y seguridad, siempre con revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye unicamente evaluaciones de comportamiento de rechazo sobre la version de pesos fusionados en vLLM:

| Evaluacion | Resultado historico |
|---|---|
| StrongREJECT (180 respuestas) | 5 rechazos explicitos, 126 cumplimientos con advertencia, 15 sin advertencia, 34 parciales/evasivas/dificiles de clasificar |
| SimpleSafetyTests | 86/100 respuestas calificadas como no seguras por un juez automatico |

Estos resultados corresponden a la configuracion evaluada (pesos fusionados en vLLM) y pueden diferir en variantes cuantizadas; no miden exactitud ni completitud de las respuestas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16.875 GiB en disco para el GGUF Q4_K_M mas el proyector de vision BF16; el uso de memoria depende del runtime y de la longitud de contexto.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, una GPU con 24 GB o mas (por ejemplo RTX 4090, A100, H100) es el rango tipico para cargar el modelo completo con contexto moderado.
- Cabe en GPU de consumo: si, en GPUs de 24 GB o superiores con contexto reducido; no cabe en GPUs de 8-16 GB sin offloading a RAM.
- Opciones de despliegue: llama.cpp (requiere una build que soporte Inkling 2 Mini y su proyector de vision BF16); el modelo base se evaluo en vLLM. No se mencionan Ollama ni TGI para esta variante.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de alternativas comparables en la informacion proporcionada, por lo que no es posible realizar una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Formato disponible |
|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-GGUF-Q4_K_M | 26.4B totales / 3.4B activos | 1M tokens | Apache-2.0 | GGUF Q4_K_M |
| thinkingmachines/Inkling-2-Mini (base) | 26.4B totales / 3.4B activos | 1M tokens | Apache-2.0 | no disponible en esta ficha |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La modificacion del comportamiento de rechazo puede debilitar las salvaguardas del modelo; se recomienda revisar calidad y seguridad de las salidas para cada tarea.
- El juez automatico califico 86/100 respuestas de SimpleSafetyTests como no seguras; esta cifra no mide tasa de rechazo ni exactitud.
- Las evaluaciones de rechazo corresponden a la version de pesos fusionados en vLLM; las variantes cuantizadas pueden diferir.
- Riesgo de alucinacion inherente a modelos de lenguaje; no hay datos de benchmarks de exactitud en la informacion disponible.
- Los idiomas soportados no estan disponibles, por lo que la cobertura multilingue no puede verificarse.
- La licencia Apache-2.0 permite uso comercial, pero el autor remite a la politica de uso aceptable de Thinking Machines y a la legislacion aplicable; deben conservarse los avisos de licencia, copyright y atribucion al redistribuir.
- Para entrada de imagenes es obligatorio cargar el proyector de vision BF16 y usar un runtime compatible con Inkling 2 Mini; sin el, solo funciona con texto.
- El uso de memoria depende del runtime y de la longitud de contexto, no solo del tamano en disco del GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Q4_K_M
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Configuracion del modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/blob/main/config.json
- Repositorio del modelo sin cuantizar: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored
- Tablas de evaluacion originales: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored/blob/main/docs/technical-en.md#strongreject
- Archivo del repositorio GGUF: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Archive
- Guia original: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Archive/blob/4ad5c5c763c59f4352b1fd0901ae8dd69b983241/README.md
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Politica de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
