# Asadbuilds/Bayaan-4B-GGUF

## Resumen

Bayaan-4B-GGUF es la distribucion cuantizada en formato GGUF del modelo Bayaan-4B, desarrollado por Asadbuilds y entrenado sobre el conjunto de datos Ganjina-Urdu (Asadbuilds/GanjinaUrdu). El modelo esta orientado a generacion de texto conversacional en urdu y en ingles, con especial atencion a la escritura nastaliq del urdu, que presenta retos particulares de tokenizacion y representacion en modelos multilingues.

El repositorio contiene cuatro variantes cuantizadas (IQ4_XS, Q4_K_M, Q5_K_M y Q8_0) generadas con una matriz de importancia (imatrix) especifica para urdu nastaliq e ingles, lo que segun el autor busca preservar la fidelidad del urdu en cuantizaciones de 4 bits. El modelo base cuenta con 4.022.468.096 parametros (aproximadamente 4,02 mil millones) y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en entornos locales mediante Ollama o llama.cpp.

Su relevancia actual radica en que cubre un nicho poco atendido: modelos conversacionales de tamano medio (4B) con soporte explicito de urdu en escritura nastaliq, un idioma con cobertura limitada en los modelos abiertos mainstream. La disponibilidad en GGUF con cuantizaciones de 4 a 8 bits permite ejecutarlo en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer de 4,02B parametros; detalles de arquitectura no publicados en la informacion disponible) |
| Parametros totales | 4.022.468.096 (aproximadamente 4,02B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q8_0 (GGUF con imatrix de urdu nastaliq + ingles) |
| Idiomas soportados | urdu (ur), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base Asadbuilds/Bayaan-4B no especifica formato en la informacion disponible |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Bayaan-4B (tipo de transformer, atencion, capas, dimensiones). Se sabe que cuenta con 4.022.468.096 parametros y que fue entrenado sobre el dataset Ganjina-Urdu (Asadbuilds/GanjinaUrdu). No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion.

La innovacion tecnica destacable de esta distribucion es el proceso de cuantizacion: se empleo una matriz de importancia (imatrix) construida especificamente con texto en urdu nastaliq e ingles, en lugar de una imatrix generica. Esto busca reducir la perdida de calidad en la representacion del urdu al comprimir a 4 bits, un aspecto critico porque los scripts nastaliq tienen una alta variabilidad de glifos y ligaduras que suelen degradarse en cuantizaciones agresivas. La model card menciona tambien compatibilidad con endpoints y uso conversacional.

## Capacidades

- Generacion de texto conversacional en urdu y en ingles.
- Soporte de escritura nastaliq en urdu, con cuantizacion optimizada para preservar su fidelidad.
- Conversaciones multi-turno (etiqueta "conversational" en los metadatos).
- Compatibilidad con Ollama y con el ecosistema GGUF (llama.cpp y derivados).
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento (etiquetas think) en la informacion disponible.

## Casos de uso

- Atencion al cliente en urdu: el modelo puede gestionar conversaciones multi-turno en urdu e ingles, adecuado para servicios dirigidos a comunidades urduparlantes donde otros modelos abiertos tienen cobertura limitada.
- Asistentes locales en dispositivos de consumo: al distribuirse en GGUF con cuantizaciones Q4_K_M e IQ4_XS, puede ejecutarse en portatiles o equipos sin GPU dedicada mediante Ollama o llama.cpp.
- Traduccion y redaccion bilingue urdu-ingles: util para generar borradores, resumir o reformular textos entre ambos idiomas en entornos editoriales o administrativos.
- Educacion y tutoria en urdu: generacion de explicaciones y material didactico en urdu nastaliq, aprovechando la imatrix especifica que preserva la calidad del script.
- Prototipado de chatbots en investigacion: modelo de 4B con licencia Apache 2.0 que permite experimentar con tecnicas de cuantizacion por idioma y evaluar su impacto en idiomas de bajos recursos.
- Despliegue en entornos con requisitos de privacidad: la ejecucion local via GGUF evita enviar datos a APIs externas, relevante para organismos que manejan contenido en urdu de forma confidencial.
- Evaluacion comparativa de cuantizaciones: las cuatro variantes publicadas permiten medir el compromiso entre tamano y calidad en un mismo modelo e imatrix.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion y overhead de contexto): IQ4_XS y Q4_K_M en torno a 2,5-3,5 GB; Q5_K_M en torno a 3,5-4,5 GB; Q8_0 en torno a 4,5-5,5 GB. El repo completo ocupa 11,9 GB porque incluye las cuatro variantes.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM o mas puede ejecutar las variantes de 4 y 5 bits; para Q8_0 se recomienda 8 GB o mas.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (8/16 GB) o RTX 4090 (24 GB); tambien en CPU con llama.cpp u Ollama, aunque con menor throughput.
- Opciones de despliegue: Ollama (`ollama run hf.co/Asadbuilds/Bayaan-4B-GGUF:Q4_K_M`), llama.cpp y servidores compatibles con GGUF; la etiqueta endpoints_compatible sugiere soporte en plataformas de inferencia gestionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Bayaan-4B-GGUF | 4,02B | no disponible | ur, en | Apache 2.0 | GGUF (IQ4_XS, Q4_K_M, Q5_K_M, Q8_0) |
| Gemma 2 2B | 2,6B | 8K | multilingue (no urdu destacado) | Gemma Terms | safetensors, GGUF |
| Qwen2.5 3B | 3,1B | 32K | multilingue (incluye urdu) | Apache 2.0 | safetensors, GGUF |
| Llama 3.2 3B | 3,2B | 128K | multilingue (cobertura de urdu limitada) | Llama 3.2 Community | safetensors, GGUF |

La comparativa se basa en caracteristicas generales conocidas de esos modelos; no hay datos de benchmarks de Bayaan-4B en la informacion disponible para comparar rendimiento real. La diferencia principal de Bayaan-4B es su enfoque explicito en urdu nastaliq con imatrix especifica, frente a modelos multilingues generalistas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre Ganjina-Urdu, los sesgos del dataset se trasladan al modelo.
- Riesgo de alucinacion: no evaluado; como todo modelo de 4B sin benchmarks publicados, debe validarse antes de uso en produccion.
- Limitaciones de contexto o idioma: solo se declaran urdu e ingles; la longitud de contexto no esta publicada. La calidad fuera de esos idiomas no esta garantizada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no impone restricciones adicionales conocidas.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado y actualizado el mismo dia (18 de diciembre de 2026), por lo que no hay evidencia de uso en produccion ni validacion comunitaria. No se han publicado benchmarks ni evaluaciones independientes de la calidad de las cuantizaciones con imatrix. La model card no detalla la arquitectura ni el contexto del modelo base.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Asadbuilds/Bayaan-4B-GGUF
- Modelo base: https://huggingface.co/Asadbuilds/Bayaan-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/Asadbuilds/GanjinaUrdu
- Ejecucion con Ollama: `ollama run hf.co/Asadbuilds/Bayaan-4B-GGUF:Q4_K_M`
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
