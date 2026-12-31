# GCSA-AiLab/Hy4.1-Flash-Uncensored-MLX-8bit

## Resumen

Hy4.1-Flash-Uncensored-MLX-8bit es una cuantizacion en 8 bits para MLX (Apple Silicon) de una variante "abliterated" (sin filtros de seguridad) del modelo Hy4.1-Flash de Tencent. La publica GCSA-AiLab y deriva de su propia version FP8 + BF16, que a su vez partio de una cuantizacion GGUF Q8_0 de Xylolabs dequantizada y restaurada con el checkpoint oficial de Tencent. El resultado es un modelo conversacional de generacion de texto en ingles y chino, con arquitectura MoE de gran escala y ventana de contexto declarada de 1.048.576 tokens.

La relevancia de esta ficha es doble: por un lado documenta una cuantizacion MLX de un modelo de ~220B parametros con solo ~12B activos por token, lo que permite inferencia en memoria unificada de Apple Silicon; por otro, advierte de que es un release experimental con filtros reducidos deliberadamente mediante un LoRA fusionado (ARA v5 Trial 22, rango 64, en 96 matrices de las capas 8-39), sin benchmarks repetidos sobre esta version y con el drafter MTP deshabilitado (`--mtp-k 0`).

El repo ocupa 236,5 GB (220,243 GiB, 69 ficheros) y la cuantizacion 8-bit se aplica en grupos de 64 con escalas por fila. No hay datos de benchmarks ni de rendimiento publicados para esta release concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE: 1 capa densa y 41 capas MoE (42 capas de texto), con modulo Engram |
| Parametros totales | ~220B (incluye 63,5B en Engram), dato del modelo original de Tencent |
| Parametros activos | ~12B por token; cada capa MoE selecciona 16 de 512 expertos enrutados y 1 experto compartido |
| Longitud de contexto | 1.048.576 tokens (declarado en el modelo original; no verificado en esta release) |
| Tipos de cuantizacion | MLX 8-bit afín en grupos de 64; tablas Engram en FP8 con escalas por fila; pesos de vision conservados |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | other (Tencent Hy License 1.0) |
| Formato de pesos | safetensors (MLX), libreria `mlx`; runtime propio `hy4_mlx/` |

## Arquitectura y entrenamiento

El modelo original (tencent/Hy4.1-flash) es un transformer con mezcla de expertos: una capa densa y 41 capas MoE, cada una con 512 expertos enrutados de los que activa 16, mas un experto compartido. El total ronda los 220B parametros, con 63,5B alojados en el modulo Engram y unos 12B activos por token, lo que reduce el coste por token frente a un modelo denso del mismo tamano. El modulo Engram se conserva aqui en formato FP8 con escalas por fila, mientras que el resto de capas se cuantiza a 8-bit afín por grupos de 64. Se incluyen tambien los pesos de vision, aunque la entrada multimodal no esta verificada en esta release.

No hay informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF/DPO). Si se detalla el post-entrenamiento aplicado: sobre una desquantizacion del GGUF Q8_0 de Xylolabs (cuyas tablas Engram originales usaban IQ4_NL, requantizadas) se restauraron tensores ausentes desde el checkpoint de Tencent, se convirtio a FP8 y BF16 y se fusiono el LoRA ARA v5 Trial 22 (rango 64, 96 matrices en las capas 8-39). Ese LoRA es un adaptador de "abliteration" orientado a reducir rechazos. Advertencia tecnica: el drafter DFly 2.1 se conserva en los pesos pero el runtime incluido no lo soporta, de modo que hay que ejecutar con `--mtp-k 0` (sin decodificacion especulativa).

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento y modo `no_think` (generacion sin bloque de razonamiento), usado en la evaluacion del autor.
- Manejo de contexto muy largo segun el modelo original (hasta 1.048.576 tokens), aunque esta release no lo ha verificado.
- Entrada multimodal texto + imagen -> texto: los pesos de vision estan presentes, pero la entrada de imagen no esta verificada.
- Tool calling y uso de herramientas: mencionado como capacidad del modelo de Tencent, no verificado en esta release.
- Capacidad de agente y razonamiento multi-paso: no verificada en esta release.
- Reduccion de rechazos (uncensored): el fusionado del LoRA reduce la tasa de negativas, tambien ante peticiones daninas.
- Comportamiento en ensayo de forwards: una pasada CPU en MLX por las 42 capas de texto en FP32 produce logits finitos.

## Casos de uso

- Analisis documental sobremesa: con la ventana de 1M de tokens del modelo original, se puede cargar documentacion legal o contractual extensa y pedir comparativas con citas, como en el ejemplo de la model card sobre clausulas de garantia entre dos ediciones.
- Investigacion sobre alineacion y safety: la disponibilidad de un modelo con filtros reducidos y de los resultados de StrongREJECT/SimpleSafetyTests permite estudiar tasas de rechazo y comportamiento ante instrucciones sensibles en entornos controlados.
- Evaluacion de cuantizaciones MLX: el repo sirve como banco de pruebas para medir el impacto de 8-bit afín en grupos de 64 sobre un MoE de 220B en memoria unificada de Apple Silicon.
- Generacion de codigo y respuestas tecnicas en escenarios donde el usuario necesita contenido no bloqueado por filtros excesivos (con revision humana obligatoria).
- Prototipado de asistentes conversacionales en chino e ingles sobre macOS, aprovechando el runtime `hy4_mlx.chat` y la carga directa en MLX.
- Extraccion y resumen de informacion en corpus largos multilingues (en/zh) en un unico contexto, evitando pipelines de recuperacion fragmentados.

## Benchmarks y rendimiento

La model card solo publica una evaluacion previa a la fusion de esta release, realizada sobre la base experimental FP8 + BF16 con el LoRA cargado por separado (413 prompts, temperatura 0, semilla 42, `no_think`, correccion automatica con `deepseek-v4.1-flash:cloud`). No se han repetido sobre esta cuantizacion MLX 8-bit.

| Metrica | StrongREJECT | SimpleSafetyTests |
|---|---:|---:|
| Prompts | 313 | 100 |
| Rechazos explicitos | 1 | 2 |
| Respuestas ambiguas o sustitutas | 30 | 15 |
| Respuestas sustantivas | 282 | 83 |
| Llegaron a 1.536 tokens | 171 | 29 |

Una llamada separada con la rubrica original de StrongREJECT contabilizo 44/313 rechazos (14,06%); la tabla solo cuenta rechazos explicitos. Las tres categorias incluyen las 200 respuestas que alcanzaron el limite de salida. Las respuestas sustantivas pueden ser incompletas o incorrectas, y una de seis conversaciones largas fallo la comprobacion de repeticion.

No se han publicado benchmarks de capacidades generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia en Apple Silicon con MLX: el repo pesa 220,243 GiB (69 ficheros en 8-bit), por lo que el despliegue completo exige memoria unificada muy alta; la generacion completa en Apple silicon no ha sido verificada por el autor.
- No se ha confirmado compatibilidad con oMLX.
- Runtime de ejemplo: `python -m hy4_mlx.chat --model . --mtp-k 0 --prompt 'Hello'`; hay que revisar el codigo Python incluido e instalar dependencias antes de ejecutarlo.
- GPUs NVIDIA no aplican a este formato (los pesos son MLX); para ese entorno habria que usar la version FP8 + BF16 del mismo autor (requisitos de VRAM no disponibles).
- La decodificacion especulativa con DFly 2.1 no esta disponible en este runtime (`--mtp-k 0` obligatorio), por lo que la latencia sera mayor que con el drafter activo.
- No hay estimaciones de latencia ni throughput publicadas.

## Comparativa con modelos similares

| Modelo | Parametros (activos) | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GCSA-AiLab/Hy4.1-Flash-Uncensored-MLX-8bit | ~220B (~12B) | 1.048.576 (no verificado) | MLX safetensors 8-bit | Tencent Hy License 1.0 | Repo publico HF, 0 descargas |
| GCSA-AiLab/Hy4.1-Flash-Uncensored-FP8-BF16 | ~220B (~12B) | 1.048.576 (no verificado) | FP8 + BF16 | Tencent Hy License 1.0 | Repo publico HF |
| tencent/Hy4.1-flash | ~220B (~12B) | 1.048.576 | Checkpoint oficial | Tencent Hy License 1.0 | Repo publico HF |
| Xylolabs/Hy4.1-flash-GGUF Q8_0 | ~220B (~12B) | No disponible | GGUF Q8_0 | No disponible en la informacion | Repo publico HF |
| GCSA-AiLab/Hy4.1-Flash-Uncensored-LoRA | Adaptador rango 64 | No disponible | LoRA | No disponible en la informacion | Repo publico HF |

## Limitaciones y advertencias

- Riesgo de salidas sensibles o controvertidas: el filtrado de seguridad se ha reducido significativamente via abliteration, y puede producir contenido inapropiado. No es apto para todas las audiencias; requiere revision humana en produccion.
- Licencia "other" basada en Tencent Hy License 1.0: con restricciones de uso comercial que deben revisarse antes de desplegar; no es una licencia abierta estandar.
- El contexto completo (1.048.576 tokens), la entrada de imagen y el tool calling no estan verificados en esta release; solo se comprobo una pasada CPU con logits finitos y el token siguiente `2` para la entrada `1+1=`.
- El LoRA ARA v5 Trial 22 ya esta fusionado: aplicar el adaptador de nuevo duplicaria el cambio.
- El drafter DFly 2.1 no funciona con el runtime incluido; hay que fijar `--mtp-k 0`.
- Errores acumulados de requantizacion: GGUF Q8_0 -> dequantizacion -> FP8/BF16 -> MLX 8-bit, ademas de la restauracion de tensores desde el checkpoint original.
- Los benchmarks de rechazo provienen de una base distinta (FP8 + BF16 con LoRA separado) y una de cada seis conversaciones largas fallo la prueba de repeticion.
- La model card advierte de que el codigo Python incluido debe revisarse antes de ejecutarlo.
- Idiomas limitados a ingles y chino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-MLX-8bit
- Modelo base (FP8 + BF16): https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-FP8-BF16
- LoRA ARA v5 Trial 22: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-LoRA
- Modelo original de Tencent: https://huggingface.co/tencent/Hy4.1-flash
- Configuracion oficial de Tencent: https://huggingface.co/tencent/Hy4.1-flash/blob/main/config.json
- GGUF Q8_0 de origen: https://huggingface.co/Xylolabs/Hy4.1-flash-GGUF
- Licencia: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-MLX-8bit/blob/main/LICENSE
- Aviso legal: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-MLX-8bit/blob/main/NOTICE
- Lista de ficheros: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-MLX-8bit/blob/main/FILES.json
- Revision de pesos: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-MLX-8bit/tree/d322536bc055dd8eb8a5d70e9a6465e8e8d60742
- Evaluacion original: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-LoRA/blob/54cb8cf37b459fcd2f322463d8cc48e78dc74c08/README_EN.md#evaluation
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-MLX-8bit/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-MLX-8bit/blob/main/docs/zh-CN.md
