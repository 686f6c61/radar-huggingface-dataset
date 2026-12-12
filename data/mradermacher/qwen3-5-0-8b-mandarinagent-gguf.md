# mradermacher/Qwen3.5-0.8B-MandarinAgent-GGUF

## Resumen

Qwen3.5-0.8B-MandarinAgent-GGUF es una coleccion de cuantizaciones estaticas en formato GGUF del modelo TheSlavvv/Qwen3.5-0.8B-MandarinAgent, publicada por el usuario mradermacher. El modelo subyacente es un ajuste fino de la familia Qwen3.5 de Alibaba, con 752.393.024 parametros reales (segun los pesos en safetensors), orientado a tareas de codigo y flujos agenticos, y etiquetado como "abliterated" (una tecnica de modificacion de pesos que elimina direcciones de rechazo en el espacio de activaciones). Esta publicacion no entrena ni modifica el modelo: solo lo convierte a GGUF en multiples niveles de cuantizacion para facilitar su ejecucion en hardware de consumo.

La relevancia de esta ficha es practica: permite desplegar un modelo de menos de 1.000 millones de parametros en CPU o GPU de gama baja mediante llama.cpp u Ollama, con tamanos de archivo que van desde 0,5 GB (Q2_K) hasta 1,6 GB (f16). El repo ocupa 7,8 GB en total porque incluye todas las variantes de cuantizacion y los suplementos multimodales (mmproj) en Q8_0 y f16, lo que sugiere que el modelo base incorpora capacidades de vision.

No se dispone de informacion sobre la longitud de contexto, la composicion del dataset de entrenamiento ni resultados de benchmarks en la informacion proporcionada. La model card del cuantizador es puramente tecnica y remite al modelo original para detalles de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5; presumiblemente transformer decoder-only, no confirmado) |
| Parametros totales | 752.393.024 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (segun metadatos; el nombre "MandarinAgent" sugiere orientacion a mandarin, no confirmado en la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Por el nombre y la familia (Qwen3.5) se infiere un transformer decoder-only, pero no se confirma en la documentacion proporcionada. El modelo base TheSlavvv/Qwen3.5-0.8B-MandarinAgent es un ajuste fino del Qwen3.5-0.8B original, etiquetado como "abliterated", lo que implica una modificacion de los pesos para eliminar la direccion de rechazo en el espacio de activaciones, reduciendo la probabilidad de respuestas negativas ante ciertas peticiones. Esta tecnica no cambia la arquitectura ni el numero de parametros, solo la distribucion de los pesos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Las etiquetas "coding" y "agentic" indican que el ajuste fino se oriento a generacion de codigo y a flujos de agente (tool calling, razonamiento multi-paso), pero no se aportan detalles cuantitativos. La presencia de archivos mmproj en el repo GGUF sugiere que el modelo base incorpora un proyector multimodal para vision, aunque no se confirma en la model card.

## Capacidades

- Generacion de texto conversacional en ingles (idioma declarado en los metadatos).
- Generacion de codigo: la etiqueta "coding" indica especializacion en tareas de programacion, aunque no se especifican lenguajes ni benchmarks.
- Capacidades agenticas: la etiqueta "agentic" sugiere soporte para tool calling y razonamiento multi-paso, no confirmado con ejemplos en la documentacion.
- Capacidades multimodales: la presencia de archivos mmproj (Q8_0 y f16) indica soporte de vision, aunque no se detalla en la model card.
- Modelo "abliterated": modifica el comportamiento de rechazo, lo que puede afectar a la utilidad en escenarios de filtrado de contenido.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" sugiere integracion con APIs tipo OpenAI.
- Soporte de plataforma Windows: etiqueta "windows" en los metadatos.
- Capacidades multilingues: no confirmadas; el unico idioma declarado es "en".

## Casos de uso

- Asistente de codigo en local: con cuantizaciones Q4_K_M (0,6 GB) o Q5_K_M (0,7 GB), el modelo puede ejecutarse en un portatil sin GPU dedicada mediante llama.cpp u Ollama, ofreciendo autocompletado y explicacion de fragmentos de codigo en entornos con requisitos de privacidad.
- Automatizacion de tareas agenticas en escritorio: la etiqueta "agentic" y el soporte de Windows sugieren su uso en scripts que invocan herramientas del sistema (ejecucion de comandos, manipulacion de archivos) mediante function calling, con la ventaja de un modelo pequeno que no requiere infraestructura cloud.
- Prototipado rapido de pipelines de IA: al ser un modelo de 0,75B parametros con licencia Apache 2.0, es adecuado para validar arquitecturas de agente y flujos de tool calling antes de migrar a modelos mayores, con un coste computacional minimo.
- Procesamiento de documentos con vision: los suplementos mmproj permiten, en teoria, pasar imagenes al modelo (por ejemplo, capturas de pantalla o diagramas) para extraer texto o describir contenido, aunque la falta de documentacion sobre el proyector limita la confianza en produccion.
- Generacion de codigo en entornos air-gapped: al ser un GGUF autonomo de menos de 1 GB, puede desplegarse en maquinas sin conexion a internet, util en entornos industriales o de defensa donde no se permite el acceso a APIs externas.
- Educacion y experimentacion: su tamano reducido permite ejecutarlo en Raspberry Pi o CPUs modestas, lo que lo hace util para ensenar conceptos de cuantizacion, inferencia local y ajuste fino sin necesidad de GPUs caras.
- Filtrado y clasificacion de contenido: la naturaleza "abliterated" puede ser contraproducente para moderacion, pero permite generar respuestas sin rechazos en tareas de redaccion tecnica o creativa donde los filtros estandar interfieren.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,5 GB (Q2_K) y 1,6 GB (f16) solo para los pesos; anadir aproximadamente 0,2-0,3 GB si se usa el proyector multimodal, mas el espacio para el contexto (no especificado).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM puede ejecutar las cuantizaciones mas bajas; una RTX 3060 o superior permite usar Q8_0 o f16 con contexto amplio. Para CPU, se recomienda un procesador con soporte AVX2.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas (GTX 1050 Ti en adelante) e incluso en iGPUs con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y cualquier runtime compatible con GGUF. La etiqueta "endpoints_compatible" sugiere compatibilidad con servidores tipo OpenAI.
- Latencia y throughput estimados: no disponibles. Para un modelo de 0,75B en Q4_K_M, es razonable esperar decenas de tokens por segundo en CPU moderna y cientos en GPU, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-MandarinAgent (este) | 752M | no disponible | Apache 2.0 | GGUF | Ajuste fino abliterated, orientado a codigo y agentes |
| Qwen2.5-0.5B | 494M | 32K (segun documentacion publica de Qwen) | Apache 2.0 | safetensors, GGUF | Modelo base generalista de Alibaba, sin ajuste agentico |
| Llama-3.2-1B | 1,24B | 128K (segun documentacion publica de Meta) | Llama 3.2 Community License | safetensors, GGUF | Mayor contexto, licencia mas restrictiva |
| SmolLM2-1.7B | 1,7B | 8K (segun documentacion publica de Hugging Face) | Apache 2.0 | safetensors, GGUF | Enfocado a eficiencia, sin capacidades agenticas declaradas |

La comparativa se basa en datos publicos de los modelos alternativos; no se dispone de benchmarks del modelo de esta ficha para contrastar rendimiento real.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al ser un ajuste fino de Qwen3.5, hereda los sesgos del modelo base, no evaluados en la informacion disponible.
- Riesgo de alucinacion: alto en modelos de menos de 1.000 millones de parametros, especialmente en tareas de razonamiento complejo o generacion de codigo extenso; no se aportan evaluaciones.
- Limitaciones de contexto o idioma: el unico idioma declarado es "en"; el nombre "MandarinAgent" sugiere capacidades en mandarin no confirmadas. La longitud de contexto no esta documentada, lo que impide planificar su uso en conversaciones largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la naturaleza "abliterated" puede entrar en conflicto con politicas de contenido de plataformas o con requisitos regulatorios (por ejemplo, en la UE, el AI Act exige evaluaciones de riesgo que este modelo no documenta).
- Caveat para produccion: la falta de benchmarks, de documentacion sobre el entrenamiento y de especificaciones de contexto hace arriesgado su despliegue en entornos productivos sin una evaluacion propia. La etiqueta "abliterated" puede generar respuestas inapropiadas en aplicaciones sensibles.
- El cuantizador indica que no hay cuantizaciones con imatrix/weighted disponibles; las cuantizaciones IQ pueden tener calidad inferior a las K-quants equivalentes en tamano.
- El repo incluye archivos mmproj, pero no se documenta como usarlos ni que tareas de vision soportan.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3.5-0.8B-MandarinAgent-GGUF
- Modelo base: https://huggingface.co/TheSlavvv/Qwen3.5-0.8B-MandarinAgent
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Qwen3.5-0.8B-MandarinAgent-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de comparacion de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
