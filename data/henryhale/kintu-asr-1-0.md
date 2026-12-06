# henryhale/Kintu-ASR-1.0

## Resumen

Kintu-ASR-1.0 es un modelo de reconocimiento automático del habla (ASR) especializado en luganda, una lengua bantú hablada principalmente en Uganda. Lo desarrolla henryhale y se construye a partir del encoder de openai/whisper-tiny, al que se le añade una única capa lineal sobre un vocabulario de 29 símbolos y se entrena con pérdida CTC. El resultado es un modelo muy pequeño, de 8.221.474 parámetros, que ocupa unos 0,3 GB en el repositorio y está pensado para entornos con recursos muy limitados.

La característica diferencial es su arquitectura sin decoder: cada letra de la salida queda anclada a un instante concreto del audio, de modo que el modelo no puede generar texto que no se haya pronunciado. Esto reduce el riesgo de alucinación típico de los modelos generativos, a costa de no producir puntuación ni mayúsculas. El modelo se distribuye en tres formatos (safetensors, ONNX y GGUF) con varias cuantizaciones, lo que facilita su despliegue tanto en servidor como en navegador.

Es relevante ahora porque cubre una lengua con muy poca cobertura en herramientas ASR comerciales, con un coste computacional mínimo y una licencia CC BY-SA 4.0 que permite uso y adaptación con atribución y compartir igual. No obstante, sus cifras de error son altas (WER del 34,7 % en el split de test de WaxalNLP), por lo que debe evaluarse con cuidado antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de Whisper-tiny (4 capas, 384 dimensiones) con cabeza lineal CTC; sin decoder |
| Parametros totales | 8.221.474 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; ventanas de audio de 30 s por llamada (el audio más largo se trocea en ventanas solapadas de 30 s) |
| Tipos de cuantizacion | ONNX: fp32, int8, q4; GGUF: f16, Q8_0, q4_0; safetensors en fp32 |
| Idiomas soportados | Luganda (lg) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors, ONNX, GGUF |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder de openai/whisper-tiny, una pila de 4 capas transformer con dimensión 384, y le añade una sola capa lineal que proyecta sobre un alfabeto de 29 símbolos más el token blank de CTC. Al prescindir del decoder, la decodificación es greedy y no hay modelo de lenguaje externo, lo que explica que la salida sea siempre minúscula, sin puntuación y con `ng'` transcrito como `ŋ`. El alfabeto completo es ` 'abcdefghijklmnoprstuvwxyzŋᵑ`.

El entrenamiento se realizó sobre 20 horas muestreadas del split `train` del dataset google/WaxalNLP (configuración `lug_asr`), reservando un 5 % para validación y otro 5 % para test. Se ejecutaron 2500 pasos con batch de 64, optimizador AdamW con weight decay 0,01 y learning rate de 1e-4 para el encoder y 1e-3 para la cabeza. La entrada es audio mono a 16 kHz y la salida se limita a letras minúsculas, dígitos, apóstrofos y espacios.

## Capacidades

- Transcripción de voz a texto en luganda con alineación temporal implícita entre letras y audio.
- Salida restringida al alfabeto de 29 símbolos: minúsculas, dígitos, apóstrofo y espacio; sin puntuación ni mayúsculas.
- Procesamiento de audio de cualquier duración mediante ventanas solapadas de 30 s.
- Inferencia en tres backends: PyTorch (safetensors), ONNX (fp32, int8, q4) y GGUF (f16, Q8_0, q4_0).
- Ejecución en navegador mediante el demo público, sin instalación.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modalidades distintas del audio.
- No es multilingüe: solo luganda.

## Casos de uso

- Transcripción de entrevistas y material de campo en luganda: el modelo acepta audio de cualquier duración troceándolo en ventanas de 30 s, lo que permite procesar grabaciones etnográficas o periodísticas con un coste computacional mínimo.
- Subtitulado de contenido audiovisual en luganda: la salida sin puntuación encaja en flujos de subtitulado que aplican postprocesado propio, y el formato GGUF permite ejecutarlo en estaciones de trabajo modestas.
- Investigación lingüística y creación de corpus: al ser un modelo CTC sin decoder, cada letra está anclada al audio, lo que facilita la alineación forzada y la revisión manual de transcripciones.
- Aplicaciones educativas offline: el tamaño de 8,2 M de parámetros y las cuantizaciones q4 permiten desplegarlo en dispositivos de bajos recursos o incluso en el navegador mediante el demo basado en ONNX.
- Preetiquetado en pipelines de anotación: sirve como primer paso para transcribir grandes volúmenes de audio en luganda antes de la revisión humana, reduciendo el esfuerzo de anotación.
- Integración en servicios de accesibilidad para hablantes de luganda: un endpoint ligero con ONNX int8 puede dar transcripción en tiempo casi real en servidores pequeños.
- Experimentación académica con ASR de bajos recursos: su licencia CC BY-SA 4.0 y su base whisper-tiny lo convierten en un punto de partida reproducible para fine-tuning en otras lenguas de WaxalNLP.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre google/WaxalNLP, configuración `lug_asr`:

| Dataset / split | Formato | WER | CER |
|---|---|---|---|
| Held-out 5 % de clips de train muestreados | PyTorch fp32 | 31,5 % | 6,3 % |
| Test (20 clips) | PyTorch fp32 (safetensors) | 34,7 % | 8,9 % |
| Test (20 clips) | ONNX fp32 | 34,7 % | 8,9 % |
| Test (20 clips) | ONNX int8 | 37,2 % | 9,7 % |
| Test (20 clips) | ONNX q4 | 41,9 % | 10,4 % |
| Test (20 clips) | GGUF f16 | 34,7 % | 8,9 % |
| Test (20 clips) | GGUF q8_0 | 35,0 % | 9,0 % |
| Test (20 clips) | GGUF q4_0 | 43,5 % | 10,8 % |

El autor señala que el WER es varias veces superior al CER porque las palabras en luganda son largas y un solo error de letra invalida la palabra completa. La decodificación es greedy y sin modelo de lenguaje. La model card incluye además un badge con un WER de test del 38,3 % y un CER del 8,5 %, que no coincide con los valores de la tabla; conviene tratar las cifras con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cualquiera de los formatos; el repositorio completo ocupa 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; no requiere A100 ni H100. Funciona en GPUs integradas y en CPU.
- Cabe holgadamente en cualquier GPU de consumo (RTX 4090, RTX 3060, GTX 1650, etc.) y también en Raspberry Pi o dispositivos móviles con las cuantizaciones q4.
- Opciones de despliegue: paquete propio `kintu-asr` con backends PyTorch, ONNX Runtime y GGUF; script CLI `scripts/transcribe.py`; demo en navegador vía ONNX. No se documenta soporte para vLLM, TGI ni llama.cpp, aunque el formato GGUF podría cargarse con herramientas compatibles.
- Latencia y throughput: la model card reporta tiempos de puntuación de 1-2 s para GGUF, 2 s para PyTorch fp32, 13-18 s para ONNX y 14 s para ONNX q4 sobre 20 clips de test, sin especificar el hardware empleado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | WER luganda | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kintu-ASR-1.0 | 8,2 M | ventanas de 30 s | 34,7 % (test, no verificado) | CC BY-SA 4.0 | Hugging Face, ONNX, GGUF |
| openai/whisper-tiny | 39 M | ventanas de 30 s | no disponible para luganda | MIT | Hugging Face |
| openai/whisper-small | 244 M | ventanas de 30 s | no disponible para luganda | MIT | Hugging Face |

No se dispone de datos públicos de WER en luganda para whisper-tiny ni whisper-small en la información proporcionada, por lo que la comparación cuantitativa no es posible. La ventaja de Kintu-ASR-1.0 frente a whisper-tiny es su menor tamaño (unas cinco veces menos parámetros) y la ausencia de decoder, que elimina el riesgo de texto inventado; la desventaja es que solo cubre luganda y no ofrece puntuación ni mayúsculas.

## Limitaciones y advertencias

- WER elevado (34,7 % en test, hasta 43,5 % en GGUF q4_0): inadecuado para producción sin revisión humana o postprocesado.
- Las métricas están declaradas por el autor y marcadas como no verificadas; además hay una discrepancia entre la tabla y el badge de la model card (38,3 % frente a 34,7 % de WER).
- Solo soporta luganda; no es multilingüe ni acepta otros idiomas.
- Salida sin puntuación, sin mayúsculas y con `ng'` transcrito como `ŋ`, lo que exige normalización posterior.
- Entrenado con solo 20 horas de audio, un volumen bajo que limita la cobertura de acentos, ruido y dominios.
- Riesgo de sesgo hacia el dominio y los hablantes presentes en WaxalNLP; no se documentan evaluaciones de equidad.
- El audio se corta a 30 s por llamada si no se trocea previamente; el pipeline del paquete lo hace de forma automática con ventanas solapadas.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a atribuir y a compartir las obras derivadas bajo la misma licencia, lo que puede ser incompatible con productos propietarios.
- No soporta tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/henryhale/Kintu-ASR-1.0
- Repositorio de código: https://github.com/henryhale/kintu-asr
- Demo en navegador: https://henryhale.github.io/kintu-asr/
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Dataset de entrenamiento: https://huggingface.co/datasets/google/WaxalNLP
