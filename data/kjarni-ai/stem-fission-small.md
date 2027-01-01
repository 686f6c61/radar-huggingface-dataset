# kjarni-ai/stem-fission-small

## Resumen

Stem Fission v1-Small (`kjarni-ai/stem-fission-small`) es un modelo de separacion de fuentes musicales (source separation) que divide una cancion en cuatro pistas: voz, bateria, bajo y "otros". El modelo original, Stem Fission, lo desarrolla Meta (Facebook Research) y esta version es una conversion a `safetensors` para el runtime Kjarni, publicada por kjarni-ai bajo licencia MIT. Se distribuye con pipeline `audio-to-audio` y 443.614.416 parametros, lo que lo sitúa en la gama pequena de modelos de separacion de audio.

El modelo resuelve el problema clasico de desmezclar una mezcla musical estereo o mono en componentes separados reutilizables (karaoke, remezclas, extraccion de stems para produccion o analisis). La model card indica que la conversion reproduce los stems del codigo original dentro de un margen de 54 a 93 dB de relacion senal-error sobre su clip de prueba, lo que sugiere una fidelidad muy alta respecto al checkpoint de referencia.

Es relevante para desarrolladores que quieran integrar separacion de stems en pipelines locales o autoalojados sin depender de modelos cerrados o APIs propietarias, gracias a una licencia MIT permisiva y a pesos en `safetensors` en float32. No hay informacion sobre el numero de tokens de contexto (no aplica a un modelo de audio) ni sobre idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de audio (spectrograma mel, 128 bandas hasta 12 kHz) + separador; detalles concretos no disponibles |
| Parametros totales | 443.614.416 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | no disponible (modelo de audio; no aplica) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, float32) |

## Arquitectura y entrenamiento

El checkpoint contiene dos bloques de tensores: `encoder.*` y `separator.*`, correspondientes al encoder y al separador del modelo original de Meta. El encoder trabaja sobre un spectrograma mel calculado con la fuente de filtros torchaudio (escala Slaney, normalizacion Slaney, 128 bandas hasta 12 kHz); esa banco de filtros se incluye en el checkpoint como `encoder.mel_filters`. Los demas hiperparametros estan en `config.json`, tomados del codigo original.

El proposito del modelo es la separacion de fuentes musicales en cuatro stems (voz, bateria, bajo y otros). La model card no detalla la composicion del dataset de entrenamiento, el numero de horas de audio, ni si hubo etapas de entrenamiento supervisado, Reinforcement Learning o fine-tuning especificas. Se menciona que el encoder deriva de PupuM2D, tambien bajo licencia MIT.

## Capacidades

- Separacion de una mezcla musical en cuatro pistas: voz, bateria, bajo y otros.
- Procesamiento de audio como `audio-to-audio` (entrada audio, salida audio).
- Encoder de audio basado en spectrograma mel de 128 bandas hasta 12 kHz, empaquetado con sus filtros, lo que facilita la reproducibilidad.
- Compatibilidad con el runtime Kjarni; el peso se publica en `safetensors` y float32 para integrarse en pipelines Python.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni generacion de texto: es un modelo especifico de audio.
- Capacidad multilingue: no aplica (no procesa texto).

## Casos de uso

- Generacion de pistas karaoke: extraer la pista de voz para eliminarla y producir una mezcla instrumental. La separacion en cuatro stems permite conservar bateria y bajo intactos.
- Remezcla y edicion musical: aislar bajo o bateria para sustituir un instrumento o aplicar procesado independiente sin afectar al resto de la mezcla.
- Produccion de covers y experimentacion: obtener stems a partir de grabaciones existentes para practicar, montar versiones o analizar arreglos.
- Reentrenamiento y fine-tuning: usar la salida del separador como pseudoetiquetas o dataset aumentado para modelos de transcripcion, generacion o clasificacion musical.
- Analisis de audio y musicologia computacional: medir presencia energetica de cada stem (por ejemplo, deteccion de entrada de bateria o comparacion de mezclas).
- Integracion en DAWs o servidores de procesamiento: el runtime Kjarni y los pesos `safetensors` permiten desplegar el modelo localmente en un servicio de audio-to-audio.
- Sistemas de derechos y cumplimiento: comprobar la cantidad de voz en una mezcla o producir versiones sin voz para plataformas que lo requieran.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada en la model card es que la conversion de Kjarni reproduce los stems del codigo original con una relacion senal-error de 54 a 93 dB sobre su clip de prueba; no es un benchmark de separacion (no hay SDR, SIR ni SAR).

## Requisitos de hardware

- VRAM estimada: con 443 M parametros en float32, el checkpoint ocupa aproximadamente 1,77 GB (el repo es de 1,8 GB). La inferencia adicional (activaciones, buffers de audio) requiere espacio adicional, pero no se ha publicado una cifra exacta.
- GPU recomendadas: no disponibles en la informacion. Por tamano, una GPU con 4-6 GB de VRAM dedicada deberia ser suficiente en float32, pero la cifra no esta confirmada.
- GPU de consumo: cabe razonablemente en tarjetas como RTX 3060 (12 GB), RTX 4060 (8 GB) o superiores, y previsiblemente en GPUs con 4-6 GB, aunque no hay datos oficiales.
- Opciones de despliegue: runtime Kjarni (libreria oficial), y probablemente inferencia en CPU con PyTorch u ONNX dado el tamano del modelo; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI (son para texto y este es un modelo de audio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Licencia | Disponibilidad | Estado |
|---|---|---|---|---|---|
| Stem Fission v1-Small (kjarni-ai) | 443,6 M | Separacion en 4 stems | MIT | Hugging Face | Este modelo |
| Stem Fission v1 (Meta, original) | no disponible | Separacion en 4 stems | MIT | GitHub (facebookresearch/stem-fission) | Modelo de referencia |
| PupuM2D | no disponible | Encoder de audio | MIT | GitHub (sizigi/PupuM2D) | Componente (encoder) |
| Demucs (Meta) | no disponible | Separacion de stems | MIT | GitHub | Alternativa popular |

No se dispone de datos comparativos de rendimiento (SDR, SIR, SAR) entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de audio, no de texto; no debe usarse para chat, generacion de codigo ni tareas linguisticas.
- La model card no detalla sesgos ni sesgos minimos; existe riesgo de degradacion en generos musicales subrepresentados en el entrenamiento y de artefactos en grabaciones con mal masterizado.
- La calidad de separacion en "otros" (otros instrumentos) es probablemente inferior a la de voz, bateria y bajo; no hay cifras publicadas que lo confirmen.
- La licencia MIT es permisiva y permite uso comercial; conviene conservar las notas de copyright de Meta, PupuM2D y otros componentes incluidos en `LICENSE` y `LICENSE_PupuM2D`.
- No se han publicado resultados de benchmarks ni cifras de latencia, por lo que hay que validar el rendimiento en el caso de uso concreto antes de produccion.
- El repo tiene descargas y likes 0 y fue creado el mismo dia de su publicacion, por lo que no hay validacion de la comunidad todavia.

## Enlaces

- Hugging Face: https://huggingface.co/kjarni-ai/stem-fission-small
- Paper: https://arxiv.org/abs/2612.27694
- Repo original de Meta: https://github.com/facebookresearch/stem-fission
- Runtime Kjarni: https://github.com/kjarni-ai/kjarni
- Encoder PupuM2D: https://github.com/sizigi/PupuM2D
