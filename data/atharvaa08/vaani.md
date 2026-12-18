# Atharvaa08/Vaani

## Resumen

Vaani es un adaptador LoRA (PEFT) publicado por el usuario Atharvaa08 sobre el modelo base `openai/whisper-small` de OpenAI, orientado a reconocimiento automatico del habla (ASR) en el dominio hinglish (mezcla de hindi e ingles). El repositorio contiene unicamente los pesos del adaptador en formato safetensors y la model card proporciona un fragmento de codigo de carga mediante `transformers` y `peft`, sin documentacion adicional sobre datos de entrenamiento, metricas ni hiperparametros.

El modelo hereda la arquitectura encoder-decoder transformer de Whisper-small (aproximadamente 244 millones de parametros en el modelo base) y se distribuye bajo licencia MIT. La relevancia actual es limitada: el repositorio registra cero descargas y cero likes, no incluye resultados de evaluacion y la model card mezcla metadatos inconsistentes (declara el dataset `roneneldan/TinyStories`, orientado a generacion de texto en ingles, junto con un adaptador de audio), lo que sugiere un proyecto experimental o en fase temprana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (Whisper-small) con adaptador LoRA |
| Parametros totales | No disponible (el modelo base Whisper-small tiene aproximadamente 244 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper procesa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el nombre del adaptador sugiere hinglish: hindi e ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `openai/whisper-small`, un modelo encoder-decoder transformer disenado para transcripcion de audio, mediante la libreria PEFT. La model card indica que se carga con `WhisperForConditionalGeneration.from_pretrained("openai/whisper-small")` y `PeftModel.from_pretrained(base, "Atharvaa08/vaani-whisper-hinglish-lora")`, lo que confirma que el repositorio almacena pesos LoRA y no un modelo completo.

No se dispone de informacion sobre el numero de tokens de audio utilizados, la composicion del dataset de entrenamiento, el proceso de ajuste (learning rate, rank del LoRA, epochs) ni si se aplicaron tecnicas de alineacion como RLHF o DPO. El campo `datasets` de la model card referencia `roneneldan/TinyStories`, un corpus de texto en ingles para modelos de lenguaje, lo que resulta incoherente con un adaptador de ASR y sugiere un error de configuracion en los metadatos.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) heredado de Whisper-small.
- Ajuste especifico para habla hinglish segun el nombre del repositorio (`vaani-whisper-hinglish-lora`), aunque no se documenta el alcance real del ajuste.
- Traduccion y transcripcion multilingue limitada a las capacidades del modelo base Whisper-small.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modos de pensamiento.
- No se documenta soporte de vision ni audio generativo.

## Casos de uso

- Transcripcion de conversaciones hinglish en atencion al cliente: el adaptador podria transcribir llamadas o notas de voz donde se mezclan hindi e ingles, aprovechando la ventana de 30 segundos de Whisper-small.
- Subtitulado de contenido audiovisual para audiencias del sur de Asia: integrado en un pipeline de procesamiento de audio con `transformers`, permitiria generar subtitulos en escenarios bilingues.
- Analisis de grabaciones de reuniones bilingues: el modelo base Whisper-small ofrece transcripcion con marcas de tiempo, y el adaptador podria mejorar la cobertura de terminos en hinglish.
- Prototipado de asistentes de voz en entornos de investigacion: al ser un adaptador LoRA ligero, permite experimentar con bajo coste de almacenamiento y computo sobre Whisper-small.
- Evaluacion comparativa de adaptadores LoRA para ASR: util como punto de partida para reproducir o contrastar ajustes sobre Whisper-small en dominios code-switching.
- Educacion y accesibilidad: transcripcion de clases o material didactico en contextos donde los estudiantes alternan hindi e ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Whisper-small requiere aproximadamente 1-2 GB en precision fp16; el adaptador LoRA anade una sobrecarga minima (decenas de MB).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente (RTX 3060, RTX 4060, RTX 4090); tambien es viable en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con al menos 4 GB de VRAM.
- Opciones de despliegue: `transformers` con `peft` (metodo documentado en la model card); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que estos requieren conversion a formatos especificos no disponibles.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Licencia | Disponibilidad |
|---|---|---|---|---|
| Vaani (Atharvaa08) | Adaptador LoRA sobre Whisper-small (~244 M base) | 30 s por ventana | MIT | Hugging Face, 0 descargas |
| openai/whisper-small | ~244 M | 30 s por ventana | MIT | Hugging Face, ampliamente usado |
| openai/whisper-medium | ~769 M | 30 s por ventana | MIT | Hugging Face |
| Whisper fine-tunes para hinglish (varios autores) | Variable | 30 s por ventana | Variable | Hugging Face, sin comparativa publicada |

La comparativa se limita al modelo base y a variantes de la misma familia, ya que no se dispone de datos de rendimiento del adaptador Vaani para contrastarlo con alternativas especificas de ASR hinglish.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Whisper-small, hereda los sesgos del modelo base en acentos, genero y dominios.
- Riesgo de alucinacion: Whisper puede generar transcripciones plausibles pero incorrectas en audio con ruido o idiomas poco representados; el ajuste LoRA no corrige necesariamente este comportamiento.
- Limitaciones de contexto o idioma: la ventana de audio de Whisper-small es de 30 segundos por segmento; no se documenta la cobertura real de hinglish ni de otros idiomas.
- Restricciones de licencia: MIT permite uso comercial, pero la licencia del modelo base Whisper-small tambien es MIT, por lo que no hay conflicto conocido.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, no incluye evaluacion ni documentacion de entrenamiento, y los metadatos del dataset (`TinyStories`) son incoherentes con un adaptador de audio. No se recomienda su uso en produccion sin validacion previa.
- El tamano del repositorio figura como 0.0 GB, lo que puede indicar que los pesos no estan correctamente subidos o que el adaptador es extremadamente pequeno; debe verificarse antes de su uso.

## Enlaces

- Hugging Face: https://huggingface.co/Atharvaa08/Vaani
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset referenciado en la model card: https://huggingface.co/datasets/roneneldan/TinyStories
