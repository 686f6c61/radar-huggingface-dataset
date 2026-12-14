# jssaluja/sravaani-sggs-kirtan-kl-stems-8067-epochs-8-test-677-heads-base-first-v3

## Resumen

SraVaani SGGs Kirtan KL Stems es un modelo de reconocimiento automático del habla (ASR) especializado en gurbani y kirtan, desarrollado por el usuario jssaluja. Se trata de un fine-tuning del modelo base `sravaani-sggs-ncer-train-211891-epochs-21-test-2246-heads-base-first`, del mismo autor, sobre el que se aplica destilación por divergencia KL a nivel de frame desde un teacher congelado, junto con pérdida CTC y cabezas auxiliares. El objetivo es mejorar la robustez del reconocimiento en grabaciones de kirtan con instrumentación musical de fondo, un escenario donde los ASR convencionales fallan por la mezcla de canto, percusión y armonio.

El modelo emplea una arquitectura FastConformer con decodificación CTC y cabezas auxiliares (base_head y first_head), con 433.489.503 parámetros entrenables. El repositorio ocupa 7,0 GB y los pesos se distribuyen en formato PyTorch (`final/model.pt`), compatible con el vocabulario `final/gurbani_512.model` y con los scripts de exportación a ONNX y Core ML. El idioma de trabajo es el panyabí (código `pa`), orientado específicamente al registro litúrgico del gurbani.

La relevancia de este modelo radica en su enfoque de entrenamiento: separa las pistas vocales mediante BS-RoFormer, aplica destilación desde un teacher congelado y mezcla datos de kirtan con replay de paath hablado limpio y de música pura para reducir falsos positivos. Los resultados reportados en el checkpoint de la época 1 muestran un WER del 19,30% en kirtan no visto (677 clips) y un 0,85% en paath hablado limpio, con cero falsos positivos sobre 179 clips de música pura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con cabeza CTC y cabezas auxiliares (base_head, first_head) |
| Parametros totales | 433.489.503 parametros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en PyTorch; exportacion a ONNX y Core ML mencionada) |
| Idiomas soportados | panyabi (`pa`), registro gurbani y kirtan |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`final/model.pt`); exportacion a ONNX y Core ML |

## Arquitectura y entrenamiento

El modelo parte de un FastConformer (familia NeMo) con decodificacion CTC y dos cabezas auxiliares, `base_head` y `first_head`, que aportan senal supervisada adicional durante el entrenamiento. El fine-tuning se realiza con destilacion a nivel de frame (divergencia KL) desde un teacher congelado, aplicada sobre voces limpiadas con BS-RoFormer, combinada con CTC sobre las transcripciones de referencia. Las ponderaciones de perdida son `kl=0.1`, `ctc=1`, `enc=0.05` y `aux={'base_head': 0.3, 'first_head': 0.3}`.

El conjunto de entrenamiento combina 2.067 stems de kirtan core con 6.000 stems de Sukhpal no raag, en lotes balanceados 50/50, con ganancia instrumental `g` entre 0,0 y 1,8. Se anade un 25% de replay de paath hablado limpio (3.000 clips, excluyendo paath cantado o instrumental) y un 2,5% de musica pura (379 clips) para mitigar falsos positivos. El optimizador es AdamW con `lr=1e-05`, warmup lineal del 10% y decaimiento coseno, durante 8 epocas con 500 pasos por epoca y batch de 8.

## Capacidades

- Reconocimiento automatico del habla en panyabi sobre el registro liturgico del gurbani.
- Transcripcion de kirtan cantado con instrumentacion de fondo (harmonio, tabla, percusion).
- Reconocimiento de paath hablado limpio con alta precision (WER del 0,85% en validacion).
- Discriminacion entre habla liturgica y musica pura, con cero falsos positivos sobre 179 clips de musica.
- Salida CTC con cabezas auxiliares que pueden aprovecharse en decodificacion o analisis interno.
- Exportacion a ONNX y Core ML para despliegue en entornos nativos.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla del ASR.

## Casos de uso

- Transcripcion de archivos de kirtan historico: el modelo esta entrenado especificamente para voces cantadas con instrumentacion, por lo que puede generar transcripciones de grabaciones liturgicas donde los ASR generalistas fallan por la mezcla musical.
- Indexacion y busqueda de sermonarios y paath: con un WER del 0,85% en paath hablado limpio, permite transcribir grabaciones de recitacion para construir indices de texto buscables.
- Subtitulado de retransmisiones de gurdwara: el modelo puede alimentar pipelines de subtitulado en directo o diferido en panyabi para emisiones con canto y recitacion.
- Archivado digital de patrimonio oral: transcripcion masiva de colecciones de kirtan para preservacion y estudio linguistico del gurbani.
- Filtrado de contenido musical en pipelines de audio: gracias a la tasa nula de falsos positivos en musica pura, puede usarse como etapa de discriminacion entre habla liturgica y musica en procesos de curaduria.
- Investigacion en ASR de bajos recursos: el esquema de destilacion KL con separacion de stems y replay sirve como referencia metodologica para otros idiomas con dominios musicales especificos.
- Despliegue en dispositivos Apple: la exportacion a Core ML permite integrar la transcripcion en aplicaciones nativas de macOS e iOS para uso devocional o educativo.

## Benchmarks y rendimiento

| Metrica | Conjunto | Resultado |
|---|---|---|
| WER | Kirtan no visto (677 clips) | 19,30% |
| CER | Kirtan no visto (677 clips) | 8,13% |
| nCER | Kirtan no visto (677 clips) | 6,87% |
| WER | Paath hablado limpio (validacion) | 0,85% |
| CER | Paath hablado limpio (validacion) | 0,20% |
| nCER | Paath hablado limpio (validacion) | 0,05% |
| Falsos positivos | Musica pura (179 clips) | 0/179 (0,0%) |

Los resultados corresponden al mejor checkpoint reportado (epoca 1). No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 433 millones de parametros en precision FP32, el modelo requiere aproximadamente 1,7 GB solo para pesos; en FP16 unos 0,9 GB. La memoria adicional para activaciones y decodificacion depende de la longitud de audio.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para inferencia en FP16; A100, H100 o RTX 4090 ofrecen margen amplio para lotes grandes y baja latencia.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 o superiores con 8 GB o mas.
- Opciones de despliegue: NeMo (framework nativo de FastConformer), exportacion a ONNX Runtime y Core ML para Apple; no se menciona soporte de vLLM, llama.cpp ni Ollama, que no aplican a modelos ASR.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Enfoque |
|---|---|---|---|---|---|
| sravaani-sggs-kirtan-kl-stems (este) | 433,5 M | no disponible | pa (gurbani/kirtan) | no disponible | FastConformer CTC con destilacion KL |
| sravaani-sggs-ncer-train-211891 (modelo base) | no disponible | no disponible | pa | no disponible | FastConformer CTC, sin adaptacion a kirtan |
| Whisper large-v3 | 1.550 M | 30 s de audio | multilingue (incluye pa) | MIT | Transformer encoder-decoder |
| NeMo FastConformer multilingue | variable | variable | multilingue | Apache 2.0 (segun variante) | FastConformer CTC/RNNT |

La comparacion con Whisper large-v3 es orientativa: aunque soporta panyabi, no esta especializado en kirtan con instrumentacion ni en el registro del gurbani, por lo que su WER en este dominio seria previsiblemente superior. No se dispone de cifras comparativas publicadas en la informacion proporcionada.

## Limitaciones y advertencias

- El WER en kirtan no visto es del 19,30%, lo que implica una tasa de error considerable para produccion sin revision humana.
- El modelo esta especializado en un unico idioma (panyabi) y en un registro liturgico concreto; su rendimiento fuera de ese dominio no esta documentado.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- Solo se reporta el checkpoint de la epoca 1; no hay evidencia de convergencia completa ni de resultados en epocas posteriores.
- El entrenamiento usa datos de kirtan y paath de procedencia no detallada, lo que plantea dudas sobre sesgos de dominio y cobertura de acentos o estilos regionales.
- Riesgo de alucinacion en pasajes musicales prolongados no medido mas alla del conjunto de 179 clips de musica pura.
- El formato de pesos es PyTorch propietario de NeMo; la integracion requiere el ecosistema NeMo o los scripts de exportacion del autor.
- No se documentan requisitos de normalizacion de audio, sample rate ni preprocesado, lo que puede afectar a la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jssaluja/sravaani-sggs-kirtan-kl-stems-8067-epochs-8-test-677-heads-base-first-v3
- Modelo base: https://huggingface.co/jssaluja/sravaani-sggs-ncer-train-211891-epochs-21-test-2246-heads-base-first
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion disponible.
