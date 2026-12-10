# mradermacher/WazoCore-8B-v6-long-i1-GGUF

## Resumen

WazoCore-8B-v6-long-i1-GGUF es una cuantización en formato GGUF del modelo WazoCore-8B-v6-long, desarrollado originalmente por mkbadeniyi y empaquetado por mradermacher. Se trata de un modelo de lenguaje de 8.153.141.312 parámetros (aproximadamente 8,15 mil millones) orientado a tareas de traducción y procesamiento de lenguas africanas de bajos recursos: yoruba (yo), hausa (ha) e igbo (ig), además del inglés (en). Su rasgo diferencial es la expansión de vocabulario y un tokenizador BPE adaptado específicamente a estos idiomas, lo que mejora la eficiencia de tokenización frente a modelos genéricos.

El modelo parte de una base tipo Llama-3 y se distribuye principalmente como pesos cuantizados GGUF para su uso con llama.cpp y herramientas compatibles, lo que facilita el despliegue en hardware de consumo. Esta versión concreta (i1) emplea cuantización con matriz de importancia (imatrix) y ofrece un amplio abanico de niveles de cuantización, desde IQ1_S (2,2 GB) hasta Q6_K (6,8 GB), permitiendo ajustar el equilibrio entre calidad y requisitos de memoria.

Su relevancia actual radica en la escasez de modelos abiertos con cobertura real de lenguas africanas de bajos recursos y en la posibilidad de ejecutarlos localmente gracias a las cuantizaciones ligeras. La licencia es la N-Atlas Open Source Research and Innovation License, que conviene revisar con detalle antes de un uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama-3 (según etiquetas del modelo); detalles internos no disponibles |
| Parámetros totales | 8.153.141.312 (8,15 B) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (la variante se denomina "long", sin cifra publicada) |
| Tipos de cuantización | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-IQ4_NL, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K; también existe un fichero imatrix |
| Idiomas soportados | Yoruba (yo), hausa (ha), igbo (ig), inglés (en) |
| Licencia | n-atlas-open-source-research-and-innovation-license |
| Formato de pesos | GGUF (cuantizaciones); modelo base original presumiblemente en safetensors |

## Arquitectura y entrenamiento

La información disponible indica que el modelo se basa en una arquitectura tipo Llama-3, con 8,15 mil millones de parámetros. El elemento técnico más destacado es la expansión de vocabulario y el uso de un tokenizador BPE adaptado a yoruba, hausa e igbo, lo que reduce el número de tokens necesarios para representar texto en estas lenguas y mejora la eficiencia y calidad de la traducción. El dataset declarado en la model card es google/smol.

No se dispone de datos sobre el número total de tokens de entrenamiento, la composición detallada del dataset, ni sobre si se aplicaron fases de RLHF, DPO u otras técnicas de alineación. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal. Esta ficha corresponde a la cuantización GGUF realizada por mradermacher con cuantización ponderada basada en imatrix, no al modelo original.

## Capacidades

- Traducción entre inglés y las lenguas yoruba, hausa e igbo, así como entre ellas.
- Generación de texto conversacional en los cuatro idiomas soportados (etiqueta "conversational").
- Procesamiento de lenguas africanas de bajos recursos gracias a la expansión de vocabulario y al tokenizador BPE especializado.
- Tokenización eficiente de texto en yoruba, hausa e igbo, con menor fragmentación que tokenizadores genéricos.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible") para despliegue como servicio.
- Ejecución local mediante llama.cpp y ecosistema GGUF.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Traducción automática inglés-yoruba/hausa/igbo: el modelo está entrenado y tokenizado específicamente para estas lenguas, lo que permite traducir documentación, noticias o contenido web con mayor fidelidad que modelos genéricos que fragmentan en exceso estos idiomas.
- Localización de productos digitales: traducción de interfaces, mensajes de error y textos de ayuda al yoruba, hausa o igbo, ejecutando el modelo en local con cuantizaciones Q4 o Q5 para reducir costes de infraestructura.
- Atención al cliente en lenguas locales: despliegue de un asistente conversacional que responda en hausa o yoruba, aprovechando la etiqueta "conversational" y la posibilidad de ejecución en servidores modestos con GGUF.
- Investigación en lingüística computacional: evaluación de tokenizadores BPE y de expansión de vocabulario para lenguas de bajos recursos, usando el fichero imatrix y las distintas cuantizaciones para estudiar el impacto en calidad.
- Procesamiento de corpus multilingües: normalización y traducción de datasets con contenido en yoruba, hausa e igbo dentro de pipelines de datos, gracias a la eficiencia de tokenización en estos idiomas.
- Despliegue en entornos con hardware limitado: uso de cuantizaciones IQ2 o Q3 (2,2-4,5 GB) en portátiles o GPUs de consumo para tareas de traducción por lotes sin conexión a la nube.
- Generación de contenido educativo: creación de materiales de aprendizaje bilingües inglés-yoruba/hausa/igbo para escuelas o plataformas de formación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): aproximadamente 2,2 GB (IQ1_S) hasta 6,8 GB (Q6_K) solo para los pesos; añadir overhead de contexto y caché KV.
- Cuantizaciones recomendadas para equilibrio calidad/tamaño: i1-Q4_K_M (5,1 GB) o i1-Q5_K_M (5,9 GB).
- GPU recomendadas: tarjetas con 8-12 GB de VRAM (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070) para cuantizaciones Q4-Q6; A100/H100 no son necesarias para un modelo de 8 B.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs con 6 GB o más de VRAM usando cuantizaciones IQ2-Q4; las cuantizaciones IQ1/IQ2 permiten incluso GPUs de 4 GB con calidad reducida.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; también es posible usar el modelo base original con transformers.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas foco | Licencia | Formato |
|---|---|---|---|---|---|
| WazoCore-8B-v6-long-i1-GGUF | 8,15 B | no disponible | yo, ha, ig, en | N-Atlas Open Source Research and Innovation License | GGUF |
| Modelos Llama-3 de 8 B genéricos | ~8 B | 8 K (típico en Llama-3 8B) | multilingüe general, cobertura limitada de lenguas africanas | Llama 3 Community License | safetensors, GGUF |
| Otros modelos especializados en lenguas africanas | no disponible | no disponible | variable | variable | variable |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de WazoCore-8B-v6-long con alternativas de forma cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; los modelos entrenados con corpus web pueden heredar sesgos de esos datos.
- Riesgo de alucinación: presente como en cualquier modelo de lenguaje de 8 B; especialmente relevante en traducción, donde puede generar contenido plausible pero incorrecto.
- Limitaciones de contexto e idioma: cobertura limitada a yoruba, hausa, igbo e inglés; el resto de idiomas no están soportados oficialmente. La longitud de contexto no está documentada.
- Restricciones de licencia: la N-Atlas Open Source Research and Innovation License debe revisarse antes de cualquier uso comercial; no se garantiza permiso comercial sin consultar los términos.
- Las cuantizaciones muy bajas (IQ1, IQ2, Q2_K) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- Esta ficha describe una cuantización de terceros (mradermacher), no el modelo original; para resultados de referencia debe consultarse el modelo base mkbadeniyi/WazoCore-8B-v6-long.
- No hay información sobre tool calling, agentes ni modo de razonamiento; no debe asumirse su disponibilidad en producción.

## Enlaces

- Repositorio Hugging Face (cuantización GGUF): https://huggingface.co/mradermacher/WazoCore-8B-v6-long-i1-GGUF
- Modelo base original: https://huggingface.co/mkbadeniyi/WazoCore-8B-v6-long
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/WazoCore-8B-v6-long-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#WazoCore-8B-v6-long-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guía sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
