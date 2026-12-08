# mradermacher/Mzansi-Qwen3.5-4B-i1-GGUF

## Resumen

Mzansi-Qwen3.5-4B-i1-GGUF es la version cuantizada en formato GGUF del modelo Mzansi-Qwen3.5-4B, un ajuste fino de Qwen3.5-4B orientado a las lenguas oficiales de Sudafrica y al habla coloquial con code-switching. El trabajo de cuantizacion lo firma mradermacher, un conocido publicador de cuantizaciones GGUF de la comunidad, que ofrece tanto cuantizaciones estaticas como cuantizaciones con imatrix (serie i1) para maximizar la calidad por bit.

El modelo base, desarrollado por mrDayz, parte de Qwen3.5-4B (arquitectura transformer de la familia Qwen) y lo especializa en once idiomas: ingles y diez lenguas sudafricanas (afrikaans, zulu, xhosa, swati, ndebele del sur, sotho del norte, tswana, sotho del sur, tsonga y venda). Incorpora tecnicas de QAT (quantization-aware training) segun las etiquetas del repositorio, y esta pensado para conversacion multilingue y registro coloquial.

La relevancia de esta ficha radica en que cubre un nicho poco atendido: modelos pequenos (4.300 millones de parametros) con cobertura real de lenguas africanas de bajos recursos, empaquetados en GGUF para ejecucion en hardware de consumo. El repositorio incluye 23 variantes de cuantizacion desde Q2_K hasta Q6_K, con tamanos de 2,1 GB a 3,7 GB, lo que permite desplegarlo en portatiles y equipos sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), ajuste fino del base Qwen3.5-4B |
| Parametros totales | 4.326.350.848 (4,33 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-Q4_0, i1-IQ4_XS, i1-Q4_K_S, i1-IQ4_NL, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas fichero imatrix) |
| Idiomas soportados | en, af, zu, xh, ss, nr, nso, tn, st, ts, ve |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer de 4.330 millones de parametros derivado de Qwen3.5-4B. El ajuste fino de mrDayz se ha realizado sobre el checkpoint base de Qwen, incorporando las etiquetas `unsloth` y `qat` en la model card, lo que sugiere el uso de Unsloth para el entrenamiento eficiente y de quantization-aware training para preservar la calidad tras la cuantizacion. El enfasis del entrenamiento esta en el multilingue sudafricano, el registro coloquial y el code-switching (alternancia de idiomas dentro de una misma conversacion), segun los tags `south-africa`, `multilingual`, `colloquial` y `code-switching`.

La model card del repositorio cuantizado no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se especifica la longitud de contexto nativa del modelo base. La model card menciona que se trata de un modelo de vision ("This is a vision model"), lo que sugiere que el base Qwen3.5-4B podria incluir capacidad multimodal; los ficheros mmproj, si existen, se alojan en el repositorio de cuantizaciones estaticas, no en este de imatrix.

La innovacion tecnica principal de este repositorio no esta en el modelo sino en el proceso de cuantizacion: mradermacher publica cuantizaciones ponderadas con fichero imatrix (`.imatrix.gguf`), que permite generar cuantizaciones personalizadas de mayor calidad que las estaticas para un mismo tamano. La tabla de cuantizaciones incluye recomendaciones explicitas de calidad, como que IQ3_S supera a Q3_K* o que IQ4_XS es preferible a IQ4_NL.

## Capacidades

- Generacion de texto conversacional en once idiomas, con especial cobertura de lenguas sudafricanas de bajos recursos.
- Manejo de code-switching: alternancia natural entre ingles, afrikaans y lenguas bantu dentro de un mismo turno.
- Registro coloquial: entrenado para responder en lenguaje informal, no solo en registro formal.
- Razonamiento y generacion de codigo heredados del base Qwen3.5-4B (no verificados en la informacion disponible para este ajuste).
- Posible capacidad de vision si el base Qwen3.5-4B la incluye (la model card lo califica de "vision model"; los ficheros mmproj estarian en el repositorio estatico).
- Compatibilidad con endpoints (tag `endpoints_compatible`) para despliegue como API.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Atencion al cliente en Sudafrica: el modelo puede gestionar conversaciones multi-turno en ingles, afrikaans, zulu o xhosa, y cambiar de idioma segun el cliente, lo que encaja con un pais con once lenguas oficiales.
- Moderacion y clasificacion de contenido multilingue: util para filtrar comentarios en redes sociales que mezclan ingles y lenguas locales, un escenario frecuente en plataformas sudafricanas.
- Traduccion asistida y localizacion: generacion de borradores en lenguas bantu para webs, apps y documentacion publica, con revision humana posterior.
- Asistentes educativos: tutoria en lengua materna para estudiantes de primaria y secundaria en zonas donde el ingles no es la primera lengua.
- Despliegue en hardware de consumo: con cuantizaciones de 2,1 a 3,7 GB, puede ejecutarse en portatiles con 8 GB de RAM via llama.cpp u Ollama, lo que facilita pilotos en entornos con recursos limitados.
- Investigacion en NLP de bajos recursos: punto de partida para fine-tuning adicional o para evaluar calidad de cuantizaciones en lenguas africanas, gracias a la disponibilidad del fichero imatrix.
- Chatbots de comunidad y ONG: asistentes locales para servicios publicos, salud o tramites, ejecutables sin conexion a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,5-4 GB para las cuantizaciones i1-Q4_K_M e i1-Q6_K; en torno a 2,1-2,4 GB para Q2_K e IQ3.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 2070) para cuantizaciones Q4-Q6; GPU de datacenter (A100, H100) innecesarias para este tamano.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 6 GB o mas; tambien en CPU pura con 8 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui; vLLM y TGI solo si se convierte a safetensors (no es el formato de este repositorio).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Mzansi-Qwen3.5-4B-i1-GGUF | 4,33 B | No disponible | 11 (Sudafrica + en) | Apache 2.0 | GGUF |
| Qwen3.5-4B (base) | ~4 B | No disponible | Multilingue general | Apache 2.0 | safetensors / GGUF |
| Gemma 2 2B | 2,6 B | 8k | Multilingue general | Gemma license | safetensors / GGUF |
| Llama 3.2 3B | 3,2 B | 128k | Multilingue general | Llama license | safetensors / GGUF |

La ventaja diferencial de Mzansi frente a los modelos generalistas es la cobertura especifica de lenguas sudafricanas y el registro coloquial; en cambio, carece de la documentacion de contexto y benchmarks que si publican los modelos de Meta y Google. Los datos de contexto de los competidores son los publicados por sus respectivos autores; para Mzansi no se dispone de ese dato.

## Limitaciones y advertencias

- Sesgos: al entrenarse sobre datos de Sudafrica, puede reproducir sesgos regionales, linguisticos y culturales; no se documenta ninguna evaluacion de sesgo.
- Alucinacion: como todo modelo de 4 B, el riesgo de alucinacion es alto, especialmente en lenguas de bajos recursos con menos datos de entrenamiento.
- Contexto e idioma: se desconoce la longitud de contexto nativa; el rendimiento en lenguas con pocos hablantes (venda, tsonga, ndebele del sur) puede ser inferior al de zulu o xhosa.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.5-4B y del ajuste de mrDayz antes de desplegar en produccion.
- Cuantizacion: las cuantizaciones Q2 y Q3 degradan notablemente la calidad; para produccion se recomienda i1-Q4_K_M o superior.
- Vision: la model card menciona vision, pero los ficheros mmproj no estan en este repositorio; para uso multimodal hay que acudir al repositorio estatico.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas, lo que dificulta la comparacion objetiva.

## Enlaces

- Repositorio Hugging Face (cuantizaciones i1): https://huggingface.co/mradermacher/Mzansi-Qwen3.5-4B-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Mzansi-Qwen3.5-4B-GGUF
- Modelo base (ajuste fino): https://huggingface.co/mrDayz/Mzansi-Qwen3.5-4B
- Pagina de descargas del autor: https://hf.tst.eu/model#Mzansi-Qwen3.5-4B-i1-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
