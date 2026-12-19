# mradermacher/Yoshino-0.8B-GGUF

## Resumen

Yoshino-0.8B-GGUF es la version cuantizada en formato GGUF del modelo Yoshino-0.8B, desarrollado originalmente por yoshinoai y convertido a GGUF por mradermacher. Se trata de un modelo de lenguaje conversacional de aproximadamente 772,8 millones de parametros, disenado para tareas de razonamiento y destilado (etiquetas "reasoning" y "distill" en la model card), con soporte unicamente para ingles.

El modelo base tiene 772.845.888 parametros, lo que lo situa en la categoria de modelos pequenos (sub-1B), adecuados para ejecucion local en hardware modesto. La cuantizacion a GGUF permite desplegarlo con llama.cpp y herramientas compatibles, reduciendo el peso desde 1,7 GB en f16 hasta 0,5 GB en Q2_K. Es relevante para desarrolladores que necesitan un modelo ligero de razonamiento en ingles ejecutable en CPU o GPU consumer, aunque la informacion publica disponible sobre arquitectura, entrenamiento y rendimiento es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de 772.845.888 parametros segun metadatos del Hub) |
| Parametros totales | 772.845.888 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; ademas mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones estaticas) |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura interna del modelo base Yoshino-0.8B en la informacion disponible. Los metadatos indican que se trata de un modelo de 772.845.888 parametros con etiquetas "reasoning" y "distill", lo que sugiere un proceso de destilacion orientado a tareas de razonamiento, pero no se especifican detalles sobre el modelo profesor, el dataset de entrenamiento, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO.

La model card de la version GGUF es una plantilla estandar de mradermacher que documenta exclusivamente el proceso de cuantizacion: cuantizaciones estaticas generadas con quantize_version 2 y output_tensor_quantised 1, conversion desde formato Hugging Face. No se indica que existan cuantizaciones ponderadas o imatrix en el momento de la publicacion. La presencia de archivos mmproj (multi-modal supplement) sugiere que el modelo base podria tener componentes multimodales, aunque no se detalla su naturaleza ni capacidades.

## Capacidades

- Generacion de texto conversacional en ingles (etiqueta "conversational").
- Razonamiento, segun la etiqueta "reasoning" de la model card.
- Destilado orientado a razonamiento (etiqueta "distill"), aunque no se especifica el mecanismo.
- Posible soporte multimodal por la presencia de archivos mmproj, sin detalles disponibles sobre que modalidades cubre.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Modo thinking o etiquetas think: no disponible.

## Casos de uso

- Prototipado local de asistentes conversacionales en ingles: con cuantizaciones Q4_K_M de 0,6 GB, el modelo puede ejecutarse en portatiles sin GPU dedicada mediante llama.cpp, ideal para pruebas de concepto de chatbots.
- Razonamiento ligero en entornos con recursos limitados: la etiqueta "reasoning" sugiere aptitud para tareas de deduccion sencilla, aunque sin benchmarks publicados conviene validar el rendimiento antes de usarlo en produccion.
- Generacion de texto en aplicaciones de borde (edge): el tamano reducido (0,5-0,9 GB segun cuantizacion) permite integrarlo en dispositivos con poca memoria para tareas de autocompletado o resumenes cortos en ingles.
- Educacion y experimentacion con modelos destilados: util para investigadores que quieran estudiar el comportamiento de modelos sub-1B destilados para razonamiento sin requerir infraestructura de GPU.
- Integracion en pipelines con Ollama o llama.cpp: al estar en formato GGUF con cuantizaciones estandar, puede desplegarse directamente en estas herramientas para tareas de generacion de texto en ingles.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 cuantizaciones distintas, lo que permite medir el impacto de la cuantizacion en calidad y velocidad sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,5 GB (Q2_K) y 0,9 GB (Q8_0) para los pesos; en f16, 1,7 GB. Hay que anadir memoria para el contexto KV, no cuantificada en los datos disponibles.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM puede ejecutar las cuantizaciones Q4_K_M o Q8_0; el modelo cabe en GTX 1650, RTX 3050, RTX 4060 y superiores. En A100 o H100 funcionaria pero seria un uso sobredimensionado.
- Cabe en consumer GPU: si, practicamente en cualquier GPU moderna e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y cualquier runtime compatible con GGUF. Los archivos mmproj permiten su uso con runtimes que soporten multimodalidad GGUF (por ejemplo, llama.cpp con soporte mmproj).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Yoshino-0.8B-GGUF | 772,8 M | no disponible | en | MIT | GGUF | Destilado para razonamiento, 12 cuantizaciones |
| Qwen2.5-0.5B | 0,5 B | 32 K | multilingue | Apache 2.0 | safetensors, GGUF | Alternativa consolidada con benchmarks publicos |
| Llama-3.2-1B | 1,2 B | 128 K | multilingue | Llama 3.2 Community | safetensors, GGUF | Mayor contexto y ecosistema amplio |
| SmolLM2-360M | 360 M | 8 K | en | Apache 2.0 | safetensors, GGUF | Mas pequeno, enfocado en eficiencia |

La comparativa se basa en caracteristicas publicas conocidas de esos modelos; no hay datos de rendimiento de Yoshino-0.8B para comparar calidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser un modelo entrenado principalmente en ingles, es probable que presente sesgos culturales anglosajones.
- Riesgo de alucinacion: no cuantificado; los modelos sub-1B suelen tener mayor propension a alucinar que modelos de mayor tamano, pero no hay evaluaciones publicadas.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no esta documentada, lo que impide planificar usos con ventanas largas.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial con atribucion; sin embargo, la licencia del modelo base debe verificarse en yoshinoai/Yoshino-0.8B.
- Caveats para produccion: ausencia de benchmarks, de documentacion de arquitectura y de datos de entrenamiento; la model card es una plantilla generica de cuantizacion. No se recomienda su uso en produccion sin evaluacion propia previa.
- Las cuantizaciones Q2_K y Q3_K_M estan marcadas como de menor calidad en la model card; se recomienda Q4_K_M o superior.
- No hay cuantizaciones ponderadas/imatrix disponibles, lo que limita las opciones de optimizacion de calidad por tamano.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Yoshino-0.8B-GGUF
- Modelo base: https://huggingface.co/yoshinoai/Yoshino-0.8B
- Pagina de descarga y vision general: https://hf.tst.eu/model#Yoshino-0.8B-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Empresa de mradermacher: https://www.nethype.de/
