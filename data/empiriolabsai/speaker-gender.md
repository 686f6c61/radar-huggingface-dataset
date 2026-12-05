# empiriolabsai/speaker-gender

## Resumen

Speaker Gender es un clasificador de audio especializado en reconocer el genero percibido de la voz de un hablante, etiquetando cada clip como `female` o `male` con una probabilidad asociada. Lo desarrolla EmpirioLabs y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. El modelo parte de `facebook/wav2vec2-xls-r-300m` mediante fine-tuning y cuenta con 315.701.659 parametros reales (316 millones declarados en la model card).

El modelo resuelve una tarea concreta dentro del pipeline estandar `audio-classification` de transformers, sin necesidad de codigo personalizado: recibe audio a 16 kHz y devuelve dos etiquetas con sus puntuaciones. Su principal argumento es la cobertura multilingue, con 43 idiomas evaluados (desde ingles, espanol o chino hasta euskera, kinyarwanda o uigur), y la disponibilidad de pesos ONNX en precision completa e int8 para ejecucion en navegador y dispositivos edge mediante transformers.js y ONNX Runtime.

Es relevante ahora porque ofrece una alternativa mas precisa que los clasificadores de genero mas descargados del ecosistema abierto (alefiury y prithivMLmods) en todos los conjuntos de prueba publicados por el autor, y porque combina esa precision con un despliegue sencillo tanto en servidor como en cliente. El modelo se publico el 20 de noviembre de 2026 y se actualizo el 24 de noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 (transformer convolucional + encoder de atencion), fine-tuning de facebook/wav2vec2-xls-r-300m |
| Parametros totales | 315.701.659 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (clips de 2 a 15 segundos de un solo hablante funcionan mejor) |
| Tipos de cuantizacion | ONNX int8 (modelo quantized de 356 MB) y ONNX en precision completa; safetensors en precision completa |
| Idiomas soportados | 43 idiomas: ar, ba, bn, ca, ckb, cs, cy, de, en, eo, es, et, eu, fa, fr, fy, gl, hi, hu, it, ja, ka, kab, ko, lg, lv, mhr, nl, pl, pt, ru, rw, sw, ta, th, tr, ug, uk, ur, uz, vi, yue, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (precision completa e int8) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `facebook/wav2vec2-xls-r-300m`, un transformer de Wav2Vec2 preentrenado de forma multilingue sobre habla sin etiquetar. Sobre esa base se anade una cabeza de clasificacion para la tarea `audio-classification` con dos etiquetas (`female` y `male`). La entrada es audio mono a 16 kHz, que puede pasarse como ruta de fichero (decodificada con ffmpeg) o como array float de muestras a 16 kHz en el formato `{"raw": array, "sampling_rate": 16000}`.

La model card no detalla el numero de tokens de audio usados en el fine-tuning, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion no esta disponible. Lo que si se documenta es la evaluacion: el autor midio balanced accuracy (media del recall de `female` y `male`) sobre hablantes no vistos durante el entrenamiento, en dos conjuntos de prueba (habla leida en 40 idiomas y el test de FLEURS en 12 idiomas), y comparo contra dos clasificadores abiertos de referencia. Tambien se verifico que el fichero ONNX int8 puntua dentro de 0,001 del modelo en precision completa, lo que indica que la cuantizacion apenas degrada la precision.

## Capacidades

- Clasificacion binaria de genero percibido de la voz: devuelve las etiquetas `female` y `male` con su probabilidad.
- Procesamiento de audio a 16 kHz en el pipeline estandar `audio-classification` de transformers, sin codigo personalizado.
- Cobertura multilingue amplia: 43 idiomas evaluados, incluidos idiomas de bajos recursos como euskera, kinyarwanda, uigur, mhr o cabileño.
- Ejecucion en navegador y edge: pesos ONNX en precision completa e int8 para transformers.js y ONNX Runtime (`dtype: "q8"` carga el fichero de 356 MB).
- Integracion con Speaker Age (mismo autor y mismo pipeline), que clasifica los mismos clips en siete bandas de edad.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio generativo: es exclusivamente un clasificador de audio.

## Casos de uso

- Analitica agregada de grabaciones de voz: clasificar grandes volumenes de llamadas o entrevistas por genero percibido para estudiar la composicion de los hablantes, con la ventaja de que el modelo esta pensado para uso agregado y no para identificar a personas.
- Equilibrado y filtrado de datasets de habla: etiquetar automaticamente corpus de audio multilingue para construir conjuntos balanceados por genero antes de entrenar modelos de ASR o TTS, aprovechando la cobertura de 43 idiomas.
- Aplicaciones de voz con consentimiento: adaptar la respuesta de un asistente o interfaz de voz segun el genero percibido del usuario, en escenarios donde las personas grabadas han dado su consentimiento.
- Despliegue en navegador sin backend: usar transformers.js con el modelo int8 (356 MB) para clasificar audio directamente en el cliente, sin enviar las grabaciones a un servidor, lo que reduce riesgos de privacidad.
- Preprocesado en pipelines de investigacion linguistica: clasificar clips de FLEURS o corpus multilingues para estudios de variacion por genero, con precision documentada por idioma (de 0,89 a 1,00 en balanced accuracy).
- Moderacion y enrutamiento en plataformas de audio: derivar clips a colas de revision o a modelos especializados segun el genero percibido, como paso previo a tareas de diarizacion o analisis de contenido.
- Enriquecimiento de metadatos en archivos de medios: etiquetar automaticamente bibliotecas de audio con el genero percibido del hablante para mejorar la busqueda y el filtrado.

## Benchmarks y rendimiento

Datos publicados por EmpirioLabs, medidos el 20 de noviembre de 2026 sobre hablantes no vistos. Metrica: balanced accuracy (media del recall de `female` y `male`); mayor es mejor. Todos los modelos respondieron a los mismos clips.

| Conjunto de prueba | Speaker Gender | alefiury xlsr-53 gender | prithivMLmods Common-Voice gender |
|---|---:|---:|---:|
| Habla leida, 40 idiomas (54.660 clips, 7.724 hablantes) | **0,973** | 0,957 | 0,962 |
| Test de FLEURS, 12 idiomas (8.035 clips) | **0,971** | 0,876 | 0,959 |
| Peor de los 27 idiomas con 100+ clips de cada etiqueta | **0,900** | 0,876 | 0,895 |

Balanced accuracy por idioma en habla leida (seleccion representativa; la tabla completa esta en la model card): ar 0,997; ba 1,000; bn 1,000; ca 0,975; ckb 0,891; cs 0,997; cy 0,973; de 0,959; en 0,971; eo 0,989; es 0,990; et 0,993; eu 0,976; fa 0,979; fr 0,954; fy 0,963; gl 0,968; hu 0,975; it 0,982; ja 0,978; ka 0,994; kab 1,000; lg 0,900; lv 0,952; mhr 0,995; nl 0,982; pl 0,992; pt 0,954; ru 0,983; rw 0,935; sw 0,969; ta 0,945; th 0,985; tr 0,981; ug 0,921; uk 0,997; ur 0,986; uz 0,982; yue 0,958; zh 0,950.

En FLEURS, las puntuaciones por idioma van de 0,895 (frances) a 1,000, salvo el japones: los tres modelos etiquetan los 79 clips japoneses marcados como `female` como `male`, lo que la tabla cuenta como error. El fichero ONNX int8 puntua dentro de 0,001 de la precision completa. No se han publicado resultados de benchmarks en la informacion disponible mas alla de los anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia: en precision completa, los 316 millones de parametros ocupan aproximadamente 1,3 GB en FP32 o unos 0,65 GB en FP16, mas el overhead de activaciones; en ONNX int8 el fichero pesa 356 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM puede ejecutar el modelo en FP16; para lotes grandes o despliegue en servidor, A100, H100 o L40S ofrecen mayor throughput.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas (RTX 3060 en adelante, e incluso GPUs integradas o moviles con el fichero int8).
- Opciones de despliegue: transformers (pipeline `audio-classification`), ONNX Runtime, transformers.js en navegador y Node.js, y servidores de inferencia compatibles con el pipeline de transformers (por ejemplo TGI o vLLM, aunque no se documenta soporte explicito en la model card).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del hardware y del backend (ONNX Runtime frente a PyTorch).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Balanced accuracy (FLEURS) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| empiriolabsai/speaker-gender | 315,7 M | audio 16 kHz, clips de 2 a 15 s | 0,971 | apache-2.0 | HF, ONNX, transformers.js |
| alefiury/wav2vec2-large-xlsr-53-gender-recognition-librispeech | no disponible | audio 16 kHz | 0,876 | no disponible | HF |
| prithivMLmods/Common-Voice-Gender-Detection | no disponible | audio 16 kHz | 0,959 | no disponible | HF |

Speaker Gender supera a ambos alternativas en los tres conjuntos de prueba publicados. La comparativa se limita a balanced accuracy porque la model card no aporta el resto de especificaciones de los modelos de referencia; esos datos figuran como "no disponible".

## Limitaciones y advertencias

- Solo dos etiquetas, aprendidas de hablantes que se describieron a si mismos como `female` o `male`. El modelo informa de como suena una voz, no de la identidad de genero de la persona, y fallara en algunas voces.
- Pensado para un unico hablante adulto por clip. Ninos, canto, susurros, hablantes solapados y ruido intenso quedan fuera de lo probado; el audio telefonico no se evaluo.
- La precision varia por idioma, de 0,89 a 1,00 en balanced accuracy; el japones presenta un fallo sistematico en FLEURS (los 79 clips femeninos se clasifican como masculinos).
- Riesgo de alucinacion no aplica en el sentido generativo, pero si hay riesgo de clasificaciones erroneas en voces atipicas, ruidosas o fuera de dominio.
- Uso previsto limitado a analitica agregada, equilibrado de datasets y aplicaciones de voz con consentimiento de las personas grabadas; no debe usarse para identificacion individual ni para inferir la identidad de genero de una persona.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantias sobre el rendimiento fuera de los dominios evaluados.
- No se documentan sesgos especificos por acento, edad o calidad de grabacion mas alla de las variaciones por idioma reportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/empiriolabsai/speaker-gender
- Modelo base: https://huggingface.co/facebook/wav2vec2-xls-r-300m
- Modelo complementario Speaker Age: https://huggingface.co/empiriolabsai/speaker-age
- Demo en navegador (Speech and text classifiers): https://huggingface.co/spaces/empiriolabsai/speech-and-text-classifiers
- Web de EmpirioLabs: https://empiriolabs.ai
- Todos los modelos del autor: https://huggingface.co/empiriolabsai
- Plataforma: https://platform.empiriolabs.ai
- Discord: https://discord.gg/bM52azW4ZD
- Modelo de comparacion alefiury: https://huggingface.co/alefiury/wav2vec2-large-xlsr-53-gender-recognition-librispeech
- Modelo de comparacion prithivMLmods: https://huggingface.co/prithivMLmods/Common-Voice-Gender-Detection
