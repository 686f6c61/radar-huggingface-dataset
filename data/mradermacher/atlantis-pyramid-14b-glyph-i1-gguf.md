# mradermacher/Atlantis-Pyramid-14B-Glyph-i1-GGUF

## Resumen

Atlantis-Pyramid-14B-Glyph-i1-GGUF es la version cuantizada en formato GGUF del modelo Atlantis-Pyramid-14B-Glyph, desarrollado originalmente por Coralfil y empaquetado por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 14.770 millones de parametros orientado a dominios de ciencias del mar: restauracion oceanica, clima oceanico, acuicultura, gestion del agua, acidificacion oceanica y biologia marina. El modelo parte de una base Qwen sobre la que se han aplicado tecnicas de ajuste supervisado (SFT) y LoRA, segun los tags de la model card.

La relevancia de este lanzamiento reside en su especializacion vertical: frente a modelos generalistas, Atlantis-Pyramid se enfoca en un nicho cientifico-tecnico donde la terminologia y el razonamiento de dominio son criticos. La version i1-GGUF de mradermacher aplica cuantizacion con matriz de importancia (imatrix) en 26 variantes distintas, desde IQ1_S hasta Q6_K, lo que permite desplegar el modelo en hardware muy diverso, incluidas GPUs de consumo.

La licencia Apache 2.0 facilita su uso comercial y su integracion en productos, aunque el idioma declarado es unicamente ingles, lo que limita su aplicacion directa en castellano sin ajuste adicional. El repositorio ocupa 171 GB en total debido a la gran cantidad de cuantizaciones incluidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen, con SFT y LoRA segun tags) |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no disponible (no es MoE segun los datos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, IQ4_NL, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (mas fichero imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base es Coralfil/Atlantis-Pyramid-14B-Glyph, construido sobre una arquitectura transformer de la familia Qwen (tag "qwen") con aproximadamente 14.770 millones de parametros. El entrenamiento incluye ajuste supervisado (SFT) y adaptadores LoRA, segun los tags de la model card, orientados a dominios de oceanografia, clima oceanico, acuicultura y biologia marina. No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO.

La version aqui descrita es la cuantizacion i1 de mradermacher, que emplea una matriz de importancia (imatrix) generada sobre el modelo original para ponderar la precision de cuantizacion por tensor. Se ofrecen tanto cuantizaciones estaticas (Q2_K a Q6_K) como cuantizaciones IQ, que suelen ofrecer mejor relacion calidad/tamano en rangos bajos. El autor advierte que las variantes por debajo de IQ2_M y Q2_K son de calidad reducida y solo recomendables en escenarios con restricciones severas de memoria.

## Capacidades

- Generacion de texto conversacional en ingles, con enfasis en dominios cientificos marinos.
- Razonamiento sobre temas de restauracion oceanica, acidificacion, clima y gestion de recursos hidricos.
- Soporte de conversaciones multi-turno (tag "conversational").
- Capacidades de dominio en biologia marina y acuicultura derivadas del ajuste SFT/LoRA.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- No se declara soporte explicito de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.
- Capacidades multilingues limitadas al ingles declarado.

## Casos de uso

- Asistencia a investigadores marinos: el modelo puede responder consultas tecnicas sobre acidificacion oceanica y dinamica climatica, actuando como asistente de consulta rapida sobre literatura del dominio.
- Soporte en acuicultura: generacion de recomendaciones y explicaciones sobre gestion de cultivos, calidad del agua y practicas sostenibles, aprovechando el ajuste especifico del modelo.
- Redaccion de informes tecnicos ambientales: borradores de secciones descriptivas sobre restauracion de ecosistemas marinos o gestion hidrica, con terminologia especializada.
- Despliegue en hardware de consumo: gracias a las cuantizaciones i1-Q4_K_M (9,1 GB) o i1-IQ4_XS (8,2 GB), el modelo puede ejecutarse en GPUs con 12-16 GB de VRAM para prototipos y demos locales.
- Educacion y divulgacion: generacion de material explicativo sobre biologia marina para plataformas educativas en ingles.
- Integracion en pipelines de analisis documental: clasificacion y resumen de documentos cientificos sobre clima oceanico, usando la cuantizacion Q5_K_M (10,6 GB) para mayor fidelidad.
- Chatbot especializado en un portal de ONG oceanica: atencion de consultas de usuarios sobre conservacion marina con un modelo alineado al dominio y licencia permisiva para uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: aproximadamente 3,7 GB (IQ1_S) hasta 12,2 GB (Q6_K); la opcion recomendada i1-Q4_K_M ocupa 9,1 GB.
- GPU recomendadas: para las cuantizaciones altas (Q5_K_M, Q6_K), RTX 3090/4090 (24 GB) o A100/H100; para Q4_K_M e IQ4_XS, RTX 4070 Ti, RTX 4080 o RTX 4090.
- Cabe en GPU de consumo: si, desde tarjetas con 8-12 GB de VRAM usando cuantizaciones IQ3/IQ4; las variantes IQ2 e inferiores caben en 6-8 GB con perdida notable de calidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF (por ejemplo, llama-cpp-python). vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones; para esos motores convendria usar el modelo base en safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Atlantis-Pyramid-14B-Glyph-i1-GGUF | 14,77 B | no disponible | Apache 2.0 | GGUF (26 cuantizaciones) | Especializado en ciencias del mar, solo ingles |
| Qwen2.5-14B-Instruct (referencia de la base) | ~14,7 B | 32.768 tokens (segun version) | Apache 2.0 (segun variante) | safetensors, GGUF | Generalista, multilingue, sin especializacion oceanica |
| Mistral-Nemo-12B-Instruct | ~12 B | 128.000 tokens | Apache 2.0 | safetensors, GGUF | Generalista, contexto largo, multilingue |
| Llama-3.1-8B-Instruct | 8 B | 128.000 tokens | Llama 3.1 Community License | safetensors, GGUF | Generalista, menor tamano, licencia con restricciones |

La comparativa se basa en caracteristicas publicas conocidas de modelos de la misma categoria; no se dispone de datos de rendimiento comparativo del modelo Atlantis-Pyramid en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; su uso en castellano producira resultados de menor calidad y requerira ajuste adicional.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar referencias cientificas, datos o cifras; en dominios cientificos conviene verificar toda afirmacion factual.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; el corpus de entrenamiento orientado a ciencias marinas podria introducir sesgos de dominio o geograficos.
- Calidad de cuantizaciones bajas: las variantes IQ1 e IQ2 degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "mostly desperate".
- Contexto: se desconoce la longitud de contexto soportada, lo que impide garantizar el rendimiento en tareas de contexto largo.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base original y de la base Qwen subyacente.
- Produccion: al ser una cuantizacion GGUF, el rendimiento en motores de alto throughput (vLLM, TGI) es limitado; para produccion a escala se recomienda el modelo base en safetensors.
- Fecha de creacion futura en los metadatos (2026), lo que sugiere que los campos de fecha del repositorio no son fiables.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Atlantis-Pyramid-14B-Glyph-i1-GGUF
- Modelo base: https://huggingface.co/Coralfil/Atlantis-Pyramid-14B-Glyph
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Atlantis-Pyramid-14B-Glyph-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Atlantis-Pyramid-14B-Glyph-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
