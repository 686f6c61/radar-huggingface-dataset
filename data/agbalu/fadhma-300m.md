# agbalu/Fadhma-300M

## Resumen

Fadhma-300M es un modelo de reconocimiento automatico del habla (ASR) especializado en cabilio (kabyle, taqbaylit, codigo `kab_Latn`), una lengua bereber de bajos recursos hablada principalmente en Argelia. Lo desarrolla el autor independiente agbalu y se construye mediante fine-tuning supervisado del backbone auto-supervisado `ylacombe/omniASR_W2V_300M_SSL` (familia Omnilingual ASR de Meta) sobre 144,31 horas de audio etiquetado.

El modelo tiene 315.479.720 parametros (311.285.416 entrenables) y utiliza una cabeza Connectionist Temporal Classification (CTC) sobre una arquitectura wav2vec2. Se decodifica de forma nativa con un modelo de lenguaje KenLM de 5-gramas entrenado sobre 3,2 millones de frases, lo que reduce el WER en 4,47 puntos porcentuales respecto a la decodificacion greedy.

Su relevancia actual radica en que cubre una lengua con muy pocos recursos y lo hace con un tamano compacto (300M) que cabe en GPUs de consumo, generando transcripciones directamente en ortografia canonica cabilia (incluyendo caracteres como ɣ, ɛ, ḥ, ḍ, ṣ, ṭ, ẓ, ṛ, č, ǧ, ţ). La licencia es comunitaria y no comercial por defecto, con acuerdo comercial separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 con cabeza CTC (fine-tuning de `ylacombe/omniASR_W2V_300M_SSL`) |
| Parametros totales | 315.479.720 (311.285.416 entrenables) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (modelo de audio; ventana de inferencia dependiente de la duracion de la entrada a 16 kHz) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | Cabilio (`kab`, `kab_Latn`) |
| Licencia | AƔBALU Community Model License 1.0 (uso no comercial gratuito; uso comercial requiere acuerdo) |
| Formato de pesos | safetensors (repo de 1,4 GB; incluye `vocab.json` y `5gram.klm`) |

## Arquitectura y entrenamiento

El modelo parte del backbone auto-supervisado `ylacombe/omniASR_W2V_300M_SSL`, un wav2vec2 de 300M de la familia Omnilingual ASR de Meta, y se afina con una cabeza CTC para transcripcion de voz en cabilio. El entrenamiento supervisado utilizo 144,31 horas de audio etiquetado. La decodificacion se complementa con un modelo de lenguaje KenLM de 5-gramas entrenado sobre 3,2 millones de frases mediante shallow fusion con `pyctcdecode` (beam width 100, alpha 0,5, beta 1,5 en los ejemplos de la model card).

La innovacion principal es la adaptacion eficiente de un backbone multilingue de gran cobertura a una lengua de bajos recursos, manteniendo un tamano compacto y una salida en ortografia canonica cabilia. La model card reporta que la fusion con el 5-grama reduce el WER en 4,47 puntos porcentuales y el CER en 0,52 puntos respecto a la decodificacion greedy, y que la particion de test de Common Voice 22.0 tiene cero solapamiento de hablantes con entrenamiento y validacion (888 hablantes no vistos).

## Capacidades

- Reconocimiento automatico del habla en cabilio a 16 kHz, con transcripcion en ortografia latina canonica (ɣ, ɛ, ḥ, ḍ, ṣ, ṭ, ẓ, ṛ, č, ǧ, ţ).
- Decodificacion greedy CTC (solo acustica) y beam search con shallow fusion de un 5-grama KenLM.
- Independencia de hablante: evaluado sobre 888 hablantes no vistos.
- Integracion en pipelines posteriores: la model card cita traduccion con `Amrouche-1.3B` y restauracion de puntuacion y mayusculas con `Belaid-31M`.
- No dispone de tool calling, function calling, modo thinking, vision ni audio generativo; es un modelo puramente ASR.
- No soporta otros idiomas distintos del cabilio.

## Casos de uso

- Transcripcion de notas de voz en cabilio: el modelo convierte grabaciones de 16 kHz en texto con ortografia canonica, adecuado para aplicaciones de mensajeria o archivo personal donde no se requiere revisión humana.
- Archivado y digitalizacion de audio en cabilio: permite transcribir archivos historicos o grabaciones de campo y alimentar buscadores o corpus textuales.
- Subtitulado y transcripcion de contenido audiovisual en cabilio: con beam search y 5-grama se obtiene un WER de 25,65 % sobre hablantes no vistos, suficiente para subtitulos revisables.
- Pipeline de traduccion cabilio a otras lenguas: la salida de Fadhma-300M alimenta directamente el modelo `Amrouche-1.3B` para traduccion, y `Belaid-31M` para restaurar puntuacion y mayusculas.
- Asistentes de voz para comunidades berberofonas: al ser un modelo de 300M, puede desplegarse en GPUs de consumo para inferencia en tiempo real o casi real en aplicaciones locales.
- Investigacion linguistica y creacion de corpus: permite generar transcripciones a escala para estudios de fonetica, ortografia o construccion de datasets de cabilio.
- Educacion y aprendizaje de la lengua: transcripcion de material didactico oral para generar ejercicios o textos de apoyo.

## Benchmarks y rendimiento

Evaluado sobre el split de test de Common Voice 22.0 en cabilio (15.003 clips, 16,00 horas, 888 hablantes no vistos). Datos declarados por el autor (no verificados):

| Metodo de decodificacion | CER | WER |
|---|---|---|
| Beam search + shallow fusion con 5-grama | 8,01 % | 25,65 % |
| Greedy CTC (solo acustica) | 8,53 % | 30,12 % |

La model card indica que la fusion con el 5-grama reduce el WER en 4,47 puntos porcentuales y el CER en 0,52 puntos. Tambien senala que las discrepancias en la separacion con guiones de cliticos pronominales y direccionales (`-d`, `-awen`, `-iw`) explican una parte sustancial de los errores de palabra, mientras que la precision a nivel de caracter supera el 91,9 %.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,3 GB solo para pesos (315M x 4 bytes), mas overhead de activaciones y del decodificador KenLM.
- VRAM estimada en fp16/bf16: aproximadamente 0,65 GB para pesos; la model card recomienda convertir los logits a `.float()` antes de pasar a numpy si se opera en bfloat16.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; cabe holgadamente en RTX 3060, RTX 4090, A100, H100 y GPUs integradas con suficiente memoria.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de 4 GB o mas.
- Opciones de despliegue: `transformers` con `AutoProcessor` y `Wav2Vec2ForCTC`, mas `pyctcdecode` para beam search con KenLM. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI (no es un modelo de texto generativo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fadhma-300M | 315M | Audio 16 kHz, sin limite documentado | Cabilio (`kab`) | AƔBALU Community Model License 1.0 (no comercial por defecto) | Hugging Face |
| `ylacombe/omniASR_W2V_300M_SSL` | 300M (aprox.) | Backbone auto-supervisado | Multilingue (Omnilingual ASR) | No disponible | Hugging Face |
| `agbalu/Amrouche-1.3B` | 1.300M (aprox.) | Traduccion de texto | Cabilio y otras | No disponible | Hugging Face |
| `agbalu/Belaid-31M` | 31M (aprox.) | Restauracion de puntuacion y mayusculas | Cabilio | No disponible | Hugging Face |

No se dispone de datos comparativos de benchmarks frente a otros modelos ASR en cabilio en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: la AƔBALU Community Model License 1.0 es gratuita solo para desarrollo personal no comercial, educacion, investigacion y uso comunitario. El uso empresarial, servicios de pago, trabajo para clientes y salidas monetizadas requieren un acuerdo comercial separado (contacto indicado en la model card). Los terminos del modelo base tambien aplican.
- Riesgo de alucinacion: como todo modelo CTC, puede producir transcripciones plausibles pero incorrectas en audio ruidoso o con acentos no representados en el entrenamiento.
- Fuera de alcance segun el autor: audio con alto ruido sin mejora previa del habla; transcripcion clinica, legal o de emergencias sin revision humana.
- Separacion de cliticos: las discrepancias en el uso de guiones frente a espacios en cliticos pronominales y direccionales generan una parte importante del WER (el CER se mantiene por debajo del 8,53 %).
- Cobertura limitada a un unico idioma (cabilio) y a audio de 16 kHz; no soporta otros idiomas ni tareas generativas.
- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados.
- No se documentan variantes cuantizadas ni formatos alternativos (GGUF, ONNX), lo que limita el despliegue en entornos sin PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agbalu/Fadhma-300M
- Licencia del modelo: https://huggingface.co/agbalu/Fadhma-300M/blob/main/LICENSE-MODEL
- Modelo base: https://huggingface.co/ylacombe/omniASR_W2V_300M_SSL
- Modelo de traduccion asociado: https://huggingface.co/agbalu/Amrouche-1.3B
- Modelo de puntuacion y mayusculas asociado: https://huggingface.co/agbalu/Belaid-31M
- Dataset de evaluacion: https://huggingface.co/datasets/fsicoli/common_voice_22_0
- Contacto comercial: abderahmane.ainouche.ai@gmail.com
