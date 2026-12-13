# gachimoto/HYMTPruned-JAEN-48E

## Resumen

HYMTPruned-JAEN-48E es un modelo de traduccion automatica especializado en el par japones-ingles, publicado por el usuario gachimoto en Hugging Face. Se trata de un derivado podado del modelo schift-io/HYMTPruned-KOENJA-16B, que a su vez desciende del modelo de traduccion Hy-MT3-30B-A3B de Tencent. La intervencion principal consiste en reducir el numero de expertos por capa de 64 a 48 y aplicar un ajuste fino ligero con LoRA sobre datos japones-ingles, con el objetivo de disminuir el tamano en disco y el consumo de memoria sin sacrificar de forma apreciable la calidad de traduccion.

El modelo emplea la arquitectura `hy_v3` (HYV3ForCausalLM), una arquitectura de mezcla de expertos (MoE) con 48 capas, 48 expertos por capa, top_k=8 y un experto compartido. Cuenta con aproximadamente 12.300 millones de parametros en BF16 (24,64 GB), frente a los 15.870 millones del modelo base. La ventana de contexto y los datos de entrenamiento originales no se detallan en la informacion disponible.

Su relevancia radica en que demuestra una estrategia de poda guiada por el enrutamiento real del modelo: en lugar de eliminar expertos de forma arbitraria, mide que expertos activan las entradas japonesas e inglesas y conserva los mas utilizados. El resultado es un modelo mas ligero que mantiene una calidad cercana a la del original en la direccion en→ja (40,97 frente a 41,85 chrF) y algo inferior en ja→en (56,60 frente a 58,39 chrF).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HYV3ForCausalLM (`hy_v3`), mezcla de expertos (MoE) |
| Parametros totales | 12.315.115.728 (aprox. 12,3B) |
| Parametros activos | top_k=8 expertos por token, mas 1 experto compartido (numero exacto de parametros activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos BF16; no se han medido tamanos ni velocidades en Q4 u otras) |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 48 capas, 48 expertos por capa, seleccion de top_k=8 expertos por token y un experto compartido, segun la configuracion `hy_v3`. El proceso de construccion consta de tres fases documentadas por el autor. Primero, una medicion del enrutamiento: se ejecutaron 200 pares japones-ingles del split de entrenamiento de FLEURS en ambas direcciones (34.706 tokens, teacher forcing) acumulando los pesos de enrutamiento por capa y experto. El analisis revelo que los 32 expertos mas usados solo cubrian el 75,0 % del peso de enrutamiento de media (minimo 68,4 %, maximo 82,2 %), lo que indica que los expertos no estan limpiamente separados por idioma y que podar a 32 eliminaria expertos que las entradas realmente utilizan.

En segundo lugar, se conservaron los 48 expertos con mayor peso de enrutamiento por capa, se eliminaron el resto, se renumeraron y se recortaron las filas de la puerta del router y de `expert_bias` en consecuencia (`num_experts: 48`). Por ultimo, se aplico un ajuste de recuperacion con LoRA (r=16, alpha=32) sobre las capas de atencion y las capas lineales del MLP compartido y denso, manteniendo congelados los expertos (parametros 3D), durante 300 pasos sobre pares japones-ingles de FLEURS en ambas direcciones (batch 1, lr 1e-4, AdamW). El LoRA se fusiono en los pesos en esta version, por lo que el modelo se carga de forma autonoma. Los datos de ajuste provienen del split de entrenamiento de FLEURS (CC-BY-4.0).

## Capacidades

- Traduccion automatica bidireccional japones-ingles (en→ja y ja→en).
- Traduccion guiada por plantilla de chat: el prompt de ejemplo pide traducir un segmento sin explicacion adicional.
- Generacion de texto autoregresiva con decodificacion greedy determinista.
- Modelo de mezcla de expertos con enrutamiento por token (top_k=8), lo que mantiene el coste de computo por token aunque se reduzca el numero total de expertos.
- Capacidad de ejecucion con `transformers` reciente que soporte `hy_v3` (medido con transformers 5.27.1 y torch 2.14, sin necesidad de `trust_remote_code` en esa version).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion de documentacion tecnica japones-ingles en pipelines de localizacion: el modelo puede integrarse en un flujo por lotes que traduzca segmentos de documentacion manteniendo terminologia consistente, aprovechando su especializacion en el par ja-en y su tamano contenido (24,64 GB en BF16) para desplegarse en una sola GPU.
- Localizacion de interfaces y cadenas de producto: para traducir textos cortos de UI (botones, mensajes de error) con decodificacion greedy, que aporta resultados deterministas y reproducibles entre ejecuciones.
- Traduccion de articulos y notas de prensa del japones al ingles: el modelo puede procesar parrafos completos y generar traducciones sin explicaciones adicionales cuando se usa la plantilla de chat adecuada, lo que simplifica el postprocesado.
- Generacion de subtitulos bilingues: traduccion de transcripciones japonesas a ingles para subtitulado, con la ventaja de que el modelo cabe en una GPU de 80 GB en BF16 y puede servir peticiones concurrentes con mayor comodidad que el modelo base de 31,74 GB.
- Evaluacion comparativa de estrategias de poda en investigacion: el modelo sirve como referencia reproducible de un pipeline de poda guiada por enrutamiento y ajuste LoRA, util para estudiar el equilibrio entre tamano y calidad en arquitecturas MoE.
- Traduccion asistida en entornos con memoria limitada: al reducir el peso en disco de 31,74 GB a 24,64 GB, permite desplegar el modelo en infraestructuras donde el modelo base original no cabria, manteniendo una calidad cercana en en→ja.

## Benchmarks y rendimiento

Evaluacion sobre el split de test de FLEURS, primeras 40 frases alineadas entre japones e ingles, 40 por direccion, decodificacion greedy, metrica chrF (sacrebleu, char_order=6, beta=2). Una ejecucion por condicion. Los valores absolutos no son directamente comparables con los oficiales de HYMTPruned porque la seleccion de frases difiere; la comparacion es valida dentro del mismo entorno local.

| Modelo | Tamano | en→ja chrF | ja→en chrF |
|---|---|---|---|
| Base (64 expertos) | 31,74 GB | 41,85 | 58,39 |
| 48 expertos, sin ajuste | 24,64 GB | 40,59 | 56,54 |
| 48 expertos + LoRA 300 (este modelo) | 24,64 GB | 40,97 | 56,60 |
| 32 expertos, sin ajuste | 17,54 GB | 31,45 | 47,00 |
| 32 expertos + LoRA 300 | 17,54 GB | 35,57 | 54,22 |
| 32 expertos + LoRA 1500 | 17,54 GB | 33,73 | 54,82 |

La poda a 48 expertos cuesta aproximadamente 1-2 puntos chrF; la poda a 32 cuesta unos 10 puntos y el LoRA no los recupera. La velocidad de generacion es practicamente identica tras la poda, ya que top_k se mantiene en 8 y los parametros activos por token no cambian; el ahorro es de disco y memoria.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 24,6 GB solo para pesos, mas memoria para el contexto y las activaciones; se recomienda una GPU con al menos 32 GB para margen operativo.
- GPU recomendadas: A100 de 40 GB u 80 GB, H100, o GPUs profesionales con 48 GB o mas. En consumer, una RTX 4090 (24 GB) queda al limite y probablemente no permite cargar los pesos completos en BF16 sin cuantizacion.
- Cabe en consumer GPU solo si se cuantiza, pero no se han medido tamanos ni velocidades en Q4 u otras cuantizaciones.
- Opciones de despliegue: `transformers` con soporte de `hy_v3` (medido con transformers 5.27.1 y torch 2.14, sin `trust_remote_code`). No se documenta soporte verificado en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La velocidad de generacion no cambia con la poda segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Contexto | en→ja chrF | ja→en chrF | Licencia |
|---|---|---|---|---|---|---|
| HYMTPruned-JAEN-48E (este) | 12,3B | 24,64 GB | no disponible | 40,97 | 56,60 | Apache-2.0 |
| schift-io/HYMTPruned-KOENJA-16B (base) | 15,87B | 31,74 GB | no disponible | 41,85 | 58,39 | Apache-2.0 |
| Version podada a 32 expertos + LoRA 1500 | no disponible | 17,54 GB | no disponible | 33,73 | 54,82 | Apache-2.0 |

No se dispone de datos de benchmarks de otros modelos de traduccion comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion se limita a 40 frases por direccion con una seleccion distinta a la del benchmark oficial; no se midio la varianza estadistica.
- El ajuste de recuperacion uso LoRA con los expertos congelados; un ajuste completo de los expertos podria recuperar mas calidad.
- Las estadisticas de enrutamiento provienen de 200 pares de FLEURS; el uso de expertos puede diferir en otros dominios.
- El rendimiento en coreano no se midio y se espera degradado, al ser una especializacion japones-ingles.
- Los nombres propios pueden fallar con mas frecuencia tras la poda; el autor cita el ejemplo de「熊本の空は青く澄んでいます。」traducido como "the sky over kumano is a clear blue".
- No se han medido tamano ni velocidad en cuantizacion (por ejemplo Q4).
- Riesgo de alucinacion y sesgos: no documentados especificamente, pero inherentes a un modelo de traduccion entrenado sobre FLEURS.
- Licencia Apache-2.0, que permite uso comercial, pero el usuario debe verificar el cumplimiento de las condiciones del modelo base y de los datos de entrenamiento (FLEURS, CC-BY-4.0).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gachimoto/HYMTPruned-JAEN-48E
- Modelo base: https://huggingface.co/schift-io/HYMTPruned-KOENJA-16B
- Modelo original de Tencent: Hy-MT3-30B-A3B (referenciado en la model card, sin enlace directo en la informacion disponible)
- Dataset FLEURS (CC-BY-4.0): no disponible enlace directo en la informacion proporcionada
