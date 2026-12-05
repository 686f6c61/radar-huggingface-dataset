# adab-tech/murya-piper-hausa-tts

## Resumen

Murya es un sistema de síntesis de voz (text-to-speech) para hausa, una lengua chádica hablada por más de 80 millones de personas principalmente en Nigeria y Níger. Lo desarrolla Adamu Danjuma Abubakar bajo el paraguas de adab-tech, y se distribuye como un checkpoint Piper/VITS multi-hablante exportado a ONNX para inferencia exclusivamente en CPU. El modelo cubre ocho voces (cuatro masculinas y cuatro femeninas) y se presenta como la primera alternativa pública de TTS para hausa, una lengua que hasta la publicación del corpus WAXAL carecía de sistemas de síntesis de voz accesibles.

La propuesta técnica es deliberadamente austera: arquitectura VITS destilada en el formato Piper, pesos ONNX de unos 0,1 GB, salida a 22.050 Hz y ejecución cliente-side vía WASM con caché en IndexedDB. No requiere GPU en ninguna fase del despliegue ni un runtime Python en el cliente, lo que lo hace apto para escenarios de conectividad intermitente y hardware de gama baja, que es precisamente el contexto donde el hausa se habla mayoritariamente.

El modelo se afina sobre el subconjunto hausa de WAXAL (google/WaxalNLP, CC-BY-4.0) y calibra su acústica sobre el hausa estándar de Kano (variante oriental). La licencia de los pesos es CC-BY-NC-SA 4.0, de modo que el uso comercial queda expresamente fuera de cobertura y requiere una licencia aparte. La evaluación MOS está en curso y el autor no reclama ninguna cifra de naturalidad hasta que cada voz alcance un mínimo de 20 valoraciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS multi-hablante (Piper), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no autoregresivo de texto) |
| Tipos de cuantizacion | no disponible (export ONNX; el autor no documenta variantes cuantizadas) |
| Idiomas soportados | hausa (ha) |
| Licencia | CC-BY-NC-SA 4.0 (pesos); código de la aplicación MIT |
| Formato de pesos | ONNX (`model.onnx` + `model.onnx.json`) |

Datos adicionales del checkpoint: frecuencia de muestreo de 22.050 Hz, ocho hablantes con mapa `F2=0, M3=1, M2=2, F4=3, M4=4, F1=5, M1=6, F3=7`, tamaño del repositorio de 0,1 GB y runtime WASM cliente-side con servidor de respaldo FastAPI (streaming rising-edge).

## Arquitectura y entrenamiento

Murya se construye sobre VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), la arquitectura que emplea Piper como backend de síntesis. VITS combina un encoder de texto, un predictor de duración, un prior normalizing flow y un decoder generativo adversarial en un único modelo entrenado de extremo a extremo, lo que le permite generar audio de forma no autoregresiva y con latencia muy baja. Piper añade un frontend fonemizador y un export a ONNX que elimina la dependencia de PyTorch en inferencia.

El ajuste fino se realiza sobre el subconjunto hausa de WAXAL, un corpus multilingüe africano a gran escala publicado en 2026 (arXiv:2602.02734) bajo licencia CC-BY-4.0. El autor indica que la arquitectura circundante, el pipeline de inferencia, el tratamiento tonal y el stack de despliegue son trabajo original y no derivativo del corpus. Un detalle técnico destacable es el manejo tonal mediante segmentación silábica por peso RTL de Litvinova, relevante porque el hausa es una lengua tonal y la correcta asignación de tonos léxicos condiciona la inteligibilidad. La calibración acústica se orienta al hausa estándar de Kano (variante oriental); las variantes de Sokoto y Gobirawa no están modeladas y se anuncian para una versión futura.

## Capacidades

- Síntesis de voz multi-hablante con ocho voces (cuatro masculinas, cuatro femeninas); la demo pública nombra dos: Malama Asabe (femenina) y Malam Garba (masculina).
- Generación de audio a 22.050 Hz con inferencia no autoregresiva propia de VITS/Piper.
- Ejecución offline en el cliente mediante ONNX Runtime Web (WASM), con caché en IndexedDB.
- Despliegue en CPU exclusivamente; no requiere GPU ni runtime Python en el cliente.
- Servidor de respaldo en FastAPI con streaming rising-edge para escenarios donde el cliente no puede ejecutar WASM.
- Tratamiento tonal del hausa mediante segmentación silábica por peso RTL.
- No soporta tool calling, function calling, agentes, visión ni audio de entrada; es un modelo TTS puro.
- No es un modelo multilingüe: únicamente hausa.

## Casos de uso

- Lectura de noticias y contenidos web en hausa: el modelo puede sintetizar artículos completos en el cliente sin conexión persistente, lo que encaja con medios locales que operan con ancho de banda limitado.
- Accesibilidad para personas con discapacidad visual: integración en lectores de pantalla o aplicaciones móviles que conviertan texto hausa en audio en tiempo real gracias a la latencia inferior a 110 ms hasta el primer fragmento de audio.
- Asistentes de voz para servicios públicos: atención en hausa en portales de sanidad, agricultura o administración, con despliegue en servidores modestos o directamente en el navegador del ciudadano.
- Educación y alfabetización: generación de material didáctico en audio para escuelas con hardware de gama baja, usando las ocho voces para diferenciar personajes o narradores.
- Audiolibros y contenido cultural: producción de narraciones en hausa con voces masculinas y femeninas alternadas, sin depender de servicios cloud de pago por carácter.
- Integración en aplicaciones de mensajería y IVR: síntesis de respuestas en hausa en centralitas telefónicas o bots de mensajería, donde el coste por inferencia en CPU es prácticamente nulo.
- Investigación lingüística y evaluación de TTS en lenguas de bajos recursos: el checkpoint sirve como línea base reproducible para comparar sistemas de síntesis en hausa y para estudios de percepción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que un estudio MOS ciego y aleatorizado (estilo ITU-T P.800, escala de naturalidad 1–5, con ancla de habla humana real) está recogiendo valoraciones, y que no se publicará ninguna puntuación hasta que cada voz supere un mínimo de 20 valoraciones. No se reclama ninguna cifra de MOS en la model card.

El único dato de rendimiento declarado es la latencia: menos de 110 ms hasta el primer fragmento de audio en inferencia WASM cliente-side.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo está diseñado para ejecutarse en CPU.
- GPU recomendadas: no aplica; no se requiere GPU en ninguna fase del despliegue.
- Cabe en cualquier hardware consumer: el checkpoint ONNX ocupa aproximadamente 0,1 GB y puede ejecutarse en navegadores modernos vía WASM, así como en Raspberry Pi y móviles de gama media.
- Opciones de despliegue: ONNX Runtime Web (WASM) en el cliente con IndexedDB para caché; servidor de respaldo FastAPI con streaming rising-edge; el formato Piper permite integración con el ecosistema Piper (piper-tts) en entornos de línea de comandos.
- Latencia: inferior a 110 ms hasta el primer fragmento de audio en WASM cliente-side según el autor. Throughput no disponible.
- Almacenamiento: unos 0,1 GB para los pesos; el caché IndexedDB añade espacio adicional en el navegador.

## Comparativa con modelos similares

| Modelo | Idioma | Hablantes | Arquitectura | Contexto / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Murya (este modelo) | Hausa | 8 (4M/4F) | VITS/Piper, ONNX | TTS no autoregresivo, 22.050 Hz | CC-BY-NC-SA 4.0 | Hugging Face, demo web |
| Piper voces genéricas (rhasspy/piper-voices) | Múltiples (sin hausa destacado) | Variable, normalmente 1 | VITS/Piper, ONNX | TTS no autoregresivo | MIT en el código; licencias variables por voz | Hugging Face, ecosistema amplio |
| MMS-TTS (facebook/mms-tts) | Más de 1.100 lenguas, incluida hausa | 1 | VITS | TTS no autoregresivo | CC-BY-NC 4.0 | Hugging Face |
| XTTS v2 (Coqui) | Multilingüe (sin hausa en el conjunto oficial) | Clonación de voz | GPT condicionado + decoder | TTS autoregresivo | Coqui Public Model License (no comercial) | Hugging Face, Coqui |

La comparativa directa es limitada porque no existen muchos sistemas TTS públicos específicos para hausa. Frente a MMS-TTS, Murya aporta ocho voces frente a una sola y un despliegue WASM cliente-side; frente a las voces Piper genéricas, la diferencia es la cobertura del hausa y el tratamiento tonal específico. No se dispone de cifras de MOS comparativas para ninguno de ellos en la información proporcionada.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA 4.0: el uso comercial no está cubierto; requiere licencia separada (contacto hi@murya.ng). La licencia MIT del código de la aplicación no se extiende a los pesos.
- Cobertura dialectal restringida: la calibración acústica apunta al hausa estándar de Kano (oriental); las variantes de Sokoto y Gobirawa no están modeladas. El autor recomienda evaluar antes de desplegar en zonas de dialecto occidental.
- Evaluación subjetiva incompleta: no hay cifras de MOS publicadas; la naturalidad percibida no está cuantificada y podría variar entre voces.
- Modelo de un solo idioma: no sintetiza otras lenguas ni acepta texto mezclado con inglés u otros idiomas de forma fiable.
- Riesgo de errores de pronunciación en préstamos léxicos, nombres propios y términos técnicos no cubiertos por el corpus de ajuste.
- El tratamiento tonal depende de la segmentación silábica; palabras con ambigüedad tonal o diacríticos ausentes pueden producir tonos incorrectos y alterar el significado.
- El corpus de ajuste (WAXAL) es de dominio público con licencia CC-BY-4.0, pero el modelo resultante hereda las limitaciones de cobertura y sesgos demográficos del corpus original.
- No apto para clonación de voz ni para síntesis de hablantes fuera de los ocho predefinidos.
- En despliegues WASM, el rendimiento depende del navegador y del dispositivo; conviene validar la latencia en el parque real de dispositivos objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adab-tech/murya-piper-hausa-tts
- Demo e interfaz de evaluación: https://app.murya.ng
- Código de la aplicación (MIT): https://github.com/adab-tech/hausa-ai
- Corpus WAXAL: https://huggingface.co/datasets/google/WaxalNLP
- Paper WAXAL: arXiv:2602.02734
- Sitio del autor: https://adamu.tech
- Contacto para licencia comercial: hi@murya.ng
