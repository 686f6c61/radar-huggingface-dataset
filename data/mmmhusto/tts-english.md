# mmmhusto/TTS-English

## Resumen

Regulus es una familia de modelos de síntesis de voz (text-to-speech) de código abierto desarrollada por el usuario mmmhusto, publicada en Hugging Face bajo el identificador mmmhusto/TTS-English. El modelo combina un modelo acústico de aproximadamente 42 millones de parámetros con un vocoder de unos 14 millones, sumando unos 41,8 millones de parámetros en los pesos completos registrados en los metadatos del Hub. Está exportado a ONNX y diseñado para ejecutarse en hardware propio, sin claves de API, sin costes por carácter y sin enviar audio fuera del dispositivo, tanto en servidor como en navegador mediante onnxruntime-web (WebGPU o WebAssembly).

El modelo cubre eslovaco e inglés. El eslovaco dispone de un frontend textual completo que resuelve números, fechas, horas, dinero y porcentajes con las terminaciones de caso correctas, además de abreviaturas, asimilación de sonoridad entre palabras, acentos, preguntas y pausas, con una tasa de error de caracteres aproximada del 1,3 % en frases no vistas. El inglés ofrece dos voces (una femenina de estilo audiolibro y otra masculina conversacional) y un modo rápido en CPU aproximadamente 9 veces más rápido que el tiempo real.

Su relevancia actual radica en que ofrece pesos abiertos (CC BY-SA 4.0) con calidad medida y despliegue offline en dispositivos, incluyendo streaming frase a frase para empezar la reproducción mientras se genera el resto del texto. La arquitectura declarada en las etiquetas es flow-matching, con soporte de decodificación en dos pasos en el modo rápido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow-matching (modelo acústico + vocoder) |
| Parametros totales | 41.829.514 (metadatos del Hub); ~42 M en el modelo acústico + ~14 M en el vocoder según la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (exportado a ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | Eslovaco (sk) e inglés (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema de flow-matching para la generación acústica, acompañado de un vocoder neuronal (Vocos en modo rápido y BigVGAN para la máxima calidad en inglés). El paquete eslovaco se ejecuta con onnxruntime y depende solo de numpy, onnxruntime y soundfile; el paquete inglés usa PyTorch y g2p_en para la conversión grafema-fonema. El modelo acústico ronda los 42 millones de parámetros y el vocoder los 14 millones, lo que permite inferencia en CPU de portátil y en navegador.

Los datos de entrenamiento declarados en las etiquetas incluyen los conjuntos streams-sro/trepal, vsisik/voice-dataset-lili, google/fleurs, sarulab-speech/commonvoice22_sidon, MikhailT/hifi-tts y eustlb/dailytalk. La model card no detalla el número total de tokens ni si hubo etapas de RLHF o DPO. Como innovaciones técnicas destacables, el frontend eslovaco gestiona reglas lingüísticas complejas (casos, asimilación de sonoridad, unas 360 nombres extranjeros) y el modelo soporta streaming frase a frase y un modo rápido de dos pasos en CPU.

## Capacidades

- Síntesis de voz en eslovaco con frontend textual completo: números, fechas, horas, dinero, porcentajes, abreviaturas, unidades y nombres extranjeros con pronunciación adaptada.
- Síntesis de voz en inglés con dos voces: en_hifi_92_clean (femenina, estilo estudio) y en_dt_0 (masculina, conversacional).
- Modo rápido en CPU aproximadamente 9 veces más rápido que el tiempo real (decodificador de 2 pasos + Vocos).
- Streaming frase a frase: permite reproducir la primera frase mientras se genera el resto.
- Ejecución offline en dispositivo con onnxruntime (servidor o portátil) y onnxruntime-web en navegador (WebGPU o WebAssembly).
- Salida de audio a 24 kHz mono en formato float32 (numpy array) o WAV.
- No se declaran capacidades de tool calling, agentes, visión ni audio de entrada; es un modelo exclusivamente text-to-speech.

## Casos de uso

- Lectura de noticias y artículos en eslovaco: el frontend resuelve fechas, horas y cifras con las terminaciones correctas ("Dňa 3. mája o 14:30 prišlo 250 ľudí"), lo que lo hace adecuado para portales de noticias que necesitan locución automática fiable.
- Asistentes de voz offline en aplicaciones de escritorio o móviles: al ejecutarse con onnxruntime sin conexión ni claves de API, encaja en productos que no pueden enviar audio a la nube por privacidad o coste.
- Audiolibros y narración de historias en inglés: la voz en_hifi_92_clean, de estilo audiolibro, está pensada para lectura larga; el streaming por frases permite iniciar la reproducción sin esperar a generar todo el capítulo.
- Síntesis en navegador con onnxruntime-web: demos, tutoriales o aplicaciones web que generan voz localmente en WebGPU o WebAssembly sin backend.
- Sistemas de accesibilidad y lectura de pantalla: la baja tasa de error de caracteres (~1,3 % en eslovaco) y el soporte de preguntas y pausas facilitan la lectura comprensible de contenido dinámico.
- Locución de anuncios y avisos con cifras y unidades: el modo inglés escribe números, dinero y unidades, útil para avisos de pedidos, precios o recordatorios ("Your order has shipped...").
- Integración en pipelines de generación de contenido: el paquete eslovaco solo requiere numpy, onnxruntime y soundfile, lo que simplifica el despliegue en servidores de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una tasa de error de caracteres aproximada del 1,3 % en frases eslovacas no vistas y un modo rápido en CPU unas 9 veces más rápido que el tiempo real.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con ~42 M de parámetros en el modelo acústico y ~14 M en el vocoder, la inferencia en CPU es viable y el consumo de memoria es reducido (el paquete web eslovaco ocupa ~110 MB).
- GPU recomendadas: no se especifican; el diseño prioriza CPU (onnxruntime) y navegador (WebGPU/WebAssembly).
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU moderna, aunque la model card no da cifras de VRAM.
- Opciones de despliegue: onnxruntime (servidor o portátil), onnxruntime-web (navegador, WebGPU o WebAssembly), PyTorch para el paquete inglés; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: modo rápido en CPU aproximadamente 9 veces más rápido que el tiempo real en inglés; no hay cifras para eslovaco ni para GPU.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia cualitativa, el modelo se posiciona frente a soluciones TTS comerciales por API (sin coste por carácter y con ejecución offline) y frente a otros TTS open source por su enfoque en eslovaco con frontend lingüístico completo y despliegue en navegador; no obstante, no hay cifras de benchmark que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a compartir las obras derivadas bajo la misma licencia y a dar atribución; conviene revisar las implicaciones antes de integrarlo en productos propietarios.
- Solo cubre eslovaco e inglés; no hay soporte declarado para otros idiomas.
- Riesgo de alucinación y errores de pronunciación en nombres propios o términos técnicos no cubiertos por las reglas del frontend.
- Las métricas de calidad publicadas se limitan al eslovaco (~1,3 % CER); no hay datos de calidad objetivos para el inglés.
- El paquete inglés usa PyTorch y g2p_en (con datos NLTK), lo que añade dependencias frente al paquete eslovaco, más ligero.
- No se detallan sesgos conocidos ni restricciones adicionales de uso en la información disponible.
- El repositorio ocupa 2,0 GB y contiene varias revisiones (main, v5.1, v2.1); es necesario seleccionar la revisión adecuada para evitar descargas innecesarias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mmmhusto/TTS-English
- Demo en navegador: https://huggingface.co/spaces/mmmhusto/TTS-English-demo
- Repositorio Regulus (referenciado en la model card): https://huggingface.co/mmmhusto/Regulus
- Muestras de audio eslovaco: https://huggingface.co/mmmhusto/Regulus/resolve/main/samples/sk_a_spravy.wav
- Muestras de audio inglés (v2.1): https://huggingface.co/mmmhusto/Regulus/resolve/v2.1/samples/story_92.wav
