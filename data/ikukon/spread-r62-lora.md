# ikukon/SPReAD-r62-lora

## Resumen

SPReAD r62 es un adaptador LoRA de rango 64 publicado por el usuario ikukon (autor citado en la model card como Zhang, Yukun) sobre el modelo base Qwen/Qwen4-35B-A3B-FP8, un transformer de arquitectura MoE con 35B parámetros totales y 3B activos. El adaptador está entrenado para responder preguntas de acuicultura y nutrición animal con respuestas cortas y ancladas en evidencia, con una mediana de 54 caracteres por respuesta.

Su relevancia es metodológica: el autor documenta que el ajuste supervisado con respuestas largas degradó gravemente la "groundedness" (precisión anclada en evidencia) en su propia línea de trabajo, de 0,9160 a 0,2328 en un modelo base de 14B, y que remedios del lado de los datos (demostraciones de abstención rebalanceadas, DPO, pares de preferencia) no lo recuperaron. r62 cambia la forma del objetivo de entrenamiento a respuestas cortas de una sola frase y recupera la groundedness del modelo base sin superarla.

El artefacto es de uso exclusivamente investigador y forma parte de la cadena de auditoría del benchmark D1_262 (262 preguntas, cada una vinculada a un DOI y a un fragmento de evidencia de referencia) del proyecto SPReAD-Bench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B-FP8 |
| Parametros totales | 35B en el modelo base; el adaptador LoRA de rango 64 ocupa 0,3 GB en disco |
| Parametros activos | 3B (A3B) en el modelo base |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Base distribuido en FP8; el adaptador se aplica en bfloat16 segun el ejemplo de carga |
| Idiomas soportados | no disponible |
| Licencia | cc-by-4-0-with-ai-disclosure (etiqueta "other" en Hugging Face) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena con LoRA de rango 64 sobre el modelo base Qwen/Qwen4-35B-A3B-FP8, un transformer MoE con 35B parámetros totales y 3B activos. La configuración de entrenamiento documentada es: 869 filas de datos, 277 pasos, 42,7 minutos de reloj en una sola GPU, y una pérdida que baja de 1,719 a 0,6366 (caída de 1,0824).

Los datos proceden de `sft_r62.jsonl` (MD5 `8f57097769ce8f48fe4e0867fa0f7f55`), con 869 pares pregunta-respuesta derivados de literatura de acuicultura, cada uno vinculado a un DOI por elemento, con exclusión a nivel de artículo de linajes de benchmark (`build_sft_r43.py --exclude-keys`). El solapamiento residual con D1_262 es de 5 de 262 elementos que comparten un fragmento de 12 o más tokens (1,9%), cero DOIs compartidos y cero elementos con coseno de embedding mayor o igual que 0,85. La innovación técnica central es el cambio de forma del objetivo (respuestas cortas, de una sola frase) frente a la forma larga empleada en r48; el autor indica que el SFT sobre este corpus no hizo entrenable la abstención.

## Capacidades

- Generación de texto en el dominio restringido de acuicultura y nutrición animal.
- Respuestas cortas ancladas en evidencia, con mediana de 54 caracteres y respuestas de una sola frase.
- Anclaje en evidencia (groundedness) evaluado con un juez de rúbrica sobre el benchmark D1_262.
- Soporte de tool calling y function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles; los idiomas no están indicados.
- Capacidades especiales: no hay modo de razonamiento extendido ni visión o audio documentados; el adaptador suprime deliberadamente el comportamiento explicativo por construcción.

## Casos de uso

- Evaluación de modelos de dominio en investigación: el adaptador sirve como artefacto reproducible de la cadena de auditoría SPReAD-Bench y alimenta el benchmark D1_262 de suficiencia de evidencia, con 262 preguntas ligadas a un DOI y un fragmento de evidencia de referencia.
- Auditoría de groundedness y form-target en LLMs: permite reproducir el hallazgo de que el objetivo de respuesta corta recupera la groundedness desde 0,5725 (r48) hasta 0,9046 (r62) en D1_262.
- Punto de partida para nuevos adaptadores en nutrición acuícola: como LoRA de rango 64 se carga sobre Qwen4-35B-A3B-FP8 con PEFT o vLLM y puede servir de base para experimentos posteriores de ajuste en el mismo dominio.
- Servicio de consulta de dominio en contexto de investigación: con vLLM y `--enable-lora --max-lora-rank 64` se puede atender consultas breves sobre nutrición acuícola en un servidor OpenAI-compatible de un solo modelo base.
- Generación de respuestas verificables para curators y editores científicos: la respuesta corta de una frase con vínculo a DOI facilita la comprobación manual de la afirmación frente a la fuente.
- Estudio de la relación longitud-anclaje en QA de dominio: cuantifica que el incremento de groundedness respecto a r48 (+33,21 puntos porcentuales, p = 1,33e-18) se obtiene reduciendo la longitud mediana de 421 a 54 caracteres.

## Benchmarks y rendimiento

Resultados del autor en D1_262 (n = 262, McNemar exacto):

| Métrica | r48 (SFT objetivo largo) | r62 (objetivo corto) | Base zero-shot |
|---|---|---|---|
| Grounded | 0,5725 | 0,9046 | 0,8855 |
| Correct | 0,9695 | 0,9427 | — |
| Complete | — | 0,8969 | — |
| Longitud mediana de respuesta | 421 caracteres | 54 caracteres | — |

- r62 frente a r48: +33,21 puntos porcentuales de grounded (pares discordantes 98/11, p = 1,33e-18).
- r62 frente a zero-shot: +1,91 puntos porcentuales, p = 0,56, no significativo. El autor interpreta el resultado como restauración al nivel del modelo base a una fracción de la longitud, no como una mejora sobre el base.
- Umbrales preregistrados y veredicto completo en `r62_verdict.json` (`SHORT_TARGET_RECOVERS_QWEN4_LARGE`).
- Datos de MMLU, HumanEval, GSM8K y similares: no disponibles.

## Requisitos de hardware

- El adaptador ocupa 0,3 GB; el grueso de los requisitos es el modelo base Qwen4-35B-A3B-FP8, con 35B parámetros totales y 3B activos.
- VRAM estimada para el base en FP8: no disponible en la información proporcionada; como orientación, los modelos MoE de 35B con 3B activos suelen requerir decenas de GB según cuantización, pero no hay cifras publicadas por el autor.
- El autor solo documenta el entrenamiento en una sola GPU (42,7 minutos para 277 pasos), sin especificar modelo de GPU.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue documentadas: vLLM con `--enable-lora --max-lora-rank 64` y `--lora-modules`, y PEFT (`PeftModel.from_pretrained`) con Transformers en bfloat16 y `device_map="auto"`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Función | Base | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SPReAD r62 | LoRA de QA con evidencia en acuicultura | Qwen4-35B-A3B-FP8 | 35B totales / 3B activos (base) | no disponible | cc-by-4-0-with-ai-disclosure | Hugging Face y Zenodo |
| SPReAD r48 | Adaptador previo de SFT con objetivo largo | 14B (según la card) y otros | no disponible | no disponible | no disponible | no referenciado directamente |
| Base Qwen4-35B-A3B-FP8 zero-shot | Modelo base MoE | — | 35B / 3B activos | no disponible | la del modelo base | Qwen/Qwen4-35B-A3B-FP8 |

No se dispone de otros adaptadores de dominio comparables en la información proporcionada.

## Limitaciones y advertencias

- Dominio único y corpus pequeño: 869 filas provenientes de unas 300 publicaciones; las conclusiones no son transferibles a otros animales u otros dominios ni a QA general.
- Las respuestas cortas suprimen por construcción el comportamiento explicativo; no puede usarse donde se requiera texto de justificación o razonamiento.
- Uso exclusivamente investigador; no es un sistema de recomendación veterinaria, clínica, de programas de alimentación ni de formulación comercial. Cualquier decisión de ración requiere un especialista.
- El SFT sobre este corpus no hizo entrenable la abstención; el autor retiró la afirmación previa de abstención tras la auditoría del linaje. La única palanca positiva encontrada fue forzar citas en inferencia (+11,07 puntos porcentuales en D1_262, a cambio de -0,38 puntos de corrección), y no forma parte del adaptador.
- Los puntajes dependen de un juez de rúbrica con fiabilidad medida: kappa de grounded de 0,7552 y kappa de correct de aproximadamente 0,19 a 0,33, por lo que la métrica de corrección debe tratarse como ruidosa.
- Validación en laboratorio de cualquier implicación de formulación fuera del alcance; no hay resultados in vivo.
- Responsabilidad del usuario sobre los términos de redistribución del modelo base; el repositorio solo distribuye los pesos del adaptador.
- Riesgo de alucinación y sesgos: no se documentan mediciones específicas en la información disponible.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/ikukon/SPReAD-r62-lora
- Dataset companion en Hugging Face: https://huggingface.co/datasets/ikukon/SPReAD
- DOI del adaptador en Zenodo: https://doi.org/10.5281/zenodo.25887003
- DOI del dataset y la cadena de auditoría numérica: https://doi.org/10.5281/zenodo.25736551
- Enlace de licencia: https://creativecommons.org/licenses/by/4.0/legalcode
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
