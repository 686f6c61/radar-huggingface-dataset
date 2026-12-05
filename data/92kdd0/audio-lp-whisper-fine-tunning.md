# 92kdd0/audio-lp-whisper-fine-tunning

## Resumen

`audio-lp-whisper-fine-tunning` es un adaptador LoRA (PEFT) publicado por el usuario 92kdd0 que se aplica sobre el modelo de reconocimiento automatico del habla `openai/whisper-large-v3-turbo`. No se trata de un modelo independiente, sino de un conjunto de pesos de bajo rango que modifican el comportamiento del Whisper original para un dominio o conjunto de datos que el autor no documenta. El repositorio ocupa 2,8 GB y contiene unicamente los pesos del adaptador en formato safetensors junto a la configuracion de PEFT.

El interes de esta ficha es limitado pero concreto: sirve como ejemplo de ajuste fino eficiente de un ASR de gran tamano y como artefacto reutilizable para quien quiera reproducir o continuar el entrenamiento. La model card es practicamente vacia (secciones "More information needed"), de modo que la mayor parte de los datos tecnicos proviene de la tabla de hiperparametros y de las metricas de validacion que genera automaticamente el Trainer de Hugging Face.

Las metricas declaradas son mixtas: una WER sin normalizar de 19,741 % frente a una WER normalizada de 5,899 % y un CER normalizado de 2,19 %, lo que sugiere que la normalizacion (puntuacion, mayusculas, posiblemente numeros) explica la mayor parte del error bruto. Sin informacion sobre el conjunto de evaluacion, estas cifras no son interpretables en terminos absolutos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer encoder-decoder (Whisper large-v3-turbo) |
| Parametros totales | No disponible (el adaptador ocupa 2,8 GB en el repositorio; el modelo base Whisper large-v3-turbo tiene 809 M de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; el modelo base admite cuantizacion a 8 y 4 bits con herramientas externas) |
| Idiomas soportados | No disponibles (heredados del modelo base, multilingue, sin lista declarada) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Whisper large-v3-turbo, un modelo encoder-decoder de tipo transformer con atencion estandar, disenado para transcripcion y traduccion de voz. Whisper large-v3-turbo reduce el numero de capas del decodificador respecto a large-v3 manteniendo el encoder, lo que baja el coste de inferencia a costa de algo de precision. Sobre esa base se aplica un ajuste con LoRA mediante la libreria PEFT 0.21.2, con Transformers 5.22.1 y PyTorch 2.11.0.

Los hiperparametros documentados son: learning rate 1e-4, batch de entrenamiento 4 con acumulacion de gradiente 4 (batch efectivo 16), batch de evaluacion 16, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-8, scheduler lineal con 200 pasos de warmup y 2000 pasos totales, semilla 42 y precision mixta nativa (AMP). El entrenamiento alcanza 133,35 epocas, lo que indica un dataset muy pequeno o un numero de pasos desproporcionado respecto al tamano de los datos. No se especifica la composicion del dataset, el numero de horas de audio ni si hubo aumento de datos.

La perdida de entrenamiento cae a valores practicamente nulos (0,0003-0,0021) en las ultimas iteraciones, mientras que la perdida de validacion se mantiene entre 0,36 y 0,58 y de hecho aumenta ligeramente al final. Este patron es un indicio claro de sobreajuste: el modelo memoriza el conjunto de entrenamiento sin mejorar de forma sostenida en validacion. No se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, destilacion, etc.).

## Capacidades

- Transcripcion de voz a texto (ASR) en el dominio cubierto por el adaptador, heredando las capacidades del modelo base Whisper large-v3-turbo.
- Traduccion de voz a texto en ingles, si el modelo base la conserva tras el ajuste (no verificado por el autor).
- Deteccion de idioma y transcripcion multilingue, sujetas a lo que el ajuste fino no haya degradado.
- Marcas temporales a nivel de segmento y de palabra, si se invocan las funcionalidades correspondientes del pipeline de Whisper.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de ASR, no un LLM conversacional.
- No se documentan capacidades de vision, audio generativo ni modo de razonamiento explicito.

## Casos de uso

- Transcripcion de audio de un dominio especifico: si el adaptador se entreno sobre un corpus concreto (por ejemplo, llamadas, podcast o dictado), puede usarse para transcribir grabaciones de ese mismo dominio, siempre que se valide la WER en una muestra propia antes de desplegarlo.
- Punto de partida para un ajuste adicional: al ser un adaptador LoRA ligero (2,8 GB) sobre un modelo base publico, sirve como inicializacion para quien quiera continuar el entrenamiento con mas datos o con una tasa de aprendizaje menor.
- Experimentacion academica con PEFT en ASR: util para comparar estrategias de ajuste eficiente (LoRA frente a ajuste completo o adaptadores) sobre Whisper large-v3-turbo con un presupuesto de GPU reducido.
- Prototipado rapido de pipelines de subtitulado: se puede cargar el adaptador sobre el modelo base y generar subtitulos en un entorno de desarrollo para evaluar la calidad antes de invertir en un ajuste completo.
- Reproduccion de experimentos: los hiperparametros y la tabla de metricas por paso permiten reproducir el entrenamiento y estudiar el efecto del sobreajuste en un modelo de ASR.
- Base para destilacion o cuantizacion: el adaptador puede fusionarse con el modelo base y despues cuantizarse a 8 o 4 bits para despliegue en CPU o GPU de gama media, aunque la calidad resultante debe medirse.

## Benchmarks y rendimiento

Los unicos datos disponibles son las metricas de validacion declaradas por el autor en la model card. No hay comparacion con otros modelos ni se especifica el conjunto de evaluacion.

| Metrica | Valor (ultimo paso, 2000) | Mejor valor observado en la tabla |
|---|---|---|
| Loss (validacion) | 0,5820 | 0,3586 (paso 250) |
| WER | 19,741 | 19,164 (paso 750) |
| WER normalizada | 5,899 | 5,612 (paso 1250) |
| CER normalizada | 2,19 | 1,958 (paso 1250) |
| MER normalizada | 5,849 | 5,563 (paso 1250) |
| WIL normalizada | 9,688 | 9,14 (paso 1250) |
| KER | 21,429 | 21,429 (constante) |

No se han publicado resultados de benchmarks estandar (LibriSpeech, Common Voice, FLEURS) en la informacion disponible. El model-index del autor esta vacio.

## Requisitos de hardware

- El adaptador en si ocupa 2,8 GB en disco, pero para inferencia hay que cargar tambien el modelo base Whisper large-v3-turbo (809 M de parametros).
- En fp16, el modelo base completo requiere aproximadamente 1,6 GB de VRAM solo para pesos; con cache de activaciones y audio de 30 s, un presupuesto realista es de 3-4 GB de VRAM.
- Cabe en GPUs de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, e incluso en GPUs de 6-8 GB si se cuantiza el modelo base a 8 bits.
- GPU recomendadas para produccion: A10G, L4, A100 40 GB o H100 si se procesan lotes grandes en paralelo; para una sola peticion, cualquier GPU moderna con 8 GB es suficiente.
- Opciones de despliegue: `transformers` con `PeftModel`, `vLLM` (soporte de Whisper en versiones recientes, verificar compatibilidad con adaptadores PEFT), `whisper.cpp` o `faster-whisper` tras fusionar el adaptador con el modelo base y convertirlo a GGUF/CT2, y `Ollama` solo si se dispone de una conversion previa.
- Latencia y throughput: no disponibles. Whisper large-v3-turbo es aproximadamente 5-8 veces mas rapido que large-v3 en GPU, pero no hay mediciones publicadas para este adaptador concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| 92kdd0/audio-lp-whisper-fine-tunning (este) | Adaptador LoRA sobre 809 M | 30 s por ventana | MIT | Hugging Face (133 descargas) | Model card vacia, metricas de validacion sin conjunto identificado |
| openai/whisper-large-v3-turbo | 809 M | 30 s por ventana | MIT | Hugging Face, ampliamente usado | Modelo base sin ajustar; referencia de calidad multilingue |
| openai/whisper-large-v3 | 1,55 B | 30 s por ventana | MIT | Hugging Face | Mayor precision que turbo a costa de mas latencia |
| distil-whisper/distil-large-v3 | 756 M | 30 s por ventana | MIT | Hugging Face | Destilado de large-v3, solo ingles, mas rapido |

No se dispone de datos de rendimiento comparables para este adaptador, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Model card practicamente vacia: no se documenta el dataset de entrenamiento, el dominio, los idiomas ni el uso previsto, lo que impide evaluar su idoneidad para un caso concreto.
- Sobreajuste evidente: la perdida de entrenamiento cae a ~0,001 mientras la de validacion sube de 0,36 a 0,58; las metricas de validacion no mejoran de forma monotona y la mejor WER normalizada se alcanza en el paso 1250, no en el final.
- Metricas no interpretables sin el conjunto de evaluacion: una WER bruta del 19,7 % frente a una normalizada del 5,9 % sugiere un efecto fuerte de la normalizacion, pero no se puede comparar con resultados publicos.
- KER constante en 21,429 en todos los pasos, lo que apunta a un posible problema de calculo o a un conjunto de evaluacion con muy pocos ejemplos.
- Riesgo de alucinacion en ASR: Whisper puede generar texto plausible en segmentos con silencio o ruido; el ajuste fino no elimina este comportamiento y puede acentuarlo si el corpus de entrenamiento contiene transcripciones inconsistentes.
- Idiomas no declarados: aunque el modelo base es multilingue, el ajuste puede haber degradado idiomas no representados en el corpus de entrenamiento.
- Licencia MIT: permite uso comercial, pero al derivar de Whisper conviene revisar tambien la licencia del modelo base (MIT) y de las dependencias (Transformers, PEFT).
- Sin garantias de produccion: no hay evaluacion independiente, ni tests de robustez frente a ruido, acentos o audio telefónico.
- El repositorio tiene 0 likes y 133 descargas, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/92kdd0/audio-lp-whisper-fine-tunning
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
- Repositorio de PEFT: https://github.com/huggingface/peft
- Documentacion de Whisper en Transformers: https://huggingface.co/docs/transformers/model_doc/whisper
- faster-whisper (implementacion CTranslate2): https://github.com/SYSTRAN/faster-whisper
- whisper.cpp: https://github.com/ggerganov/whisper.cpp
