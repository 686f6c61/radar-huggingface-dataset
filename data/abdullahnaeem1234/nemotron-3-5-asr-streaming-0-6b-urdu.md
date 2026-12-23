# abdullahnaeem1234/nemotron-3.5-asr-streaming-0.6b-urdu

## Resumen

`nemotron-3.5-asr-streaming-0.6b-urdu` es un modelo de reconocimiento automático del habla (ASR) en urdu, obtenido mediante ajuste fino del modelo base `nvidia/nemotron-3.5-asr-streaming-0.6b` de NVIDIA. Lo publica el usuario `abdullahnaeem1234` en Hugging Face y esta orientado a transcripcion en tiempo real con baja latencia, empleando una arquitectura FastConformer con decodificacion RNNT y mecanismos de cache para streaming.

El modelo aborda un problema concreto: el urdu es un idioma de bajos recursos con escasa cobertura en sistemas ASR comerciales, y las aplicaciones de agentes de voz en Pakistan y comunidades urduparlantes requieren transcripcion en streaming con latencia reducida. Con 0,6 mil millones de parametros, el modelo esta disenado para ejecutarse en hardware modesto, lo que facilita su despliegue en entornos de produccion con restricciones de computo.

Es relevante ahora porque combina un modelo base reciente de NVIDIA (familia Nemotron 3.5) con un ajuste especifico para urdu, publicado bajo la licencia OpenMDW 1.1 y con acceso restringido que requiere aceptar condiciones en Hugging Face. El repositorio ocupa 2,6 GB y se distribuye a traves de la libreria NeMo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificacion RNNT y cache-aware streaming |
| Parametros totales | 0,6 mil millones (0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | urdu (ur) |
| Licencia | OpenMDW 1.1 (acceso restringido, gated) |
| Formato de pesos | NeMo (libreria `nemo`); tamano del repo 2,6 GB |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura FastConformer, una variante del transformer con convoluciones que reduce la longitud de la secuencia de entrada y mejora la eficiencia en tareas de audio. La decodificacion se realiza mediante RNNT (Recurrent Neural Network Transducer), un esquema adecuado para streaming porque permite emitir tokens de forma incremental sin necesidad de reprocesar toda la ventana de audio. El modelo incorpora mecanismos de cache-aware streaming, que mantienen estados intermedios entre fragmentos de audio para habilitar transcripcion en tiempo real con baja latencia.

El ajuste fino parte del modelo base `nvidia/nemotron-3.5-asr-streaming-0.6b`. No se dispone de informacion sobre el numero de tokens de audio utilizados en el ajuste, la composicion exacta del dataset de entrenamiento, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas adicionales mas alla de las inherentes al modelo base (FastConformer, RNNT y cache-aware streaming).

## Capacidades

- Reconocimiento automatico del habla en urdu, con transcripcion de audio a texto.
- Streaming en tiempo real con baja latencia, gracias a la arquitectura cache-aware.
- Decodificacion RNNT que permite emision incremental de tokens.
- Orientado a agentes de voz y aplicaciones de reconocimiento de voz en tiempo real.
- Soporte para escenarios de bajos recursos (low-resource) en urdu.
- No se documentan capacidades de vision, audio generativo, tool calling ni razonamiento multi-paso.

## Casos de uso

- **Atencion al cliente automatizada en urdu**: el modelo puede transcribir en streaming las intervenciones del usuario para alimentar un sistema de dialogo o un agente de voz, gracias a su baja latencia y a la decodificacion incremental RNNT.
- **Subtitulado en directo de contenido en urdu**: integrado en un pipeline de captura de audio, el modelo genera transcripciones en tiempo real para videos, retransmisiones o reuniones, aprovechando el streaming cache-aware.
- **Agentes de voz para Pakistan**: el modelo sirve como capa ASR en asistentes conversacionales orientados a urduparlantes, donde la latencia reducida es critica para la experiencia de usuario.
- **Transcripcion de llamadas y grabaciones**: en centros de contacto o servicios de atencion telefonica, el modelo convierte audio en texto para su posterior analisis, indexacion o cumplimiento normativo.
- **Accesibilidad para personas con discapacidad auditiva**: generacion de subtitulos automaticos en urdu para contenidos hablados en tiempo real.
- **Procesamiento de audio en dispositivos con recursos limitados**: con 0,6B de parametros, el modelo puede desplegarse en GPUs de consumo o entornos edge para aplicaciones de transcripcion offline o semionline.
- **Investigacion en ASR de bajos recursos**: el modelo sirve como punto de partida para experimentos de ajuste fino y evaluacion en urdu y otros idiomas de bajos recursos.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Dataset | Metrica | Valor |
|---|---|---|
| Common Voice Urdu (197 hablantes held-out) | WER (normalizado) | 17,59 |
| Common Voice Urdu (197 hablantes held-out) | CER (normalizado) | 6,63 |
| UrduSpeech (60 hablantes held-out) | WER (normalizado) | 28,49 |
| UrduSpeech (60 hablantes held-out) | CER (normalizado) | 16,86 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explicita; con 0,6B de parametros, la inferencia en precision completa requiere aproximadamente 2,4 GB de VRAM solo para pesos, mas memoria para estados de cache y overhead de runtime.
- **GPU recomendadas**: no disponible. Por tamano, el modelo es compatible con GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090, asi como con GPUs de datacenter (A100, H100) para despliegues de mayor throughput.
- **Cabe en consumer GPU**: si, previsiblemente en GPUs con 4 GB o mas de VRAM, aunque el dato no esta confirmado en la informacion proporcionada.
- **Opciones de despliegue**: libreria NeMo (formato nativo del modelo). No se documentan soportes para vLLM, llama.cpp, Ollama o TGI.
- **Latencia y throughput estimados**: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos alternativos de ASR en urdu en la informacion proporcionada. Como referencia estructural, el modelo comparte arquitectura y tamano con su base `nvidia/nemotron-3.5-asr-streaming-0.6b`, pero no se han publicado metricas comparativas con otros sistemas ASR en urdu.

| Modelo | Parametros | Contexto | Rendimiento (WER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nemotron-3.5-asr-streaming-0.6b-urdu | 0,6B | no disponible | 17,59 (Common Voice Urdu) | OpenMDW 1.1 (gated) | Hugging Face |
| nvidia/nemotron-3.5-asr-streaming-0.6b | 0,6B | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas ASR en urdu | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Sesgos conocidos**: no se documentan sesgos especificos; al ser un modelo ajustado en urdu, su rendimiento puede variar segun el acento, dialecto y calidad del audio.
- **Riesgo de alucinacion**: como todo sistema ASR, puede producir transcripciones incorrectas o inventar texto en segmentos de audio ruidoso o ininteligible; el WER de 28,49 en UrduSpeech indica un margen de error considerable en determinados dominios.
- **Limitaciones de contexto o idioma**: el modelo solo soporta urdu (`ur`); no se documenta soporte multilingue. La longitud de contexto de audio no esta disponible.
- **Restricciones de licencia**: la licencia OpenMDW 1.1 y el acceso restringido (gated) en Hugging Face implican que el uso comercial puede estar sujeto a condiciones que deben revisarse antes de desplegar el modelo en produccion.
- **Caveats para produccion**: los resultados de benchmarks no estan verificados (`verified: false`); el modelo se publica en un repositorio con muy pocas descargas (5) y likes (1), lo que sugiere validacion limitada por parte de la comunidad. No se documentan opciones de cuantizacion ni soporte en runtimes distintos de NeMo.
- **Dependencia de la libreria NeMo**: el despliegue requiere el ecosistema NeMo, lo que puede limitar la integracion con pipelines basados en otras herramientas.

## Enlaces

- Hugging Face: https://huggingface.co/abdullahnaeem1234/nemotron-3.5-asr-streaming-0.6b-urdu
- Modelo base: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
