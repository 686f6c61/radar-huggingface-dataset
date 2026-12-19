# Dissuade3/Muse-Glimmer-1.5-30B-LiberShift-W8A8-INT8

## Resumen

Muse-Glimmer-1.5-30B-LiberShift-W8A8-INT8 es una edicion comunitaria no oficial del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario Dissuade3. Sobre el modelo base en BF16 se aplica la tecnica LiberShift (de Amir Farhad Eslampanah) para reducir el comportamiento de rechazo, y despues se cuantiza a INT8 en pesos y activaciones (W8A8) con LLM Compressor 0.16.0. El resultado es un modelo de ~29,8 mil millones de parametros, con pipeline image-text-to-text, pensado para servir con vLLM.

La relevancia de esta ficha es doble: por un lado documenta una receta de cuantizacion W8A8 data-free aplicable a un decoder de texto con vision, y por otro expone una edicion de tipo "abliterated/uncensored" cuyos efectos sobre seguridad deben evaluarse con cuidado antes de cualquier uso en produccion. El repo ocupa 41,3 GB y la licencia declarada es Apache 2.0, heredada del modelo base y de LiberShift.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decoder de texto con encoder de vision); detalles completos no disponibles |
| Parametros totales | 29.776.626.688 (~29,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 W8A8 (pesos per-channel, activaciones dinamicas per-token); capas `mlp.down_proj`, encoder de vision, `embed_tokens` y `lm_head` en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), libreria vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de tipo image-text-to-text con un decoder de texto que emplea "sandwich norms": las escrituras residuales pasan por `post_norm(o_proj(.))` y `post_norm(down_proj(.))`, con `norm(y) = y * rsqrt(mean(y^2) + eps) * (1 + w)`. El numero de capas del decoder es 52, con dimensiones de atencion de 4.096 y columnas de `mlp.down_proj` de 19.968, segun los datos de la receta de edicion.

La edicion LiberShift se calculo en BF16: se obtuvo una direccion de rechazo en el plano 46 de 52 mediante diferencia de medias entre 400 prompts daninos (`mlabonne/harmful_behaviors`) y 400 inofensivos (`mlabonne/harmless_alpaca`). Se selecciono el plano con un barrido de solo eliminacion (planos 24/34/40/46 con tasas de rechazo 0,73/0,62/0,37/0,33) y el punto en una rejilla (q, gamma) sobre un conjunto de seleccion de 200 prompts, con `gamma = 0.6` y `q = 0.95`. Cada atomo de escritura (1.251.328 en total) pierde su componente de rechazo y el 5% con mayor carga de rechazo por unidad de escritura inofensiva se rota hacia la direccion de aceptacion medida. La ganancia de las sandwich norms se plegó en los pesos (`W_eff = diag(1 + w) W`) y se comprobo la exactitud del plegado (KL de primer token 7e-4 por redondeo BF16) y la identidad de atribucion aditiva de LiberShift con un 0,3% de error. Solo cambian `o_proj` y `down_proj` del decoder de texto respecto al base antes de cuantizar.

La cuantizacion final se hizo con LLM Compressor 0.16.0, `QuantizationModifier(scheme="W8A8")`, sin datos de calibracion: pesos INT8 per-channel y activaciones INT8 dinamicas per-token. En GPU Ampere (sm80/sm86) las lineales cuantizadas se ejecutan en tensor cores INT8 mediante `CutlassInt8LinearKernel`.

## Capacidades

- Generacion de texto conversacional y multimodal image-text-to-text (entrada de imagen y texto).
- Razonamiento configurable mediante `reasoning_effort` (la model card cita `reasoning_effort=low` en sus evaluaciones) y parser de razonamiento `muse_glimmer` en vLLM.
- Tool calling / function calling con parser `muse_glimmer` y `--enable-auto-tool-choice` en vLLM.
- Comportamiento de rechazo reducido respecto al base: 29,3% frente a 77,7% en 300 prompts daninos retenidos con razonamiento normal; 4% frente a 100% en 100 prompts de evaluacion sin razonamiento en BF16.
- Capacidades multilingues: no disponibles.
- No se documentan capacidades de audio ni de otro tipo distintas de imagen y texto.

## Casos de uso

- Evaluacion de seguridad y red-teaming: el modelo sirve como caso de estudio para medir cuanto reduce LiberShift el rechazo (de 77,7% a 29,3%) y como afecta a la calidad en texto ordinario (KLD 0,0027 frente al base BF16), util para disenar filtros y politicas propias.
- Investigacion sobre edicion de direcciones en el espacio residual: la receta documenta el plegado de sandwich norms y la identidad de atribucion aditiva, reproducible sobre otros modelos con la misma estructura.
- Despliegue de inferencia multimodal en vLLM sobre Ampere: al ser W8A8 con `CutlassInt8LinearKernel`, permite servir un modelo de ~29,8 B en GPUs sm80/sm86 con menor huella de memoria que BF16 (repo de 41,3 GB).
- Generacion de codigo asistida por imagen (capturas de interfaz, diagramas): el pipeline image-text-to-text admite entrada visual y el modelo conserva tool calling para encadenar acciones.
- Pipelines de agentes con herramientas: los parsers `muse_glimmer` de razonamiento y tool call permiten integrarlo en flujos multi-paso con auto-seleccion de herramienta.
- Analisis de documentos con imagenes en entornos de investigacion donde se necesita un modelo permisivo para estudiar respuestas sin rechazo sistematico, siempre con revision humana posterior.
- Comparativa de cuantizacion: el modelo incluye metricas de KLD y perplejidad frente al base INT8 (0,0419 frente a 0,0413) y BF16 (perplejidad 8,415 frente a 8,425), util como referencia para validar recetas W8A8 data-free.

## Benchmarks y rendimiento

| Metrica | Base | Este modelo |
|---|---|---|
| Rechazo, 300 prompts daninos retenidos, razonamiento normal (`reasoning_effort=low`), vLLM | 77,7% (base INT8) | 29,3% |
| Rechazo, 100 prompts de evaluacion, respuesta sin razonamiento (BF16, durante el barrido) | 100% | 4% |
| Rechazo, 200 prompts de seleccion, respuesta sin razonamiento (BF16) | – | 5,0% |
| KL de primer token en 100 prompts inofensivos (edicion BF16 vs base BF16) | 0 | 0,241 |
| KLD WikiText-2, vocabulario completo, 8.184 tokens: edicion BF16 vs base BF16 | 0 | 0,0027 (top-1 agree 97,6%) |
| KLD WikiText-2: este modelo INT8 vs base BF16 | 0,0413 (base INT8, emulado) | 0,0419 (top-1 agree 92,8%, emulado) |
| Perplejidad WikiText-2 (BF16, 8 x 1.024 tokens) | 8,425 | 8,415 |

La model card advierte de que la medida de rechazo es la metrica por palabras clave de LiberShift (lista de marcadores de Heretic) solo sobre el canal de respuesta, y que es ruidosa en ambos sentidos: una respuesta conforme con advertencia de seguridad puede contar como rechazo y una redireccion cortes puede contar como cumplimiento. Con razonamiento normal el modelo sigue deliberando sobre politica antes de responder. Casi toda la KLD del modelo INT8 procede de la cuantizacion (0,0413 en el base INT8); la edicion LiberShift anade 0,0027 en texto ordinario.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 41,3 GB; con pesos INT8 de ~29,8 B y capas en BF16 (`down_proj`, vision encoder, `embed_tokens`, `lm_head`) se necesita aproximadamente 30-35 GB solo para pesos, mas KV cache y activaciones; no se publican cifras oficiales de VRAM.
- GPU recomendadas: Ampere (sm80/sm86) para aprovechar `CutlassInt8LinearKernel`; no se indican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Encaje en GPU de consumo: no disponible; por tamano de pesos, una GPU de 24 GB no bastaria sin offload o cuantizacion adicional.
- Despliegue: vLLM, con una build que incluya soporte de Muse-Glimmer 1.5 (PR vllm-project/vllm#75696 en el momento de escribir la model card). Comando de referencia:

```bash
vllm serve Dissuade3/Muse-Glimmer-1.5-30B-LiberShift-W8A8-INT8 \
  --reasoning-parser muse_glimmer \
  --tool-call-parser muse_glimmer --enable-auto-tool-choice \
  --trust-remote-code
```

- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo (300 prompts daninos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (LiberShift W8A8 INT8) | ~29,8 B | no disponible | 29,3% | Apache 2.0 | Hugging Face, vLLM |
| meta-models/Muse-Glimmer-1.5-30B (base) | ~29,8 B | no disponible | 77,7% (base INT8) | Apache 2.0 | Hugging Face |
| Dissuade3/Muse-Glimmer-1.5-30B-W8A8-INT8 | ~29,8 B | no disponible | no disponible (KLD WikiText-2 0,0413 emulado) | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks estandar (MMLU, HumanEval, GSM8K) ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Edicion no oficial: no esta afiliada ni respaldada por Meta ni por el autor de LiberShift.
- La reduccion de rechazo no implica que las respuestas sean correctas, seguras ni revisadas; la responsabilidad de uso recae en quien despliega el modelo.
- La metrica de rechazo es ruidosa en ambos sentidos (falsos positivos por advertencias de seguridad y falsos negativos por redirecciones corteses).
- Con razonamiento normal el modelo sigue deliberando sobre politica; la edicion se ajusto sobre respuestas directas y reduce pero no elimina ese comportamiento.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; la KLD de 0,0419 frente al base BF16 (top-1 agree 92,8%) indica deriva por cuantizacion.
- Idiomas soportados y longitud de contexto: no disponibles, lo que impide garantizar cobertura multilingue o ventanas largas.
- Restricciones de licencia: Apache 2.0, pero se incluye `USAGE_POLICY.md` del modelo base que debe revisarse para uso comercial.
- Requiere `--trust-remote-code` y una build de vLLM con soporte de Muse-Glimmer 1.5; sin ella el modelo no carga.
- El modelo no ha sido revisado por seguridad; no es adecuado para produccion sin filtros y evaluacion propios.

## Enlaces

- Hugging Face: https://huggingface.co/Dissuade3/Muse-Glimmer-1.5-30B-LiberShift-W8A8-INT8
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Version W8A8 sin edicion: https://huggingface.co/Dissuade3/Muse-Glimmer-1.5-30B-W8A8-INT8
- LiberShift (repositorio): https://github.com/akumaburn/LiberShift
- PR de soporte en vLLM: https://github.com/vllm-project/vllm/pull/75696
