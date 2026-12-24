# kanoyo/NVC-Pretrained

## Resumen

NVC-Pretrained es un repositorio de checkpoints preentrenados y activos de vocoder para NVC v2 (NVC Studio), un sistema de conversion de voz desarrollado por el usuario kanoyo y asociado al proyecto rvc-rs en GitHub. El repositorio no contiene un modelo de lenguaje, sino pesos base para una tarea de voice conversion: transformar una grabacion de voz de un hablante en la voz de otro manteniendo el contenido linguistico. La version por defecto, `nvc_v2.pt`, se describe como un modelo CFM (flow matching) de 44.1 kHz entrenado sobre 440 horas de audio con una variante "zero-discriminator"; existe ademas una alternativa, `nvc_v2_5.pt`, descrita como una "440h polish" (refinamiento sobre las mismas 440 horas).

El paquete ocupa 0,8 GB en el repositorio de Hugging Face e incluye el vocoder NSF-HiFiGAN de 44.1 kHz de DiffSinger Community (OpenVPI Team), con `hop=512` y `n_mels=128`, bajo licencia CC BY-NC-SA 4.0. La relevancia actual es limitada pero concreta: ofrece pesos base y hashes SHA-256 verificables para quien quiera ejecutar o afinar el pipeline NVC v2 en local sin partir de cero, y documenta de forma explicita la procedencia y licencia de cada activo. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 21 de noviembre de 2026 con ultima actualizacion el 18 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CFM (flow matching) para voice conversion; vocoder NSF-HiFiGAN 44.1 kHz (`hop=512`, `n_mels=128`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a un modelo de voice conversion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT para los checkpoints NVC v2; CC BY-NC-SA 4.0 para el vocoder NSF-HiFiGAN 2024 |
| Formato de pesos | PyTorch (`.pt`) para los checkpoints; `.ckpt` y `config.json` para el vocoder |

## Arquitectura y entrenamiento

La model card describe `nvc_v2.pt` como un modelo "440h zero-discriminator CFM 44.1 kHz", lo que indica un esquema de flow matching condicionado entrenado sobre 440 horas de audio a 44,1 kHz sin discriminador adversarial. `nvc_v2_5.pt` se presenta como una variante "440h polish", es decir, un refinamiento sobre el mismo corpus de 440 horas, ofrecida como base alternativa. No se detallan la composicion del dataset, el numero de tokens o frames procesados, ni si hubo etapas de ajuste fino posteriores.

El vocoder asociado es el NSF-HiFiGAN 44.1 kHz de DiffSinger Community, mantenido por el OpenVPI Team, con configuracion `hop=512` y `n_mels=128`. El repositorio proporciona hashes SHA-256 para todos los ficheros, lo que permite verificar integridad en despliegues automatizados. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal ni tecnicas de RLHF/DPO, que en cualquier caso no aplican a esta categoria de modelo.

## Capacidades

- Conversion de voz (voice conversion) entre hablantes: transformacion del timbre manteniendo el contenido linguistico de la entrada.
- Generacion de audio a 44,1 kHz mediante el vocoder NSF-HiFiGAN incluido.
- Dos variantes de checkpoint base: `nvc_v2.pt` (por defecto) y `nvc_v2_5.pt` (alternativa "polish").
- Integracion con el pipeline NVC Studio del proyecto rvc-rs.
- Verificacion de integridad mediante SHA-256 documentado para cada fichero.
- No disponible: soporte de tool calling, agentes, razonamiento multi-paso, vision, audio de entrada adicional, modo thinking ni capacidades multilingues explicitas.

## Casos de uso

- Prototipado de pipelines de conversion de voz en local: el repositorio entrega checkpoints base listos para cargar en NVC Studio, de modo que un desarrollador puede evaluar la calidad del modelo sin entrenar desde cero.
- Fine-tuning sobre voces objetivo concretas: los checkpoints preentrenados sobre 440 horas sirven como inicializacion para ajustar un modelo a un hablante especifico con un dataset reducido.
- Investigacion sobre flow matching y zero-discriminator en audio: la variante `nvc_v2.pt` permite reproducir y comparar el efecto de prescindir de discriminador adversarial frente a esquemas GAN tradicionales.
- Doblaje y postproduccion de audio: la salida a 44,1 kHz con vocoder NSF-HiFiGAN es adecuada para material destinado a video y musica, donde las tasas de 16 kHz quedan cortas.
- Anonimizacion de voz en conjuntos de datos de habla: la conversion de voz permite sustituir el timbre de hablantes reales antes de publicar datasets de investigacion.
- Integracion en herramientas de creacion de contenido: NVC Studio expone el modelo como base para aplicaciones de modificacion de voz en tiempo de proceso por lotes.
- Verificacion de cadena de suministro de modelos: los hashes SHA-256 permiten a un equipo de infraestructura validar que los pesos descargados coinciden con los publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas (MOS, similitud de hablante, error de pitch) ni comparaciones cuantitativas con otros sistemas de conversion de voz.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa 0,8 GB, lo que sugiere un modelo pequeno que previsiblemente cabe en GPUs de consumo, pero no se confirma el pico de memoria en ejecucion.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la documentacion; el tamano del repositorio (0,8 GB) es compatible con tarjetas de 8 GB o superiores, pero es una estimacion no verificada.
- Opciones de despliegue: NVC Studio (rvc-rs) es el runtime de referencia; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de voice conversion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano del repo | Licencia | Runtime | Disponibilidad |
|---|---|---|---|---|---|
| NVC-Pretrained (NVC v2) | Voice conversion, CFM + NSF-HiFiGAN 44,1 kHz | 0,8 GB | MIT (checkpoints) / CC BY-NC-SA 4.0 (vocoder) | NVC Studio (rvc-rs) | Hugging Face: kanoyo/NVC-Pretrained |
| RVC (Retrieval-based Voice Conversion) | Voice conversion, VITS/HuBERT | no disponible | MIT en implementaciones de referencia | Varios (RVC WebUI, rvc-rs) | Repositorios publicos |
| DiffSinger (OpenVPI) | Sintesis de canto | no disponible | CC BY-NC-SA 4.0 en vocoders | OpenVPI / DiffSinger | GitHub OpenVPI |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada. La comparativa se limita a categoria, licencia y disponibilidad.

## Limitaciones y advertencias

- Ausencia total de metricas: no hay benchmarks, evaluaciones subjetivas ni comparaciones publicadas; la calidad real del modelo no esta cuantificada.
- Licencia del vocoder: NSF-HiFiGAN 2024 se distribuye bajo CC BY-NC-SA 4.0, lo que prohibe el uso comercial y exige compartir bajo la misma licencia las obras derivadas. Aunque los checkpoints NVC v2 son MIT, el pipeline completo con este vocoder queda restringido para uso comercial salvo sustitucion del vocoder.
- Compatibilidad de licencias: la combinacion de pesos MIT con un vocoder no comercial debe revisarse antes de cualquier despliegue en produccion.
- Repositorio sin traccion: 0 descargas y 0 likes en la fecha de consulta; no hay evidencia de comunidad, issues resueltos ni soporte.
- Documentacion escasa: no se especifican parametros, dataset de entrenamiento, idiomas, requisitos de hardware ni limites de calidad.
- Riesgo de uso indebido: como toda tecnologia de clonacion y conversion de voz, puede emplearse para suplantacion; no se documentan salvaguardas ni mecanismos de consentimiento en la model card.
- Idiomas no declarados: no hay informacion sobre el idioma o idiomas del corpus de 440 horas, por lo que el rendimiento fuera de ese ambito es desconocido.
- Alucinacion: no aplica en el sentido de un LLM, pero si existe riesgo de artefactos y perdida de inteligibilidad en la conversion, no evaluado.

## Enlaces

- Hugging Face: https://huggingface.co/kanoyo/NVC-Pretrained
- Proyecto NVC Studio (rvc-rs): https://github.com/kanoyo-git/rvc-rs
- Vocoders OpenVPI: https://openvpi.github.io/vocoders/
- Aviso de licencia del vocoder: `vocoders/nsf_hifigan_2024/NOTICE.txt` dentro del repositorio
