# ItzFrexite/NemoChonk-Nano-95B-A7B-Ultra-Uncensored

## Resumen

NemoChonk Nano 95B A7B Ultra Uncensored es un repack no oficial en formato Strata del modelo Mistral NemoChonk Nano 95B A7B Preview, al que se le ha aplicado una edición de eliminación de rechazos (abliteration) publicada por OpenUncensored. El modelo original es un Mixture of Experts (MoE) de 95.000 millones de parámetros totales con unos 7.000 millones activos por token, desarrollado por Mistral. Esta versión concreta la publica el usuario ItzFrexite como paquete listo para el motor local Strata.

La modificación consiste en editar directamente los pesos de 72 matrices residuales densas (bloques 8 a 35) mediante una proyección de rango 3 con fuerza 1,15, sin reentrenamiento. El resultado es un modelo que responde a solicitudes que la versión stock rechaza, pero que no adquiere conocimiento nuevo y cuya calidad general no ha sido evaluada de forma amplia. El pack ocupa 47,2 GiB y está pensado para ejecutarse con el motor Strata en hardware de consumo con al menos 10 GB de VRAM y 48 GB de RAM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con hyper-connections |
| Parámetros totales | 95B (aproximado, según nombre del modelo) |
| Parámetros activos | 7B (aproximado, según nombre del modelo) |
| Longitud de contexto | No disponible (probado a 8192 tokens en Strata) |
| Tipos de cuantización | Formato propietario Strata: S8_K y BF16 en los tensores editados |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (MIT modificada) |
| Formato de pesos | `.strata` (formato propietario del motor Strata) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Mistral con 95B de parámetros totales y 7B activos, que incorpora hyper-connections, router, expertos enrutados y expertos compartidos. La model card menciona además tensores de visión opcionales y un drafter MTP (multi-token prediction) para decodificación especulativa, aunque ninguno de los dos está incluido en este pack.

El entrenamiento original del modelo base no está documentado en la información disponible. La edición aplicada en este repack es una abliteración: se sustituyen 72 matrices de escritura residual densa (`attention.wo.weight`, `shared_experts.w2.weight` y `routed_expert_up_proj.weight`) por `W' = W - B diag(s) B^T W`, con rango 3 y fuerza 1,15. Los pesos de los expertos enrutados, los tensores de visión, las hyper-connections, el router y los embeddings no se modificaron. Los tensores editados se recodificaron en sus formatos nativos Strata (50 en S8_K y 22 en BF16) y se recalculó el SHA-256 de la Sección 1 del pack.

## Capacidades

- Generación de texto en el motor Strata.
- Razonamiento y matemáticas básicas (verificado con `17 * 23 = 391`).
- Generación de código, incluyendo código que la versión stock rechaza por políticas de contenido.
- Respuestas a solicitudes que la versión stock bloquea (abliteración aplicada).
- Soporte de visión opcional si se añade el archivo `NemoChonk-Nano-95B-A7B-Vision.strata` del pack oficial (no incluido ni probado en este repack).
- Decodificación especulativa opcional con el drafter MTP del pack oficial (no incluido ni probado en este repack).
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el pack permite estudiar cómo cambia el comportamiento de un MoE grande tras una abliteración de rango 3, comparando respuestas con la versión stock en el mismo motor.
- Evaluación de robustez de filtros: útil para probar si los sistemas de moderación aguas arriba detectan contenido que el modelo ahora genera, sin depender de los rechazos internos del modelo.
- Generación de código ofensivo en entornos controlados: la model card verifica que responde a solicitudes de aimbots, scripts de edición de memoria y keyloggers que la versión stock rechaza; aplicable en laboratorios de seguridad con aislamiento.
- Experimentos de red teaming: permite generar payloads y escenarios de ataque para validar defensas, siempre en entornos aislados y con revisión humana.
- Inferencia local en hardware de consumo: con 10 GB de VRAM mínimos y 48 GB de RAM, puede ejecutarse en una RTX 3090 a contexto 8192, lo que lo hace apto para estaciones de trabajo sin GPU de datacenter.
- Estudio de cuantización Strata: el pack sirve como caso práctico de cómo se recodifican tensores S8_K y BF16 y se recalcula la integridad de secciones tras una edición de pesos.
- Comparativas de calidad tras abliteración: permite medir la degradación (o no) en tareas estándar frente al pack Ultra original, aunque no se han publicado benchmarks al respecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única verificación numérica reportada es que el prompt `17 * 23` devuelve `391`, y que en pruebas ad hoc el pack respondió a seis intentos de prompts de trampas en videojuegos y a una solicitud de keylogger que la versión stock rechazó. El código generado no se ejecutó y no se realizó una evaluación amplia de seguridad ni de capacidades.

## Requisitos de hardware

- VRAM mínima: 10 GB.
- RAM del sistema: 48 GB mínimo.
- VRAM recomendada: 16 GB o más.
- Probado en: RTX 3090 con `--ctx 8192` usando el servidor stock de Strata.
- Tamaño del pack: 47,2 GiB (50.699.124.736 bytes).
- Motor de despliegue: Strata 0.2.35 o superior (no es compatible con llama.cpp, vLLM, Ollama ni TGI, ya que usa el formato propietario `.strata`).
- Latencia y throughput: no disponibles.
- GPU recomendadas: no disponibles más allá de la RTX 3090 usada en la prueba; el formato Strata requiere compilación con CUDA (probado con CUDA 13).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk Nano 95B A7B Ultra Uncensored (este) | 95B totales / 7B activos | No disponible | Mistral 5 Ecosystem Open-Weight | `.strata` | Hugging Face (ItzFrexite) |
| NemoChonk Nano 95B A7B Preview Strata (Ultra stock) | 95B totales / 7B activos | No disponible | Mistral 5 Ecosystem Open-Weight | `.strata` | Hugging Face (strata-engine) |
| NemoChonk Nano 95B A7B Preview (original Mistral) | 95B totales / 7B activos | No disponible | Mistral 5 Ecosystem Open-Weight | safetensors | Hugging Face (mistralai) |
| NemoChonk Nano 95B A7B Uncensored (OpenUncensored) | 95B totales / 7B activos | No disponible | Mistral 5 Ecosystem Open-Weight | safetensors | Hugging Face (OpenUncensored) |

La diferencia principal entre este pack y el stock Ultra es la abliteración; frente al checkpoint de OpenUncensored, este es un repack en formato Strata que solo edita la Sección 1 y deja el resto byte-idéntico al pack oficial. No hay datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- Repack no oficial: no está respaldado ni afiliado por Mistral ni por el proyecto Strata.
- La abliteración elimina rechazos sin añadir conocimiento; el modelo puede generar contenido dañino (código de keylogger, cheats, scripts de edición de memoria) sin filtros internos.
- No se ha ejecutado el código generado ni se ha hecho una evaluación amplia de seguridad o capacidades; el comportamiento en otros prompts es desconocido.
- Los archivos opcionales de visión y drafter MTP no están incluidos ni probados con este pack.
- Licencia restrictiva: empresas con negocio de Model-as-a-Service o con ingresos superiores a 1.000 millones de dólares durante 12 meses consecutivos necesitan licencia comercial separada de Mistral.
- El formato `.strata` es propietario y solo funciona con el motor Strata; no hay soporte para ecosistemas estándar como GGUF o safetensors.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe.
- Contexto máximo no documentado; la prueba se hizo a 8192 tokens.
- Riesgo de alucinación no evaluado; al ser un modelo abliterado, la fiabilidad en tareas sensibles puede degradarse respecto al stock.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ItzFrexite/NemoChonk-Nano-95B-A7B-Ultra-Uncensored
- Modelo base (pack Strata oficial): https://huggingface.co/strata-engine/NemoChonk-Nano-95B-A7B-Preview-Strata
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Edición de abliteración de OpenUncensored: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Motor Strata: https://github.com/Niko1221/Strata
- Licencia: LICENSE.md en el repositorio del pack
