# fluxa0223/IndexTTS-2.5-Hindi-LoRA-experimental

## Resumen

IndexTTS-2.5-Hindi-LoRA-experimental es un adaptador LoRA experimental para el modelo de síntesis de voz IndexTTS-2.5, desarrollado por el usuario fluxa0223 sobre el modelo base IndexTeam/IndexTTS-2.5. Se trata de un LoRA de solo atención (attention-only) entrenado específicamente para hindi, que congela todos los pesos del modelo base (incluidos embeddings, text_head, mel_head y módulos acústicos) y entrena únicamente las proyecciones A/B de `c_attn` y `c_proj` en las 24 capas del GPT compartido.

El modelo resuelve un problema concreto: añadir capacidad de síntesis en hindi a IndexTTS-2.5 sin reentrenar el modelo completo. Para ello emplea un formato de adaptador nativo propio (`hi_h200_native_attention_lora_only_v1`) que no es compatible con el estándar PEFT ni con nodos LoRA convencionales de ComfyUI. El adaptador contiene 1.474.560 parámetros entrenables distribuidos en 48 módulos y 96 tensores con rank 8.

Es relevante ahora porque demuestra un enfoque de bajo coste para extender la cobertura lingüística de un TTS sin tocar los pesos base, pero también porque su propio autor lo publica como experimental y con el estado de producción en HOLD: la integración en el runtime T8 no está completada, no hay evaluación de calidad con oyentes nativos y `quality_verified=false`. El repositorio no contiene pesos en formato estándar (safetensors/GGUF), sino un ZIP con `adapter.pt` y metadatos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA attention-only sobre GPT de 24 capas de IndexTTS-2.5 (transformer) |
| Parametros totales | 1.474.560 parametros entrenables en el adaptador (96 tensores, 48 modulos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en BF16/FP32 segun el ZIP; no se documentan cuantizaciones) |
| Idiomas soportados | hindi (hi); el modelo base soporta otros idiomas, pero este adaptador solo se entrena para hindi |
| Licencia | bilibili-model-license (heredada del modelo base) |
| Formato de pesos | `adapter.pt` dentro de ZIP `Hindi-LoRA-step100-public.zip` (6.941.415 bytes); no es safetensors ni GGUF ni PEFT estandar |
| Rank / alpha / dropout | 8 / 16 / 0 |
| Modulos entrenados | `base.gpt.h.{0..23}.attn.{c_attn,c_proj}.{lora_A,lora_B}` |
| Base fijada | IndexTeam/IndexTTS-2.5, revision `c39ce5ba981572cb187443877ff559dfb246ce63` |
| Checkpoint seleccionado | step 100 (seleccionado por VAL8 mean minimo, predeclarado) |
| Estado de calidad | `quality_verified=false`, produccion en HOLD |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el GPT de 24 capas de IndexTTS-2.5. Solo se entrenan las matrices A/B de las proyecciones `c_attn` y `c_proj` de atención, con rank 8, alpha 16 y dropout 0, lo que da 1.474.560 parámetros. Todos los pesos base de atención, los embeddings de idioma y texto (incluida la fila 17 de hindi), el `text_head`, el `mel_head` y el resto de módulos GPT y acústicos permanecen congelados. La función de pérdida es `CE_semantic_code + 0.2 × CE_text`; el `mel_head` emite logits de código semántico discreto, no mel continuo, y el text head auxiliar congelado permite que el gradiente llegue a las matrices A/B sin actualizar sus propios parámetros. No se entrena códec, CFM/DiT ni BigVGAN, y no se usa recompensa ASR.

El entrenamiento se realizó en H200 con BF16, batch 1, acumulación de gradiente 4, AdamW con lr 1e-4 y warmup de 10 pasos, partiendo del base original verificado y no de adaptadores previos sobreajustados. Los datos provienen de AI4Bharat IndicVoices-R (revision `5f4495c91d500742a58d1be2ab07d77f73c0acf8`), únicamente la partición TRAIN en hindi, con 946.963.686 bytes descargados. El conjunto propio se dividió por hablante en TRAIN (48 clips, 12 hablantes, 491,029 s), VAL (8 clips, 2 hablantes, 82,950 s) y TEST (8 clips, 2 hablantes, 69,924 s); este TEST no es el TEST oficial del publicador. Se preservan nukta, virama, marcas combinantes y joiners, con normalización NFC y de espacios. La ruta de características nativas a 16 kHz difiere numéricamente de la ruta librosa estándar, lo que impide extrapolar conclusiones de equivalencia de audio a partir de comprobaciones de una sola característica.

## Capacidades

- Síntesis de voz en hindi sobre el modelo base IndexTTS-2.5, con transferencia de estilo y timbre del modelo original.
- Adaptación de bajo rango que modifica únicamente la atención del GPT, preservando el resto de la pipeline acústica del base.
- Carga mediante un runtime nativo dedicado que mantiene las ramas A/B sin fusionar; no se genera un GPT fusionado temporal.
- Aislamiento por proceso: el hindi se sirve con una instancia del modelo base más el adaptador, mientras que otros idiomas usan instancias del base sin cargar el adaptador.
- No soporta tool calling, function calling ni razonamiento multi-paso (es un modelo TTS).
- No incluye capacidades de visión, audio de entrada ni modo thinking.
- Compatibilidad con PEFT, safetensors y nodos LoRA estándar de ComfyUI: no garantizada y, según el autor, no completada.

## Casos de uso

- Síntesis de voz en hindi para audiolibros y contenido editorial: el adaptador añade cobertura hindi sobre una pipeline TTS ya desplegada, siempre que se acepte su estado experimental y se valide la pronunciación con revisión humana.
- Doblaje y localización de vídeo a hindi: al mantener el resto de módulos del base congelados, el timbre y el estilo del hablante de referencia se conservan, lo que facilita el doblaje con voz consistente.
- Prototipado de asistentes de voz en hindi: útil en entornos de I+D donde se quiera evaluar la calidad antes de comprometerse con un modelo hindi dedicado, dado el bajo coste del adaptador (1,47 M de parámetros).
- Investigación sobre adaptación lingüística eficiente: sirve como referencia metodológica para estudiar LoRA attention-only en TTS multilingüe, con el paquete de reproducibilidad (SHA256, metadatos de base, código de empaquetado) incluido.
- Generación de voces para accesibilidad en hindi: lectura de textos para usuarios con discapacidad visual, con la advertencia de que la calidad no está verificada y requiere validación previa.
- Evaluación comparativa de estrategias de adaptación: el adaptador permite comparar atención-only frente a enfoques que actualizan embeddings o heads, ya que el autor documenta explícitamente que versiones previas con actualizaciones de filas/heads no son equivalentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no se realizó evaluación TEST/ASR independiente ni escucha por hablantes nativos en esta ronda, y que no existe conclusión de calidad aprobada. La única validación reportada es funcional: síntesis de 2/2 frases con base + adaptador en H200, con lectura independiente de los WAV y comprobaciones de integridad del ZIP y del `adapter.pt`.

## Requisitos de hardware

- El adaptador en sí ocupa 5.931.907 bytes; el requisito real lo marca el modelo base IndexTTS-2.5, cuyas necesidades de VRAM no se detallan en la información disponible.
- Entrenamiento validado en NVIDIA H200 con BF16; el autor menciona también un flujo de trabajo en RTX 5090 para la verificación de sustitución del GPT.
- VRAM estimada para inferencia: no disponible.
- GPU consumer: el adaptador es trivial en tamaño, pero la viabilidad depende del base; no se documenta que quepa en GPUs consumer concretas.
- Despliegue: solo mediante el runtime nativo `hi_h200_native_attention_lora_only_v1`; no se garantiza vLLM, llama.cpp, Ollama, TGI ni nodos LoRA de ComfyUI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| IndexTTS-2.5-Hindi-LoRA-experimental | LoRA attention-only sobre IndexTTS-2.5 | 1,47 M entrenables | no disponible | bilibili-model-license | Experimental, HOLD |
| IndexTTS-2.5 (base) | TTS transformer | no disponible | no disponible | bilibili-model-license | Oficial |
| Adaptadores PEFT estandar sobre TTS | LoRA generico | variable | no disponible | segun base | Formato distinto, no compatible |

No se dispone de datos de rendimiento comparables entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental: `quality_verified=false` y estado de produccion en HOLD; no hay evaluacion de calidad con oyentes nativos ni ASR independiente.
- Integracion incompleta en el runtime T8; no se garantiza compatibilidad con PEFT, safetensors, nodos LoRA de ComfyUI u otros formatos comunitarios.
- El adaptador no es un modelo hindi oficial; la fila 17 de hindi y el token `<|hi|>` son ranuras condicionales preexistentes y no implican que el base haya sido entrenado o evaluado en hindi.
- El conjunto de evaluacion propio (8 clips, 2 hablantes) es muy reducido y no es el TEST oficial del publicador, por lo que las conclusiones de calidad serian debiles incluso si se hubieran medido.
- Diferencias numericas entre la ruta de caracteristicas nativa a 16 kHz y la ruta librosa del base pueden afectar a la equivalencia de audio en produccion.
- Licencia bilibili-model-license heredada: revisar restricciones de uso comercial antes de desplegar.
- Riesgo de sesgo y alucinacion acustica: al entrenar solo atencion sobre 48 clips de 12 hablantes, la cobertura fonetica y de hablantes es limitada y puede degradar la pronunciacion en dominios no vistos.
- Los derechos de las voces del corpus IndicVoices-R (CC-BY-4.0) no equivalen a autorizacion de clonacion o redistribucion ilimitada; el autor advierte de que no se verifico consentimiento individual para todos los usos.
- No se deben usar adaptadores previos (best100 con actualizaciones de filas/heads) como punto de partida ni como sustituto de este adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fluxa0223/IndexTTS-2.5-Hindi-LoRA-experimental
- ZIP del adaptador (revision fija): https://huggingface.co/fluxa0223/IndexTTS-2.5-Hindi-LoRA-experimental/resolve/88e6297852699eb6dfbf6d4677446d37afcacf5f/Hindi-LoRA-step100-public.zip
- Modelo base: https://huggingface.co/IndexTeam/IndexTTS-2.5/tree/c39ce5ba981572cb187443877ff559dfb246ce63
- Licencia del base: https://huggingface.co/IndexTeam/IndexTTS-2.5/blob/c39ce5ba981572cb187443877ff559dfb246ce63/LICENSE
- Codigo oficial de IndexTTS: https://github.com/index-tts/index-tts/tree/d9e41aac89fd00b3d71497fddb287b7f24613712
- Repositorio del autor: https://github.com/allenflux/indextts25-hindi-h200
- Script de empaquetado: https://github.com/allenflux/indextts25-hindi-h200/blob/e041f7cfde95932475628aedb03e64d62d059ad3/scripts/build_pure_lora_release.py
- Dataset IndicVoices-R: https://huggingface.co/datasets/ai4bharat/indicvoices_r/tree/5f4495c91d500742a58d1be2ab07d77f73c0acf8
- Paper IndicVoices-R: https://arxiv.org/abs/2409.05356
- Licencia CC-BY-4.0 del dataset: https://creativecommons.org/licenses/by/4.0/
