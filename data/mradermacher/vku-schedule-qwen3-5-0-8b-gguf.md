# mradermacher/vku-schedule-qwen3.5-0.8b-GGUF

## Resumen

vku-schedule-qwen3.5-0.8b-GGUF es un conjunto de cuantizaciones en formato GGUF del modelo base conanWinner/vku-schedule-qwen3.5-0.8b, un modelo derivado de la familia Qwen3.5 con 752 millones de parametros totales. Lo publica el cuantizador mradermacher, conocido en Hugging Face por generar versiones GGUF listas para usar con llama.cpp y herramientas compatibles. El modelo esta especializado en tareas de planificacion de horarios (scheduling) y en la generacion de salida estructurada en JSON, orientado a un dominio concreto y a un idioma principal, el vietnamita.

La relevancia de esta ficha radica en que se trata de un modelo pequeno (menos de 1.000 millones de parametros) pero afinado para una tarea muy especifica: producir horarios y estructuras JSON validas en lugar de texto libre. Ello lo hace apto para despliegues en hardware modesto, incluso en CPU, con un coste de inferencia bajo. El repositorio incluye cuantizaciones que van desde Q2_K (0,5 GB) hasta f16 (1,6 GB), ademas de un complemento multimodal (mmproj).

La licencia es Apache 2.0 y el modelo base declara soporte unicamente para vietnamita. No se dispone de informacion sobre la longitud de contexto, el proceso de entrenamiento ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Qwen3.5, segun nombre; detalles no publicados) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj-f16 y mmproj-Q8_0 (multimodal) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. Por el nombre (qwen3.5) se infiere que deriva de la familia Qwen3.5, pero el repositorio no publica el numero de capas, dimensiones ocultas, mecanismo de atencion ni si emplea attention lineal u otras innovaciones. Tampoco se documentan los datos de entrenamiento, el numero de tokens utilizados ni si hubo fases de RLHF o DPO.

La aportacion de este repositorio es exclusivamente la cuantizacion estatica del modelo base mediante el pipeline de mradermacher (convert_type hf, quantize_version 2). Se ofrecen cuantizaciones K-quant e IQ (IQ4_XS) y un complemento multimodal mmproj, lo que sugiere que el modelo base podria tener capacidades de vision, aunque no se confirma en la informacion disponible. No se han publicado cuantizaciones ponderadas o con imatrix por parte de este autor.

## Capacidades

- Generacion de texto conversacional (tag conversational en el repositorio).
- Salida estructurada en JSON (tags json y structured-output), orientada a la produccion de horarios y planificaciones.
- Tarea especializada de scheduling: generacion y organizacion de horarios.
- Capacidad multimodal potencial: el repositorio incluye ficheros mmproj (f16 y Q8_0), lo que indica soporte de entrada de imagenes en el modelo base, aunque no se detalla su alcance.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte linguistico limitado al vietnamita.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la informacion disponible.
- No se documenta modo thinking ni otras capacidades especiales.

## Casos de uso

- Generacion automatica de horarios academicos: el modelo puede producir estructuras JSON con asignaturas, aulas y franjas horarias, lo que encaja con su etiqueta structured-output y su dominio de scheduling.
- Planificacion de turnos de personal: integrado en un backend que valide el JSON devuelto, sirve para proponer cuadrantes de empleados en pequenas empresas con recursos de computo minimos.
- Automatizacion de agendas en aplicaciones vietnamitas: al estar entrenado para vietnamita, puede gestionar peticiones de planificacion en ese idioma en asistentes o chatbots locales.
- Prototipado rapido en CPU: con cuantizaciones de 0,5 a 0,9 GB, permite desplegar un servicio de generacion de horarios en un portatil o servidor sin GPU, ideal para pruebas de concepto.
- Extraccion y validacion de datos estructurados: su orientacion a JSON lo hace util para transformar texto libre en objetos de planificacion que alimenten bases de datos o calendarios (por ejemplo, formato iCalendar).
- Educacion y demostraciones: por su tamano reducido, sirve como ejemplo didactico de fine-tuning de un modelo pequeno para una tarea concreta y de su cuantizacion para despliegue.
- Integracion en pipelines de agentes ligeros: como componente de generacion de JSON dentro de un flujo mayor, siempre que el idioma de trabajo sea el vietnamita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-0,9 GB con cuantizaciones Q2_K a Q8_0; alrededor de 1,6 GB con f16. El complemento mmproj anade 0,2-0,3 GB si se usa la parte multimodal.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM es suficiente (por ejemplo, GTX 1650, RTX 3050, RTX 4060). En GPU de datacenter (A100, H100) el modelo queda sobredimensionado en recursos.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta grafica moderna, e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con APIs de tipo OpenAI. Para el modelo base en safetensors, transformers.
- Latencia y throughput estimados: no disponibles. Por el tamano (752 M de parametros), se espera una latencia baja en GPU y aceptable en CPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| vku-schedule-qwen3.5-0.8b-GGUF | 752 M | no disponible | vi | Apache 2.0 | GGUF |
| Qwen2.5-0.5B-Instruct | 494 M | 32.768 tokens (segun documentacion publica de Qwen) | multilingue | Apache 2.0 | safetensors, GGUF |
| Qwen2.5-1.5B-Instruct | 1.540 M | 32.768 tokens (segun documentacion publica de Qwen) | multilingue | Apache 2.0 | safetensors, GGUF |
| SmolLM2-1.7B-Instruct | 1.700 M | 8.192 tokens (segun documentacion publica) | ingles principalmente | Apache 2.0 | safetensors, GGUF |

La comparacion con modelos de la familia Qwen y SmolLM se basa en datos publicos de sus model cards; el modelo de esta ficha no publica su contexto ni benchmarks, por lo que la comparacion de rendimiento no es posible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un fine-tuning sobre Qwen3.5, puede heredar sesgos del modelo base, no evaluados en la informacion disponible.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; en tareas de scheduling, la salida JSON puede contener conflictos de horario o datos inventados si no se valida con reglas externas.
- Limitacion de idioma: solo declara vietnamita; su uso en castellano u otros idiomas no esta garantizado y probablemente degrade la calidad.
- Contexto: no se publica la longitud de contexto, lo que impide planificar el tamano de las peticiones con seguridad.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales, no documentadas aqui.
- Produccion: es un modelo especializado y pequeno; no debe usarse como asistente general. Requiere validacion estricta de la salida JSON y control de errores.
- Las cuantizaciones Q2_K y Q3_K_S sacrifican calidad; para produccion se recomienda Q4_K_M o superior.
- No se han publicado cuantizaciones ponderadas o con imatrix; si la calidad de las estaticas no basta, habria que solicitarlas al autor.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/vku-schedule-qwen3.5-0.8b-GGUF
- Modelo base: https://huggingface.co/conanWinner/vku-schedule-qwen3.5-0.8b
- Pagina de descargas del autor: https://hf.tst.eu/model#vku-schedule-qwen3.5-0.8b-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
