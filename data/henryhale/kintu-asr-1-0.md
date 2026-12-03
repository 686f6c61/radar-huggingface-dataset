# henryhale/Kintu-ASR-1.0

## Resumen

Kintu-ASR-1.0 es un modelo de reconocimiento automático del habla (ASR) especializado en luganda, una lengua bantú hablada principalmente en Uganda. Lo desarrolla henryhale y se construye a partir del encoder de openai/whisper-tiny, al que se le añade una única capa lineal con pérdida CTC para predecir caracteres. Con unos 8,2 millones de parámetros, es un modelo extremadamente ligero orientado a despliegues con recursos muy limitados.

La particularidad del modelo es su arquitectura sin decoder: al usar CTC sobre el encoder de Whisper, cada letra de la salida queda alineada con un instante del audio, lo que reduce el riesgo de que el modelo genere contenido que no se ha pronunciado. Esto lo hace atractivo para transcripción literal en contextos de bajo recurso, donde los modelos grandes no cubren bien la lengua.

Es relevante ahora porque el luganda sigue estando infrarrepresentado en los sistemas ASR comerciales, y este modelo ofrece una alternativa abierta de apenas 0,2 GB en el repositorio, distribuida en safetensors, ONNX y GGUF, y ejecutable incluso en el navegador mediante una demo web. Su licencia CC BY-SA 4.0 permite uso y adaptación con atribución y compartir igual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de Whisper-tiny (transformer, 4 capas, 384 dims) + capa lineal CTC |
| Parametros totales | 8.219.934 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de hasta 30 s por llamada (audio mas largo se trocea en ventanas solapadas de 30 s) |
| Tipos de cuantizacion | ONNX: fp32, int8, q4; GGUF: f16, Q8_0, q4_0; safetensors en fp32 |
| Idiomas soportados | Luganda (lg) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors, ONNX, GGUF |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder de openai/whisper-tiny, un transformer de 4 capas y dimensión 384, y le añade una única capa lineal que proyecta sobre un alfabeto de 29 símbolos más el blank de CTC. No hay decoder autorregresivo: la salida se obtiene mediante decodificación CTC voraz (greedy) sin modelo de lenguaje. El alfabeto incluye letras minúsculas, dígitos, apóstrofo y espacio, con la particularidad de que `ng'` se representa como `ŋ`.

El entrenamiento se realizó sobre 20 horas muestreadas del split `train` de google/WaxalNLP (configuración `lug_asr`), reservando un 5 % para validación y otro 5 % para test. Se ejecutaron 2500 pasos con batch de 64 y optimizador AdamW (weight decay 0.01), con learning rate de 1e-4 para el encoder y 1e-3 para la cabeza. La entrada es audio mono a 16 kHz y la salida son letras en minúscula, dígitos, apóstrofos y espacios, sin puntuación ni mayúsculas.

## Capacidades

- Reconocimiento de voz en luganda con salida a nivel de carácter (CTC), sin decoder autorregresivo.
- Alineación temporal implícita: cada letra se vincula a un instante del audio, lo que limita la generación de texto no pronunciado.
- Procesamiento de audio de cualquier duración mediante ventanas solapadas de 30 s.
- Entrada de audio en cualquier formato legible por librosa, remuestreado a 16 kHz mono.
- Tres backends de inferencia: PyTorch (safetensors), ONNX (fp32, int8, q4) y GGUF (f16, Q8_0, q4_0).
- Ejecución en navegador mediante demo web (henryhale.github.io/kintu-asr).
- No soporta tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de entrevistas y testimonios en luganda: el modelo procesa audio de cualquier duración troceándolo en ventanas de 30 s, lo que permite digitalizar grabaciones de campo en proyectos de documentación lingüística.
- Subtitulado de contenido audiovisual local: al ser un modelo de 8,2 M de parámetros y 0,2 GB, se puede desplegar en servidores modestos para generar subtítulos en luganda de vídeos educativos o informativos.
- Aplicaciones móviles y de borde: las variantes ONNX int8 y GGUF q4_0 permiten inferencia en dispositivos con poca memoria, útil para apps de dictado o accesibilidad en zonas con conectividad limitada.
- Investigación en ASR de bajos recursos: sirve como línea base ligera y reproducible para experimentos con WaxalNLP y otras lenguas africanas, con código abierto en henryhale/kintu-asr.
- Transcripción en el navegador: la demo web permite probar el modelo sin instalación, adecuado para validación rápida o para usuarios finales que necesitan transcribir clips cortos.
- Preservación y enseñanza del luganda: la salida literal a nivel de carácter facilita la creación de corpus alineados para estudios fonéticos y materiales didácticos.
- Integración en pipelines de datos: la API `Transcriber` con selección de backend permite incorporar la transcripción en procesos ETL de audio a texto con requisitos de hardware mínimos.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente):

| Conjunto de datos | Formato | WER | CER | Tamaño de muestra |
|---|---|---|---|---|
| Held-out 5 % de clips de train muestreados | PyTorch fp32 | 38,3 % | 8,5 % | 172 clips |
| Split oficial `test` | PyTorch fp32 (safetensors) | 41,6 % | 10,7 % | 20 clips |
| Split oficial `test` | ONNX fp32 | 41,6 % | 10,7 % | 20 clips |
| Split oficial `test` | ONNX int8 | 47,1 % | 12,0 % | 20 clips |
| Split oficial `test` | ONNX q4 | 45,1 % | 11,6 % | 20 clips |
| Split oficial `test` | GGUF f16 | 41,6 % | 10,7 % | 20 clips |
| Split oficial `test` | GGUF q8_0 | 41,1 % | 10,6 % | 20 clips |
| Split oficial `test` | GGUF q4_0 | 48,7 % | 12,7 % | 20 clips |

El WER es varias veces superior al CER porque las palabras en luganda son largas y un solo error de letra invalida la palabra completa. La decodificación es voraz y sin modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32; las variantes int8 y q4_0 reducen aún más el consumo, siendo aptas para dispositivos de borde.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; también funciona en CPU sin problemas por su tamaño reducido.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, GTX 1650, etc.) e incluso en Raspberry Pi o navegador.
- Opciones de despliegue: PyTorch nativo, ONNX Runtime, GGUF (compatible con llama.cpp y ecosistema GGUF), y la demo web basada en navegador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | WER (luganda) |
|---|---|---|---|---|---|
| Kintu-ASR-1.0 | 8,2 M | Ventanas de 30 s | Luganda | CC BY-SA 4.0 | 41,6 % (test) |
| openai/whisper-tiny | 39 M | 30 s | Multilingüe (99 idiomas) | MIT | No disponible para luganda en la información |
| openai/whisper-base | 74 M | 30 s | Multilingüe | MIT | No disponible para luganda en la información |

No se dispone de datos de benchmarks de alternativas específicas para luganda en la información proporcionada. Whisper-tiny y whisper-base son los modelos base comparables por arquitectura, pero no se han publicado resultados de WER en luganda para ellos en esta ficha.

## Limitaciones y advertencias

- El WER en el split oficial de test es del 41,6 %, lo que implica que aproximadamente 4 de cada 10 palabras se transcriben incorrectamente; no es adecuado para transcripción de precisión sin revisión humana.
- El modelo solo soporta luganda; no es multilingüe y no debe usarse con otras lenguas.
- La salida no incluye puntuación ni mayúsculas, lo que limita su uso directo en productos editoriales.
- El audio debe ser mono a 16 kHz; audios más largos de 30 s se trocean, lo que puede introducir errores en las fronteras de las ventanas.
- Riesgo de alucinación reducido por la arquitectura CTC, pero persisten errores de sustitución a nivel de carácter, especialmente en palabras largas.
- La licencia CC BY-SA 4.0 exige atribución y compartir igual: las obras derivadas deben distribuirse bajo la misma licencia, lo que puede ser restrictivo para uso comercial propietario.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente; el conjunto de test oficial contiene solo 20 clips, lo que limita la significación estadística.
- El modelo se basa en el encoder de whisper-tiny, que fue preentrenado en datos multilingües; pueden persistir sesgos de esos datos, aunque no se detallan en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/henryhale/Kintu-ASR-1.0
- Repositorio de código: https://github.com/henryhale/kintu-asr
- Demo en navegador: https://henryhale.github.io/kintu-asr
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Dataset: https://huggingface.co/datasets/google/WaxalNLP
