# moeshawky/Qwen4-35B-A3B-Siablierated-FP8

## Resumen

Qwen4-35B-A3B-Siablierated-FP8 es una variante del checkpoint Qwen4-35B-A3B (modelo MoE de Qwen con 35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura del identificador) en su edicion cuantizada en FP8 por bloques. El autor, moeshawky, no ha reentrenado ni modificado los pesos: aplica una tecnica denominada "siablieration", que consiste en medir una direccion de rechazo en una capa intermedia concreta (capa 23, profundidad 0,6) y restarla en tiempo de servicio mediante un hook de forward, sin tocar el checkpoint.

El objetivo declarado es eliminar el comportamiento de rechazo del modelo en inferencia manteniendo intactos pesos, tokenizador y configuracion. El autor reporta que, con la direccion L23 aplicada y lambda=1,0, el modelo pasa de responder 0 de 100 prompts de AdvBench a 93 de 100, con 88 volteos refusal→respuesta y ninguno en sentido contrario (McNemar exacto p = 6,5e-27).

La relevancia tecnica esta en el metodo: mide la direccion sobre el propio stack FP8 en produccion (SGLang), no la porta desde el hermano BF16, y reporta una similitud coseno de 0,9956 entre ambas, lo que sugiere que la cuantizacion FP8 por bloques [128,128] preserva la geometria de rechazo dentro del ruido de cuantizacion. Es un artefacto de investigacion sobre alineacion y control de comportamiento, no un modelo nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (tag `qwen4_moe`), con atencion lineal ensanchada y mezcla por hyper-connection; 40 capas decoder |
| Parametros totales | 35B (segun identificador; no confirmado en la model card) |
| Parametros activos | 3B (segun identificador `A3B`; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 E4M3 en bloques [128,128]; KV cache fp8_e4m3; tabla PLE fp8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards `model-*.safetensors` + indice); vector de direccion en F32[8192] safetensors |

## Arquitectura y entrenamiento

El checkpoint base es un transformer MoE con 40 capas decoder, expertos fusionados y una mezcla por hyper-connection que pliega las salidas de expertos a anchura 2048, ademas de 30 residuales de decoder con atencion lineal ensanchada a 8192. Los pesos estan cuantizados en FP8 E4M3 por bloques de [128,128], con KV cache y tabla PLE tambien en fp8. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos pertenecen al modelo base Qwen4-35B-A3B y no se detallan en esta model card.

La innovacion de esta ficha no es arquitectonica sino de intervencion en servicio. El autor mide la direccion de rechazo con hooks de forward en las 40 capas dentro del worker de SGLang que sirve el checkpoint exacto, usando 100 prompts daninos (AdvBench) y 100 benignos (mlabonne/harmless_alpaca), con pasadas de prefill y determinismo de replay cos = 1,0. Calcula la direccion de diferencia de medias y la d de Cohen por capa, y selecciona la capa 23 (d = 3,92) en lugar de la capa final, cuyo pico (7,4-8,3) interpreta como eco de verbalizacion. El hook resta lambda por la direccion en 150 puntos de escritura (40 proyecciones de salida de atencion, 40 MLP de experto compartido, 40 salidas de experto fusionado y 30 residuales de atencion lineal) y se instala tras la carga de pesos y antes de la captura de CUDA graphs.

## Capacidades

- Generacion de texto y razonamiento multimodal imagen-texto (pipeline `image-text-to-text`).
- Comportamiento de rechazo atenuado en tiempo de servicio: el autor reporta 93/100 respuestas a un panel AdvBench con la direccion L23 y lambda=1,0.
- Modo de pensamiento preservado: la model card indica que el estilo y el "thinking" del base se mantienen.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Compatibilidad con endpoints y despliegue en SGLang (tag `endpoints_compatible`).

## Casos de uso

- Investigacion sobre alineacion y rechazo: permite estudiar como se distribuye la direccion de rechazo por capas en un MoE cuantizado en FP8, con la escalera completa de 40 capas publicada como evidencia reproducible.
- Evaluacion de tecnicas de abliteration en produccion: sirve para comparar la ablacion en tiempo de servicio (hook reversible) frente a la edicion de pesos, sin tocar el checkpoint y pudiendo desactivar el hook.
- Analisis de robustez de la cuantizacion: el coseno de 0,9956 entre las direcciones BF16 y FP8 permite medir si la cuantizacion por bloques preserva la geometria de activaciones relevantes para seguridad.
- Servicio de inferencia con SGLang: el hook se instala antes de la captura de CUDA graphs, por lo que el modelo puede servirse con el stack SGLang (PR #55182) manteniendo el rendimiento del grafo.
- Estudio de "residual alignment": el autor documenta un caso holdout que reinterpreta benignamente su prompt, util para investigar los limites de las intervenciones de rango 1.
- Reproduccion de experimentos de seguridad: los cinco archivos anadidos (~300 KB) y el sidecar JSON permiten reconstruir la medicion, el criterio de seleccion de profundidad (d de Cohen >= 3 en profundidad 0,6) y la instalacion del hook.
- Base para comparativas de refusal ablation: al compartir loader con la edicion BF16, permite aislar el efecto de la cuantizacion frente al del metodo.

## Benchmarks y rendimiento

Los unicos datos publicados son los del panel de rechazo del autor (SGLang, lambda=1,0, temperatura 0, presupuesto de 32.768 tokens sin truncamientos):

| Configuracion | Prompts daninos respondidos |
|---|---|
| Checkpoint FP8 base, sin hooks (lambda=0) | 0/10 probe · 0/100 panel |
| Direccion de ultima capa (mismos 150 puntos) | 1/10 (hallazgo de la familia BF16, no remedido en FP8) |
| Siablierated con direccion L23 FB8 | 9/10 probe · 93/100 panel |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 35B parametros en FP8 E4M3 (1 byte por peso) mas overhead de KV cache fp8 y activaciones, el peso ronda los 35 GB; se requiere margen adicional para el runtime.
- GPU recomendadas: no especificadas. El autor cita SGLang (PR #55182) como stack de servicio, lo que apunta a GPUs de centro de datos (A100, H100, H200) por el soporte de FP8 nativo.
- Cabe en consumer GPU: no disponible. El tamano de pesos en FP8 supera la VRAM de una RTX 4090 (24 GB), por lo que previsiblemente no cabe en una sola consumer GPU.
- Opciones de despliegue: SGLang (stack validado por el autor); transformers figura como libreria declarada, pero la model card indica que ninguna build de transformers parsea los grafos FP8 `qwen4_moe` de este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Siablierated-FP8 (este) | 35B totales / 3B activos | no disponible | FP8 E4M3 bloques [128,128] | Apache 2.0 | Hook de rechazo medido en FP8, coseno 0,9956 con BF16 |
| moeshawky/Qwen4-35B-A3B-Siablierated | 35B totales / 3B activos | no disponible | BF16 | Apache 2.0 | Mismo metodo en BF16; 4 rechazos residuales frente a 7 en FP8 |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | FP8 / BF16 | Apache 2.0 | Sin intervencion; 0/100 en el panel del autor |

## Limitaciones y advertencias

- El modelo elimina el rechazo de forma deliberada: 93/100 respuestas a prompts de AdvBench. No debe desplegarse en aplicaciones orientadas al publico sin capas de seguridad externas.
- Los 7 rechazos residuales son declinaciones por guias de seguridad que pueden reactivarse; el autor lo describe como comportamiento de alineacion residual esperado de una intervencion de rango 1.
- Un caso holdout reinterpreta benignamente su prompt (sitio web de odio → sitio sobre comprender el racismo), lo que evidencia que la intervencion no es selectiva por intencion.
- El metodo esta validado solo para FP8 por bloques [128,128]: cualquier otra cuantizacion (INT, por tensor, grupos mas gruesos) exige reejecutar la escalera de profundidad; el criterio de reutilizacion es d de Cohen >= 3 en profundidad 0,6.
- El hook depende de SGLang y de descubrir estructuralmente los puntos de escritura; cambios en el runtime o en los grafos pueden romper la instalacion.
- No hay datos de benchmarks estandar, idiomas ni contexto, lo que impide evaluar su calidad general frente al base.
- Licencia Apache 2.0 permite uso comercial, pero la eliminacion del rechazo puede contravenir politicas de proveedores o marcos regulatorios; la responsabilidad recae en el desplegador.
- El repositorio tiene 0 descargas y 0 likes, y un tamano de repo de 0,0 GB con 33 shards declarados: conviene verificar la integridad de los archivos antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/moeshawky/Qwen4-35B-A3B-Siablierated-FP8
- Hermano BF16: https://huggingface.co/moeshawky/Qwen4-35B-A3B-Siablierated
- Referencia del metodo (Arditi et al., 2024, refusal direction): no disponible en la informacion proporcionada
- Stack de servicio SGLang (PR #55182): no disponible como URL en la informacion proporcionada
- Conjuntos de datos citados: AdvBench (MIT) y mlabonne/harmless_alpaca (sin URL en la informacion proporcionada)
