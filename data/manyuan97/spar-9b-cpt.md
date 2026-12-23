# manyuan97/SPAR-9B-CPT

## Resumen

SPAR-9B-CPT es un checkpoint de continuo preentrenamiento encarnado (embodied continual pre-training, CPT) desarrollado por Meituan Robotics sobre el backbone Qwen/Qwen3.5-9B, con 9.409.813.744 parametros. El modelo se presenta como la etapa 1 de la familia SPAR, descrita en el informe tecnico "Scaling Native Robot Use in Foundation Models from Pre-Training to Real-Time Deployment" (arXiv:2612.22941), y esta orientado a robótica, agentes de uso de robot (robot-use-agent) y IA encarnada, manteniendo tambien capacidades de vision-lenguaje (pipeline image-text-to-text).

La propuesta tecnica clave es que el backbone no se modifica estructuralmente: conserva las 24 capas Gated DeltaNet y 8 capas de atencion completa de Qwen3.5-9B, sin cabezas de accion adicionales ni cirugia de vocabulario. El entrenamiento se realizo sobre aproximadamente 45.000 millones de tokens conjuntos robot-VLM, con una mezcla estratificada por pasos del 35% robot y 65% VLM, empaquetado BFD a 16K y una tasa de aprendizaje del ViT fijada en eta_ViT = 0.25 * eta_LLM, incluyendo un annealing cinematico en dos etapas sobre 7 morfologias de robot reales (~500.000 trayectorias reales, ~16.000 millones de tokens de robot unicos).

Su relevancia actual radica en que demuestra que un VLM generico de 9B puede adquirir competencias de control robotico nativo mediante preentrenamiento continuo a gran escala sin rediseñar la arquitectura, y sirve como inicializacion para la etapa posterior SPAR-9B-CoSFT. La licencia Apache 2.0 facilita su adopcion comercial e investigadora.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Qwen3.5 (24 capas Gated DeltaNet + 8 capas de atencion completa), sin cabezas de accion ni modificacion de vocabulario |
| Parametros totales | 9.409.813.744 (~9,4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (max-model-len usado en el ejemplo de despliegue con vLLM); no se especifica la longitud nativa maxima del backbone |
| Tipos de cuantizacion | No disponible (el ejemplo oficial usa bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda sin cambios el backbone Qwen/Qwen3.5-9B, una arquitectura hibrida que combina 24 capas Gated DeltaNet (atencion lineal con estado recurrente) con 8 capas de atencion completa, lo que reduce el coste de contexto largo frente a un transformer denso clasico. No se anaden cabezas de accion ni se modifica el vocabulario, de modo que el control robotico se expresa a traves de la generacion de texto/JSON del propio VLM.

El entrenamiento corresponde a la etapa 1 (CPT encarnado) y se realizo sobre aproximadamente 45.000 millones de tokens conjuntos robot-VLM, con una proporcion estratificada por pasos de 35% robot y 65% VLM, empaquetado BFD a 16K y eta_ViT = 0.25 * eta_LLM. Los datos de robot provienen de 7 morfologias reales, con unas 500.000 trayectorias reales y unos 16.000 millones de tokens de robot unicos. Se aplico un annealing cinematico en dos etapas, de amplio a alineado. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto y vision-lenguaje (pipeline image-text-to-text) sobre el backbone Qwen3.5-9B.
- Control robotico nativo expresado como texto/JSON estructurado, sin cabezas de accion dedicadas.
- Razonamiento multimodal y uso de agente de robot (robot-use-agent) en bucle cerrado, segun la evaluacion LIBERO mencionada en la model card.
- Inferencia "zero-CoT Fast": la model card indica que se puede hacer prefill hasta los dos puntos de apertura de coordenada (funcion build_bpe_safe_json_prefill en spar.protocol) sin espacios finales, para que la tokenizacion BPE de numeros negativos coincida con el entrenamiento.
- Soporte de despliegue compatible con endpoints y con vLLM (--enable-prefix-caching, --max-model-len 32768).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no se documenta explicitamente; el control se realiza via salida JSON estructurada.
- Modo thinking: no documentado.

## Casos de uso

- Control de manipulacion en bucle cerrado (LIBERO): el modelo se evalua con el script examples/eval/eval_libero.sh contra un endpoint vLLM, generando comandos de accion en JSON a partir de observaciones imagen-texto; es adecuado porque el CPT sobre trayectorias reales alinea la salida con acciones de robot.
- Servido en tiempo real en una unica GPU RTX 5090D: la model card incluye un stack de serving para esa GPU con vLLM y bfloat16, pensado para despliegue de baja latencia en robotica.
- Inicializacion para fine-tuning posterior (SPAR-9B-CoSFT): el checkpoint sirve como punto de partida de la etapa 2; la model card afirma que mas que duplica el resultado de RoboDojo-2 frente a la inicializacion desde Base.
- Agente de robot multi-paso: al conservar el backbone VLM completo, puede razonar sobre escenas y planificar secuencias de acciones antes de emitir coordenadas, usando el modo zero-CoT Fast para reducir latencia.
- Investigacion en IA encarnada: como checkpoint CPT reproducible con licencia Apache 2.0 y codigo en GitHub, permite estudiar el efecto del preentrenamiento continuo robot-VLM sobre 7 morfologias.
- Evaluacion VLM general: mantiene un 70,7-70,9% en el conjunto de 16 benchmarks VLM (pre-SFT), por lo que puede usarse tambien en tareas VLM estandar ademas de robotica.
- Prototipado de pipelines de robot-use-agent con salida JSON: la funcion build_bpe_safe_json_prefill facilita integrar la generacion de coordenadas en pipelines deterministas.

## Benchmarks y rendimiento

| Benchmark | SPAR-9B-CPT | Qwen3.5-9B Base | Diferencia |
|---|---|---|---|
| 16-Benchmark VLM (Pre-SFT) | 70,7-70,9% | 68,16% | +2,6 pp |
| Downstream Transfer (RoboDojo-2, via SPAR-9B-CoSFT) | Mas que duplica la inicializacion desde Base | Referencia | No cuantificado en la informacion disponible |

No se han publicado en la informacion disponible resultados detallados por benchmark individual (MMLU, HumanEval, GSM8K, etc.) ni cifras de LIBERO.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 18,8 GB solo de pesos (tamano del repo), por lo que se necesita una GPU con al menos ~20-24 GB de VRAM para el modelo sin cuantizar; con contexto de 32K y cache KV la huella aumenta.
- GPU recomendadas: la model card menciona explicitamente un stack de serving en una unica RTX 5090D; para produccion son adecuadas A100 40/80 GB, H100 o GPUs consumer de 24 GB o mas.
- Cabe en GPU consumer: si, en GPUs de 24 GB o superiores (por ejemplo RTX 4090/5090) en bfloat16 con contexto moderado; en GPUs de 16 GB requeriria cuantizacion, no documentada oficialmente.
- Opciones de despliegue: vLLM (ejemplo oficial con --dtype bfloat16 --enable-prefix-caching --max-model-len 32768), el stack de serving RTX 5090D del repo SPAR, y transformers como libreria base. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card menciona inferencia "zero-CoT Fast" para reducir latencia, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SPAR-9B-CPT | ~9,4B | 32.768 (configurado en serving) | VLM + robot-use-agent (CPT encarnado) | Apache 2.0 | Hugging Face (manyuan97/SPAR-9B-CPT) |
| Qwen/Qwen3.5-9B | ~9,4B | No disponible en esta ficha | VLM generico base | No disponible en esta ficha | Hugging Face |
| SPAR-9B-CoSFT | No disponible | No disponible | Etapa 2 de SPAR (post-SFT) | No disponible | Coleccion manyuan97/spar en Hugging Face |

La comparativa directa con otros VLM roboticos de tamano similar no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de etapa 1 (CPT), no un modelo final afinado para instrucciones; para tareas de agente se recomienda la etapa SPAR-9B-CoSFT.
- La evaluacion publicada se limita al conjunto agregado de 16 benchmarks VLM y a la transferencia inicial; no hay cifras por tarea ni de LIBERO en la informacion disponible.
- Riesgo de alucinacion en la generacion de coordenadas y comandos JSON: la model card advierte de que la tokenizacion BPE de numeros negativos depende de no dejar espacios finales en el prefill, lo que puede provocar errores si no se usa la utilidad oficial.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no disponibles; el backbone Qwen3.5-9B no detalla idiomas en esta ficha.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero no se documentan las condiciones del backbone base Qwen3.5-9B en la informacion proporcionada.
- Caveat de produccion: el ejemplo de serving fija max-model-len 32768; superar ese contexto no esta validado en la documentacion disponible.
- El modelo no define cabezas de accion: el control depende de la fidelidad de la salida textual/JSON, lo que introduce fragilidad en entornos ruidosos.

## Enlaces

- Hugging Face: https://huggingface.co/manyuan97/SPAR-9B-CPT
- Project Page: https://manyuan97.github.io/spar/
- arXiv: https://arxiv.org/abs/2612.22941
- Paper PDF: https://github.com/manyuan97/spar/blob/main/assets/paper/SPAR_Technical_Report.pdf
- GitHub: https://github.com/manyuan97/spar
- Coleccion en Hugging Face: https://huggingface.co/collections/manyuan97/spar
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
