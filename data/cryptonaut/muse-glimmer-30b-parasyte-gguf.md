# cryptonaut/Muse-Glimmer-30B-Parasyte-GGUF

## Resumen

Muse-Glimmer-30B-Parasyte-GGUF es una cuantizacion GGUF de alta precision del modelo Muse-Glimmer-30B-uncensored, a su vez una version abliterated (sin mecanismos de rechazo) del Muse-Glimmer-30B de Meta, publicado bajo licencia Apache-2.0. El trabajo corre a cargo del usuario cryptonaut, que aplica una receta de cuantizacion por tensor denominada "Parasyte K_P" sobre los pesos F16 originales. El modelo resuelve el problema de desplegar un LLM denso de casi 28.000 millones de parametros con contexto muy largo en una unica GPU de consumo de 32 GB, manteniendo una fidelidad numerica alta en las rutas sensibles a error.

La arquitectura es un transformer denso `muse_glimmer` de 52 bloques, con hidden size 6656, intermediate 19968, GQA con 32 cabezas de query y 2 de KV, head_dim 128, capas de atencion con ventana deslizante y logit softcap. El autor parchea la longitud de contexto declarada de 131.072 a 262.144 tokens (rango nativo de rope). Incluye ademas un sidecar de decodificacion especulativa (DFlash) y una torre de vision en un fichero mmproj separado, lo que permite entrada multimodal.

La relevancia actual del modelo es doble: por un lado demuestra una estrategia de cuantizacion mixta (Q8_0 en atencion, FFN down y LM head; F32 en todas las normas; Q6_K en el bulk de la FFN) que evita el uso de imatrix; por otro, su enfoque "uncensored" y su contexto de 256K lo orientan a flujos agenticos y conversacionales donde el modelo base aplicaria rechazos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso `muse_glimmer`, 52 bloques |
| Parametros totales | 27.854.794.240 (nominal 30B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (parcheada desde 131.072 nativos) |
| Tipos de cuantizacion | Receta mixta por tensor: Q8_0 (314 tensores), F32 (313 normas), Q6_K (104 tensores FFN); 7,5397 bpw solo pesos. Sidecars: Q8_0 y Q4_0; mmproj Q8_0 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (731 tensores, 24,462 GiB en disco) |
| Hidden size | 6656 |
| Intermediate size | 19968 |
| Cabezas de atencion | GQA, 32 Q / 2 KV, head_dim 128 |
| Plantilla de chat | ATEM embebida en metadatos del GGUF |
| Muestreo recomendado | temp 1.0, top_k 64, top_p 0.95 |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 bloques con atencion por grupos (GQA) de 32 cabezas de query y solo 2 de clave/valor, lo que reduce drasticamente el coste de cache KV en contextos largos. Incorpora capas de atencion con ventana deslizante (sliding-window attention) y logit softcap, dos mecanismos habituales para estabilizar el entrenamiento y controlar la distribucion de logits en generacion. La torre de vision se distribuye por separado como fichero mmproj (809 tensores, 1,912 GiB), lo que confirma que el modelo original admite entrada multimodal.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original de Meta, ni en la version abliterated de TrevorJS. La innovacion tecnica destacable de esta ficha no esta en el entrenamiento sino en la cuantizacion: la receta Parasyte K_P asigna precision por tipo de tensor en lugar de aplicar un unico tipo global. Las rutas sensibles a error (atencion, FFN down, LM head, embedding) se mantienen en Q8_0; todas las normas en F32; y el bulk de la FFN (gate/up, la mayoria de parametros) en Q6_K. No se emplea imatrix, con el argumento de que a partir de 6 bits por elemento la asignacion por tensor ya absorbe el error. El autor anade ademas un sidecar de decodificacion especulativa DFlash (2,6B parametros) con `n_max 7` como ajuste recomendado, y una plantilla ATEM embebida que permite tool calling y prompts de razonamiento sin configuracion extra.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 262.144 tokens.
- Razonamiento guiado por system prompt con niveles low / medium / high / xhigh.
- Tool calling y function calling, gracias a la plantilla ATEM embebida en el GGUF.
- Flujos agenticos y razonamiento multi-paso (el modelo base se describe como agentic).
- Entrada de vision al cargar el fichero mmproj Q8_0 (809 tensores).
- Decodificacion especulativa mediante sidecar DFlash, con ajuste recomendado `n_max 7`.
- Capacidades multilingues: solo ingles declarado.
- Modo "uncensored": la abliteration elimina los rechazos del modelo original, lo que permite respuestas sobre temas que el modelo base bloquearia.

## Casos de uso

- Atencion al cliente automatizada: el contexto de 262.144 tokens permite mantener historiales de conversacion muy largos o inyectar bases de conocimiento completas sin truncar, algo util en soporte tecnico multi-sesion.
- Agentes autonomos con tool calling: la plantilla ATEM embebida y el soporte de function calling permiten integrar el modelo en pipelines de agentes que consultan APIs, ejecutan codigo o navegan, sin configuracion adicional en llama.cpp.
- Analisis de documentos extensos: con 256K de contexto y torre de vision, se pueden procesar contratos, informes o expedientes completos junto con imagenes escaneadas en una sola pasada.
- Generacion de codigo en produccion: el modelo puede integrarse en asistentes de IDE o pipelines de CI/CD que requieran explicaciones tecnicas sin filtros de contenido, apoyandose en el sidecar DFlash para reducir latencia.
- Investigacion sobre alineacion y seguridad: al ser una version abliterated, sirve para estudiar el comportamiento del modelo sin rechazos, comparar respuestas frente al original y analizar sesgos residuales.
- Despliegue en estacion de trabajo unica: con 24,46 GiB de pesos y una GPU de 32 GB (RTX 5090), el modelo cabe con contexto completo y ofrece unas 220 t/s de decodificacion, adecuado para prototipado local sin infraestructura cloud.
- Procesamiento multimodal por lotes: la torre de vision Q8_0 permite clasificar o describir imagenes en flujos de documentacion tecnica o moderacion de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de rendimiento medido es la velocidad de decodificacion reportada por el autor: aproximadamente 220 t/s con el sidecar DFlash Q8_0 y `n_max 7`, sobre una RTX 5090 con offload completo.

| Metrica | Valor | Condiciones |
|---|---|---|
| Decodificacion | ~220 t/s | RTX 5090, offload completo, DFlash Q8_0, n_max 7 |
| Tamano en disco (cerebro) | 24,462 GiB | 7,5397 bpw solo pesos |
| Tamano en disco (DFlash Q8_0) | 2,545 GiB | 8,5 bpw |
| Tamano en disco (DFlash Q4_0) | 1,352 GiB | 4,5 bpw |
| Tamano en disco (mmproj) | 1,912 GiB | Q8_0 + F32 |

## Requisitos de hardware

- VRAM estimada para inferencia: 24,46 GiB solo para los pesos del cerebro; sumando el sidecar DFlash Q8_0 (2,55 GiB) y el mmproj (1,91 GiB) se superan los 28 GiB, por lo que se recomienda una GPU de 32 GB para contexto completo.
- GPU recomendadas: RTX 5090 (32 GB) es el objetivo declarado por el autor; tambien encaja en A100 40 GB, H100 80 GB o RTX 6000 Ada. En GPUs de 24 GB habria que reducir contexto o prescindir del sidecar y del mmproj.
- Cabe en GPU de consumo: si, en RTX 5090 con 32 GB y offload completo; en RTX 4090 (24 GB) no cabe el cerebro completo con contexto largo sin cuantizacion adicional o particionado.
- Opciones de despliegue: llama.cpp build b10353 o superior (commit `62bf73d25`, PR #26841); `llama-server` con `-ngl 999`. No se menciona soporte en vLLM, TGI u Ollama.
- Latencia y throughput: ~220 t/s de decodificacion en RTX 5090 con DFlash Q8_0 y `n_max 7`; no se reporta throughput de prefill ni latencia de primer token.
- El sidecar DFlash Q4_0 (1,35 GiB) es la opcion de baja VRAM; el port DFlash2 de z-lab / Inco AI (1,53 GiB) es una alternativa A/B.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo ni de comparativas publicadas por el autor, por lo que la comparacion se limita a parametros y contexto.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Muse-Glimmer-30B-Parasyte-GGUF | 27,85B densos | 262.144 | Apache-2.0 | GGUF |
| Muse-Glimmer-30B (base Meta) | ~30B densos | 131.072 | Apache-2.0 | safetensors |
| Muse-Glimmer-30B-uncensored (TrevorJS) | ~30B densos | 131.072 | Apache-2.0 | safetensors F16 |

No disponible para modelos de otros fabricantes con los que comparar rendimiento, al no haberse publicado resultados de benchmarks.

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de rechazos implica que puede generar contenido danino, sesgado o inapropiado sin filtros; requiere moderacion externa en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como todo LLM denso de este tamano, puede inventar datos, especialmente en contextos muy largos.
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta verificado y probablemente sea inferior.
- Contexto: los 262.144 tokens son un parche del autor sobre los 131.072 declarados por la fuente; el comportamiento mas alla del rango nativo de rope no esta validado masivamente.
- Licencia Apache-2.0 permite uso comercial, pero la condicion "uncensored" traslada al desplegador la responsabilidad legal y etica del contenido generado.
- Dependencia de version: requiere llama.cpp b10353 o superior; builds anteriores rechazan el fichero con `unknown model architecture: 'muse-glimmer'`.
- El modelo base y la version uncensored no documentan dataset de entrenamiento ni fases de alineacion, lo que dificulta auditar sesgos.
- El rendimiento de ~220 t/s esta medido en una unica configuracion (RTX 5090, DFlash Q8_0, n_max 7); en otros hardware o sin sidecar sera notablemente menor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/cryptonaut/Muse-Glimmer-30B-Parasyte-GGUF
- Modelo fuente uncensored: https://huggingface.co/TrevorJS/Muse-Glimmer-30B-uncensored
- Repositorio llama.cpp (soporte `muse-glimmer`, PR #26841, commit `62bf73d25`): no disponible como enlace directo en la informacion proporcionada
- Pagina de soporte del autor (RTX 5090 FUND): https://throne.com/plaguekind/item/073bace1-2e1a-4492-95e6-024b4da6459b
