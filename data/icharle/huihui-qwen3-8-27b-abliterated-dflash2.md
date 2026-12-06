# icharle/Huihui-Qwen3.8-27B-abliterated-DFlash2

## Resumen

Huihui-Qwen3.8-27B-abliterated-DFlash2 es un modelo borrador (draft model) para decodificacion especulativa DFlash2, desarrollado por el usuario icharle. No es un modelo de lenguaje autonomo: es un drafter de 1.924 millones de parametros que acelera la inferencia del modelo objetivo huihui-ai/Huihui-Qwen3.8-27B-abliterated, una variante "abliterated" (con los rechazos de seguridad suprimidos) construida sobre Qwen3.8-27B. El modelo parte de los pesos oficiales de z-lab/Qwen3.8-27B-DFlash2 y se ajusta finamente sobre las propias salidas del modelo objetivo.

La relevancia de esta publicacion es metodologica mas que de rendimiento: el autor documenta de forma explicita un resultado negativo. El drafter ajustado aprende la distribucion del modelo abliterated (la perdida de validacion baja un 13%), pero la longitud de aceptacion apenas mejora un 1,5% y la velocidad real de decodificacion es indistinguible del drafter oficial dentro del ruido entre ejecuciones. La conclusion es que la abliteration apenas desplaza la distribucion de salida en prompts ordinarios, por lo que el drafter oficial ya encaja bien con el modelo objetivo.

Tecnicamente es un modelo de difusion por bloques (block diffusion) para decodificacion especulativa, con 81 tensores en BF16 y la misma arquitectura, nombres de tensor y config.json que el drafter oficial, lo que garantiza compatibilidad directa con SGLang. El repositorio incluye datos, scripts de entrenamiento y resultados por peticion para hacer el experimento reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 (block diffusion) para decodificacion especulativa; drafter de 81 tensores |
| Parametros totales | 1.924.404.480 (1,92 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con seq length 3072) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |
| Tamano del repositorio | 3,8 GB |
| Modelo base | z-lab/Qwen3.8-27B-DFlash2 (finetune) |
| Modelo objetivo | huihui-ai/Huihui-Qwen3.8-27B-abliterated |
| Tokens de borrador por paso | 8 (`--speculative-num-draft-tokens 8`) |
| Inferencia | `inference: false` en la model card; se sirve via SGLang |

## Arquitectura y entrenamiento

El modelo es un drafter DFlash2 basado en difusion por bloques: predice bloques de tokens candidatos que el modelo objetivo verifica en un solo paso. Mantiene exactamente la misma arquitectura, nombres de tensor y config.json que el drafter oficial (81 tensores, BF16), con dos codebooks de selector. El objetivo de entrenamiento original de DFlash2 no esta publicado; el autor reconstruye uno equivalente con la receta `TrainDFlash2Recipe` de NVIDIA NeMo Automodel (commit d433bc8), que combina entropia cruzada por bloque con entropia cruzada top-K del selector, block size 8, 64 anchors, longitud de secuencia 3072, decaimiento de perdida gamma 4.0 y peso de perdida del selector 0.5.

Los datos de entrenamiento proceden del dataset icharle/Huihui-Qwen3.8-27B-abliterated-selfdistill: aproximadamente 12.000 prompts de UltraChat, alpaca-gpt4-zh, COIG-CQIA, open-perfectblend, GSM8K train y Magicoder, respondidos por el propio modelo objetivo en BF16 (temperatura 1.0, top_p 0.95, top_k 20, hasta 2560 tokens, razonamiento conservado). Se generaron 11.659 conversaciones para entrenamiento y las ultimas 300 por identificador para validacion. El ajuste parte de los 81 tensores oficiales (warm start) con los dos codebooks del selector congelados, dejando 1.797 B parametros entrenables. Se uso el optimizador flashoptim FlashAdamW con pesos maestros de 24 bits, lr 1e-4 (3% warmup, coseno hasta 1e-5), betas (0.9, 0.95) y batch efectivo de 16 conversaciones; una epoca equivale a 729 pasos. El entrenamiento completo se ejecuto en una sola GPU de 96 GB con objetivo y drafter en el mismo proceso, en 2 h 05 min y con un pico de 66 GiB. Se realizo ademas una segunda ejecucion mas agresiva (lr 3e-4, 2 epocas, codebooks descongelados) cuyos pesos no se publicaron por dar peores resultados.

## Capacidades

- Decodificacion especulativa: genera tokens candidatos que el modelo objetivo verifica, acelerando la inferencia del modelo huihui abliterated.
- Aceleracion medida: aproximadamente 140 tok/s en matematicas y codigo, y 80 tok/s en chat y chino, frente a 27 tok/s sin decodificacion especulativa (un solo stream).
- Compatibilidad directa con SGLang 0.5.23 mediante `--speculative-algorithm DFLASH`.
- Soporte de parser de razonamiento de Qwen3 (`--reasoning-parser qwen3`), con modo de razonamiento activado.
- Idiomas: ingles y chino.
- No genera texto de forma autonoma: requiere siempre el modelo objetivo para verificar los borradores.
- No soporta tool calling, agentes ni vision por si mismo; esas capacidades residen en el modelo objetivo.

## Casos de uso

- Aceleracion de inferencia en produccion del modelo huihui abliterated: desplegar este drafter junto al objetivo en SGLang para multiplicar por aproximadamente 5 la velocidad en matematicas y codigo (de 27 a 140 tok/s) en un solo stream.
- Servicio de chat de baja latencia: usar el drafter para reducir el tiempo hasta el primer token y el tiempo total en conversaciones multi-turno, con la salvedad de que la longitud de aceptacion en chat es menor (en torno a 3,7 frente a 6,3 en matematicas).
- Generacion de codigo asistida: la alta longitud de aceptacion en HumanEval (6,34 en c1) lo hace adecuado para autocompletado y generacion de funciones en pipelines de desarrollo.
- Razonamiento matematico interactivo: con aceptacion de 6,28 en GSM8K, es util en entornos donde el modelo objetivo resuelve problemas paso a paso y la latencia importa.
- Investigacion en decodificacion especulativa: el repositorio sirve como caso de estudio reproducible de resultado negativo, con datos, scripts y resultados por peticion en `results/`.
- Reproduccion de experimentos de destilacion: los scripts de construccion de prompts, autodestilacion, preparacion de datos, entrenamiento, validacion y benchmark permiten replicar el pipeline sobre otros modelos objetivo.
- Despliegue en hardware de gama alta: con 1,92 B parametros en BF16, el drafter ocupa poco espacio adicional frente al objetivo de 27 B, lo que permite alojar ambos en una sola GPU de 96 GB.

## Benchmarks y rendimiento

Longitud de aceptacion (tokens por paso de verificacion del objetivo) con SGLang 0.5.23, objetivo huihui BF16 en una RTX PRO 6000 Blackwell (96 GB), 8 tokens de borrador, decodificacion greedy, razonamiento activado, 1024 tokens nuevos:

| Drafter | math c1 | code c1 | chat c1 | zh c1 | math c8 | code c8 | chat c8 | zh c8 |
|---|---|---|---|---|---|---|---|---|
| oficial z-lab | 6,36 | 6,40 | 3,78 | 3,67 | 6,36 | 6,54 | 3,17 | 3,28 |
| este repo (paso 729) | 6,28 | 6,34 | 3,74 | 3,60 | 6,36 | 6,55 | 3,05 | 3,21 |
| este repo (paso 400, no publicado) | 6,33 | 6,29 | 3,83 | 3,58 | 6,34 | 6,53 | 3,11 | 3,23 |
| ejecucion v2 (lr 3e-4, no publicada) | 6,14 | 6,35 | 3,59 | 3,57 | 6,25 | 6,48 | 2,99 | 3,17 |

Validacion con teacher forcing sobre 300 conversaciones autodestiladas reservadas (metricas de NeMo):

| Drafter | val loss | val accept_len | base accept_len | recall de candidatos |
|---|---|---|---|---|
| oficial z-lab | 2,815 | 3,880 | 3,780 | 0,804 |
| este repo | 2,456 | 3,940 | 3,797 | 0,819 |
| ejecucion v2 | 2,484 | 3,891 | 3,756 | 0,817 |

Velocidad en un solo stream con cualquiera de los dos drafters: aproximadamente 140 tok/s en matematicas y codigo, y 80 tok/s en chat y chino, frente a 27 tok/s sin decodificacion especulativa. El autor concluye que este drafter no es mas rapido que el oficial: la mejora de perdida de validacion (-13%) no se traduce en mejora de aceptacion real (+1,5%) ni en velocidad de decodificacion.

## Requisitos de hardware

- VRAM del drafter: aproximadamente 3,8 GB en BF16 (1,92 B parametros); se suma a la del modelo objetivo de 27 B.
- Configuracion de referencia del autor: una RTX PRO 6000 Blackwell de 96 GB con objetivo y drafter en el mismo proceso (pico de 66 GiB durante el entrenamiento).
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB), A100 80 GB, H100 80 GB; cualquier GPU con memoria suficiente para alojar el objetivo de 27 B en BF16 junto al drafter.
- No cabe por si solo en GPU de consumo como criterio aislado: el requisito real lo marca el modelo objetivo de 27 B, no el drafter.
- Despliegue: SGLang (unica via documentada, con `--speculative-algorithm DFLASH`). La model card indica `inference: false`, por lo que no esta pensado para uso directo con transformers.
- Latencia y throughput: aproximadamente 140 tok/s en matematicas y codigo y 80 tok/s en chat y chino en un solo stream, frente a 27 tok/s sin decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Aceptacion math c1 | Aceptacion chat c1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| este repo (Huihui-DFlash2) | 1,92 B | drafter DFlash2 ajustado | 6,28 | 3,74 | apache-2.0 | Hugging Face |
| z-lab/Qwen3.8-27B-DFlash2 | 1,92 B | drafter DFlash2 oficial | 6,36 | 3,78 | apache-2.0 | Hugging Face |
| Ejecucion v2 del autor (no publicada) | 1,92 B | drafter DFlash2, lr 3e-4 | 6,14 | 3,59 | apache-2.0 | no disponible |

Frente al drafter oficial, este modelo empata en decodificacion real (diferencias dentro del ruido) y mejora la perdida de validacion con teacher forcing (2,456 frente a 2,815), pero no supera la longitud de aceptacion. No se dispone de datos de otros drafters comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es mas rapido que el drafter oficial: el propio autor lo declara explicitamente; en decodificacion real las diferencias estan dentro del ruido entre ejecuciones.
- Solo funciona como drafter: no genera texto de forma autonoma y requiere el modelo objetivo huihui-ai/Huihui-Qwen3.8-27B-abliterated y SGLang.
- La aceptacion es notablemente menor en chat y chino (en torno a 3,6-3,7) que en matematicas y codigo (en torno a 6,3), por ser texto menos predecible.
- El modelo objetivo es una variante abliterated: se han suprimido los rechazos de seguridad, lo que implica un mayor riesgo de generar contenido inapropiado o danino. No se debe desplegar en produccion orientada al publico sin filtros adicionales.
- Riesgo de alucinacion: inherente al modelo objetivo de 27 B; el drafter no lo mitiga ni lo agrava, ya que el objetivo verifica todos los tokens.
- Idiomas limitados a ingles y chino; no hay soporte documentado de otros idiomas.
- El objetivo de entrenamiento de DFlash2 original no esta publicado; la receta de NeMo es una reconstruccion, lo que limita la comparabilidad con el drafter oficial.
- La ejecucion con learning rate mas alto (v2) empeora los resultados, lo que sugiere que el ajuste fino adicional aleja al drafter del optimo oficial.
- Licencia apache-2.0, que permite uso comercial, pero sujeta a las condiciones del modelo objetivo y del drafter original.
- Popularidad muy baja (95 descargas, 0 likes en el momento de la consulta): no hay validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/icharle/Huihui-Qwen3.8-27B-abliterated-DFlash2
- Modelo base (drafter oficial): https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Modelo objetivo: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Dataset de autodestilacion: https://huggingface.co/datasets/icharle/Huihui-Qwen3.8-27B-abliterated-selfdistill
- Blog de DFlash2: https://inco.ai/blog/dflash2/
- Repositorio GitHub de DFlash: https://github.com/z-lab/dflash
