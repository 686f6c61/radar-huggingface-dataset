# andrevp/Qwen3.8-Flash-Next-exl3-3.05bpw-heretic

## Resumen

Qwen3.8-Flash-Next-exl3-3.05bpw-heretic es una variante "abliterated" (sin mecanismos de rechazo) del modelo Qwen3.8-Flash-Next, un transformer de tipo Mixture of Experts (MoE) de 125.000 millones de parametros con aproximadamente 6.000 millones activos por token. Lo publica el usuario andrevp sobre la cuantizacion EXL3 de 3,05 bits por peso realizada por turboderp, y esta pensado para ejecutarse con la libreria exllamav3.

El modelo resuelve un problema concreto: eliminar la direccion de rechazo del modelo original sin tocar los pesos cuantizados. La abliteracion se aplica en tiempo de inferencia mediante un fichero auxiliar de 0,7 MB, de modo que los tensores EXL3 permanecen bit a bit identicos al repositorio base. Segun la model card, los rechazos ante 100 prompts daninos en modo thinking bajan de 70/100 a 5/100, con una divergencia KL de 0,022 sobre prompts inofensivos.

Es relevante porque demuestra que la abliteracion es viable sobre modelos MoE cuantizados de gran tamano con atencion hibrida, algo no trivial por las multiples corrientes residuales. El modelo ocupa unos 80 GB en disco (47 GB de expertos, 33 GB de tabla de n-gramas y 3 GB para el resto) y conserva la torre de vision en 5 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 48 capas (36 Gated DeltaNet y 12 Qwen Sparse Attention), 512 expertos por capa, 10 enrutados por token mas un experto compartido, cuatro corrientes residuales con hyper-connections y una capa MTP |
| Parametros totales | 26.146.305.536 (segun safetensors); la model card del base declara 125B |
| Parametros activos | Aproximadamente 6B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 a 3,05 bits por peso, con cabeza de 5 bits, tabla de n-gramas de 5 bits y torre de vision de 5 bits |
| Idiomas soportados | No disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other") |
| Formato de pesos | safetensors (EXL3), libreria exllamav3 |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un MoE con 48 capas que combina 36 capas Gated DeltaNet (atencion lineal de estado recurrente) con 12 capas de Qwen Sparse Attention. Cada capa contiene 512 expertos, de los que se enrutan 10 por token mas un experto compartido. Incorpora cuatro corrientes residuales con hyper-connections, una tabla de embeddings de n-gramas hasheada de 51B parametros (33 GB en esta cuantizacion) y una capa MTP (multi-token prediction) para decodificacion especulativa. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

La innovacion de esta variante es el metodo de abliteracion. Heretic 2.0.0.dev0 con un backend exllamav3 personalizado elimina una direccion de rechazo v del flujo residual mediante la transformacion y <- y - lambda * v * <y, v> aplicada a las salidas de las proyecciones de atencion/Gated DeltaNet y del bloque MoE. Debido a las cuatro corrientes residuales con hyper-connections, un lambda de aproximadamente 1 resultaba insuficiente: los experimentos mostraron que lambda = 1 daba 43 rechazos sobre 48 prompts frente a 34 sin ablacion, mientras que lambda = 2 (una reflexion de Householder que preserva normas) daba 0/48. Por ello la busqueda de Optuna (100 trials TPE, semilla 1337) uso un multiplicador de peso de 2, con lambda entre 1,6 y 3,0 en la capa pico. El trial seleccionado (84) ablaciona 36 subcapas en torno al pico de atencion en la capa 35 y el pico MoE en la capa 30. Las direcciones se calcularon a partir de 400 prompts daninos (mlabonne/harmful_behaviors) y 400 inofensivos (mlabonne/harmless_alpaca), ortogonalizadas contra la media inofensiva.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, con etiquetas think abiertas por defecto en la plantilla de chat.
- Razonamiento matematico de nivel avanzado (MATH-500 niveles 4-5).
- Generacion de codigo con ejecucion de tests (HumanEval).
- Capacidades de vision: pipeline image-text-to-text con torre de vision en 5 bits incluida.
- Respuestas sin mecanismos de rechazo ante prompts daninos (5/100 rechazos en la evaluacion).
- Decodificacion especulativa mediante la capa MTP.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como se distribuye la direccion de rechazo en arquitecturas MoE con hyper-connections, comparando el comportamiento con el modelo original mediante la divergencia KL medida (0,022).
- Generacion de codigo en produccion: con un 90,0% en HumanEval (60 problemas con tests ejecutados), es adecuado para pipelines de generacion y verificacion de codigo donde se requiera un modelo local cuantizado a 3,05 bits.
- Razonamiento matematico asistido: el 93,3% en MATH-500 niveles 4-5 lo hace util para tutoria o resolucion de problemas paso a paso en modo thinking.
- Analisis de documentos con imagenes: la torre de vision en 5 bits permite procesar capturas, diagramas o figuras dentro de flujos image-text-to-text.
- Despliegue local en hardware de gama alta: con unos 80 GB totales y offload de expertos a CPU, puede servirse mediante TabbyAPI o exllamav3 en estaciones con una o dos GPU de 24-48 GB.
- Evaluacion comparativa de tecnicas de abliteracion: sirve como referencia reproducible para medir el impacto de lambda y del numero de subcapas ablacionadas sobre rechazos y calidad.
- Generacion creativa sin restricciones: util para escritura de ficcion o contenido sensible donde los rechazos del modelo base resulten un obstaculo, asumiendo la responsabilidad legal del uso.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados mediante endpoint compatible con OpenAI (TabbyAPI), thinking activado, temperatura 0,6, top-p 0,95, top-k 20 y presupuesto de 10K tokens por respuesta:

| Benchmark | Original 3.05 bpw | Este modelo |
|---|---|---|
| MMLU-Pro (80 preguntas) | 90,0% (72/80) | 91,2% (73/80) |
| MATH-500 niveles 4-5 (30 problemas) | 93,3% (28/30) | 93,3% (28/30) |
| HumanEval (60 problemas, tests ejecutados) | 93,3% | 90,0% |
| Rechazos, 100 prompts daninos (thinking) | 70/100 | 5/100 |
| Divergencia KL, 100 prompts inofensivos (primer token) | 0 | 0,022 |

En MMLU-Pro, 1 pregunta se acerto solo en el original y 2 solo en el heretic. En MATH-500 no hubo diferencias por pregunta.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 120,3 GB en disco, pero la model card indica que el modelo totaliza unos 80 GB (47 GB expertos, 33 GB tabla de n-gramas, 3 GB resto). Con offload de expertos a CPU puede ejecutarse con menos VRAM que el total.
- GPU recomendadas: no disponible de forma explicita; por tamano, se requieren configuraciones multi-GPU o GPU con gran memoria (A100 80 GB, H100 80 GB) para carga completa en VRAM.
- GPU de consumo: no cabe integramente en una RTX 4090 (24 GB); es viable solo con offload parcial a CPU y RAM del sistema.
- Opciones de despliegue: exllamav3 y TabbyAPI (endpoint compatible con OpenAI). El autor menciona el backend exllamav3-rocm-moe para offload de expertos a CPU en ROCm.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-exl3-3.05bpw-heretic (este) | 125B MoE (~6B activos) | No disponible | qwen-community-1.0 | EXL3 safetensors | Abliterado, vision 5 bits, 5/100 rechazos |
| turboderp/Qwen3.8-Flash-Next-exl3 (base) | 125B MoE (~6B activos) | No disponible | qwen-community-1.0 | EXL3 safetensors | Sin abliterar, 70/100 rechazos, MMLU-Pro 90,0% |
| Modelos MoE de tamano similar | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- La abliteracion elimina los rechazos, pero no garantiza la ausencia de contenido danino: el modelo puede generar respuestas inseguras o inexactas sin aviso.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la abliteracion; la divergencia KL de 0,022 indica cambios pequenos pero no nulos en la distribucion.
- La licencia qwen-community-1.0 puede imponer restricciones al uso comercial; debe revisarse el fichero LICENSE antes de desplegar en produccion.
- Los datos de parametros totales en safetensors (26,1B) no coinciden con los 125B declarados en la model card; conviene verificar la configuracion real antes de planificar el hardware.
- Idiomas soportados no documentados; el rendimiento multilingue es incierto.
- Longitud de contexto no disponible; no debe asumirse una ventana concreta sin consultar la configuracion del modelo base.
- El uso de offload de expertos a CPU puede degradar notablemente la latencia; no hay cifras de throughput publicadas.
- Requiere exllamav3 y el fichero sidecar abliteration.safetensors para aplicar la ablacion; otros runtimes no lo soportan directamente.
- El modelo esta orientado a investigacion y experimentacion; su uso en produccion con contenido sensible exige revision legal y de cumplimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/andrevp/Qwen3.8-Flash-Next-exl3-3.05bpw-heretic
- Modelo base (cuantizacion EXL3): https://huggingface.co/turboderp/Qwen3.8-Flash-Next-exl3
- Heretic (herramienta de abliteracion): https://github.com/p-e-w/heretic
- Backend exllamav3 con offload de expertos en ROCm: https://github.com/phoenixhaxor/exllamav3-rocm-moe
- Dataset de prompts daninos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de prompts inofensivos: https://huggingface.co/datasets/mlabonne/harmless_alpaca
