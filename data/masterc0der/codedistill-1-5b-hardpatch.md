# masterc0der/CodeDistill-1.5B-HardPatch

## Resumen

CodeDistill-1.5B-HardPatch es un adaptador PEFT (LoRA de rango 16) entrenado por Tarun Upadhyay (usuario masterc0der de Hugging Face) sobre el modelo base Qwen/Qwen2.5-Coder-1.5B-Instruct. Su cometido es muy concreto: recibir una funcion Python numerada junto a una asercion que falla y devolver una unica linea en el formato `N | reemplazo`, donde N es el indice (base 1) de la linea defectuosa y el reemplazo es el codigo corregido sin indentacion. Forma parte de la fase 9.8 del proyecto de investigacion CodeDistill, orientado a la reparacion automatica de programas cortos.

El adaptador no es un modelo generalista: es una pieza especializada dentro de un pipeline de reparacion programatica. Se apoya en el conocimiento de codigo del base Qwen2.5-Coder y lo ajusta para emitir ediciones quirurgicas de una sola linea. El repositorio ocupa 0,1 GB y contiene unicamente los tensores LoRA, sin pesos fusionados ni tokenizador.

Su relevancia es metodologica: documenta con detalle el proceso de entrenamiento (424 fallos y 88 exitos previos, dos epocas, 64 actualizaciones AdamW a 5e-5), las mediciones de reparacion (16/72 reparaciones completas) y los intervalos de confianza de los experimentos paired, lo que permite evaluar con honestidad la eficacia real del enfoque en lugar de presentar resultados inflados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con adaptador LoRA PEFT |
| Parametros totales | No disponible (adaptador de rango 16 sobre un base de 1.5B; el repositorio ocupa 0.1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit NF4 con doble cuantizacion (bitsandbytes) en el base; adaptador en BF16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria `peft`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32, con dropout 0.05, aplicado sobre las proyecciones de atencion (q, k, v, o) y de MLP (gate, up, down) de Qwen2.5-Coder-1.5B-Instruct, fijado a la revision `2e1fd397ee46e1388853d2af2c993145b0f1098a`. El entrenamiento se realizo en una RTX 4060 Laptop de 8 GB con cuantizacion 4-bit NF4 de doble cuantizacion, computo en BF16, tamano de lote efectivo 16 y dos epocas con enmascarado de prompts. La fase 9.8 continuo desde la fase 8.2: un modelo de parcheo anterior y congelado selecciono 896 candidatos, y este adaptador se entreno con los 424 fallos y los 88 exitos de esa criba, completando 64 actualizaciones AdamW a tasa de aprendizaje 5e-5.

Los datos de entrenamiento provienen del dataset nvidia/OpenCodeInstruct (segun las etiquetas del repositorio), dedicado a instrucciones de codigo. El entrenamiento se llevo a cabo con 512 ejemplos por epoca y decodificacion greedy en las evaluaciones, con pruebas de ejecucion locales. Conviene destacar que los estudios que acompañan al modelo miden la reparacion real ejecutando aserciones, no solo la coincidencia textual: la fase 9.9 empleo 72 problemas distintos, con servicios que combinan este adaptador y uno de reescritura, y utilizo intervalos de confianza por bootstrap de 10.000 muestras emparejadas por tarea y estratificadas por familia de bug.

## Capacidades

- Reparacion puntual de funciones Python cortas: dada una funcion numerada y una asercion fallida, identifica la linea defectuosa y propone su reemplazo.
- Salida restringida a un formato concreto (`N | reemplazo`), lo que simplifica el parseo automatico y la validacion de indices.
- Razonamiento sobre condiciones de error en funciones simples (por ejemplo, errores de contabilidad de indices en bucles, como muestra el ejemplo de `last_index` con `found = i + 1`).
- Integracion con el base Qwen2.5-Coder-1.5B-Instruct, que aporta la competencia general en generacion de codigo y el tokenizador.
- No incluye capacidades de tool calling, agentes, vision ni audio: el modelo es un componente de un pipeline de reparacion, no un asistente general.
- No soporta variado multilingue: esta entrenado y evaluado en ingles.
- El prompt del sistema debe fijar el formato exacto; el autor indica rechazar ediciones mal formadas, truncadas o fuera de rango.
- Se puede combinar con un adaptador de reescritura (CodeDistill-1.5B-Rewrite) en un servicio de dos etapas, aunque los resultados de esa combinacion corresponden al servicio completo y no a este adaptador en solitario.

## Casos de uso

- Reparacion automatica en pipelines de CI: dado un test que falla en una funcion corta, el paso de CI extrae la funcion y la asercion fallida, invoca al adaptador y aplica la linea propuesta si el indice es valido y la firma se conserva.
- Asistente de correccion en entornos educativos de programacion: con una asercion visible del alumno, el adaptador propone una edicion de una sola linea, lo que facilita la pista sin reescribir todo el ejercicio.
- Filtrado previo en un sistema de dos etapas: el adaptador se emplea como parcheador rapido y solo se recurre a un modelo de reescritura completo si el parche no supera la validacion.
- Generacion de parches para revision humana: al emitir `N | reemplazo`, el revisor ve exactamente que linea cambia, lo que reduce el coste de inspeccion frente a una reescritura completa.
- Investigacion sobre reparacion de programas: sirve como punto de comparacion reproducible de adaptadores LoRA de bajo rango frente a pipelines directos, con mediciones paired y pruebas de ejecucion.
- Construccion de datasets de parches: el modelo puede usarse para generar candidatos de reparacion sobre los que luego verificar con pruebas baseZero y construir datos sinteticos de entrenamiento.
- Evaluacion local en equipos modestos: al requerir solo 8 GB de VRAM con cuantizacion 4-bit, se puede ejecutar en un portatil con GPU consumer para experimentos de investigacion.

## Benchmarks y rendimiento

Mediciones publicadas en la model card para el adaptador en solitario (fase 9.8, respuesta unica, decodificacion greedy):

| Medida | Resultado |
|---|---:|
| Reparaciones completas | 16/72 (22.2%) |
| Linea correcta predicha | 34/72 |
| Reparaciones completas entre localizaciones correctas | 14/34 |
| Programa sin cambios | 20/72 |
| Tokens generados totales | 907 |

Comparacion dentro de la fase 9.8: ambos adaptadores de parche nuevos repararon 16 problemas y compartieron 11 correcciones; la diferencia emparejada fue de 0,00 puntos porcentuales (IC 95%: -8,33 a +8,33). El adaptador conjunto anterior resolvio 12 y el reescritor directo 20. El autor advierte que la muestra de entrenamiento mas dura no demostro una ventaja fiable.

Experimento de dos adaptadores (fase 9.9, 72 problemas distintos):

| Estrategia | Resueltos | Llamadas | Puntos porcentuales (IC 95%) |
|---|---:|---:|---|
| Servicio combinado parche + reescritura | 38/72 | 117 | +11,11 [+4,17, +19,44] frente a reescritura directa |
| Reescritura directa | 30/72 | 72 | referencia |

Latencia en caliente en segundos (media / mediana / p95): 10,11 / 12,53 / 18,26 para el servicio combinado frente a 10,92 / 10,76 / 15,85 para la reescritura directa. El intervalo de la diferencia de medias tiempo incluyo el cero. El autor subraya que estos resultados finales son del servicio y no se pueden atribuir solo a este adaptador.

## Requisitos de hardware

- GPU recomendada para inferencia: cualquier NVIDIA compatible con BF16 o con soporte de bitsandbytes; el ejemplo oficial se ejecuta con cuantizacion 4-bit NF4 de doble cuantizacion y BF16 como tipo de computo.
- VRAM estimada: en torno a 8 GB o menos con cuantizacion 4-bit del base de 1.5B, segun el propio autor (entreno en una RTX 4060 Laptop de 8 GB). No se publican cifras exactas de inferencia medidas.
- Cabe en GPU consumer: si, en RTX 4060/4070/4080/4090 y equivalentes con 8 GB o mas; en BF16 sin cuantizar requeriria aproximadamente 3.5-4 GB solo para pesos mas el overhead de contexto y KV cache.
- Opciones de despliegue: Transformers + PEFT + Accelerate + bitsandbytes (configuracion documentada por el autor, con `attn_implementation="sdpa"`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Versionado de referencia del autor: PyTorch 2.13.0+cu126, Transformers 4.57.6, PEFT 0.18.1, Accelerate 1.12.0, bitsandbytes 0.49.2.
- Latencia/throughput publicados: media/mediana/p95 de 10,11 / 12,53 / 18,26 segundos por consulta en el servicio combinado en fase 9.9; se indica que cada reintento es mas lento. El throughput por segundo no se detalla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en reparacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CodeDistill-1.5B-HardPatch | LoRA rango 16 sobre base 1.5B | No disponible | 16/72 reparaciones completas (22.2%) | Apache 2.0 | Hugging Face + GitHub |
| Qwen/Qwen2.5-Coder-1.5B-Instruct (base) | 1.5B | No disponible en la informacion proporcionada | No disponible como parcheador de linea unica | Apache 2.0 | Hugging Face |
| Adaptador "joint patch" del autor (fase previa) | LoRA sobre el mismo base | No disponible | 12/72 reparaciones | Apache 2.0 (mismo proyecto) | Repositorio del proyecto CodeDistill |
| CodeDistill-1.5B-Rewrite (reescritura directa) | Adaptador sobre el mismo base | No disponible | 20/72 en fase 9.8, 30/72 en fase 9.9 | Apache 2.0 | Plataforma del autor (PDF y CSV de mediciones) |

## Limitaciones y advertencias

- Es un adaptador, no un modelo completo: no incluye pesos fusionados ni tokenizador, y debe cargarse sobre Qwen/Qwen2.5-Coder-1.5B-Instruct en la revision concreta indicada. Cargarlo sobre otra version puede romper el comportamiento.
- No se recomienda usar varios adaptadores simultaneamente; el autor indica "use only one adapter at a time".
- Rendimiento bajo en reparacion: solo 22,2% de reparaciones completas; en 20/72 problemas ni siquiera modifica el programa.
- Riesgo de soluciones incorrectas que pasan la asercion publica: el autor documenta un caso (tarea de conteo de flujos) en el que ambos parcheadores superaron la asercion publica pero fallaron pruebas ocultas. Las cinco comprobaciones adicionales se retuvieron en la evaluacion.
- Sesgos de dominio y lenguaje: entrenado con funciones Python cortas y en ingles; no se conocen evaluaciones fuera de ese dominio.
- Riesgo de alucinacion: puede proponer indices fuera de rango o reemplazos mal formados, por lo que el pipeline debe validar el indice, dividir por la primera barra vertical y preservar la indentacion original.
- Licencia Apache 2.0 heredada, sin restricciones adicionales documentadas; el uso comercial del adaptador no queda prohibido por la licencia, aunque el contenido del dataset nvidia/OpenCodeInstruct tiene sus propios terminos que conviene revisar.
- Las cifras de la fase 9.9 corresponden a un servicio de dos etapas y no se pueden atribuir al adaptador en solitario. Los intervalos no cuentan con correccion por comparaciones multiples ni variabilidad de semilla.
- Repositorio practicamente sin uso (0 descargas y 0 likes en el momento del registro): no hay comunidad ni tests independientes que validen los resultados.
- Formato de salida estricto: fuera del patron `N | reemplazo` el pipeline debe rechazar la respuesta. No se publica comportamiento en texto libre.

## Enlaces

- Hugging Face: https://huggingface.co/masterc0der/CodeDistill-1.5B-HardPatch
- Repositorio GitHub del proyecto: https://github.com/Tarun-Upadhyay05/CodeDistill
- Caso de estudio interactivo: https://tarun-upadhyay-portfolio.vercel.app/projects/codedistill/
- Paper de investigacion: https://tarun-upadhyay-portfolio.vercel.app/codedistill/CodeDistill.pdf
- Mediciones de reparacion emparejadas (CSV): https://tarun-upadhyay-portfolio.vercel.app/codedistill/repairs.csv
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct/tree/2e1fd397ee46e1388853d2af2c993145b0f1098a
- Dataset: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
