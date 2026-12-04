# emc348/difftlm

## Resumen

diffTLM Vocal-Tract Autoencoder (identificador `difftlm-english`) es un autoencoder de voz a tracto vocal desarrollado por Eric Ming Chen, Jin Woo Lee y Vincent Sitzmann, presentado como Spotlight en NeurIPS 2026. El modelo resuelve un problema concreto de la investigacion en sintesis y analisis de voz: inferir la geometria del tracto vocal (secciones transversales a lo largo del eje glotal-labial) a partir de una onda de audio, sin necesidad de datos de resonancia magnetica ni de etiquetas anatomicas.

La innovacion central es el uso de un simulador acustico diferenciable en el dominio de la frecuencia basado en el modelo de linea de transmision (transmission-line), que permite entrenar el encoder de forma auto-supervisada: se predice la geometria del tracto y se re-sintetiza el audio, y el error de reconstruccion retropropaga hasta el encoder. La arquitectura combina un encoder neuronal (`Wav2VecVocalEncoder`) implementado en JAX/Flax con el simulador fisico diferenciable.

El modelo se distribuye con licencia MIT, esta entrenado exclusivamente con voz en ingles (LibriTTS-R, 16 kHz) y su repositorio ocupa 0,4 GB. Es relevante para investigadores en fonetica computacional, articulatory speech synthesis y modelos inversos de produccion de voz, mas que como modelo generativo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder neuronal (encoder `Wav2VecVocalEncoder` en JAX/Flax) acoplado a un simulador acustico diferenciable de linea de transmision en dominio frecuencial |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa segmentos de audio a 16 kHz; no es un modelo de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente fp32/bf16) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`difftlm-english.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un autoencoder auto-supervisado que mapea formas de onda de voz a una representacion de la geometria del tracto vocal. El encoder neuronal produce los parametros del tracto (por ejemplo, areas de seccion transversal por tramo), que alimentan un simulador acustico diferenciable basado en el modelo de linea de transmision (TLM) en el dominio de la frecuencia. El simulador sintetiza una onda que se compara con la entrada original, y el gradiente del error de reconstruccion se propaga a traves del simulador hasta el encoder. Esta es la innovacion clave: no se necesitan datos anatomicos supervisados, solo pares (audio, audio) y un modelo fisico diferenciable.

El entrenamiento se realizo sobre LibriTTS-R a 16 kHz, un corpus de voz leida en ingles de alta calidad. La implementacion esta en JAX/Flax, lo que permite diferenciar el pipeline completo de forma eficiente. No se dispone de informacion sobre el numero de tokens, la composicion exacta del dataset mas alla de LibriTTS-R, ni sobre fases de RLHF o DPO (no aplicables a este tipo de modelo).

## Capacidades

- Inferencia inversa de la geometria del tracto vocal a partir de audio de voz en ingles.
- Re-sintesis de audio a partir de la geometria estimada mediante el simulador de linea de transmision.
- Analisis articulatorio auto-supervisado sin necesidad de datos de MRI ni etiquetas anatomicas.
- Procesamiento de audio a 16 kHz (frecuencia de muestreo de LibriTTS-R).
- Extraccion de representaciones latentes del tracto vocal utilizables para analisis fonetico.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No es un modelo multilingue: solo ingles.
- No dispone de modo thinking, vision ni audio generativo de proposito general.

## Casos de uso

- Investigacion en fonetica articulatoria: estimar la geometria del tracto vocal de grabaciones existentes para estudiar la produccion del habla sin necesidad de sesiones de MRI, usando el encoder sobre corpus de voz en ingles.
- Analisis inverso de voz para estudios de coarticulacion: procesar segmentos de LibriTTS-R u otras grabaciones a 16 kHz y extraer trayectorias de area del tracto para analizar transiciones entre fonemas.
- Validacion de modelos fisicos de produccion de voz: comparar la geometria estimada por el autoencoder con simulaciones de linea de transmision para calibrar parametros del simulador diferenciable.
- Docencia en acustica del habla: usar la re-sintesis a partir de la geometria estimada como herramienta didactica para ilustrar la relacion entre tracto vocal y espectro.
- Generacion de datos articulatorios sinteticos: producir pares (audio, geometria) para entrenar otros modelos que requieran supervision articulatoria, aprovechando el caracter auto-supervisado.
- Reproduccion de resultados de investigacion: ejecutar el pipeline `infer_autoencoder` del repositorio diffTLM sobre audios de prueba para replicar los experimentos del paper de NeurIPS 2026.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio de pesos ocupa 0,4 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo (estimacion orientativa inferior a 4 GB en fp32, no confirmada).
- GPU recomendadas: cualquier GPU compatible con JAX/Flax (CUDA en NVIDIA, ROCm en AMD); no se especifican modelos concretos.
- Cabe en GPU de consumo: si, dado el tamano del checkpoint (0,4 GB), aunque no hay confirmacion oficial de requisitos minimos.
- Opciones de despliegue: el repositorio oficial usa `uv run python -m difftlm.jax.infer_autoencoder`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de inferencia inversa de tracto vocal ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Entrenado exclusivamente con voz en ingles (LibriTTS-R); el rendimiento en otros idiomas no esta validado.
- Frecuencia de muestreo fija a 16 kHz; audio con otras tasas requiere remuestreo previo.
- No es un modelo generativo de texto ni de audio de proposito general: su salida es una estimacion de geometria del tracto vocal.
- Riesgo de que la geometria estimada no sea unica (problema inverso mal condicionado): distintas geometrias pueden producir espectros similares.
- Sesgos potenciales derivados del corpus LibriTTS-R (voz leida, predominantemente de hablantes adultos, dominio acustico limitado).
- Licencia MIT permite uso comercial, pero el modelo esta pensado para investigacion; no hay garantias de robustez en produccion.
- No se han publicado benchmarks en la informacion disponible, por lo que no es posible evaluar su calidad frente a alternativas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere escasa validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/emc348/difftlm
- Repositorio de codigo: https://github.com/echen01/diffTLM
- Paper (arXiv): https://arxiv.org/abs/2609.36737
