# junafinity/qwen38-mtp-head-fc-bf16-4bit

## Resumen

`junafinity/qwen38-mtp-head-fc-bf16-4bit` es una cabeza de borrador (drafting head) para decodificación especulativa con predicción multi-token nativa (MTP) del modelo Qwen3.8-27B, empaquetada para MLX sobre Apple Silicon. No es un modelo autónomo: es un artefacto auxiliar de 110,6 millones de parámetros que se acopla a un backbone Qwen3.8-27B para proponer tokens candidatos que el modelo grande verifica en una sola pasada. Lo desarrolla junafinity bajo la marca VeriSafe.Live, y deriva del checkpoint `EigenLabs/Qwen3.8-27B-MTP-bf16` (commit `26a328e`).

La innovación concreta es de precisión mixta: mantiene la matriz `fc` en bf16 y cuantiza las otras siete proyecciones lineales de la cabeza a 4 bits afín con grupo de 64, la misma geometría que el backbone cuantizado. El autor justifica esta decisión citando la release oficial `Qwen/Qwen3.8-27B-FP8`, que excluye `mtp.fc` de la cuantización (`modules_to_not_convert`), porque esa matriz fusiona el flujo de embeddings con el estado oculto del backbone (`concat[embed, hidden]` de 10240 a 5120) y su error se propaga a todas las posiciones de borrador.

Es relevante ahora como pieza de infraestructura para quien sirva Qwen3.8-27B en Mac: el ahorro de una verificación aceptada amortiza una pasada de verificación de aproximadamente 15,6 GB en el modelo denso de 27B, de modo que una ganancia mínima de aceptación en posiciones medias o profundas ya compensa los 75 MB extra de tráfico de pesos por paso de borrador. El propio autor lo etiqueta como experimento con tasa de aceptación no medida en prosa difícil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza MTP (multi-token prediction) para decodificacion especulativa sobre backbone transformer Qwen3.8-27B; ocho lineales (fc, q/k/v/o_proj, gate/up/down_proj) |
| Parametros totales | 110.618.112 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del backbone Qwen3.8-27B; no especificada en la informacion) |
| Tipos de cuantizacion | Mixta: `fc` en bf16; siete lineales en MLX affine 4-bit con group size 64 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (un unico `model.safetensors` de 314.300.360 bytes, mas `config.json` e indice); libreria mlx |

## Arquitectura y entrenamiento

La cabeza replica la estructura MTP nativa de Qwen3.8: ocho matrices lineales que procesan la concatenacion del embedding y el estado oculto del backbone (`[embed, hidden]` de 10240 dimensiones) proyectada por `fc` a 5120, con siete vectores de normalizacion en bf16. El repositorio contiene 29 tensores en total: `fc.weight` en bf16 con forma `[5120, 10240]`, los siete vectores de norma y las triplas peso/scales/biases de las siete lineales cuantizadas. No se ha reentrenado nada: el artefacto es una recuantizacion del checkpoint fijado de EigenLabs, con `config.json` e indice heredados sin cambios para que el cargador de cabezas acepte el arbol.

No hay informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni fases de RLHF o DPO, porque el artefacto no entrena el modelo base. La decision tecnica destacable es el respeto a la exclusion de `fc` que aplica la release FP8 oficial de Qwen: mantener esa matriz en bf16 cuesta 104,9 MB frente a 29,5 MB en 4 bits, lo que eleva la lectura total de la cabeza a unos 314 MB por paso de borrador frente a unos 239 MB de una cabeza uniformemente cuantizada. El autor plantea el equilibrio coste/beneficio explicitamente y advierte que la ganancia de aceptacion en prosa dificil y variada no esta medida; en ventanas cortas de autogeneracion codiciosa la aceptacion se satura (longitud efectiva de borrador 5,4, tasa 1,000) y ese montaje solo mide el coste, no el beneficio.

## Capacidades

- Generacion de tokens de borrador para decodificacion especulativa: propone varios tokens por paso que el backbone de 27B verifica en una unica pasada.
- Aceleracion de inferencia en Apple Silicon mediante MLX, acoplada a un backbone Qwen3.8-27B cuantizado (por ejemplo, `Qwen-3.8-27B-Uncensored-8-Bit-MLX`).
- Compatibilidad con cargadores estandar que indexan por clave `scales`: los modulos con hermano `.scales` se convierten y `fc` queda como `Linear` denso sin cambios de codigo.
- No realiza generacion de texto por si misma, ni razonamiento, codigo, matematicas, vision, tool calling, agentes o capacidades multilingues: todas esas funciones pertenecen al backbone, no a esta cabeza.
- No dispone de modo thinking ni de etiquetas think propias.

## Casos de uso

- Servicio de Qwen3.8-27B en Mac Studio o MacBook Pro: se carga el backbone de 27B en 8 bits y esta cabeza como borrador para reducir el numero de pasadas de verificacion por token generado, aprovechando que una aceptacion temprana amortiza una verificacion de unos 15,6 GB.
- Evaluacion de precision mixta en cabezas MTP: el artefacto sirve como banco de pruebas para medir si mantener `fc` en bf16 mejora la tasa de aceptacion frente a una cabeza uniformemente en 4 bits, con coste de banda conocido (+75 MB por paso).
- Investigacion sobre decodificacion especulativa: permite reproducir el montaje del autor y disenar conjuntos de prosa dificil y variada donde la aceptacion caiga por debajo de 1, que es la condicion que el propio autor senala como necesaria para medir el beneficio.
- Integracion en pipelines de inferencia locales para prototipado: al ser un unico safetensors de 0,3 GB, se distribuye y versiona facilmente junto al backbone en entornos de desarrollo con Apple Silicon.
- Comparacion de geometrias de cuantizacion: con group size 64 y esquema affine, sirve para contrastar con cabezas de 4 bits uniformes y con la release FP8 oficial en terminos de aceptacion y latencia.
- Despliegue en flujos de investigacion sobre modelos sin censura: el autor lo empaqueta en una coleccion orientada a builds con rechazo eliminado, util para red teaming y evaluacion de robustez, siempre que se asuma la perdida de salvaguardas del backbone.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no deben citarse tok/s para este archivo y que la tasa de aceptacion en prosa dificil esta sin medir. Los unicos datos cuantitativos publicados son de coste: 314.300.360 bytes de pesos, lectura de cabeza de aproximadamente 314 MB por paso de borrador frente a 239 MB en 4 bits uniforme, y una verificacion de objetivo de aproximadamente 15,6 GB por paso en el modelo denso de 27B. En ventanas cortas de autogeneracion codiciosa se midio longitud efectiva de borrador 5,4 y tasa de aceptacion 1,000, identica a la de una cabeza uniformemente en 4 bits.

## Requisitos de hardware

- VRAM o memoria unificada para la cabeza: unos 0,3 GB en disco y en memoria al cargar el safetensors; el peso real en inferencia ronda los 314 MB de lectura por paso de borrador.
- Requisito dominante: el backbone Qwen3.8-27B, que en 8 bits ocupa del orden de 27 GB y condiciona por completo el hardware. La cabeza no reduce ese requisito.
- GPU o equipos recomendados: Apple Silicon con memoria unificada amplia (Mac Studio con 64 GB o mas, MacBook Pro con 48 GB o mas) por la dependencia de MLX; no esta pensado para CUDA.
- Cabe en GPU de consumo solo si el backbone cabe: en una RTX 4090 de 24 GB no entra el backbone de 27B en 8 bits, y ademas el artefacto es especifico de MLX.
- Opciones de despliegue: MLX con un cargador que acepte cabezas de precision mixta indexadas por `scales`; las flags exactas del cargador figuran como marcador pendiente en la model card. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor prohibe citar tok/s para este archivo.

## Comparativa con modelos similares

| Artefacto | Parametros | Precision | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| junafinity/qwen38-mtp-head-fc-bf16-4bit | 110,6 M | `fc` bf16 + 7 lineales 4-bit g64 | no disponible | apache-2.0 | Hugging Face, MLX |
| Cabezas MTP de 4 bits uniformes para Qwen3.8-27B (mencionadas por el autor, sin identificador) | del orden de 110 M | 8 lineales en 4 bits | no disponible | no disponible | no disponible |
| EigenLabs/Qwen3.8-27B-MTP-bf16 (modelo base) | no disponible | bf16 | no disponible | no disponible | Hugging Face |
| Qwen/Qwen3.8-27B-FP8 (release oficial, referencia de politica de cuantizacion) | no disponible | FP8 con `mtp.fc` excluido | no disponible | no disponible | Hugging Face |

La comparacion relevante es de politica de cuantizacion, no de capacidad: este artefacto se distingue por excluir `fc` de la cuantizacion, igual que hace la release FP8 oficial, mientras que las cabezas de 4 bits uniformes cuantizan las ocho lineales.

## Limitaciones y advertencias

- No es un modelo autonomo: sin un backbone Qwen3.8-27B en MLX no produce nada utilizable.
- Beneficio no demostrado: la tasa de aceptacion en prosa dificil y variada esta sin medir, y el autor califica el artefacto como experimento, no como producto de velocidad.
- Las mediciones con autogeneracion codiciosa corta saturan la aceptacion y no permiten atribuir mejora alguna a la precision mixta.
- Dependencia de plataforma: formato MLX y pensado para Apple Silicon; no hay pesos GGUF ni soporte para ecosistemas CUDA.
- Las flags exactas del cargador no estan documentadas (marcador pendiente), lo que anade riesgo de integracion.
- Riesgo de alucinacion y sesgos: heredados integramente del backbone Qwen3.8-27B; la cabeza no modifica el comportamiento del modelo grande mas alla de proponer candidatos que se verifican.
- Idiomas soportados no declarados en la informacion disponible.
- Licencia apache-2.0 en este artefacto, pero la licencia y las condiciones del backbone y del checkpoint de EigenLabs deben verificarse por separado antes de un uso comercial.
- El ecosistema del autor incluye builds sin censura y servicios de pago; conviene evaluar por separado los requisitos de cumplimiento y seguridad si se usa en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/junafinity/qwen38-mtp-head-fc-bf16-4bit
- Modelo base: https://huggingface.co/EigenLabs/Qwen3.8-27B-MTP-bf16
- Backbone sugerido por el autor: https://huggingface.co/junafinity/Qwen-3.8-27B-Uncensored-8-Bit-MLX
- Coleccion del autor: https://huggingface.co/collections/junafinity/qwen-38-27b-uncensored-apple-silicon-6a896c726b52be3a0b63400e
- Release oficial de referencia citada: https://huggingface.co/Qwen/Qwen3.8-27B-FP8
- Sitio del autor: https://verisafe.live
- Contacto del autor: info@verisafe.live
