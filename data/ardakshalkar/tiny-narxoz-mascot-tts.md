# ardakshalkar/tiny-narxoz-mascot-tts

## Resumen

Tiny Narxoz Mascot TTS es un modelo de sintesis de voz (text-to-speech) trilingue en kazajo, ruso e ingles, desarrollado por el usuario ardakshalkar y disenado como voz de mascota ("mascot_teen_male") para la Universidad Narxoz de Almaty. Con 37,99 millones de parametros totales, esta concebido para despliegue en web, kioscos, CPU y dispositivos edge: el paquete ONNX de solo CPU ocupa 149,3 MB y funciona entre 2,3 y 3,1 veces mas rapido que el tiempo real sin depender de PyTorch.

El modelo resuelve el problema de disponer de una voz trilingue extremadamente ligera para un dominio linguistico poco cubierto (kazajo) junto con ruso e ingles, usando una arquitectura de generacion basada en flow matching (OT-CFM) con prediccion de duracion por monotonic alignment search (MAS) y encoder tipo Conformer, acoplada a un vocoder Vocos de 24 kHz. Los pesos acusticos en FP16 ocupan 46,8 MB (93,6 MB en FP32), lo que permite ejecucion en CPU convencional con latencias sub-segundo por locucion.

Es relevante por su receta de destilacion de conocimiento sobre 1.765 clips filtrados con faster-whisper-large-v3-turbo y por ofrecer pesos limpios sin pickle ni estado de optimizador, con licencia Apache-2.0, algo poco habitual en modelos TTS de dominio especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Acustico OT-CFM + MAS + Conformer + vocoder Vocos 24 kHz |
| Parametros totales | 37,99 M (24,46 M acusticos + 13,53 M Vocos); 24.457.289 pesos completos segun metadatos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32 y FP16; exportacion ONNX (sin cuantizacion int8 documentada) |
| Idiomas soportados | Kazajo (kk), ruso (ru), ingles (en) |
| Licencia | Apache-2.0 (vocoder derivado de charactr/vocos-mel-24khz, MIT) |
| Formato de pesos | safetensors (FP32 y FP16), ONNX Runtime |
| Frecuencia de muestreo de salida | 24 kHz |
| Vocabulario | 110 tokens compartidos: 0..53 cirilico kk/ru, 54..109 fonemas IPA Misaki (ingles) |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El componente acustico emplea flow matching con transporte optimo (OT-CFM) junto a prediccion de duracion por MAS y un encoder Conformer, con una cabeza vocoder Vocos de 24 kHz de 13,53 M de parametros. El vocabulario de texto es compartido y de 110 tokens: indices 0..53 para cirilico kazajo y ruso, inicializados en caliente desde ardakshalkar/tiny-kazakh-flow-tts, e indices 54..109 para fonemas IPA del ingles americano generados con Misaki y espeakng-loader.

El entrenamiento consistio en destilacion de conocimiento: se generaron 1.800 frases diversas (600 en kk, 600 en ru, 600 en en) con una voz profesora masculina adolescente nativa de kazajo (CER medio 0,062, 5/5 en kk) y la voz "mascot_teen_male" para ru/en, usando k2-fsa/OmniVoice en paralelo sobre 2 x RTX 5080. Se filtraron estrictamente con faster-whisper-large-v3-turbo, conservando 1.765 clips (98,1 %, 1,48 horas): kk 595 con CER 0,051, ru 594 con CER 0,005 y en 576 con CER 0,008. Se inicializaron en caliente 218 tensores coincidentes y text_emb[:54] del modelo tiny-kazakh-flow-tts y se entrenaron 180 epocas en BF16 con EMA, con mejor checkpoint en la epoca 100 (val_cfm = 0,24234).

## Capacidades

- Sintesis de voz trilingue (kazajo, ruso e ingles) con una voz de personaje juvenil ("mascot_teen_male").
- Generacion de audio a 24 kHz con normalizacion de texto especifica por idioma (text_norm.py y text_norm_tri.py).
- Ejecucion en inferencia por lotes o frase a frase, con generacion en 8 pasos por metodo midpoint y CFG=1,5.
- Despliegue sin PyTorch mediante ONNX Runtime (para kk y ru; en ingles el G2P Misaki arrastra PyTorch de forma transitiva).
- Soporta entrada con texto cirilico y con frases en ingles convertidas a IPA.
- No dispone de tool calling, razonamiento multi-paso, vision ni audio de entrada; es exclusivamente TTS.

## Casos de uso

- Asistente de kiosco en el campus de la Universidad Narxoz: el modelo puede leer en kazajo, ruso o ingles mensajes de bienvenida e indicaciones con una voz de mascota coherente, con latencia de ~1 s en CPU, ideal para hardware embebido sin GPU.
- Sitio web institucional con lectura de avisos: integracion en el navegador o en backend via ONNX Runtime para convertir notificaciones dinamicas en audio, aprovechando los 149,3 MB del paquete ONNX.
- Demos interactivas en CPU para formacion y accesibilidad: ejecucion de 2,3 a 3,1 veces mas rapido que el tiempo real en CPU convencional permite narrar textos largos en entornos sin acelerador.
- Prototipado rapido de personajes digitales y avatares en kazajo: al estar destilado sobre una voz "mascot_teen_male", sirve como base para animaciones y contenido en redes sociales sin coste de licencia restrictiva.
- Educacion linguistica y aprendizaje de pronunciacion: la salida de voz en kk/ru/en permite construir ejercicios de escucha y practica de pronunciacion con un modelo pequeno y autoalojado.
- Integracion en pipelines ligeros de atencion al cliente: la API Python (infer.py) y el paquete ONNX permiten encadenar la sintesis dentro de flujos existentes para respuestas habladas, siempre que se valide antes la calidad en ingles.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Velocidad GPU (8 pasos midpoint, CFG=1,5) | 96,9 ms/locucion (RTF 0,0302; 33,1x tiempo real) |
| Velocidad PyTorch CPU | 765,0 ms/locucion (RTF 0,1834; 5,5x tiempo real) |
| Velocidad ONNX Runtime CPU puro (sin PyTorch) | 937-1038 ms (RTF 0,33-0,44; 2,3-3,1x tiempo real) |
| Deriva numerica ONNX vs PyTorch | enc: 2,38e-6; dec: 5,25e-6; voc: 4,20e-5 |

| Idioma | Coincidencia de idioma Whisper | CER medio | WER medio | Similitud de hablante ECAPA |
|---|---:|---:|---:|---:|
| Kazajo (kk) | 5/5 | 10,31 % | 47,18 % | 0,7789 |
| Ruso (ru) | 5/5 | 10,95 % | 28,48 % | 0,8383 |
| Ingles (en) | 4/5 | 23,09 % (0,0 % en 2/5) | 27,45 % | 0,7763 |

Los datos corresponden a 15 frases no vistas (5 por idioma). En en#3, Whisper etiqueto una frase corta como ruso (p=0,39); en en#0 el CER fue 3,8 % y en en#2 y en#4 fue 0,0 %.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de pesos, el acustico FP16 ocupa 46,8 MB y el paquete ONNX 149,3 MB, por lo que el uso de memoria es muy bajo.
- GPU recomendadas: no hay una lista oficial; el autor reporta entrenamiento en 2 x RTX 5080 y velocidades GPU de 96,9 ms/locucion, compatibles con cualquier GPU con al menos un par de GB de VRAM.
- Cabe en GPU de consumo y en CPU: si, el paquete ONNX funcionando en CPU pura es la via de despliegue principal, y la inferencia PyTorch en CPU tambien esta soportada.
- Opciones de despliegue: PyTorch directo (infer.py) y ONNX Runtime (opcion --onnx). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 96,9 ms por locucion en GPU (33,1x tiempo real), 765,0 ms en PyTorch CPU (5,5x) y 937-1038 ms en ONNX CPU (2,3-3,1x).

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Despliegue | Enlaces |
|---|---|---|---|---|---|
| tiny-narxoz-mascot-tts | 37,99 M | kk, ru, en | Apache-2.0 | PyTorch, ONNX Runtime (CPU) | Hugging Face |
| ardakshalkar/tiny-kazakh-flow-tts | no disponible | kk (origen de pesos calientes) | no disponible | no disponible | Hugging Face |
| charactr/vocos-mel-24khz | 13,53 M (vocoder) | no aplica (vocoder) | MIT | PyTorch / ONNX | Hugging Face |
| k2-fsa/OmniVoice | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de benchmarks publicos de modelos TTS trilingues equivalentes en la informacion proporcionada para realizar una comparacion numerica directa.

## Limitaciones y advertencias

- Dataset de entrenamiento pequeno: 1.765 clips (1,48 horas) generados por destilacion de voces profesor, por lo que la cobertura fonetica y prosodica es limitada.
- Calidad desigual en ingles: CER medio del 23,09 % y una frase de 5 etiquetada como ruso por Whisper; los valores de CER son 0,0 % en dos de cinco frases, lo que indica alta variabilidad.
- WER elevado en kazajo (47,18 %), aunque el CER es 10,31 %; conviene revisar la inteligibilidad en frases largas o nombres propios.
- Riesgo de artefactos y alucinacion acustica en textos fuera del dominio de entrenamiento (sobre todo numeros, siglas y nombres propios).
- En ONNX Runtime puro, el ingles arrastra PyTorch de forma transitiva a traves de misaki.en, por lo que la ejecucion sin PyTorch solo es limpia en kk y ru.
- La licencia Apache-2.0 permite uso comercial, pero el vocoder derivado de charactr/vocos-mel-24khz es MIT y debe respetarse su atribucion.
- No se documentan restricciones eticas ni de uso documentadas aparte de la licencia; al ser una voz clonada de un personaje, se recomienda limitar su uso a la mascota institucional.
- La coincidencia de hablante ECAPA ronda 0,78-0,84, lo que indica fidelidad moderada respecto a la voz original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ardakshalkar/tiny-narxoz-mascot-tts
- Modelo base de inicializacion: https://huggingface.co/ardakshalkar/tiny-kazakh-flow-tts
- Vocoder original (MIT): https://huggingface.co/charactr/vocos-mel-24khz
- Voz profesora para destilacion: https://huggingface.co/k2-fsa/OmniVoice
