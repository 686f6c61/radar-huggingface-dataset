# mradermacher/ting-9b-GGUF

## Resumen

Ting-9b es un modelo de lenguaje de 9.094.607.872 parámetros (aproximadamente 9,1 mil millones) desarrollado por birgermoell en el marco del proyecto OpenEuroLLM, con el sello Prelude. Está orientado a razonamiento, uso de herramientas (tool-use) y function calling, y se distribuye como research preview bajo licencia Apache 2.0. El modelo base es multilingüe y cubre quince idiomas europeos, con el sueco y el inglés como idiomas principales.

La ficha que nos ocupa, mradermacher/ting-9b-GGUF, no es el modelo original sino una colección de cuantizaciones estáticas en formato GGUF generadas por mradermacher a partir de birgermoell/ting-9b. Estas cuantizaciones permiten ejecutar el modelo en hardware de consumo mediante llama.cpp y derivados, algo inviable con los pesos completos en precisión nativa.

La relevancia actual del modelo radica en su combinación de tamaño contenido (9B), licencia permisiva, soporte declarado de function calling y una cobertura lingüística amplia dentro de las lenguas europeas, lo que lo sitúa como candidato para despliegues locales en entornos con requisitos de soberanía de datos o presupuesto de hardware limitado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base tipo transformer, sin detalle en la información proporcionada) |
| Parámetros totales | 9.094.607.872 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | sv, en, de, fr, es, it, pt, nl, da, fi, pl, cs, el, uk, ro |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base en la documentación proporcionada. Por el recuento de parámetros (9,1B) y la librería declarada (transformers), se trata de un transformer denso de escala media, sin indicios de que emplee mezcla de expertos. Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

Las etiquetas del modelo (reasoning, tool-use, function-calling, research-preview) sugieren que el entrenamiento incluyó datos orientados a razonamiento multi-paso y a la invocación estructurada de herramientas, aunque no se aportan detalles sobre las técnicas concretas empleadas. El proyecto OpenEuroLLM y el sello Prelude indican una iniciativa de carácter europeo centrada en modelos multilingües; no obstante, la información disponible no permite confirmar innovaciones técnicas específicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en quince idiomas europeos, con especial atención al sueco y al inglés.
- Razonamiento multi-paso, según la etiqueta reasoning de la model card.
- Uso de herramientas y function calling, según las etiquetas tool-use y function-calling.
- Soporte declarado de endpoints compatibles (endpoints_compatible), lo que facilita su integración en servicios de inferencia estándar.
- Capacidad multilingüe amplia dentro de la familia de lenguas germánicas, románicas, eslavas y ugrofinesas (sueco, danés, finés, neerlandés, alemán, francés, español, italiano, portugués, polaco, checo, griego, ucraniano y rumano).
- No se documentan capacidades de visión, audio ni modo thinking explícito en la información proporcionada.

## Casos de uso

- Asistentes conversacionales multilingües en el ámbito europeo: el modelo cubre quince idiomas, lo que permite atender a usuarios en su lengua materna sin depender de traducción intermedia, con despliegue local en infraestructura propia.
- Automatización de atención al cliente en sueco: al ser el idioma principal del modelo, es adecuado para entornos nórdicos donde se requiera procesamiento de lenguaje natural local y cumplimiento de normativa de protección de datos.
- Integración en pipelines de function calling: las etiquetas de tool-use permiten emplearlo como motor de decisión para invocar APIs, consultar bases de datos o ejecutar acciones estructuradas en flujos de automatización.
- Despliegue en estaciones de trabajo sin GPU dedicada de gama alta: las cuantizaciones Q4_K_S y Q4_K_M (5,5 y 5,8 GB) caben en GPUs de consumo con 8 GB de VRAM, lo que habilita prototipado rápido y pruebas de concepto.
- Investigación en procesamiento de lenguas europeas de menor recursos: el modelo sirve como base para experimentos de evaluación multilingüe en griego, ucraniano, rumano o checo, idiomas con menos cobertura en modelos comerciales.
- Generación de contenido y resumen documental en entornos con requisitos de soberanía de datos: al ser Apache 2.0 y ejecutable en local, permite procesar documentación sensible sin enviar datos a servicios externos.
- Educación y formación técnica: su tamaño contenido y su licencia permisiva lo hacen apto para entornos docentes donde se requiere ejecución en hardware asequible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~3,9 GB; Q3_K_S ~4,4 GB; Q3_K_M ~4,8 GB; Q3_K_L ~5,1 GB; IQ4_XS ~5,3 GB; Q4_K_S ~5,5 GB; Q4_K_M ~5,8 GB; Q5_K_S ~6,5 GB; Q5_K_M ~6,6 GB; Q6_K ~7,6 GB; Q8_0 ~9,8 GB; f16 ~18,3 GB.
- GPU recomendadas: para f16, A100 o H100 (o GPUs con 24 GB o más); para Q8_0, RTX 4090 o similar con 12-16 GB; para Q4_K_M, RTX 3060/4060 con 8 GB.
- Cabe en GPU de consumo: sí, con cuantizaciones Q4_K_S, Q4_K_M, IQ4_XS y Q3_K_* en tarjetas de 6-8 GB; Q5 y Q6 requieren 8-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base también puede servirse con vLLM o TGI en formato safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ting-9b (esta ficha) | 9,1B | no disponible | Apache 2.0 | GGUF y safetensors en Hugging Face |
| Gemma 2 9B | 9B | 8K | Gemma License | Pesos abiertos con restricciones de uso |
| Llama 3.1 8B | 8B | 128K | Llama 3.1 Community License | Pesos abiertos con restricciones |
| Qwen 2.5 7B | 7B | 128K | Apache 2.0 | Pesos abiertos |

La comparación se limita a parámetros, contexto y licencia, ya que no se dispone de datos de rendimiento del modelo en la información proporcionada. Frente a Gemma 2 y Llama 3.1, Ting-9b ofrece una licencia Apache 2.0 sin restricciones de uso comercial, aunque su contexto no está documentado y su ecosistema de herramientas es más reducido.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información proporcionada.
- Riesgo de alucinación inherente a los modelos de lenguaje de esta escala; no se aportan métricas de fidelidad.
- La longitud de contexto no está especificada, lo que impide planificar despliegues con ventanas largas sin verificación previa.
- El modelo se presenta como research preview, lo que desaconseja su uso en producción crítica sin evaluación adicional.
- Aunque la licencia Apache 2.0 permite uso comercial, la ausencia de benchmarks y de documentación sobre el entrenamiento limita la capacidad de evaluar su idoneidad para tareas reguladas.
- La cobertura idiomática declarada no implica calidad uniforme; el sueco y el inglés son los idiomas de referencia, y el rendimiento en el resto puede variar.
- El repositorio GGUF (82,4 GB) contiene múltiples cuantizaciones; debe seleccionarse la variante adecuada al hardware para evitar descargas innecesarias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/ting-9b-GGUF
- Modelo base: https://huggingface.co/birgermoell/ting-9b
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/ting-9b-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#ting-9b-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
