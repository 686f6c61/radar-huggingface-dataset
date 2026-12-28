# ahrazzle/Nemotron-3.5-Decision-8B-SphereMap-v3-LUT4

## Resumen

Nemotron 3.5 Decision 8B · SphereMap v3 LUT4 es una cuantizacion de un checkpoint de decision publicado por el usuario ahrazzle a partir del modelo base NVIDIA-Nemotron-3.5-Decision-8B-BF16 de NVIDIA. No es un modelo generativo al uso: es un cabezal de decision de tipo clasificacion de texto (pipeline `text-classification`) que, dada una situacion y un conjunto de opciones, devuelve probabilidades y puntuaciones para elegir una opcion, responder si o no o evaluar evidencia frente a una rubrica. Cada consulta se resuelve con una lectura bidireccional del contexto y sin generar ningun token, lo que elimina latencia de decodificacion.

El checkpoint combina una arquitectura NemotronForDecision de 34 capas Ministral 3 con un esquema de cuantizacion propio denominado SphereMap v3, con transformada de Hadamard y tablas de busqueda (LUT) de 16 niveles a 4 bits por peso. Los pesos empaquetados ocupan 5,66953 GiB en dos shards safetensors, mientras que las tablas de embedding y de vocabulario se conservan en BF16. La relevancia es de nicho: interesa a quien necesite enrutado, moderacion o scoring reproducible en GPU con baja latencia y no requiera texto generado.

Es un artefacto muy reciente (creado el 28 de diciembre de 2026) con cero descargas y cero likes en Hugging Face, por lo que no cuenta con validacion de la comunidad. El codigo de carga es `custom-cuda` y exige un cargador local especifico: las herramientas estandar de Transformers no pueden interpretar los tensores empaquetados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NemotronForDecision, 34 capas Ministral 3, ancho 4.096, feedforward 14.336 |
| Parametros totales | 8.489.553.920 en 309 tensores fuente (4.897.656.848 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de evaluacion usa 128 tokens; la sonda de vocabulario, 48 posiciones) |
| Tipos de cuantizacion | 4,25 bits por peso con escalas en 238 proyecciones empaquetadas (LUT4 sobre tablas de 16 niveles, transformada de Hadamard); normas y dos tablas de vocabulario sin atar en BF16; 5,736568 bits por parametro en el checkpoint completo |
| Idiomas soportados | en |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (2 shards), con codigo de carga `custom-cuda` |

Detalle de atencion: 32 cabezas de consulta, 8 cabezas de clave y valor, 128 dimensiones por cabeza.

## Arquitectura y entrenamiento

La arquitectura es `NemotronForDecision`, definida en el codigo de NVIDIA y basada en 34 capas del tipo Ministral 3 con anchura 4.096 y anchura de feedforward 14.336. La atencion usa 32 cabezas de consulta agrupadas con 8 cabezas de clave y valor (GQA) de 128 dimensiones. El modelo no genera tokens: realiza una unica pasada bidireccional sobre la plantilla de decision y emite distribuciones sobre los candidatos suministrados. La atencion nativa del modelo base permite a una posicion leer su sufijo y, por tanto, la plantilla completa.

No se dispone de informacion sobre el entrenamiento del modelo base (tokens, composicion del dataset, uso de RLHF o DPO); la model card solo documenta el proceso de cuantizacion. Sobre este, la innovacion destacable es SphereMap v3 con LUT4: cada peso de las 238 proyecciones empaquetadas se representa a 4 bits que indexan una tabla de 16 niveles, previa transformada de Hadamard, con 7.415.529.472 parametros empaquetados a 4,25 bits por peso incluyendo escalas. Los 1.074.024.448 parametros restantes (69 normas y las dos tablas de vocabulario sin atar) permanecen en BF16. El cargador local `nemotron_lut4.load_packed` importa el codigo de decision de NVIDIA y carga solo las filas de embedding necesarias desde memoria de host.

## Capacidades

- Eleccion entre opciones suministradas (`type: choice`), con distribucion de probabilidad sobre los candidatos.
- Respuestas si/no y puntuacion de evidencia frente a una rubrica.
- Lectura bidireccional en una sola pasada, sin generacion de tokens, lo que reduce el coste frente a un modelo autoregresivo.
- Devolucion de probabilidades y puntuaciones interpretables (KL medible respecto al modelo en BF16).
- Clasificacion de texto como tarea principal del pipeline.
- Capacidad de recuperar el siguiente token en un contexto enmascarado (sonda de vocabulario sobre 131.072 entradas), aunque no es una capacidad generativa declarada.
- Solo ingles; no se documenta soporte multilingue.
- No se documenta soporte de tool calling, agentes, vision ni audio.

## Casos de uso

- Enrutado de tickets de soporte: con el patron `system_one(state=..., questions={"answer": {"type": "choice", ...}})`, el modelo asigna un billete a facturacion u operaciones devolviendo probabilidades en lugar de texto, lo que facilita umbrales de derivacion automatica a revision humana cuando la confianza es baja.
- Moderacion y triaje binario: preguntas de si/no con una unica lectura bidireccional, adecuado para pipelines de alta concurrencia porque cada decision cuesta milisegundos (183 ms por lectura medidos en el ejemplo de 128 tokens) y no un bucle de decodificacion.
- Valoracion de evidencia contra rubricas: dado un fragmento de contexto y criterios definidos, como la rubrica de puntuacion indicada en la model card.
- Seleccion de herramienta o siguiente accion en un orquestador: aunque no implementa tool calling generativo, puede puntuar opciones predefinidas y actuar como clasificador de intencion dentro de un grafo de agentes.
- Evaluacion comparativa de cuantizaciones: el artefacto incluye protocolo y recibos de medida, util como referencia para validar tecnicas de cuantizacion de 4 bits con tablas de busqueda frente a RTN uniforme.
- Clasificacion offline sobre WikiText y otros corpus en lote: la sonda de 301.616 objetivos sobre WikiText-2 procesada en ventanas disjuntas de 590 unidades sirve como practica de evaluacion perplejidad y KL respecto a BF16.
- Investigacion de metodos de atencion: el diagnostico causal con atencion solo precedente permite medir el efecto del enmascarado sobre la calidad, siempre que se acepte que no refleja la precision nativa de decision.

## Benchmarks y rendimiento

Tabla de calidad de decision (8 preguntas fijas, plantilla original, atencion nativa):

| Pesos | Aciertos / 8 | Coincidencia con BF16 / 8 | KL de eleccion (nats) | Lecturas/s | ms/lectura |
|---|---|---|---|---|---|
| BF16 | 8 | 8 | 0 | 0,4299 | 2.326,006 |
| SphereMap v3 LUT4 | 8 | 8 | 0,0005768138 | 5,4632 | 183,044 |
| Uniform RTN-4 | 8 | 8 | 9,920062e-05 | 7,0544 | 141,756 |

Sonda de vocabulario enmascarado (590 ventanas de WikiText, 131.072 entradas de vocabulario):

| Pesos | PPL | KL medio | KL mediano | Top 1 (%) | Conjunto Top 5 (%) | Solapamiento Top 5 (%) | Docente primero entre cinco (%) |
|---|---|---|---|---|---|---|---|
| BF16 | 16,918393 | 0 | 0 | 100 | 100 | 100 | 100 |
| SphereMap v3 LUT4 | 16,689944 | 0,13388398 | 0,045372679 | 84,40678 | 38,813559 | 83,864407 | 98,305085 |
| Uniform RTN-4 | 17,949691 | 0,14462787 | 0,065960038 | 82,372881 | 34,40678 | 82,067797 | 98,305085 |

El diagnostico causal evaluo 301.616 objetivos de WikiText-2 raw test en 590 ventanas disjuntas (inicio en token 1), con atencion restringida a posiciones actuales y precedentes. Los tres modelos puntuaron los mismos objetivos; esta variante describe un patron de atencion alterado y no mide la precision nativa de decision. Las cifras de tiempo excluyen la tokenizacion. Con ocho preguntas no se puede establecer exactitud ni calibracion en carga real: el propio autor lo advierte.

## Requisitos de hardware

- VRAM estimada: los dos shards suman 5,66953 GiB (6.087.613.448 bytes de checkpoint). Con el embedding en memoria de host, la carga en `cuda:0` del ejemplo requiere estos 5,7 GiB; mover las tablas completas a GPU anade aproximadamente 1 GiB.
- GPU: los datos de la model card se obtuvieron con NVIDIA NVML, pero no se especifica el modelo exacto de GPU empleado. Requiere CUDA y Triton 3.9.0; no es ejecutable en CPU con el cargador suministrado.
- Consumer GPU: con 5,7 GiB de pesos empaquetados mas 1 GiB de tablas, encaja teoricamente en tarjetas con 8 GB o mas; el autor no publica pruebas en consumer.
- Despliegue: solo cargador local `nemotron_lut4.load_packed` con codigo de NVIDIA y biblioteca `custom-cuda`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento declarado: 183,044 ms por lectura en SphereMap v3 LUT4 (5,4632 lecturas/s) frente a 2.326,006 ms en BF16, sobre el ejemplo de 128 tokens tras calentamiento; RTN-4 alcanza 141,756 ms (7,0544 lecturas/s).
- Entorno probado: Python 3.12.16, PyTorch 2.15.0, Transformers 5.24.0, Triton 3.9.0, safetensors 0.8.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SphereMap v3 LUT4 | 8.489.553.920 | no disponible | 8/8 aciertos, PPL 16,689944 en la sonda | openmdw-1.1 | HF, 0 descargas y 0 likes |
| Base BF16 (NVIDIA-Nemotron-3.5-Decision-8B-BF16) | no disponible | no disponible | 8/8 aciertos, PPL 16,918393 | no disponible | HF, revision cb83b363 |
| Uniform RTN-4 | no disponible | no disponible | 8/8 aciertos, PPL 17,949691 | no disponible | cuantizacion de referencia del mismo autor |

Alternativas de la misma categoria (modelos de decision de 8B en ingles): no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Muestra de evaluacion minima: ocho preguntas fijas no permiten concluir exactitud ni calibracion en un despliegue real, advertencia explicita del autor.
- La sonda Top 5 solo obtiene un 38,813559 % de coincidencia exacta del conjunto y un 84,40678 % de top 1 frente al BF16: la cuantizacion degrada la distribucion de tokens en contextos enmascarados.
- RTN-4 se mantiene mas cerca de las probabilidades BF16 que LUT4 en KL media (0,0000992 frente a 0,000577), aunque LUT4 es mas rapido.
- La atencion nativa permite leer el sufijo: no es seguro reutilizar el modelo para puntuar texto con fuga de respuesta, como se indica en el diagnostico.
- Solo ingles; no hay declaracion de soporte para otros idiomas.
- Licencia openmdw-1.1: es necesario revisar los terminos del enlace de licencia antes de cualquier uso comercial; no se detallan restricciones en la model card.
- Cargador no estandar: Transformers no puede leer los tensores empaquetados, lo que complica la integracion en plataformas de despliegue habituales y obliga a verificar los SHA-256 antes de ejecutar.
- Repositorio creado y actualizado el mismo dia, con 0 descargas y 0 likes: no existe evidencia de uso en produccion.
- Es un modelo de decision, no generativo; usarlo para generacion de texto no forma parte de su proposito declarado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/Nemotron-3.5-Decision-8B-SphereMap-v3-LUT4
- Modelo base en Hugging Face: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16/tree/cb83b363e8cbef0b2345a5f656eee0c5fc820146
- Licencia: https://openmdw.ai/license/1-1/
- Resultados: https://huggingface.co/ahrazzle/Nemotron-3.5-Decision-8B-SphereMap-v3-LUT4/blob/main/FINDINGS.md
- Manifiesto de cuantizacion: https://huggingface.co/ahrazzle/Nemotron-3.5-Decision-8B-SphereMap-v3-LUT4/blob/main/quant_manifest.json
- Mediciones: https://huggingface.co/ahrazzle/Nemotron-3.5-Decision-8B-SphereMap-v3-LUT4/blob/main/eval_nvml_receipt.json
- Protocolo de evaluacion: https://huggingface.co/ahrazzle/Nemotron-3.5-Decision-8B-SphereMap-v3-LUT4/blob/main/eval_protocol.json
