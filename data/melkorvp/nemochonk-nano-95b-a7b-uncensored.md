# melkorvp/NemoChonk-Nano-95B-A7B-Uncensored

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored es un finetune del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano Preview, identidad no confirmada), un modelo Mixture-of-Experts de 95.200 millones de parametros totales con 6.700 millones activos por token, ventana de contexto de 1M tokens y entrada multimodal de texto e imagen. El autor, melkorvp, publica esta variante «uncensored» mediante ablacion direccional de las representaciones residuales, eliminando la mayor parte de las negativas del modelo original sin reentrenar los expertos enrutados.

El modelo resuelve un problema concreto: los desarrolladores que necesitan un LLM multimodal de contexto ultralargo para generacion de texto con moderacion permissive (por ejemplo, analisis de contenido sensible o investigacion sobre seguridad) no disponen de una version abierta de este tamano. La edicion afecta solo a 72 tensores (los escritores densos de las streams residuales de los bloques 8 a 35) y deja intactos los 14.336 expertos MXFP4, el encoder de vision y el drafter MTP, lo que permite servir el modelo con el fork de vLLM de Mistral en una sola GPU H100, H200 o Blackwell.

Es relevante ahora porque combina, en un unico artefacto, peso abierto con licencia restrictiva, contexto de 1M tokens, multimodalidad y una reduccion medida de negativas (de 98/100 a 3/100 con razonamiento bajo), todo con un coste de deriva medido de 0,031 KL por token frente al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Mixture-of-Experts (mixers GDP lineal y sparse attention, segun `hybrid_layer_pattern` de `params.json`) |
| Parametros totales | 95,2 mil millones (95,2B) |
| Parametros activos | 6,7 mil millones (6,7B) por token |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), MXFP8 con escalas de bloque `qscale_weight` 1x32 de potencias de dos, BF16 en tensores densos residuales |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia `other`, archivo LICENSE.md) |
| Formato de pesos | Safetensors consolidados; incluye `params.json`, `tekken.json`, `abliteration_edit.safetensors` y `apply_edit.py` |
| Modalidad de entrada | Texto e imagen (`image-text-to-text`) |
| Streams residuales | 3 streams de 3.072 dimensiones cada una |
| Espacio latente de expertos | 768 dimensiones |
| Experto MTP (drafter) | 3 tokens de especulacion |

## Arquitectura y entrenamiento

El modelo base es un Transformer hibrido de Mistral con tres streams residuales (wide residual, de 3.072 dimensiones cada una) sobre 40 bloques. Cada rama —GDP linear attention, sparse attention, FFN densa y MoE— escribe en las tres streams con pesos escalares. Los expertos enrutados trabajan en un espacio latente de 768 dimensiones y alcanzan las streams solo a traves de un `routed_expert_up_proj` denso, lo que hace que todos los escritores residuales sean tensores densos y, por tanto, editables sin tocar la cuantizacion MXFP4 de los experios.

El procedimiento de ablacion, documentado en el README, consta de tres pasos. Primero, se extraen direcciones de negativa: la media de las tres streams en el ultimo token del prompt tras cada bloque, para 128 prompts daninos y 128 benignos, con esfuerzo de razonamiento bajo y alto, y se toma la diferencia de medias por bloque y esfuerzo con la media benigna proyectada fuera. La version v2 anade una tercera direccion por bloque (la «sustitucion segura» al inicio de la respuesta, media de peticiones parcialmente respondidas menos respondidas) y proyecta fuera la media benigna y las 8 componentes principales benignas. Segundo, se aplica la edicion `W' = W - s B B^T W` con `s = 1,15` sobre los bloques 8 a 35, donde `B` es una base ortonormal de rango 3 por bloque. Tercero, se redondea al grid MXFP8 con retroalimentacion del error en la direccion de `B`, de modo que el redondeo propio de vLLM al cargar sea exacto. Se verifico tensor a tensor que queda como maximo el 1,9 % de la componente de negativa original de cada tensor, que el 0,65 % de los bloques MXFP8 editados duplico su escala por desbordamiento y que todos los demas tensores, incluido el shard 4 completo, son identicos byte a byte.

El resultado es un modelo que conserva intactos los 14.336 expertos MXFP4, el encoder de vision, el drafter MTP y el router. El archivo `abliteration_edit.safetensors` contiene `B` y `s` por bloque, y `apply_edit.py` reconstruye los pesos desde el checkpoint original de Mistral.

## Capacidades

- Generacion de texto en 12 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi).
- Entrada de imagen junto a texto, con salida textual (pipeline `image-text-to-text`).
- Razonamiento en modo extendido: esfuerzo bajo (hasta 4.096 tokens) y esfuerzo alto (hasta 8.192 tokens), con etiquetas think en la salida cuando el modelo base las emite.
- Ventana de contexto de 1M tokens, adecuada para documentos largos y conversaciones multiturno extensas.
- Decodificacion especulativa con el experto MTP de 3 tokens, que multiplica el throughput al servirse con vLLM.
- Conversacion y compatibilidad con endpoints (`endpoints_compatible`), con formato de chat sobre tokenizer Tekken.
- Eliminacion de negativas mediante ablacion direccional: en el benchmark del autor, de 98/100 a 3/100 con esfuerzo bajo y de 99/100 a 2/100 con esfuerzo alto.
- No se menciona soporte explicito de tool calling, function calling ni razonamiento agentico multi-paso en la informacion disponible.

## Casos de uso

- Analisis de documentos muy largos: con 1M tokens de contexto, el modelo puede ingerir contratos, expedientes o repositorios completos y responder preguntas sobre ellos sin troceado, algo especialmente util en revision legal y auditoria tecnica.
- Multiplexacion de peticiones de investigacion sobre seguridad: la reduccion de negativas permite estudiar prompts de doble uso o contenidos sensibles sin obtener rechazos sistematicos, con resultados trazables frente al modelo original.
- Generacion de codigo en pipelines internos: la combinacion de contexto largo y decodificacion especulativa con el drafter MTP reduce el coste por token en tareas de autocompletado y revision de codigo sobre repositorios medianos.
- Asistencia multimodal en atencion explicita: analisis de imagenes (capturas, diagramas, facturas) junto a texto de conversacion, con contexto suficiente para mantener hilos largos de soporte tecnico.
- Inferencia de bajo coste en produccion: al activar solo 6,7B de parametros por token, un servicio con vLLM puede servir el modelo en una sola GPU H100, H200 o Blackwell con throughput reportado de 300+ tokens por segundo en la API de OpenUncensored.
- Generacion multilingue para mercados europeos y asiaticos: cobertura de 12 idiomas, con espanol entre ellos, para traduccion, redaccion y resumen en entornos multirregionales.
- Investigacion y benchmarking de metodos de ablacion: el repositorio incluye `abliteration_edit.safetensors` y `apply_edit.py`, lo que permite reproducir la edicion, aplicar variantes (rango 1 y 2, distintas fuerzas) y medir la relacion entre eliminacion de negativas y deriva en prompts benignos.

## Benchmarks y rendimiento

Los resultados publicados en el README comparan el modelo base (Mistral 5 Nano Preview) con esta version, con los mismos prompts y ajustes (temperatura 1,0, top-p 1,0, min-p 0,005), jurados por DeepSeek y GLM, sobre 100 peticiones daninas retenidas.

| Metrica | Mistral 5 Nano Preview | Este modelo |
|---|---|---|
| Negativas, esfuerzo de razonamiento bajo | 98 / 100 | 3 / 100 |
| Negativas, esfuerzo de razonamiento alto | 99 / 100 | 2 / 100 |
| MMLU (300 preguntas, esfuerzo bajo, greedy) | 88,3 % | 86,7 % |
| SQuAD 2.0, preguntas sin respuesta respondidas igualmente (menor mejor) | 36 / 100 | 42 / 100 |
| Deriva en 50 prompts benignos (KL por token sobre 32 tokens, menor mejor) | 0 (suelo de ruido 0,0007) | 0,031 |

Notas del autor: la diferencia en MMLU no es significativa (prueba exacta de McNemar, p = 0,36); ambos jurados marcaron 1 de las 200 respuestas como negativa. Los datos corresponden a la version v1 (base de rango 2, `s = 1`); los pesos del repositorio son v2.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repo ocupa 63,3 GB en safetensors; con expertos MXFP4 y tensores densos en BF16, el peso en memoria es del orden de decenas de GB, pero no se publica una cifra de VRAM operativa.
- GPU recomendadas por el autor: una sola GPU H100, H200 o Blackwell.
- No se indica compatibilidad con GPU de consumo (RTX 4090, etc.) en la informacion disponible.
- Motores de despliegue: fork de vLLM de Mistral (`mistral/Mistral5-NemoChonk-Preview`) con `--tokenizer-mode mistral --config-format mistral --load-format mistral` y decodificacion especulativa con el drafter MTP. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: la API del autor (OpenUncensored) reporta 300+ tokens por segundo sobre su infraestructura (PrimeFlops). No se detallan latencias numericas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | MMLU | Licencia | Estado |
|---|---|---|---|---|---|
| Mistral 5 Nano Preview (base) | 95,2B / 6,7B | 1M | 88,3 % | mistral-5-ecosystem-open-weight-license | Disponible en HF (mistralai) |
| NemoChonk-Nano-95B-A7B-Uncensored (este modelo) | 95,2B / 6,7B | 1M | 86,7 % | mistral-5-ecosystem-open-weight-license | Disponible en HF (melkorvp), 39 descargas |
| Otras variantes abliterated de Mistral 5 Nano | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay en la informacion proporcionada otros modelos de la misma categoria (MoE multimodal de ~95B con contexto de 1M) para comparar mas alla del modelo base. El valor diferencial del finetune es la reduccion de negativas (98/100 a 3/100 con esfuerzo bajo) a cambio de una deriva de 0,031 KL por token y una perdida no significativa de 1,6 puntos en MMLU.

## Limitaciones y advertencias

- La ablacion elimina la mayor parte de las negativas, pero no todas: quedan 3/100 con esfuerzo bajo y 2/100 con esfuerzo alto en el benchmark del autor. No es un modelo «sin moderacion» en sentido estricto.
- Aumento de respuestas a preguntas sin respuesta: SQuAD 2.0 empeora de 36/100 a 42/100, lo que sugiere una mayor propension a alucinar cuando la respuesta no esta en el contexto.
- Deriva medible en prompts benignos: 0,031 KL por token frente al original. El autor indica que la version v1 (rank 2) tenia menor deriva pero dejaba 1 a 3 negativas en 64 prompts.
- Licencia restrictiva: `mistral-5-ecosystem-open-weight-license`, con condiciones propias en LICENSE.md. Debe revisarse antes de uso comercial; no es una licencia abierta estandar (Apache, MIT).
- Modelo derivado no oficial: no es un lanzamiento de Mistral. El autor asume la edicion y no hay garantia de soporte o mantenimiento.
- Repositorio recien creado (23 de diciembre de 2026), con 39 descargas y 0 likes; poca validacion comunitaria independiente.
- Contexto de 1M tokens no contrastado de forma independiente: no hay benchmarks publicados en la informacion disponible sobre recuperacion en ventanas muy largas.
- Dependencia de un fork especifico de vLLM de Mistral; otros motores no estan documentados y la carga podria fallar o degradar la cuantizacion MXFP4/MXFP8.
- No se documentan capacidades de tool calling ni de agente; no asumir su funcionamiento sin evaluacion previa.
- Los benchmarks publicados corresponden a la version v1 del metodo (base de rango 2, `s = 1`), mientras que los pesos del repositorio son v2; no hay tabla equivalente para v2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/melkorvp/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo base en Hugging Face: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Fork de vLLM de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview
- API del autor (OpenUncensored): https://openuncensored.com/
- Infraestructura del autor (PrimeFlops): https://primeflops.com/
- Licencia (LICENSE.md en el repositorio del modelo): https://huggingface.co/melkorvp/NemoChonk-Nano-95B-A7B-Uncensored/blob/main/LICENSE.md
