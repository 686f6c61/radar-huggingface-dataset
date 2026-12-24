# mradermacher/negotio-8B-REFUEL-5-GGUF

## Resumen

`mradermacher/negotio-8B-REFUEL-5-GGUF` es un repositorio de cuantizaciones GGUF estáticas del modelo base `LuckyLukke/negotio-8B-REFUEL-5`, publicado por mradermacher el 17 de enero de 2025. No es un modelo entrenado desde cero, sino una conversión del modelo original a formato GGUF para su ejecución con llama.cpp y sus derivados (Ollama, llama-cpp-python, LM Studio, etc.), lo que permite desplegarlo en hardware de consumo sin GPU de datacenter.

El modelo base cuenta con 8.030.261.312 parámetros (aproximadamente 8B) y está orientado a conversación en inglés, según las etiquetas del Hub (`conversational`, `en`). El repositorio ofrece doce variantes de cuantización que van desde Q2_K (3,3 GB) hasta f16 (16,2 GB), pasando por IQ4_XS, Q4_K_M, Q5_K_M y Q8_0, con un tamaño total del repositorio de 71,8 GB.

Es relevante ahora como opción práctica para ejecutar modelos conversacionales de ~8B en local: la familia GGUF de mradermacher es referencia habitual en el ecosistema open source por su amplia cobertura de niveles de compresión y su compatibilidad con endpoints de inferencia estándar. No se dispone de información pública en la ficha sobre arquitectura interna, datos de entrenamiento ni benchmarks del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 8.030.261.312 (~8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas del modelo base) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura del modelo base `LuckyLukke/negotio-8B-REFUEL-5`. Por el número de parámetros (8.030.261.312) y la nomenclatura habitual de modelos de 8B en el ecosistema, se trata de un transformer denso, pero no se confirma en la ficha. Tampoco se especifican número de capas, dimensión de atención, tipo de atención ni mecanismos de decodificación especulativa.

Respecto al entrenamiento, no se publican datos sobre volumen de tokens, composición del dataset ni si hubo fases de RLHF, DPO u otras técnicas de alineación. El repositorio de cuantización únicamente indica que se generaron cuantizaciones estáticas a partir del modelo base mediante el flujo de trabajo habitual de mradermacher (`quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf`), y señala que no había cuantizaciones ponderadas o imatrix disponibles en el momento de la publicación.

## Capacidades

- Generación de texto en inglés, orientada a conversación multi-turno según la etiqueta `conversational`.
- Compatibilidad con endpoints estándar (tag `endpoints_compatible`), lo que facilita su despliegue mediante servidores de inferencia compatibles con OpenAI API.
- Ejecución en formatos GGUF con distintos niveles de precisión, desde Q2_K hasta f16.
- No hay evidencia en la información disponible de soporte de tool calling, function calling, razonamiento multi-paso, visión, audio, modo thinking ni capacidades multilingües más allá del inglés.
- Las capacidades específicas del modelo base no están documentadas en la ficha.

## Casos de uso

- Ejecución local de un asistente conversacional: las cuantizaciones Q4_K_M (5,0 GB) y Q5_K_M (5,8 GB) permiten desplegar un modelo de 8B en portátiles y sobremesas con GPU de consumo, integrándolo en aplicaciones con llama.cpp u Ollama sin depender de API externas.
- Prototipado rápido de chatbots en inglés: la etiqueta `conversational` sugiere uso para diálogo, y el formato GGUF reduce los tiempos de puesta en marcha frente a un checkpoint completo con motor tipo vLLM.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece doce variantes que permiten medir el impacto de la compresión (por ejemplo, Q4_K_S frente a Q8_0) sobre perplejidad y calidad conversacional en el mismo modelo base.
- Servicios de inferencia autoalojados: el tag `endpoints_compatible` y el tamaño moderado permiten exponer el modelo en un servidor local compatible con la API de OpenAI, útil para entornos con requisitos de privacidad de datos.
- Aplicaciones integradas en escritorio: con Q4_K_S (4,8 GB), el modelo cabe en GPUs de 8 GB de VRAM y se puede incrustar en clientes de escritorio o herramientas internas sin infraestructura de servidor.
- Investigación sobre cuantización: el rango de cuantizaciones (Q2_K a f16) permite estudiar degradación de calidad y requisitos de memoria en un modelo de 8B como referencia docente o experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según el tamaño de cuantización y el overhead de contexto):
  - Q2_K: 3,3 GB de pesos, ~4 GB de VRAM en práctica.
  - Q3_K_S / Q3_K_M / Q3_K_L: 3,8 a 4,4 GB, ~4,5 a 5 GB.
  - IQ4_XS / Q4_K_S / Q4_K_M: 4,6 a 5,0 GB, ~5,5 a 6 GB.
  - Q5_K_S / Q5_K_M: 5,7 a 5,8 GB, ~6,5 GB.
  - Q6_K: 6,7 GB, ~7,5 GB.
  - Q8_0: 8,6 GB, ~9,5 GB.
  - f16: 16,2 GB, ~17 GB. Esta cifra es una estimación a partir del tamaño de los archivos, no un dato publicado.
- GPU recomendadas: para Q4_K_M, cualquier GPU con 8 GB de VRAM como RTX 3060 12 GB, RTX 3070, RTX 4060 Ti 16 GB o RTX 4070; para Q8_0 o f16, RTX 4090 (24 GB), A100 (40/80 GB) o H100 (80 GB).
- Cabe en GPU de consumo: sí, la mayoría de variantes hasta Q8_0 caben en GPUs de 8 a 12 GB; f16 requiere al menos 16 GB de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, llama-cpp-python, LM Studio y servidores compatibles con la API de OpenAI. No se indica soporte nativo para vLLM, TGI u otros motores que no consuman GGUF.
- Latencia y throughput estimados: no disponibles (no se han publicado mediciones).

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento, contexto ni licencia de este modelo, por lo que no se puede establecer una comparativa cuantitativa fiable. A continuación se recoge una comparación estructural con modelos de 8B de referencia en el ecosistema GGUF, sin cifras de rendimiento:

| Modelo | Parámetros | Contexto | Licencia | Formato GGUF |
|---|---|---|---|---|
| mradermacher/negotio-8B-REFUEL-5-GGUF | ~8,03B | no disponible | no disponible | Sí (12 variantes) |
| Llama 3 8B (Meta) | ~8,03B | 8K tokens | Llama 3 Community | Sí (comunidad) |
| Mistral 7B (Mistral AI) | ~7,24B | 32K tokens | Apache 2.0 | Sí (comunidad) |
| Qwen2.5 7B (Alibaba) | ~7,6B | 32K tokens | Apache 2.0 (7B) | Sí (comunidad) |

La comparativa solo puede ser estructural; para una evaluación de calidad sería necesario disponer de benchmarks publicados, que no aparecen en la ficha. En contexto y licencia, los modelos de referencia suelen ofrecer ventajas documentadas que este repositorio no aclara.

## Limitaciones y advertencias

- La licencia no está especificada en la información proporcionada; antes de un uso comercial es imprescindible consultar el modelo base `LuckyLukke/negotio-8B-REFUEL-5` para conocer las restricciones aplicables.
- Solo se declara inglés como idioma (`en`); se desconoce el comportamiento en castellano u otros idiomas.
- No hay benchmarks publicados, por lo que no se puede estimar la calidad del modelo ni su tasa de alucinación.
- No se dispone de información sobre la longitud de contexto, lo que impide planificar casos de uso que dependan de ventanas largas.
- No se indica si el modelo ha recibido alineación (RLHF, DPO) ni sobre qué datos, por lo que existe riesgo de respuestas no alineadas o sesgos no documentados.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) degradan la calidad; la propia ficha marca Q3_K_M como "lower quality" y recomienda Q4_K_S y Q4_K_M para uso rápido.
- No había cuantizaciones imatrix/ponderadas disponibles en el momento de la publicación; su ausencia puede afectar al equilibrio calidad/tamaño en comparación con esas variantes.
- El tamaño del repositorio (71,8 GB) implica descargar únicamente la variante necesaria en lugar del repositorio completo.
- El modelo no está documentado en cuanto a soporte de tool calling ni agentes; su integración en pipelines con esas funciones requeriría validación empírica.

## Enlaces

- Repositorio de cuantizaciones: https://huggingface.co/mradermacher/negotio-8B-REFUEL-5-GGUF
- Modelo base: https://huggingface.co/LuckyLukke/negotio-8B-REFUEL-5
- Página de descarga con vista general: https://hf.tst.eu/model#negotio-8B-REFUEL-5-GGUF
- Preguntas frecuentes y solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Referencia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (ikawrakow, imagen): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa de mradermacher (nethype GmbH): https://www.nethype.de/
