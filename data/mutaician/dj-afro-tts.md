# mutaician/dj-afro-tts

## Resumen

DJ Afro TTS es un modelo experimental de síntesis de voz (text-to-speech) en suajili que adapta el modelo base Chatterbox Multilingual de ResembleAI para reproducir el ritmo y la cadencia de narración del locutor keniano DJ Afro. Lo desarrolla el usuario independiente mutaician (Cian) como proyecto de investigación sobre narración, prosodia y alternancia de código (code-switching) entre suajili y sheng, el argot urbano de Nairobi.

El modelo no es un transformer de lenguaje generativo, sino un adaptador de voz: se compone de un ajuste fino del modelo de flujo S3Gen de Chatterbox más un adaptador LoRA de rango 64 sobre el módulo T3, entrenado durante 15.000 pasos sobre un corpus de 4.307 clips (aproximadamente 5,5 horas de voz). El checkpoint publicado (`cb2/lora_3000`, paso 3.000) se combina con el checkpoint final de flujo `sg1/flow_15344.pt` y dos tensores de condicionamiento de hablante medio.

Es relevante por su nicho: los recursos de TTS de calidad para lenguas africanas de bajos recursos siguen siendo escasos, y este experimento documenta métricas concretas de inteligibilidad (CER) y similitud de voz (coseno de embeddings ECAPA) sobre suajili y sheng. El repositorio ocupa 0,6 GB y la inferencia requiere cargar también el modelo base upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Chatterbox Multilingual (T3 + flujo S3Gen) con adaptador LoRA rango 64 sobre T3 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision original) |
| Idiomas soportados | suajili (sw) y sheng (mezcla suajili-ingles) |
| Licencia | CC BY 4.0 para los aportes del autor; el material base Chatterbox conserva licencia MIT |
| Formato de pesos | safetensors (adaptador `adapter_model.safetensors` + `adapter_config.json`), checkpoint de flujo `flow_15344.pt` y tensores `spk_mean.pt`, `xv_mean.pt` |
| Tamano del repositorio | 0,6 GB |
| Pipeline | text-to-speech |
| Modelo base | ResembleAI/chatterbox |
| Dataset de entrenamiento | mutaician/dj-afro-tts-dataset (4.307 clips, ~5,5 h) |
| Pasos de entrenamiento | 15.000 pasos T3; checkpoint publicado en paso 3.000 |

## Arquitectura y entrenamiento

El modelo parte de Chatterbox Multilingual, una arquitectura de TTS que combina el módulo T3 (generación de tokens acústicos) con el modelo de flujo S3Gen (conversion de esos tokens en forma de onda). El experimento de mutaician ajusto en primer lugar el modelo de flujo S3Gen y despues entreno un adaptador LoRA de rango 64 sobre T3 durante 15.000 pasos. El checkpoint seleccionado es `cb2/lora_3000`, correspondiente al paso 3.000 de T3, que se empareja con el checkpoint final de flujo `sg1/flow_15344.pt` y con dos tensores de condicionamiento de hablante medio (`spk_mean.pt` y `xv_mean.pt`) que permiten sintetizar sin grabacion de referencia.

El corpus de entrenamiento contiene 4.307 clips con aproximadamente 5,5 horas de voz, procedentes de las peliculas del narrador (que tambien aparecen en la evaluacion, lo que introduce una caveat metodologica importante). No se documenta en la informacion disponible el uso de RLHF, DPO ni un numero de tokens de texto de entrenamiento. La innovacion principal es la adaptacion de un TTS multilingue a una variedad linguistica concreta (suajili y sheng) y a un estilo de narracion especifico, con soporte opcional de referencia de voz para condicionar el timbre.

## Capacidades

- Sintesis de voz (text-to-speech) en suajili a partir de texto.
- Manejo de sheng y frases con alternancia de codigo suajili-ingles.
- Condicionamiento opcional mediante clip de referencia de voz (`mode="ref"`), con control de consistencia (`consistent`).
- Modo sin referencia: sintesis usando los tensores de hablante medio, sin necesidad de grabaciones fuente.
- Reproduccion del ritmo y la cadencia de narracion del locutor DJ Afro.
- Control de semilla (`seed`) y de paso del checkpoint (`step`) en la inferencia.
- No soporta tool calling, agentes, vision ni audio de entrada: es exclusivamente TTS.

## Casos de uso

- Narracion de audiolibros y relatos en suajili: el modelo reproduce el estilo de narrador de DJ Afro, adecuado para ficcion y cuentos con ritmo pausado, usando el modo sin referencia para no depender de grabaciones adicionales.
- Doblaje y locucion de contenido divulgativo en Kenia: permite generar voces en suajili para videos, podcasts o material educativo, con la ventaja de manejar frases con sheng habituales en registros urbanos.
- Prototipado de asistentes de voz en suajili: util para investigar interfaces conversacionales en lenguas de bajos recursos antes de invertir en grabaciones profesionales.
- Investigacion sobre code-switching: el modelo esta entrenado explicitamente para mezclar suajili y sheng, lo que lo hace util en estudios de prosodia y naturalidad en habla mezclada.
- Generacion de avisos y contenido de servicio publico: con la debida identificacion como voz sintetica, puede emplearse para mensajes de salud o agricultura en suajili.
- Evaluacion comparativa de TTS multilingue: sirve como caso de estudio de adaptacion LoRA sobre Chatterbox para medir CER y similitud de hablante en una lengua concreta.
- Clonacion de estilo con consentimiento: con un clip de referencia autorizado, se puede condicionar la salida a un timbre concreto para produccion de contenido narrado.

## Benchmarks y rendimiento

Evaluacion del checkpoint 3.000 sobre 12 clips emparejados, con CER de un sistema ASR NeMo ajustado y similitud coseno de embeddings ECAPA:

| Condicion | CER | Similitud coseno |
|---|---|---|
| Con referencia de voz | 7,7 % | 0,730 |
| Sin referencia de voz | 7,7 % | 0,815 |
| Clips originales | 12,6 % | 0,722 |

Excluyendo un clip marcado como poco claro o posiblemente de otro hablante, los valores son 7,8 %, 7,9 % y 11,2 % de CER, y 0,731, 0,816 y 0,732 de similitud coseno, respectivamente. El autor advierte que los clips fuente tambien aparecen en el entrenamiento y que estas metricas miden propiedades de las muestras bajo los evaluadores elegidos; la naturalidad y el parecido requieren escucha humana. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque no aplican a un modelo TTS.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; la inferencia requiere CUDA y cargar el modelo base Chatterbox Multilingual ademas del adaptador, por lo que se recomienda una GPU con al menos 8-16 GB de VRAM (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible; el ejemplo oficial asume entorno CUDA.
- Compatibilidad con GPU de consumo: probable en tarjetas NVIDIA modernas con CUDA, pero no confirmado en la informacion disponible.
- Opciones de despliegue: el autor proporciona un repositorio de codigo propio (`tts_infer.py`) con entorno Python y CUDA; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Contexto / datos | Disponibilidad |
|---|---|---|---|---|---|
| DJ Afro TTS | Adaptador TTS sobre Chatterbox | Suajili, sheng | CC BY 4.0 (aportes) + MIT (base) | 4.307 clips, ~5,5 h, LoRA rango 64 | Hugging Face, 0 descargas |
| ResembleAI/chatterbox | TTS multilingue base | Multiples | MIT | No disponible en esta ficha | Hugging Face |
| Otros TTS para lenguas africanas | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con alternativas especificas de TTS en suajili no esta disponible en la informacion proporcionada. El unico punto de referencia claro es el modelo base Chatterbox Multilingual, del que este proyecto es un adaptador.

## Limitaciones y advertencias

- Modelo experimental de investigacion: la inteligibilidad y la consistencia pueden variar segun el texto y la semilla, especialmente en pasajes largos y frases con mezcla de lenguas.
- Riesgo de alucinacion acustica: como todo TTS generativo, puede producir pronunciaciones incorrectas o artefactos en palabras poco frecuentes.
- Sesgo de dominio: entrenado sobre las peliculas del narrador DJ Afro, lo que limita la diversidad de estilos y puede sobreajustar a ese registro.
- Evaluacion contaminada: los clips fuente tambien aparecen en el entrenamiento, por lo que las metricas de CER y similitud estan optimistas.
- Limitacion de idioma: solo suajili y sheng; no hay soporte documentado para castellano ni otras lenguas.
- Licencia: los aportes estan bajo CC BY 4.0, que exige atribucion a Cian (mutaician) y credito a DJ Afro como narrador; el material base Chatterbox conserva MIT. Verificar el cumplimiento antes de uso comercial.
- Consentimiento y etica: el autor exige que la voz sintetica se identifique claramente y que se respete el consentimiento del hablante, especialmente al usar referencias de voz.
- Sin datos de cuantizacion ni de despliegue en produccion: no hay guias para servir el modelo a escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mutaician/dj-afro-tts
- Dataset: https://huggingface.co/datasets/mutaician/dj-afro-tts-dataset
- Modelo base Chatterbox Multilingual: https://huggingface.co/ResembleAI/chatterbox
- Repositorio de codigo y setup: https://github.com/mutaician/dj-afro-tts#setup
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Aviso MIT de Chatterbox: https://huggingface.co/mutaician/dj-afro-tts/blob/main/LICENSE-Chatterbox.txt
- Muestra sin referencia: https://huggingface.co/mutaician/dj-afro-tts/resolve/main/samples/swahili-no-reference.wav
- Muestra con referencia: https://huggingface.co/mutaician/dj-afro-tts/resolve/main/samples/swahili-with-reference.wav
- Muestra en sheng sin referencia: https://huggingface.co/mutaician/dj-afro-tts/resolve/main/samples/sheng-no-reference.wav
