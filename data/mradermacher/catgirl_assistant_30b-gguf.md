# mradermacher/Catgirl_Assistant_30B-GGUF

## Resumen
Catgirl_Assistant_30B-GGUF es la version cuantizada en formato GGUF del modelo Catgirl_Assistant_30B, desarrollado por el usuario SicariusSicariiStuff y convertido a GGUF por mradermacher. Se trata de un ajuste fino (fine-tune) de un modelo de ~27.850 millones de parametros orientado a generacion conversacional de personajes, escritura creativa, roleplay y generacion de historias en ingles, con una persona concreta: un asistente con estetica de chica-gato (catgirl). El modelo esta etiquetado como uncensored y su dataset de entrenamiento asociado es SicariusSicariiStuff/UBW_Tapestries.

La relevancia de esta ficha reside en que ofrece una alternativa cuantizada practica para ejecutar un modelo de 30B en hardware de consumo mediante llama.cpp, Ollama y otros runtimes compatibles con GGUF. La cuantizacion permite reducir el peso de 16,2 GB (Q4_K_S) hasta 10,8 GB (Q2_K), lo que facilita el despliegue local en GPU con 12-24 GB de VRAM. Los pesos completos tienen 27.854.794.240 parametros en bfloat16, y el repositorio ocupa 162,4 GB en total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se especifica el tipo exacto) |
| Parametros totales | 27.854.794.240 (~27,85B), segun metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); modelo base en bfloat16/transformers |
| Modelo base | SicariusSicariiStuff/Catgirl_Assistant_30B |
| Dataset | SicariusSicariiStuff/UBW_Tapestries |

## Arquitectura y entrenamiento
El modelo es un transformer cuantizado a GGUF de un fine-tune de ~27,85B de parametros. No se dispone de informacion detallada sobre la arquitectura interna del transformer base (tipo de atencion, numero de capas, cabezas o ventana de contexto) ni sobre el numero de tokens de entrenamiento. La model card indica que es un fine-tune del modelo SicariusSicariiStuff/Catgirl_Assistant_30B, entrenado con el dataset SicariusSicariiStuff/UBW_Tapestries, orientado a conversacion con persona, roleplay y escritura creativa. No se documenta el uso de RLHF, DPO ni otras tecnicas de alineacion.

La cuantizacion la realiza mradermacher de forma estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf). Se ofrecen cuantizaciones de 2 a 8 bits, incluyendo Q4_K_S como opcion "rapida y recomendada", ademas de suplementos multimodales mmproj (Q8_0 y f16), lo que sugiere que el modelo base puede tener componentes multimodales, aunque no se detalla su alcance. El autor indica que no hay cuantizaciones weighted/imatrix disponibles por el momento.

## Capacidades
- Generacion de texto conversacional en ingles con una persona especifica de asistente "catgirl".
- Roleplay y escritura creativa: etiquetas del modelo como roleplay, story generation, fiction writing, companion y waifu.
- Generacion de historias y ficcion.
- Modelo etiquetado como uncensored, con menor filtrado de contenido que modelos alineados convencionales.
- Soporte multimodal potencial mediante los archivos mmproj (Q8_0 y f16) incluidos en el repositorio.
- Formato compatible con endpoints y conversacional segun metadatos del Hub.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso
- Roleplay interactivo y compania conversacional: el fine-tune esta disenado para mantener personajes con una persona concreta, lo que lo hace adecuado para chatbots de personaje o aplicaciones de entretenimiento conversacional en ingles, ejecutandose localmente con GGUF sin necesidad de GPU de datacenter.
- Escritura creativa y generacion de ficcion: con etiquetas especificas de story generation y fiction writing, el modelo puede asistir en la redaccion de relatos, dialogos y escenas narrativas con estilo de personaje consistente.
- Prototipado rapido de aplicaciones de chat con personaje: al ofrecer cuantizaciones Q4_K_S (16,2 GB) y Q2_K (10,8 GB), permite validar un bot de personaje en una estacion de trabajo antes de escalar a produccion.
- Despliegue local en hardware de consumo: los archivos GGUF se cargan en llama.cpp, Ollama o runtimes equivalentes, lo que facilita entornos de desarrollo aislados y privados donde los datos no salen de la maquina.
- Investigacion sobre personalidad y consistencia de personajes: el modelo permite experimentos comparativos sobre how el fine-tuning afecta la persona, el tono y la coherencia en generacion de dialogo en ingles.
- Base para evaluacion de cuantizaciones: al disponer de una grilla amplia de cuantizaciones (de Q2_K a Q8_0 y Q6_K), resulta util para medir el impacto de la cuantizacion en calidad de generacion creativa y conversacional con un modelo de ~28B.
- Generacion de contenido en entornos con restricciones de censura: al estar marcado como uncensored, puede emplearse en proyectos donde se requiere menos filtrado, siempre revisando la adecuacion legal y etica del caso.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 10,8 GB para Q2_K, 16,2 GB para Q4_K_S. Para el resto de cuantizaciones no se han publicado tamanos concretos en la informacion disponible; el repo completo ocupa 162,4 GB.
- GPU recomendadas: no disponible de forma explicita. Por tamano de los GGUF, Q4_K_S (16,2 GB) cabe en GPU consumer de 24 GB como RTX 3090 o RTX 4090, y en GPU profesionales como A100 o H100 sin problema. Q2_K (10,8 GB) podria caber en GPU de 12-16 GB.
- Cabe en GPU consumer: si, en el rango de 12 a 24 GB de VRAM segun la cuantizacion (no se aportan datos oficiales del autor).
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; los archivos mmproj (Q8_0 y f16) permiten despliegues con soporte multimodal en runtimes que lo soporten.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (fine-tunes de ~28B orientados a personaje/roleplay) ni datos de rendimiento para establecer una comparativa numerica.

## Limitaciones y advertencias
- Idioma: el modelo solo soporta ingles segun la model card; no hay evidencia de capacidades multilingues.
- Riesgo de alucinacion: los modelos fine-tunes de ~28B para personaje pueden generar contenido plausible pero inexacto, especialmente fuera de su dominio de roleplay y escritura creativa; no hay benchmarks que respalden precision factual.
- Etiqueta "uncensored": implica menor filtrado de contenido; debe revisarse el cumplimiento legal, etico y de politicas de la plataforma antes de cualquier uso en produccion.
- Personalidad "catgirl": el sesgo de persona puede reducir la utilidad del modelo como asistente general; no esta disenado para tareas tecnicas, codigo o razonamiento.
- Contexto y arquitectura: la longitud de contexto y los detalles de la arquitectura del transformer base no estan documentados, lo que dificulta predecir el comportamiento en conversaciones largas.
- Licencia apache-2.0: permite uso comercial, pero el modelo base y el dataset provienen de terceros (SicariusSicariiStuff); se recomienda verificar las condiciones de esos repositorios antes de produccion.
- Cuantizaciones: el autor indica que no hay cuantizaciones weighted/imatrix; las cuantizaciones de 2 a 3 bits (Q2_K, Q3_*) pueden degradar notablemente la calidad en tareas creativas.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: no existe validacion comunitaria de calidad.

## Enlaces
- Modelo GGUF: https://huggingface.co/mradermacher/Catgirl_Assistant_30B-GGUF
- Modelo base: https://huggingface.co/SicariusSicariiStuff/Catgirl_Assistant_30B
- Dataset: https://huggingface.co/datasets/SicariusSicariiStuff/UBW_Tapestries
- Estadisticas/overview de cuantizaciones: https://hf.tst.eu/model#Catgirl_Assistant_30B-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Empresa del cuantizador: https://www.nethype.de/
