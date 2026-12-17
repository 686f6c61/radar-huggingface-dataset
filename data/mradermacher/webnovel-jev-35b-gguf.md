# mradermacher/WebNovel-JEV-35B-GGUF

## Resumen

WebNovel-JEV-35B-GGUF es la version cuantizada en formato GGUF del modelo WebNovel-JEV-35B, desarrollado originalmente por shiqianyan y cuantizado por mradermacher. Se trata de un modelo especializado en tareas de evaluacion y decision (judge, reward model y decision model) orientado al dominio de novelas web, con capacidades conversacionales y soporte para chino e ingles. El modelo esta construido sobre una arquitectura Qwen 3.5 MoE y ha sido sometido a un proceso de quantisation-aware training (QAT), lo que facilita la generacion de cuantizaciones de alta calidad.

Con 35.505.251.456 parametros totales, el modelo se posiciona en la categoria de modelos de tamano medio-grande, adecuado para despliegues en infraestructura con GPU de gama alta o configuraciones multi-GPU. La disponibilidad de cuantizaciones GGUF desde Q2_K hasta Q8_0 permite adaptar el modelo a distintos presupuestos de memoria, desde entornos con alrededor de 13,4 GB de VRAM hasta configuraciones de 37,9 GB.

La relevancia actual de este modelo radica en su especializacion como reward model y judge para el dominio de novelas web, un nicho donde los modelos generalistas suelen carecer de criterios de evaluacion especificos. La licencia Apache 2.0 y su compatibilidad con endpoints y vLLM lo hacen atractivo para integraciones en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen 3.5 MoE (Mixture of Experts) |
| Parametros totales | 35.505.251.456 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); modelo base en bf16 |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen 3.5 MoE, una variante de transformer con mezcla de expertos. La informacion disponible indica que el modelo ha pasado por un proceso de quantisation-aware training (QAT), lo que implica que el entrenamiento considero la cuantizacion para preservar la calidad en formatos comprimidos. El modelo base se distribuye en bf16 y soporta vLLM para inferencia de alto rendimiento.

No se dispone de datos detallados sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card del modelo base no esta incluida en la informacion proporcionada, por lo que estos aspectos quedan como no disponibles. La presencia de archivos mmproj (multi-modal supplement) sugiere soporte para capacidades multimodales, aunque no se detalla el tipo de modalidad adicional.

## Capacidades

- Evaluacion y juicio de textos narrativos (judge model): el modelo esta disenado para emitir juicios o valoraciones sobre contenido de novelas web.
- Modelo de recompensa (reward model): puede asignar puntuaciones de calidad o preferencia a respuestas o fragmentos de texto.
- Modelo de decision (decision model): orientado a tomar decisiones estructuradas dentro de flujos de evaluacion.
- Generacion de texto conversacional: soporta interacciones multi-turno en formato conversacional.
- Capacidades multilingues: chino (zh) e ingles (en).
- Soporte multimodal: la presencia de archivos mmproj indica capacidad de procesamiento multimodal, aunque no se especifica el tipo exacto.
- Compatibilidad con tool calling y agentes: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion automatica de novelas web: el modelo puede actuar como judge para puntuar capitulos o fragmentos narrativos generados por otros modelos, comparando calidad, coherencia y estilo dentro del dominio de la novela web. Su especializacion en este nicho lo hace mas adecuado que modelos generalistas para esta tarea.
- Sistemas de recomendacion con reward model: integrado como reward model en pipelines de RLHF o DPO, el modelo puede puntuar respuestas generadas por un modelo de lenguaje para guiar el ajuste fino hacia contenido de mayor calidad narrativa.
- Filtrado de contenido en plataformas editoriales: el modelo puede evaluar y clasificar textos enviados por autores o generados automaticamente, asignando puntuaciones de calidad o adecuacion antes de su publicacion.
- Generacion asistida de ficcion: con capacidades conversacionales en chino e ingles, el modelo puede asistir a escritores en la generacion de borradores, continuaciones o variaciones de escenas dentro del dominio de la novela web.
- Control de calidad en pipelines de generacion de contenido: integrado via vLLM o endpoints compatibles, el modelo puede actuar como verificador en un pipeline de generacion de novelas, evaluando cada salida antes de pasar a la siguiente etapa.
- Investigacion en evaluacion de modelos narrativos: investigadores pueden utilizar el modelo como referencia para estudiar sesgos, criterios de evaluacion y correlacion con juicios humanos en el dominio de la ficcion web.
- Despliegue en entornos con recursos limitados: gracias a las cuantizaciones GGUF desde Q2_K (13,4 GB) hasta Q8_0 (37,9 GB), el modelo puede ejecutarse en configuraciones de GPU consumer o servidores con VRAM moderada, facilitando su adopcion en proyectos con presupuesto limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion:
  - Q2_K: aproximadamente 13,4 GB
  - Q3_K_S: aproximadamente 15,7 GB
  - Q3_K_M: aproximadamente 17,3 GB
  - Q3_K_L: aproximadamente 18,7 GB
  - IQ4_XS: aproximadamente 19,5 GB
  - Q4_K_S: aproximadamente 20,5 GB
  - Q4_K_M: aproximadamente 21,8 GB
  - Q5_K_S: aproximadamente 24,7 GB
  - Q5_K_M: aproximadamente 25,5 GB
  - Q6_K: aproximadamente 29,3 GB
  - Q8_0: aproximadamente 37,9 GB
  - Archivos mmproj adicionales: 0,7 GB (Q8_0) y 1,0 GB (f16)
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano de las cuantizaciones, las configuraciones Q4_K_M y superiores requieren GPU con al menos 24 GB de VRAM (por ejemplo, RTX 4090, A5000) o multiples GPU. Las cuantizaciones Q2_K y Q3_K podrian caber en GPU consumer de 16 GB.
- Cabe en GPU consumer: si, en cuantizaciones bajas (Q2_K a Q3_K_L) en GPU de 16 GB o superiores. Las cuantizaciones Q4_K_M en adelante requieren GPU de 24 GB o configuraciones multi-GPU.
- Opciones de despliegue: llama.cpp (formato GGUF), vLLM (soportado segun los tags del modelo), endpoints compatibles, transformers.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. El modelo es un caso especializado (judge/reward model para novelas web) sobre arquitectura Qwen 3.5 MoE, y no se han encontrado alternativas directas documentadas en los datos disponibles.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WebNovel-JEV-35B-GGUF | 35,5B | no disponible | apache-2.0 | GGUF en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se dispone de informacion sobre sesgos evaluados. Al estar especializado en novelas web en chino e ingles, puede presentar sesgos culturales y linguisticos propios de esos dominios y idiomas.
- Riesgo de alucinacion: como todo modelo de lenguaje, existe riesgo de generar evaluaciones o juicios inconsistentes o inventados, especialmente en textos fuera de su dominio de especializacion.
- Limitaciones de contexto o idioma: solo se declaran soporte para chino e ingles; el rendimiento en otros idiomas no esta garantizado. La longitud de contexto no esta documentada, lo que supone un riesgo para tareas que requieran ventanas largas.
- Restricciones de licencia: la licencia es Apache 2.0, que permite uso comercial, modificacion y redistribucion con atribucion. No obstante, el modelo base (shiqianyan/WebNovel-JEV-35B) deberia verificarse por si tuviera condiciones adicionales no reflejadas en esta ficha.
- Caveats para produccion: el modelo es una cuantizacion estatica (no imatrix/weighted), por lo que las cuantizaciones de baja precision (Q2_K, Q3_K) pueden degradar la calidad de forma notable. Se recomienda Q4_K_M o superior para uso en produccion. La ausencia de datos de benchmarks impide garantizar el rendimiento frente a alternativas. El tamano del repo (244,5 GB) refleja la suma de todas las cuantizaciones, no el peso de una sola.

## Enlaces

- Repositorio Hugging Face (cuantizacion GGUF): https://huggingface.co/mradermacher/WebNovel-JEV-35B-GGUF
- Modelo base: https://huggingface.co/shiqianyan/WebNovel-JEV-35B
- Pagina de resumen y descargas del cuantizador: https://hf.tst.eu/model#WebNovel-JEV-35B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
