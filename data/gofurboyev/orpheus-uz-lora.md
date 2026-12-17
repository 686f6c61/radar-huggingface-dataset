# gofurboyev/orpheus-uz-lora

## Resumen

Orpheus 3B Uzbek + English LoRA es un conjunto de adaptadores LoRA (PEFT) desarrollado por el usuario gofurboyev que añade soporte de uzbeko (escritura latina) a Orpheus 3B, un modelo de texto a voz basado en Llama 3.2 que genera códigos de audio SNAC como tokens y los decodifica a voz de 24 kHz. El adaptador se entrenó mediante SFT con Unsloth y TRL sobre unos 5.000 clips de voz (aproximadamente 85 % uzbeko y 15 % inglés) procedentes del dataset `gofurboyev/uzbek-tts`, con el objetivo de enseñar uzbeko sin degradar el inglés del modelo base.

El modelo parte de `unsloth/orpheus-3b-0.1-ft-unsloth-bnb-4bit`, una copia cuantizada a 4 bits de `canopylabs/orpheus-3b-0.1-ft`. Es relevante porque el uzbeko es un idioma con escasa cobertura en sistemas TTS de código abierto, y este adaptador ofrece una vía de bajo coste (entrenado en la capa gratuita de GPU de Kaggle) para obtener síntesis de voz en uzbeko con voces predefinidas mediante nombres de hablante (`uz_f1:` para uzbeko y `en_aria:` para inglés).

El repositorio ocupa 0,8 GB y contiene únicamente los pesos del adaptador en formato safetensors; para la inferencia se necesita el modelo base cuantizado a 4 bits, el decodificador SNAC de 24 kHz y una GPU NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre un modelo de lenguaje Llama 3.2 de 3B configurado como TTS basado en tokens de audio SNAC |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (valor usado en el ejemplo de inferencia con `max_seq_length=2048`) |
| Tipos de cuantizacion | Base en 4 bits (bnb-4bit); adaptador en safetensors; existe versión fusionada en 16 bits (`gofurboyev/orpheus-uz-lora-merged`) |
| Idiomas soportados | Uzbeko (escritura latina) e inglés |
| Licencia | Apache-2.0 (el autor marca "TODO: confirm" y advierte de que debe coincidir con la del modelo base Orpheus, basado en Llama 3.2) |
| Formato de pesos | Safetensors (adaptador PEFT); el modelo base en formato de Hugging Face |

## Arquitectura y entrenamiento

El modelo base Orpheus 3B es un transformer tipo Llama 3.2 de 3.000 millones de parámetros que trata el audio como una secuencia de tokens: genera códigos de audio SNAC intercalados (7 tokens por trama repartidos en 3 capas del códec) y un decodificador SNAC externo (`hubertsiuzdak/snac_24khz`) los convierte en voz a 24 kHz. El adaptador LoRA se entrenó con SFT usando Unsloth y TRL sobre aproximadamente 5.000 clips de 10 a 17 segundos, con texto de prosa de Wikipedia en uzbeko (85 %) e inglés (15 %). El audio de entrenamiento es sintético: el uzbeko se generó con el TTS uzbeko gapiring (voz `f1`) y el inglés con la voz `en-US-AriaNeural` de Microsoft Edge mediante edge-tts.

La innovación práctica es el uso de nombres de hablante como prefijo (`uz_f1: <texto>` o `en_aria: <texto>`) para seleccionar el idioma y la voz dentro de un mismo modelo, junto con un entrenamiento de bajo coste (capa gratuita de Kaggle) que demuestra la viabilidad de adaptar un TTS multilingüe a un idioma de bajos recursos. No se documentan técnicas como decodificación especulativa ni atención lineal.

## Capacidades

- Síntesis de voz (texto a voz) en uzbeko con escritura latina mediante el hablante `uz_f1` (voz femenina).
- Síntesis de voz en inglés mediante el hablante `en_aria` (voz femenina).
- Generación de audio a 24 kHz a través del decodificador SNAC.
- Control de la generación mediante parámetros de muestreo (temperatura recomendada en torno a 0,6, top_p 0,95, repetition_penalty 1,1).
- Soporte de texto de prosa en frases completas de 160 a 280 caracteres, con números y símbolos escritos en palabras.
- Punto de partida para ajuste fino adicional en uzbeko (por ejemplo, con grabaciones de un hablante real).
- No dispone de tool calling, capacidades de agente, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Asistentes de voz en uzbeko: el modelo convierte respuestas de texto en voz para interfaces conversacionales en uzbeko, usando el prefijo `uz_f1:` y frases de 160 a 280 caracteres para mantenerse dentro del dominio de entrenamiento.
- Funciones de lectura en voz alta: integración en aplicaciones web o móviles para leer artículos o contenidos en prosa uzbeka o inglesa, dividiendo textos largos en frases para evitar derivas.
- Herramientas de accesibilidad: generación de audio para personas con discapacidad visual a partir de contenido textual en uzbeko, aprovechando la ventana de contexto de 2048 tokens del modelo base.
- Prototipado de productos TTS multilingües: evaluación rápida de la calidad de voz en uzbeko antes de invertir en grabaciones humanas o en un ajuste fino más amplio.
- Generación de narraciones para contenidos educativos o divulgativos en uzbeko: el dominio de entrenamiento (prosa de Wikipedia) encaja con textos expositivos, aunque requiere convertir cifras y abreviaturas a palabras.
- Base para ajuste fino posterior: como adaptador LoRA sobre Orpheus 3B, permite continuar el entrenamiento con grabaciones de un hablante real o con un dominio específico (por ejemplo, noticias o documentación técnica) partiendo de un modelo que ya conoce el uzbeko.
- Localización de contenido en inglés: generación de audio en inglés con la voz `en_aria` para prototipos que necesiten ambas lenguas con un único pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el ejemplo oficial carga el modelo base en 4 bits (`load_in_4bit=True`) con `max_seq_length=2048` y el decodificador SNAC en la misma GPU; no se indica una cifra exacta de VRAM, pero un modelo de 3B en 4 bits suele requerir del orden de 3 a 5 GB, más el decodificador SNAC y las cachés de generación.
- GPU recomendadas: se indica que se necesita una GPU NVIDIA; el autor entrenó en la capa gratuita de Kaggle, lo que sugiere que una GPU de gama media con al menos 16 GB (por ejemplo, T4 o RTX 4090) es suficiente para inferencia.
- Compatibilidad con GPU de consumo: previsiblemente sí en tarjetas con 8 GB o más al usar el base en 4 bits, aunque no se documenta de forma explícita.
- Opciones de despliegue: el código de ejemplo usa Unsloth (`FastLanguageModel.from_pretrained`), `snac`, `soundfile` y PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Orpheus 3B Uzbek + English LoRA (este) | LoRA sobre base de 3B | 2048 tokens | Uzbeko (latino), inglés | Apache-2.0 (pendiente de confirmar) | Hugging Face, adaptador PEFT |
| canopylabs/orpheus-3b-0.1-ft | 3B | No disponible | Inglés (principalmente) | No disponible en la información | Hugging Face |
| unsloth/orpheus-3b-0.1-ft-unsloth-bnb-4bit | 3B en 4 bits | No disponible | Inglés (principalmente) | No disponible en la información | Hugging Face |
| gofurboyev/orpheus-uz-lora-merged | 3B fusionado en 16 bits | 2048 tokens | Uzbeko (latino), inglés | Apache-2.0 (pendiente de confirmar) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Audio de entrenamiento sintético: no se grabó ninguna voz humana; el uzbeko proviene del TTS gapiring (voz `f1`) y el inglés de `en-US-AriaNeural` de Microsoft Edge, por lo que el modelo hereda sus errores de pronunciación y acentuación y no puede sonar mejor que esas voces.
- Licencia de las voces: los términos de gapiring y de las voces de Edge pueden limitar el uso o la distribución de un modelo entrenado con su salida; el autor marca "TODO" para revisarlos antes de publicar o usar comercialmente.
- Licencia del adaptador: figura como Apache-2.0, pero el propio autor indica "TODO: confirm" y que debe coincidir con la del modelo base Orpheus (basado en Llama 3.2), lo que introduce incertidumbre legal.
- Dominio textual estrecho: todo el texto de entrenamiento es prosa de Wikipedia; el habla conversacional, informal o dialectal puede sonar plana o leerse mal.
- Solo dos voces, ambas femeninas: pedir cualquier otro nombre de hablante produce resultados impredecibles.
- Duración de los clips: los clips de entrenamiento duran entre 10 y 17 segundos; textos mucho más largos pueden derivar, repetirse o cortarse antes de tiempo, por lo que conviene dividirlos en frases.
- Audio alucinado: como otros TTS basados en tokens, puede omitir o repetir palabras o generar ruido, especialmente con temperaturas de muestreo altas.
- Texto fuera de dominio: no se entrenó con cifras, abreviaturas, URL ni símbolos (se filtraron del texto de entrenamiento), y no vio uzbeko en cirílico ni otros idiomas distintos del uzbeko y el inglés.
- Uso indebido: cualquier modelo TTS puede emplearse para crear audio engañoso; se recomienda etiquetar la voz generada como sintética.
- Usos fuera de alcance: imitar la voz de una persona real, uzbeko en cirílico, idiomas no soportados y aplicaciones donde un error de pronunciación cause daño (médicas, legales o de emergencia) sin revisión humana.
- Recomendaciones del autor: escuchar la salida antes de usarla en contextos importantes, escribir números, fechas y abreviaturas como palabras, limitar cada petición a una o pocas frases y mantener la temperatura de muestreo en torno a 0,6.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/gofurboyev/orpheus-uz-lora
- Modelo fusionado en 16 bits: https://huggingface.co/gofurboyev/orpheus-uz-lora-merged
- Dataset de entrenamiento: https://huggingface.co/datasets/gofurboyev/uzbek-tts
- Modelo base cuantizado: https://huggingface.co/unsloth/orpheus-3b-0.1-ft-unsloth-bnb-4bit
- Modelo base original: https://huggingface.co/canopylabs/orpheus-3b-0.1-ft
- Decodificador SNAC: https://huggingface.co/hubertsiuzdak/snac_24khz
- Artículo PEFT (arXiv:1910.09700): https://arxiv.org/abs/1910.09700
- Artículo Orpheus TTS (arXiv:2410.14411): https://arxiv.org/abs/2410.14411
