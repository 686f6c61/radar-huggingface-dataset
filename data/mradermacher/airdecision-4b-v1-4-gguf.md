# mradermacher/AirDecision-4B-v1.4-GGUF

## Resumen

AirDecision-4B-v1.4-GGUF es la version cuantizada en formato GGUF del modelo AirDecision-4B-v1.4, desarrollado por YellowPlus y cuantizado por mradermacher. Se trata de un modelo especializado en la generacion de decisiones tipadas (_typed decisions_), orientado a tareas de razonamiento estructurado y evaluacion en el benchmark JevBench. Con 4.205.751.296 parametros (~4,2 mil millones), esta disenado para ejecutarse en hardware de consumo gracias a las multiples cuantizaciones disponibles.

El modelo parte de una base etiquetada como qwen3.5 y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en pipelines de produccion. Su relevancia radica en ofrecer un modelo compacto y especializado en toma de decisiones estructuradas, con soporte conversacional y compatibilidad con endpoints, lo que lo hace adecuado para despliegues ligeros en entornos con recursos limitados.

Al tratarse de una cuantizacion estatica del modelo original, esta ficha documenta tanto las caracteristicas heredadas del modelo base como las particularidades de los ficheros GGUF proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base qwen3.5; detalles de capas no disponibles) |
| Parametros totales | 4.205.751.296 (~4,2 B) |
| Parametros activos | No aplica (no es MoE, segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion estatica); el modelo base esta en formato transformers |

## Arquitectura y entrenamiento

El modelo base AirDecision-4B-v1.4 emplea una arquitectura transformer derivada de la familia qwen3.5, con aproximadamente 4,2 mil millones de parametros. Los metadatos del repositorio indican que el modelo esta orientado a "typed decisions" y evaluado en el benchmark JevBench, lo que sugiere un entrenamiento enfocado en tareas de decision estructurada y razonamiento. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La cuantizacion GGUF ha sido realizada por mradermacher mediante cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf). El repositorio incluye ficheros mmproj (multi-modal supplement) en variantes Q8_0 y f16, lo que indica soporte para componentes multimodales complementarios, aunque no se detalla la naturaleza exacta de dicha modalidad. No hay cuantizaciones ponderadas/imatrix disponibles segun el autor.

## Capacidades

- Generacion de texto y razonamiento conversacional (tag "conversational").
- Generacion de decisiones tipadas (_typed decisions_), capacidad central del modelo.
- Evaluacion y razonamiento estructurado en el contexto del benchmark JevBench.
- Soporte de componentes multimodales complementarios mediante ficheros mmproj.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Capacidad multilingue limitada al ingles.
- No se documentan capacidades explicitas de tool calling, function calling, agentes o modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Clasificacion y toma de decisiones estructuradas: el modelo genera decisiones tipadas, por lo que puede emplearse para clasificar solicitudes, enrutar tickets o asignar categorias en flujos de negocio automatizados.
- Evaluacion automatizada en JevBench: util como modelo de referencia o componente en pipelines de evaluacion de razonamiento estructurado.
- Sistemas conversacionales ligeros en ingles: su tamano (~4,2 B) y las cuantizaciones Q4 permiten desplegar chatbots de atencion basica en GPUs de consumo.
- Prototipado rapido en local: las cuantizaciones Q2_K a Q4_K_M (2,1-2,8 GB) permiten experimentar en portatiles con GPU modesta o incluso CPU.
- Integracion en pipelines con endpoints: la compatibilidad con endpoints facilita su inclusion como servicio en arquitecturas de microservicios.
- Extraccion de decisiones en procesos de moderacion o filtrado: su enfoque en decisiones tipadas lo hace adecuado para clasificar contenido o aplicar reglas en flujos automatizados.
- Componente multimodal auxiliar: los ficheros mmproj permiten incorporar informacion multimodal en tareas de decision cuando el despliegue lo soporte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El modelo menciona su evaluacion en JevBench, pero no se proporcionan cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion:
  - Q2_K (2,1 GB): ~2,5-3 GB de VRAM.
  - Q4_K_M (2,8 GB): ~3,5-4 GB de VRAM.
  - Q6_K (3,6 GB): ~4,5-5 GB de VRAM.
  - Q8_0 (4,6 GB): ~5,5-6 GB de VRAM.
  - f16 (8,5 GB): ~9-10 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090) para cuantizaciones Q4-Q8. Para f16 se recomienda al menos 10-12 GB (RTX 3080 12GB, RTX 4080). En entornos de servidor, A100 o H100 son validas pero sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer modernas con 6 GB o mas usando Q4_K_M o inferior; las variantes Q2/Q3 caben en GPUs de 4 GB.
- Opciones de despliegue: llama.cpp, Ollama, y otros runtimes compatibles con GGUF (el modelo base es compatible con transformers). No se confirma soporte especifico de vLLM o TGI para la version GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| AirDecision-4B-v1.4-GGUF | ~4,2 B | No disponible | Apache 2.0 | GGUF | Especializado en decisiones tipadas, JevBench |
| Modelo base AirDecision-4B-v1.4 | ~4,2 B | No disponible | Apache 2.0 | Transformers | Version sin cuantizar del mismo modelo |
| Alternativas de ~4 B (Qwen, Llama, Phi) | ~3-4 B | Variable | Variable | GGUF/Transformers | No se dispone de datos comparativos especificos en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al estar entrenado principalmente en ingles, puede presentar sesgos propios del corpus anglosajon.
- Riesgo de alucinacion: como todo modelo generativo de ~4 B, existe riesgo de generar contenido incorrecto, especialmente fuera del dominio de decisiones estructuradas.
- Limitaciones de contexto e idioma: solo se declara soporte de ingles; la longitud de contexto no esta documentada, lo que limita su uso en tareas de contexto largo sin verificacion previa.
- Restricciones de licencia: licencia Apache 2.0, permisiva para uso comercial con atribucion y sin garantias.
- Caveats para produccion: las cuantizaciones Q2_K y Q3 pueden degradar la calidad; se recomienda Q4_K_M o superior para produccion. No hay cuantizaciones ponderadas/imatrix disponibles. El modelo es una cuantizacion estatica de terceros (mradermacher), no la version oficial del autor original. El repositorio es reciente (0 descargas, 0 likes), por lo que no hay validacion comunitaria extensa.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/mradermacher/AirDecision-4B-v1.4-GGUF
- Modelo base: https://huggingface.co/YellowPlus/AirDecision-4B-v1.4
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#AirDecision-4B-v1.4-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
