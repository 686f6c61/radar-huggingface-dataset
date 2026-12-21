# muhib-karim/shobdo-v3-asr-mobile

## Resumen

Shobdo-ASR-v3-Mobile (version 3.5.0) es un modelo de reconocimiento automatico del habla (ASR) desarrollado por muhib-karim, obtenido mediante ajuste fino completo (full fine-tuning) de `openai/whisper-small` (241,7 millones de parametros segun los metadatos del Hub). Esta especializado en bangla hablado (`bn-BD`, `bn-IN`, dialectos regionales de Bangladesh), habla code-mixed bangla-ingles (banglish) y audio telefonico ruidoso (banda 300-3400 Hz, SNR de 5 dB), con transcripcion a bangla Unicode NFC.

Su relevancia actual radica en que esta disenado para dictado 100 % offline en movil y escritorio: el repositorio distribuye artefactos listos para `whisper.cpp` (GGML/GGUF en f16, q4_k, q5_0 y q8_0, desde 138,7 MB), `faster-whisper` (CTranslate2 INT8, 233,3 MB) y ONNX Runtime. Al ser un fine-tuning completo (no LoRA ni adaptadores), las conversiones a formatos de inferencia en dispositivo funcionan sin fusionar pesos adicionales. La evaluacion se realizo con exclusion de hashes de texto normalizado de los conjuntos de test para evitar fuga de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder de tipo Whisper (base `openai/whisper-small`), ajuste fino completo |
| Parametros totales | 241.734.912 (segun metadatos del Hub; la model card cita 244M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (ventana de audio de Whisper-small, no especificada en la informacion) |
| Tipos de cuantizacion | f16, q4_k, q5_0, q8_0 (GGML/GGUF para whisper.cpp); int8 (CTranslate2 para faster-whisper); ONNX |
| Idiomas soportados | bn (bn-BD, bn-IN, dialectos regionales), en (code-mixed banglish); tarea principal: transcripcion a bangla Unicode NFC |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers), GGML/GGUF (whisper.cpp), CTranslate2 (faster-whisper), ONNX |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-small`, un transformer encoder-decoder para ASR, y se ha ajustado de forma completa: todos los pesos del encoder y del decoder se actualizan directamente (`--full-finetune --source-balanced --include-fleurs-train`), sin adaptadores ni LoRA. La model card indica que se usa para transcripcion (`language="bn"`, `task="transcribe"`).

Los datos de entrenamiento provienen de una mezcla de corpus declarada en las etiquetas del modelo: `muhib-karim/shobdo-v3-asr-corpus`, `amithm3/shrutilipi`, `SUST-CSE-Speech/SUBAK.KO`, `fsicoli/common_voice_22_0`, `SPRINGLab/IndicTTS_Bengali`, `bengaliAI/Ben-10`, `fsicoli/common_voice_17_0` y `google/fleurs`. No se especifica en la informacion disponible el numero total de tokens ni horas de audio, ni si hubo etapas de RLHF o DPO. Si se documenta una evaluacion con cero fuga de datos: los hashes de texto normalizado de `google/fleurs` (`bn_in/test`), `SUBAK.KO` (`test`), el split reservado de `Ben-10` y `common_voice_17_0` (`bn/test`) quedaron excluidos de todos los shards de entrenamiento (tambien el split de YouTube de `SUBAK.KO`). El ultimo checkpoint citado es el paso 11427, que tambien es el mejor checkpoint para `fleurs_bn_test`.

## Capacidades

- Reconocimiento automatico del habla en bangla (`bn-BD`, `bn-IN`) y dialectos regionales de Bangladesh.
- Transcripcion de habla code-mixed bangla-ingles (banglish).
- Transcripcion de audio telefonico ruidoso (300-3400 Hz, SNR de 5 dB).
- Salida en bangla Unicode NFC.
- Ejecucion 100 % offline en movil y escritorio mediante whisper.cpp (GGML/GGUF), faster-whisper (CTranslate2 INT8) y ONNX Runtime.
- Conversiones a formatos de inferencia en dispositivo sin fusionar adaptadores, al ser un fine-tuning completo.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento; el modelo es especifico de ASR.

## Casos de uso

- Dictado offline en movil (iOS y Android): con el artefacto `ggml-shobdo-asr-v3-mobile-q4_k.bin` (138,7 MB) ejecutado en whisper.cpp, el modelo permite dictado en bangla sin conexion y con huella de memoria reducida, adecuado para dispositivos con RAM limitada.
- Transcripcion de llamadas telefonicas: entrenado para banda 300-3400 Hz y SNR de 5 dB, puede integrarse en sistemas de atencion al cliente para transcribir grabaciones telefonicas en bangla, aunque con un WER de 32,5 en el split ruidoso de SUBAK.KO.
- Subtitulado y transcripcion de contenido en bangla: con el artefacto f16 (465,0 MB) en whisper.cpp o el INT8 de faster-whisper (233,3 MB), se puede transcribir audio de video en bangla en escritorio CPU o GPU.
- Procesamiento de habla code-mixed banglish: util en comunidades bilingues donde el hablante alterna bangla e ingles dentro de la misma frase, escenario frecuente en Bangladesh y en la diaspora.
- Sistemas de transcripcion en servidor con CPU: el paquete CTranslate2 INT8 (233,3 MB) permite desplegar en `faster-whisper` sobre CPU de escritorio o servidor sin GPU, con un consumo de memoria bajo.
- Aplicaciones de accesibilidad y notas de voz: integracion en apps de notas o asistentes de voz para usuarios de bangla que necesitan transcripcion local sin enviar audio a la nube.
- Investigacion en ASR de bajo recurso: como punto de partida (fine-tuning completo de Whisper-small) para otros idiomas o dialectos del sur de Asia, con evaluacion reproducible sobre FLEURS, SUBAK.KO, Common Voice y Ben-10.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados, `verified: false`):

| Dataset / Split | WER | CER |
|---|---|---|
| FLEURS bn_in test (`google/fleurs`) | 19,49 | 6,26 |
| SUBAK.KO bn-BD test (`SUST-CSE-Speech/SUBAK.KO`) | 14,47 | 4,57 |
| SUBAK.KO Telephony 5 dB (`noisy_5db`) | 32,50 | 13,64 |
| Ben-10 Regional BD Dialect test (`bengaliAI/Ben-10`) | 71,06 | 44,19 |
| Common Voice bn test (`fsicoli/common_voice_22_0`) | 24,63 | 7,02 |

El mejor checkpoint para `fleurs_bn_test` es el paso 11427. No se han publicado en la informacion disponible resultados de benchmarks comparativos con otros modelos.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 139 MB con q4_k, 167 MB con q5_0, 252 MB con q8_0, 465 MB con f16 (GGML/GGUF), y 233 MB con CTranslate2 INT8; el modelo completo en safetensors ocupa alrededor de 1 GB en fp32/fp16 (no confirmado en la informacion).
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 1 GB de VRAM libre; tambien en CPU y en moviles iOS/Android mediante whisper.cpp.
- GPU recomendadas: no se especifican en la informacion; por el tamano, cualquier GPU moderna (RTX 3060 o superior, A100, H100) es sobrada para este modelo.
- Opciones de despliegue: whisper.cpp (GGML/GGUF, f16, q4_k, q5_0, q8_0), faster-whisper (CTranslate2 INT8), ONNX Runtime, transformers (safetensors).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | WER FLEURS bn | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shobdo-ASR-v3-Mobile | 241,7M | No disponible | 19,49 | Apache-2.0 | Hugging Face, GGML/GGUF, CTranslate2, ONNX |
| openai/whisper-small (base) | 244M | No disponible | No disponible en la informacion | MIT (no confirmado en la informacion) | Hugging Face, whisper.cpp, faster-whisper |
| Otros modelos ASR en bangla | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion proporcionada no incluye resultados de benchmarks de los modelos comparables; la comparativa se limita al modelo base y a la ausencia de datos verificables de alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no se documenta; en ASR de Whisper es un riesgo conocido, pero no hay datos propios del modelo en la informacion.
- Rendimiento bajo en dialectos regionales: WER de 71,06 y CER de 44,19 en Ben-10 Regional BD Dialect, muy superior al rendimiento en bangla estandar.
- Degradacion en ruido telefonico: WER de 32,50 en SUBAK.KO Telephony 5 dB, mas del doble que en condiciones limpias (14,47).
- Alcance limitado de idiomas: el modelo esta especializado en bangla y banglish; para otros idiomas debe usarse el base `openai/whisper-small` sin modificar.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y sin garantia; revisar los terminos de los datasets de entrenamiento si se redistribuye el modelo.
- Caveats de produccion: los resultados de benchmarks estan declarados por el autor y no verificados; la evaluacion se realizo con exclusion de hashes de texto normalizado, pero no se detalla la metodologia completa.
- La model card no especifica la longitud de contexto de audio ni el numero total de horas de entrenamiento, lo que dificulta estimar el rendimiento fuera de los dominios evaluados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muhib-karim/shobdo-v3-asr-mobile
- Demo: https://huggingface.co/spaces/muhib-karim/shobdo-v3-studio
- Guia de dictado offline: https://github.com/muhib-karim/shobdo/blob/main/docs/OFFLINE_MOBILE_DICTATION.md
- Repositorio GitHub: https://github.com/muhib-karim/shobdo
- Archivos del modelo: https://huggingface.co/muhib-karim/shobdo-v3-asr-mobile/tree/main
- Modelo base: https://huggingface.co/openai/whisper-small
