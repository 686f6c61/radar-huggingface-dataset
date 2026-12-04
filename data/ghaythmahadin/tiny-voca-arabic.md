# GhaythMahadin/tiny-voca-arabic

## Resumen

tiny-voca-arabic es un modelo de síntesis de voz (text-to-speech) para árabe estándar moderno (فصحى, MSA) desarrollado por GhaythMahadin bajo el paraguas del proyecto oddadmix. Se trata de un modelo entrenado desde cero sobre la arquitectura tiny-voca de Muhammed Nazeem (@n4ze3m), con un front-end fonético árabe nuevo construido específicamente para este modelo. Con solo 4.531.723 parámetros (18 MB en PyTorch, 21 MB en ONNX), genera audio mono a 24 kHz a partir de texto y funciona a aproximadamente 200 veces el tiempo real en dos hilos de CPU, sin necesidad de GPU.

El modelo resuelve un problema concreto: la síntesis de voz en árabe estándar de alta calidad en entornos con recursos muy limitados (CPU, dispositivos embebidos, servidores sin acelerador). Incluye el generador de forma de onda completo: el texto entra y el audio sale, sin vocoder neuronal separado, ya que emplea un sintetizador fuente-filtro tras un modelo acústico que predice duraciones, pausas, tono, sonoridad y energía.

Es relevante ahora porque, según la model card, ocupa el primer puesto de 13 modelos en árabe en el Open TTS Leaderboard (versión 1.7.3, a fecha de 2026-11-24) con un WER compuesto de 3,40, por delante de modelos mucho mayores como fishaudio/drama-3 (35.000 millones de parámetros). Su licencia Apache-2.0 y su tamaño reducido lo hacen especialmente atractivo para despliegues en producción de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | tiny-voca (modelo acústico + sintetizador fuente-filtro, sin vocoder neuronal) |
| Parametros totales | 4.531.723 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa texto frase a frase; máximo de 500 fonemas por fragmento según la model card) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX y safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | árabe (árabe estándar moderno, MSA) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (onnxruntime) y safetensors (PyTorch) |

## Arquitectura y entrenamiento

La arquitectura tiny-voca consta de un modelo acústico que predice duraciones, pausas, tono (F0), sonoridad y energía a partir de una secuencia de fonemas, seguido de un sintetizador fuente-filtro que genera la forma de onda directamente. No hay vocoder neuronal separado. El front-end lingüístico incluye cuatro etapas: expansión de números a palabras en MSA, diacritización con CATT (encoder-decoder Apache-2.0), conversión de fonemas mediante un conversor basado en reglas con 49 símbolos (asimilación de letras solares, elisión de hamzat al-wasl con vocales de apoyo, acortamiento de vocales largas ante wasl, shadda como consonante doble, tanween, tāʾ marbūṭa, formas pausales, refuerzo enfático de /a/ junto a ص ض ط ظ ق y tras خ غ ر, lām oscura en الله y acento por peso silábico), y finalmente la red acústica y el sintetizador.

El entrenamiento se realizó desde cero (sin reutilizar pesos de tiny-voca) sobre 45.737 enunciados que suman 89 horas de audio, durante 104.000 pasos en 2,6 horas en una única GPU. El dataset es oddadmix/msa-duplex-assistant-tts. Una innovación destacable es el tratamiento de las terminaciones de caso (iʿrāb): durante el alineamiento de los datos, cada terminación a mitad de frase se conservó o eliminó por clip según lo que el audio soportaba (comparación de verosimilitud CTC), de modo que el modelo aprendió de lo que realmente se pronunció; aproximadamente la mitad se descartaron. El modelo usa una única voz sintética MSA identificada como `a000`.

## Capacidades

- Síntesis de voz en árabe estándar moderno (MSA) a partir de texto, con salida mono a 24 kHz.
- Expansión automática de números a palabras en árabe (por ejemplo, «2,500,000» se lee como palabras MSA).
- Diacritización automática del texto no vocalizado mediante CATT.
- Conversión fonética basada en reglas con fenómenos fonológicos árabes: asimilación de letras solares, elisión de hamzat al-wasl, shadda, tanween, tāʾ marbūṭa, formas pausales y refuerzo enfático.
- Control de velocidad (parámetro `speed`), desplazamiento de tono (`pitch_shift`, con 0,058 ≈ un semitono) y rango de entonación (`pitch_range`).
- Inferencia en CPU: aproximadamente 200 veces el tiempo real en dos hilos de CPU.
- No soporta tool calling, function calling ni razonamiento multi-paso (es un modelo TTS, no un LLM).
- No soporta visión ni audio de entrada; solo texto a audio.
- Capacidad multilingüe limitada al árabe; no se documentan otros idiomas.

## Casos de uso

- Asistentes de voz en árabe para atención al cliente: el modelo convierte respuestas de texto en audio MSA natural, y su reducido tamaño permite ejecutarlo en el mismo servidor CPU que gestiona la lógica conversacional, sin GPU dedicada.
- Lectura de noticias y artículos en árabe: se puede procesar el texto frase a frase (la model card recomienda leer frases de hasta 500 fonemas) y generar audio a 24 kHz para podcasts o servicios de accesibilidad.
- Sistemas de navegación y avisos por voz en dispositivos embebidos: con 21 MB en ONNX y ~200× tiempo real en dos hilos de CPU, cabe en hardware de bajo consumo para anunciar rutas, números y direcciones en MSA.
- Accesibilidad para personas con discapacidad visual: lectura en voz alta de documentos y pantallas en árabe estándar, con expansión correcta de cifras y porcentajes (el modelo maneja casos como «2,500,000» y «35%»).
- Locución automática para contenido educativo: generación de audio para cursos y materiales didácticos en árabe, con control de velocidad y entonación para adaptarse al ritmo del estudiante.
- Pruebas y prototipado de interfaces de voz: al ser Apache-2.0 y ejecutarse en CPU, sirve para validar pipelines de TTS en árabe antes de invertir en modelos mayores o en infraestructura GPU.
- Generación de audiolibros y contenido largo: la lectura frase a frase con pausas controladas permite sintetizar textos extensos de forma secuencial y determinista.

## Benchmarks y rendimiento

La model card reporta evaluaciones con transcripciones de Whisper large-v3 del audio generado frente al texto de entrada (sin diacríticos ni puntuación). Los conjuntos de validación y test provienen de diálogos no vistos en entrenamiento; las frases nuevas no aparecen en ningún split.

| Conjunto | Clips | CER | WER | CER de las grabaciones originales |
|---|---|---|---|---|
| Validación | 25 | 0,5 % | 1,2 % | 1,0 % |
| Test | 25 | 1,8 % | 2,4 % | 2,1 % |
| Frases nuevas | 8 | 0,3 % | 1,4 % | — |

La mayoría de los errores restantes corresponden a Whisper escribiendo números hablados como dígitos. Las duraciones generadas quedan dentro del 3 % de las grabaciones y la variación de tono coincide (3,6 semitonos).

En el Open TTS Leaderboard (versión 1.7.3, a fecha de 2026-11-24), el modelo ocupa el primer puesto de 13 modelos en árabe en la tabla de voz fija, con WER y RTFx compuestos sobre los benchmarks MiniMax y ZTTS2-Eval-Mini (clean):

| Puesto | Modelo | WER ↓ | RTFx ↑ | Tamaño (miles de millones) |
|---:|---|---:|---:|---:|
| 1 | oddadmix/tiny-voca-arabic | 3,40 | 6,5 | 0,0266 |
| 2 | Supertone/supertonic-3 | 4,45 | 67,7 | 0,1 |
| 3 | fishaudio/drama-3 | 4,58 | 24,9 | 35,0 |

La model card advierte de que el RTFx se generó en CPU (host H200) y no es directamente comparable con modelos generados en GPU; el tamaño incluye el front-end diacritizador CATT y su sobrecarga por frase se cuenta en el RTFx.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo pesa 18 MB en PyTorch y 21 MB en ONNX, por lo que la inferencia en CPU usa memoria del sistema muy reducida.
- GPU recomendadas: no son necesarias. La model card reporta ~200× tiempo real en dos hilos de CPU; el leaderboard se generó en un host H200 usando su CPU.
- ¿Cabe en GPU de consumo? Sí, con enorme holgura (cualquier GPU con unos pocos cientos de MB libres), aunque el diseño está orientado a CPU.
- Opciones de despliegue: ONNX Runtime con `CPUExecutionProvider` (documentado), y por tanto compatible con cualquier runtime que ejecute ONNX; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (son runtimes de LLM y no aplican a este modelo).
- Latencia y throughput: ~200× tiempo real en dos hilos de CPU según la model card; RTFx de 6,5 en el leaderboard compuesto (incluyendo la sobrecarga del diacritizador CATT por frase).
- Dependencias de despliegue: `onnxruntime`, `numpy`, `soundfile`, `tqdm`; el front-end requiere el diacritizador CATT (incluido en el Space de demostración como `catt_tashkeel/`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | WER (leaderboard árabe) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oddadmix/tiny-voca-arabic | 4,53 M | texto, frases de hasta 500 fonemas | 3,40 | Apache-2.0 | Hugging Face (ONNX + safetensors) |
| Supertone/supertonic-3 | 100 M | texto | 4,45 | no disponible | Hugging Face |
| fishaudio/drama-3 | 35.000 M | texto | 4,58 | no disponible | Hugging Face |

El modelo destaca por combinar el mejor WER del leaderboard árabe con un tamaño tres órdenes de magnitud menor que drama-3 y más de veinte veces menor que supertonic-3, a costa de un RTFx inferior (6,5 frente a 67,7 y 24,9), aunque medido en CPU y no directamente comparable. No se dispone de datos de benchmarks de otros modelos TTS árabes en la información proporcionada.

## Limitaciones y advertencias

- Una sola voz sintética (`a000`): no hay variedad de hablantes ni clonación de voz.
- Solo árabe estándar moderno (MSA); no cubre dialectos árabes ni otros idiomas.
- El texto debe procesarse frase a frase (máximo de 500 fonemas por fragmento según la model card); no gestiona párrafos largos de una sola pasada.
- Depende del diacritizador CATT para texto no vocalizado, lo que añade latencia por frase y puede introducir errores de vocalización que afecten a la pronunciación.
- Riesgo de errores en la lectura de números y símbolos no cubiertos por las reglas de expansión.
- El WER reportado se mide con Whisper large-v3, que confunde números hablados con dígitos; el WER real percibido puede diferir.
- El RTFx del leaderboard se midió en CPU y no es comparable con modelos evaluados en GPU.
- Licencia Apache-2.0: permite uso comercial y modificación, pero se debe conservar el aviso de licencia y atribuir el trabajo original de tiny-voca (n4ze3m) y el front-end CATT (abjadai).
- Modelo con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validación externa aún muy limitados.
- No se documentan sesgos específicos más allá de los propios de los datos de entrenamiento (89 horas de un único dataset y una única voz).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GhaythMahadin/tiny-voca-arabic
- Dataset de entrenamiento: https://huggingface.co/datasets/oddadmix/msa-duplex-assistant-tts
- Demo (Space): https://huggingface.co/spaces/oddadmix/tiny-voca-arabic
- Modelo base tiny-voca: https://huggingface.co/n4ze3m/tiny-voca
- Repositorio tiny-voca: https://github.com/n4ze3m/tiny-voca
- Diacritizador CATT: https://github.com/abjadai/catt
- Open TTS Leaderboard: https://huggingface.co/spaces/hf-audio/open_tts_leaderboard
- Resultados en árabe (versión 1.7.3): https://huggingface.co/spaces/hf-audio/open_tts_leaderboard?version=1.7.3&languages=ar
