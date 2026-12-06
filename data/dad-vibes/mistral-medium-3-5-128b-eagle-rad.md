# dad-vibes/Mistral-Medium-3.5-128B-EAGLE-rad

## Resumen

Mistral-Medium-3.5-128B-EAGLE-rad es un contenedor de pesos en formato `.rad` para el motor de inferencia Radiance (y su fork para Windows, Brilliance, orientado a GPUs AMD RDNA4 con backend HIP). No se trata de un modelo generativo completo, sino de la cabeza de decodificación especulativa EAGLE de Mistral Medium 3.5 128B, empaquetada como drafter independiente que se coloca junto al contenedor del modelo principal.

El modelo base es `mistralai/Mistral-Medium-3.5-128B-EAGLE`, del que este repositorio es una cuantización Q8_0 convertida desde el release original en FP8 mediante la herramienta `rad-drafter` de Brilliance. El drafter propone tokens candidatos que el modelo principal verifica uno a uno, de modo que solo afecta a la velocidad de generación, nunca al contenido de la salida.

Es relevante porque permite acelerar la inferencia de un modelo de 128B en hardware AMD de consumo profesional (Radeon AI PRO R9700) sin alterar los resultados byte a byte, un caso poco habitual en el ecosistema, dominado por CUDA. El estado es de preview: requiere una build de desarrollo de Brilliance (0.4.1) que aún no está en release.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza EAGLE de decodificación especulativa (2 capas más proyección fc 12288 × 24576) sobre Mistral Medium 3.5 128B |
| Parametros totales | No disponible (el drafter ocupa 3.264.462.848 bytes en Q8_0; el modelo principal es de 128B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (drafter); el modelo principal asociado se distribuye en Q4_K_M y Q4_K_S |
| Idiomas soportados | No disponible |
| Licencia | Modified MIT (atribución obligatoria; sin derechos para empresas con ingresos consolidados mensuales globales superiores a 20 millones de dólares) |
| Formato de pesos | `.rad` (contenedor propietario de Radiance/Brilliance), convertido desde FP8 |
| Tamano del repo | 3,3 GB |
| Nombre de fichero | `medium-eagle-q8_0.rad` (sha256 `cc993b67078e521bc1f2dfc2ae621fb8a69997d14eb7dedb334c24bf5e2e4e97`) |
| Modelo base | `mistralai/Mistral-Medium-3.5-128B-EAGLE` @ `d31694b0` |
| Libreria | radiance |
| Hardware objetivo | AMD RDNA4 (ROCm/HIP), probado en Radeon AI PRO R9700 |

## Arquitectura y entrenamiento

El drafter reproduce la cabeza EAGLE del release de Mistral: dos capas más una proyección `fc` de 12288 × 24576, publicada originalmente en FP8 y convertida aquí a Q8_0 con una desviación RMS de aproximadamente el 0,55 % por peso. Consta de 19 tensores bajo la nomenclatura propia del modelo (`blk.88`, `blk.89`) y comparte el embedding y la cabeza de salida del modelo principal, por lo que no incluye esos pesos de forma redundante.

El funcionamiento es el de decodificación especulativa: el drafter genera varias propuestas por paso (3 en la configuración de referencia) y el modelo principal las valida en paralelo. La innovación práctica no está en el entrenamiento del drafter, sino en el empaquetado: un contenedor `.rad` autónomo, con checksum publicado, que el motor carga mediante la directiva `draft-model:` del perfil `mistral-medium-35-4card-b32-eagle`. No se dispone de información sobre el dataset de entrenamiento de la cabeza EAGLE ni sobre procesos de RLHF o DPO.

## Capacidades

- Aceleración de decodificación especulativa: propone tokens candidatos para el modelo principal, con una tasa de aceptación del 38-43 % según las pruebas del autor.
- Garantía de fidelidad: la salida es byte-idéntica con y sin drafter, ya que el modelo principal verifica cada token.
- Integración con Radiance/Brilliance: se carga como fichero independiente junto al contenedor del modelo principal.
- Perfil de tensor parallel 4 documentado para cuatro GPUs.
- No genera texto por sí mismo: carece de capacidad autónoma de generación, razonamiento, código o tool calling; todas esas capacidades residen en el modelo principal.
- Sin soporte multilingüe propio ni capacidades de visión o audio.

## Casos de uso

- Aceleración de inferencia en producción sobre AMD: desplegar Mistral Medium 3.5 128B en servidores con GPUs RDNA4 añadiendo este drafter para elevar el throughput de un solo stream de 21,2 a 26,1 tok/s, con el mismo hardware y sin cambios en las respuestas.
- Servicio de chat de baja latencia: en aplicaciones interactivas donde el tiempo hasta el primer token y la velocidad por token importan, el incremento de aproximadamente el 23 % en tok/s mejora la percepción de fluidez sin coste de calidad.
- Validación de pipelines de decodificación especulativa: sirve como referencia reproducible (checksum publicado, tasas de aceptación medidas) para equipos que evalúan técnicas de speculative decoding en sus propias cargas.
- Despliegue en clústeres de GPUs de consumo profesional: con unos 26 GiB de VRAM por tarjeta en tensor parallel 4 sobre R9700, permite servir un modelo de 128B en hardware AMD de gama profesional sin recurrir a aceleradores de datacenter.
- Sustitución del contenedor combinado: para equipos que prefieren gestionar el drafter por separado del modelo (por ejemplo, para actualizar solo uno de los dos), este repositorio evita descargar el fichero unificado Q4_K_S con la cabeza embebida.
- Reproducción de benchmarks internos: dado que la salida es determinista respecto al modelo principal, se puede usar para medir el impacto de la decodificación especulativa en latencia y throughput sin contaminar las métricas de calidad.

## Benchmarks y rendimiento

Datos publicados por el autor (2026-12-06, cuatro Radeon AI PRO R9700 a tensor parallel 4, tarjetas al -20 % de potencia, modelo Q4_K_M):

| Metrica | Con drafter | Sin drafter |
|---|---|---|
| Throughput, un solo stream | 26,1 tok/s | 21,2 tok/s |
| Tokens por paso | 2,15 | No aplica |
| Borradores aceptados | 38-43 % | No aplica |
| Fidelidad de salida | 12/12 respuestas byte-idénticas | Referencia |
| VRAM por tarjeta | ~26 GiB | ~26 GiB |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible; el drafter no altera la calidad del modelo principal por diseño.

## Requisitos de hardware

- VRAM: aproximadamente 26 GiB por tarjeta en la configuración de referencia (4 × R9700, tensor parallel 4, modelo Q4_K_M más este drafter de 3,3 GB).
- GPUs validadas: AMD Radeon AI PRO R9700 (RDNA4) con backend HIP/ROCm.
- GPU de consumo: no hay datos de funcionamiento en GPUs de consumo convencionales; el requisito de RDNA4 y la build de desarrollo de Brilliance limitan el despliegue a ese segmento.
- Despliegue: exclusivamente mediante el motor Radiance y su fork Brilliance (build de desarrollo 0.4.1, rama principal, plugin `mistral3`). No hay soporte para vLLM, llama.cpp, Ollama ni TGI, dado el formato `.rad`.
- Latencia y throughput: 26,1 tok/s por stream en la configuración medida; no se publican datos de concurrencia ni de batching.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Formato / motor |
|---|---|---|---|---|---|
| Mistral-Medium-3.5-128B-EAGLE-rad (este) | Drafter EAGLE cuantizado Q8_0 | 2 capas + fc (3,3 GB) | No disponible | Modified MIT | `.rad` / Radiance, Brilliance |
| mistralai/Mistral-Medium-3.5-128B-EAGLE | Drafter EAGLE original | 2 capas + fc | No disponible | Modified MIT | FP8 (formato original) |
| dad-vibes/Mistral-Medium-3.5-128B-Q4_K_S-EAGLE-rad | Modelo principal + drafter en un solo fichero | 128B | No disponible | Modified MIT | `.rad` / Radiance, Brilliance |
| dad-vibes/Mistral-Medium-3.5-128B-Q4_K_M-rad | Modelo principal (sin drafter) | 128B | No disponible | Modified MIT | `.rad` / Radiance, Brilliance |

No se dispone de datos de rendimiento comparativo frente a drafters equivalentes en otros motores (por ejemplo, variantes EAGLE para vLLM o TensorRT-LLM) en la información proporcionada.

## Limitaciones y advertencias

- Estado preview: requiere la build de desarrollo 0.4.1 de Brilliance, en la rama principal y no incluida en ningún release; no es apto para producción estable sin asumir ese riesgo.
- Dependencia total del motor: el formato `.rad` solo lo lee Radiance/Brilliance; no es portable a otros runners.
- Hardware restringido: validado únicamente en AMD RDNA4 (R9700) con HIP; sin datos en otras arquitecturas.
- Licencia restrictiva: la Modified MIT exige atribución y excluye a empresas con ingresos consolidados mensuales globales superiores a 20 millones de dólares; conviene revisar el texto de `LICENSE` antes de un uso comercial.
- Sin capacidades autónomas: no genera texto, razona ni ejecuta tool calling por sí mismo; cualquier evaluación de calidad debe hacerse sobre el modelo principal.
- Sin datos de sesgos, alucinación o cobertura idiomática: la información disponible no los documenta, y en cualquier caso dependen del modelo principal, no del drafter.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria independiente.
- Fecha de creación futura (2026-12-06) en los metadatos: conviene verificar la procedencia y vigilar posibles actualizaciones del perfil o del checksum.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dad-vibes/Mistral-Medium-3.5-128B-EAGLE-rad
- Modelo base (EAGLE head): https://huggingface.co/mistralai/Mistral-Medium-3.5-128B-EAGLE
- Modelo principal: https://huggingface.co/mistralai/Mistral-Medium-3.5-128B
- Contenedor principal Q4_K_M: https://huggingface.co/dad-vibes/Mistral-Medium-3.5-128B-Q4_K_M-rad
- Contenedor unificado Q4_K_S con EAGLE: https://huggingface.co/dad-vibes/Mistral-Medium-3.5-128B-Q4_K_S-EAGLE-rad
- Motor Brilliance (fork de Radiance para Windows, AMD RDNA4): https://github.com/adamczhang/Brilliance
