# abishek-aiml/ada-s2s-770m

## Resumen

ADA-S2S 770M es un sistema de traduccion de voz a voz (speech-to-speech) para el par de idiomas tamil-ingles, desarrollado por el usuario abishek-aiml y publicado en Hugging Face el 29 de diciembre de 2026 bajo licencia CC-BY-4.0. No se trata de un unico modelo monolitico, sino de un pipeline de seis modelos encadenados (reconocimiento de voz, correccion de texto, traduccion en ambos sentidos y sintesis de voz) empaquetado en formato CTranslate2 y distribuido como biblioteca Python (`ada-speech`).

El objetivo principal es la interpretacion bidireccional en tiempo real sobre CPU, sin GPU ni conexion a internet: el usuario habla en tamil y escucha ingles, o al reves, con una latencia de unos 3 segundos por frase. El autor reporta puntuaciones chrF++ superiores a SeamlessM4T v2 large (2.3B) en ambas direcciones sobre el conjunto de test FLEURS, con un tamano total de 770M parametros frente a los 2300M del modelo de Meta.

Su relevancia reside en que demuestra que la traduccion de voz offline de idiomas de bajos recursos como el tamil puede funcionar en hardware consumer, lo que la hace interesante para aplicaciones de privacidad (la voz no sale del dispositivo) y para entornos con conectividad limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pipeline de seis modelos (ASR, correccion de texto, dos traductores y dos sintetizadores TTS); la arquitectura interna de cada componente no esta detallada en la informacion disponible |
| Parametros totales | 770M (suma del conjunto: 244M + 93M + 200M + 200M + 28M + 4,5M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en detalle; el formato publicado es CTranslate2 |
| Idiomas soportados | tamil (ta) y ingles (en), con traduccion bidireccional |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (biblioteca `ctranslate2`) |

## Arquitectura y entrenamiento

El sistema se compone de seis modelos especializados que se ejecutan secuencialmente en el pipeline de interpretacion:

| Componente | Modelo | Parametros |
|---|---|---|
| Voz a texto | ada-stt-tamil-244m | 244M |
| Correccion de texto (ingles hablado) | ada-text-fixer | 93M |
| Traduccion tamil a ingles | ada-translate-ta-en-200m | 200M |
| Traduccion ingles a tamil | ada-translate-en-ta-200m | 200M |
| Voz tamil | ada-tts-tamil-english-28m | 28M |
| Voz inglesa | ada-tts-english-4.5m | 4,5M |

No se dispone en la informacion proporcionada del detalle de la arquitectura interna de cada componente (tipo de transformer, encoder/decoder, numero de capas, atencion, etc.), ni del numero de tokens de entrenamiento, ni de si hubo fases de alineamiento preferente (RLHF/DPO). Tampoco se indica el数据集 de entrenamiento ni la composicion del mismo.

Una innovacion concreta mencionada en la model card es una correccion de velocidad aplicada posteriormente, que segun el autor no cambio las puntuaciones de practica, y el enfoque global de ejecutar todo el pipeline en CPU con CTranslate2 para inferencia offline.

## Capacidades

- Traduccion de voz a voz bidireccional: tamil a ingles y ingles a tamil.
- Entrada en tiempo real por microfono o desde archivo de audio (WAV).
- Salida en audio sintetizado en el idioma destino.
- Generacion de la transcripcion de la traduccion (campo `text` por frase en la API Python).
- Procesamiento por frases: la API Python permite iterar (`interpret`) oracion a oracion, mostrando lo escuchado y la traduccion.
- Modo manos libres con auriculares (`--headphones`): el sistema sigue escuchando mientras habla.
- Ejecucion completamente offline en CPU sin GPU.
- Interfaz web de demostracion en navegador (Hugging Face Spaces) sin instalacion.
- Correccion de texto especifica para ingles hablado (componente `ada-text-fixer`).

No se documentan capacidades de vision, razonamiento general, generacion de codigo, matematicas ni tool calling; se trata de un sistema especializado en traduccion de voz.

## Casos de uso

- Interpretacion en atencion al publico: un funcionario habla en tamil y un ciudadano en ingles (o viceversa) frente a un portatil con el microfono, con una latencia de unos 3 segundos por frase. Encaja porque el modelo esta disenado exactamente para ese flujo bidireccional y no requiere conexion.
- Atencion sanitaria en entornos con conectividad limitada: traduccion en directo entre paciente y personal medico en zonas sin red, manteniendo la privacidad al no enviar audio fuera del dispositivo.
- Subtitulado y transcripcion con voz para idiomas de bajos recursos: la API Python devuelve por cada frase lo escuchado y la traduccion, lo que permite generar transcripciones bilingues de grabaciones existentes.
- Traduccion de archivos de audio historicos o de archivo: procesar grabaciones WAV (`ada-s2s talk.wav --to en -o talk-en.wav`) para obtener versiones en ingles o tamil de material existente.
- Integracion en aplicaciones de viaje o kioscos: un portatil o mini-PC sin GPU puede ejecutar el pipeline para guiar a viajeros tamil parlantes, usando el modo por microfono con frases cortas.
- Investigacion en ASR y MT de bajos recursos: el pipeline separa las seis etapas, de modo que los investigadores pueden evaluar o sustituir componentes individuales (por ejemplo, el traductor o el TTS) sin reentrenar el conjunto.
- Formacion y aprendizaje de idiomas: con el modo de auriculares, un usuario puede practicar conversacion y escuchar la traduccion de inmediato, un caso de uso respaldado por la propia interfaz web de demostracion.

## Benchmarks y rendimiento

Puntuacion de traduccion chrF++ sobre el conjunto de test publico FLEURS (mayor es mejor). Los datos proceden del autor; la puntuacion mide el texto traducido.

| Direccion | Grabaciones | ADA-S2S 770M | SeamlessM4T v2 large (2.3B) |
|---|---|---|---|
| Tamil a ingles | 336 | 50,7 | 48,1 |
| Ingles a tamil | 350 | 52,4 | 50,9 |

El autor indica que ambas ventajas son estadisticamente claras (intervalos de confianza al 95% de +1,4 a +3,7 y de +0,6 a +2,6) y que la puntuacion se midio antes de una correccion de velocidad que dejo las puntuaciones de practica sin cambios.

No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo esta disenado para ejecucion en CPU; con 770M parametros totales y el formato CTranslate2, no se indica un requisito de VRAM. En GPU se podria ejecutar con aproximadamente 1,6 GB en FP16 (estimacion derivada del tamano, no confirmada en la informacion disponible).
- GPU recomendadas: no se especifican; la model card enfatiza ejecucion en portatil con CPU ("normal laptop, offline, with no GPU").
- Consumer GPU: el despliegue objetivo es CPU, por lo que cabe sin problema en cualquier portatil; no se detallan requisitos de GPU.
- Opciones de despliegue: CTranslate2 (formato publicado) y el paquete Python `ada-speech[s2s]` con el comando `ada-s2s`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para este pipeline de audio.
- Latencia y throughput: aproximadamente 3 segundos entre el final de una frase y la respuesta reproducible, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Puntuacion chrF++ (ta->en / en->ta) | Despliegue |
|---|---|---|---|---|---|
| ADA-S2S 770M | 770M | tamil, ingles | CC-BY-4.0 | 50,7 / 52,4 | CPU, offline, CTranslate2 |
| SeamlessM4T v2 large | 2,3B | multilingue | no disponible en la informacion | 48,1 / 50,9 | GPU recomendada |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada por el autor es frente a SeamlessM4T v2 large, con ventaja de ADA-S2S en ambas direcciones a un tercio del tamano.

## Limitaciones y advertencias

- Cobertura de idiomas limitada: solo tamil e ingles; no hay traduccion a otros idiomas ni mezcla de idiomas.
- Riesgo de alucinacion y errores en la traduccion: los resultados de chrF++ (~50) indican que una parte sustancial del texto traducido difiere del de referencia; no es apto para usos legales, medicos o contractuales sin revision humana.
- Sin informacion sobre sesgos: la model card no documenta sesgos conocidos ni evaluaciones de robustez frente a dialectos o acentos del tamil.
- Latencia de unos 3 segundos por frase: puede no ser suficiente para conversacion con solapamiento de turnos; el modo `--headphones` esta pensado para mitigar esto.
- Correccion de texto solo para ingles hablado: el componente `ada-text-fixer` es especifico y no hay garantia equivalente para el tamil.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; hay que citar al autor. No es una licencia de modelo abierto tipo MIT ni tiene terminos de uso adicionales conocidos, pero conviene verificar la atribucion en productos derivados.
- Formato CTranslate2: no se distribuyen pesos safetensors ni GGUF, lo que limita la integracion con ecosistemas como Hugging Face Transformers o llama.cpp.
- Poca adopcion: 98 descargas y 1 like en el momento de la consulta, lo que implica poca validacion comunitaria independiente.
- La puntuacion reportada mide el texto traducido, no la calidad percibida del audio sintetizado.

## Enlaces

- Hugging Face: https://huggingface.co/abishek-aiml/ada-s2s-770m
- Demo en navegador: https://huggingface.co/spaces/abishek-aiml/ada-playground
- Paquete PyPI: https://pypi.org/project/ada-speech/
- Perfil del autor en Hugging Face: https://huggingface.co/abishek-aiml
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Componentes:
  - https://huggingface.co/abishek-aiml/ada-stt-tamil-244m
  - https://huggingface.co/abishek-aiml/ada-text-fixer
  - https://huggingface.co/abishek-aiml/ada-translate-ta-en-200m
  - https://huggingface.co/abishek-aiml/ada-translate-en-ta-200m
  - https://huggingface.co/abishek-aiml/ada-tts-tamil-english-28m
  - https://huggingface.co/abishek-aiml/ada-tts-english-4.5m
