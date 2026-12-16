# dong2542107715/moondream3-preview-ascend310b

## Resumen

Este repositorio no contiene el modelo original, sino un paquete de despliegue derivado de Moondream 3 Preview, un modelo de vision-language (VLM) de tipo Mixture of Experts (MoE) con 9B parametros totales y 2B activos, desarrollado por M87 Labs (Moondream team). El objetivo del repositorio es habilitar la inferencia en el borde (edge) sobre una placa OrangePi AI Pro 20T con NPU Ascend 310B1 (23 GB de memoria unificada, CANN 8.0.0), mediante pesos cuantizados en W4A16 group32 (5,4 GB) para el modelo de texto y fp16 (0,85 GB) para el codificador de vision.

La relevancia radica en que demuestra que un VLM MoE de 9B puede ejecutarse en hardware de bajo consumo (NPU de 20 TOPS) con optimizaciones de layout de pesos (AX/Axpy-N), logrando una mejora de 11,4x en decode (de 2,39 s/token a 0,21 s/token, es decir 4,8 tok/s) manteniendo consistencia bit a bit con la linea base. Es un caso practico de portabilidad de modelos open source a aceleradores no convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE vision-language (ViT de 27 capas + transformer de texto de 24 capas) |
| Parametros totales | 9B |
| Parametros activos | 2B (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 group32 (fase intercalada) para texto; fp16 para vision |
| Idiomas soportados | ingles (en) |
| Licencia | Business Source License 1.1 (BSL 1.1), Licensor M87 Labs, Inc.; Change Date a 2 anos -> Apache 2.0. Scripts y docs en MIT |
| Formato de pesos | safetensors / snapshot del repo (6,7 GB total) con `meta.txt` y tokenizer SuperBPE `moondream/starmie-v1` |

## Arquitectura y entrenamiento

Moondream 3 Preview es un VLM MoE con 9B parametros totales y 2B activos. El repositorio derivado conserva la arquitectura original: un codificador de vision ViT de 27 capas (con atencion en CPU por conflicto entre head_dim=72 y la restriccion de matmul de 32B de la 310B1) y un transformer de texto de 24 capas. Los pesos de texto se cuantizan a W4A16 con grupos de 32 y layout AX/Axpy-N, donde los pesos se reordenan offline a `[g][w8][n]` con 4 nibbles por palabra para vectorizar el kernel de decode a lo largo de N sin arbol de reduccion. La cuantizacion de vision es fp16, ya que el repositorio oficial int4 mantiene el codificador de vision en bf16 sin cuantizar.

No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO en la informacion proporcionada. El tokenizer es SuperBPE `moondream/starmie-v1`. Se documenta soporte de decodificacion especulativa (prompt-lookup) con una tasa de aceptacion del 68,8% y una aceleracion de decode de 1,92x, aunque sin ganancia neta end-to-end.

## Capacidades

- Generacion de texto e image-text-to-text (pipeline declarado: image-text-to-text).
- Razonamiento visual basico: el ejemplo documentado responde "The circle is red." a una imagen con un circulo rojo.
- Procesamiento de imagenes con recorte simplificado de un solo window (n_crops=2), lo que limita la resolucion en imagenes grandes.
- Soporte multilingue limitado al ingles.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.
- No se documenta soporte de audio.

## Casos de uso

- Inspeccion visual en el borde: clasificacion y descripcion de imagenes en placas OrangePi AI Pro 20T sin conexion a la nube, aprovechando que el modelo cabe en 23 GB de memoria unificada con cuantizacion W4A16.
- Asistencia a personas con discapacidad visual: descripcion de escenas capturadas por camara en tiempo casi real (4,8 tok/s en decode con layout AX/Axpy-N) en un dispositivo embebido de bajo consumo.
- Control de calidad industrial en linea: verificacion de presencia y color de componentes en imagenes de produccion, con inferencia local para evitar latencia de red.
- Vigilancia y monitorizacion de espacios: generacion de alertas textuales a partir de fotogramas, integrable con sistemas de gestion en el borde.
- Prototipado de VLMs en NPU Ascend: base para desarrolladores que quieran portar modelos MoE a la 310B1 y evaluar kernels AscendC personalizados.
- Investigacion en cuantizacion y layouts de pesos: el repositorio sirve como referencia reproducible de W4A16 group32 con layout AX/Axpy-N y su impacto en throughput (11,4x en decode).
- Demo educativa de inferencia multimodal en hardware no convencional: util para cursos y talleres sobre despliegue en aceleradores Huawei.

## Benchmarks y rendimiento

| Escenario | Resultado | Tiempo |
|---|---|---|
| Decode texto (24 capas), layout por defecto | "Hello! How can I help you today?", corr 0.9996+ | 2,38 s/token |
| Decode texto, `MD3_LAYOUT=axpy` | 4,8 tok/s (consistencia bit a bit con baseline) | 0,21 s/token |
| Prefill texto (7 tokens, ACLNN) | Salida identica a decode | 9,9 s |
| Vision encoder (2 crops, 27 capas ViT) | corr≈1 frente a referencia bf16 | 40,4 s |
| Image QA (730 tokens de prefijo + 16 generados) | "The circle is red." | 145 s |
| Decodificacion especulativa (prompt-lookup) | Aceptacion 68,8%, decode 1,92x | Sin ganancia neta end-to-end |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 6,7 GB en disco (5,4 GB texto W4A16 + 0,85 GB vision fp16); cabe en los 23 GB de memoria unificada de la OrangePi AI Pro 20T.
- GPU/NPU recomendados: Ascend 310B1 (OrangePi AI Pro 20T, CANN 8.0.0) es el unico hardware validado. No se documenta soporte en GPU NVIDIA (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU consumer: no disponible (no se ha validado en GPU).
- Opciones de despliegue: motor propio `md3_engine` en C++ con operadores AscendC, compilado desde el repositorio GitHub `dong-12345/moondream3_310b` (MIT). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decode 0,21 s/token (4,8 tok/s) con layout AX/Axpy-N; prefill 9,9 s para 7 tokens; image QA completa 145 s; vision encoder 40,4 s.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros VLMs en la informacion proporcionada. El modelo base (Moondream 3 Preview) compite en la categoria de VLMs MoE de ~9B, pero no se han incluido resultados de benchmarks ni especificaciones de alternativas en el material disponible.

## Limitaciones y advertencias

- El repositorio es un derivado no oficial: los pesos son una conversion cuantizada de Moondream 3 Preview y siguen sujetos a BSL 1.1, no a MIT ni Apache.
- Restriccion comercial: BSL 1.1 permite uso en produccion salvo que se ofrezca el modelo como producto hosted o embedded que compita con las versiones de pago de M87 Labs. Uso interno organizacional no se considera oferta competitiva. Contacto para licencias comerciales: contact@m87.ai.
- La licencia cambia a Apache 2.0 dos anos despues de la primera publicacion de la version.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no documentado; el ejemplo de QA visual es correcto pero no hay evaluacion sistematica.
- Limitaciones de contexto e idioma: solo ingles; longitud de contexto no disponible.
- Limitaciones tecnicas documentadas por el autor: (1) el vision encoder tiene desviacion acumulada f16 frente a la referencia bf16 (semantica correcta en QA); (2) la atencion de vision corre en CPU por conflicto de head_dim=72 con la restriccion de matmul de 32B de la 310B1; (3) recorte de imagen simplificado con n_crops=2, perdiendo resolucion en imagenes grandes; (4) solo validado en OrangePi AI Pro 20T + CANN 8.0.0.
- El rendimiento end-to-end en image QA (145 s) puede ser demasiado lento para aplicaciones interactivas en tiempo real.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere una validacion comunitaria muy limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dong2542107715/moondream3-preview-ascend310b
- Repositorio oficial de Moondream 3 Preview: https://huggingface.co/moondream/moondream3-preview
- Licencia oficial (BSL 1.1): https://huggingface.co/moondream/moondream3-preview/blob/main/LICENSE
- Codigo de despliegue (MIT): https://github.com/dong-12345/moondream3_310b
- Codigo y documentacion del layout AX/Axpy-N: https://github.com/dong-12345/qwen38-27B-ascendc
- Contacto para licencias comerciales: contact@m87.ai
