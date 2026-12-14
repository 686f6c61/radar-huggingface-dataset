# Achilles822/bambu

## Resumen

Bambu es un modelo de síntesis de voz (text-to-speech) especializado en vietnamita, desarrollado por el usuario Achilles822 y publicado en Hugging Face. Se trata de un ajuste fino del modelo Kokoro-82M de hexgrad, entrenado con la receta de StyleTTS 2 en dos etapas: una primera de reconstrucción y una segunda de entrenamiento conjunto del muestreador de estilo por difusión y del predictor de prosodia. Una fase adicional y breve lo entrenó sobre párrafos de varias frases para enseñarle pausas y ritmo.

El modelo resuelve la generación de audio hablado en vietnamita con tonos completos, e incluye la capacidad de leer palabras y frases enteras en inglés con voz vietnamita. Ofrece 18 voces vietnamitas (11 masculinas y 7 femeninas) que cubren los acentos del norte, centro y sur del país, cada una representada como un vector de estilo de 256 valores. La salida es mono a 24 kHz.

Con unos 82 millones de parámetros en la ruta de síntesis, Bambu es un modelo compacto y desplegable en hardware modesto: según la model card, alcanza un RTF de 0,023 en una RTX 3060 para una frase de 15 palabras, y puede ejecutarse en CPU mediante exportación ONNX. Su licencia Apache-2.0, idéntica a la del modelo base, facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS 2 (reconstrucción + difusión de estilo y predictor de prosodia), ajuste fino de Kokoro-82M |
| Parametros totales | Aproximadamente 82M en la ruta de síntesis, más el muestreador de estilo por difusión |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS; procesa texto por frases) |
| Tipos de cuantizacion | Exportación ONNX para CPU; no se detallan otras cuantizaciones |
| Idiomas soportados | Vietnamita (vi) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (.pth) y ONNX (.onnx) |

## Arquitectura y entrenamiento

Bambu sigue la receta de StyleTTS 2 sobre la base de Kokoro-82M. El entrenamiento se dividió en dos etapas: una primera de reconstrucción y una segunda de entrenamiento conjunto del muestreador de estilo por difusión y del predictor de prosodia. Posteriormente, una ejecución corta adicional entrenó el modelo sobre párrafos de múltiples frases para que aprendiera pausas y cadencia. La ruta de inferencia incluye bloques de BERT, denoising y síntesis, exportados a ONNX para ejecución en CPU.

El dato más relevante es que el modelo se entrenó exclusivamente con audio sintético etiquetado con fonemas IPA y tokens de tono. El texto de entrada pasa por un normalizador vietnamita que gestiona números, fechas, unidades, divisas, abreviaturas, química y fórmulas matemáticas, y después por sea-g2p para convertirlo a IPA con tokens de tono. Cada una de las 18 voces es un vector de estilo de 256 valores almacenado en la carpeta `voices/`.

## Capacidades

- Síntesis de voz en vietnamita con tonos completos y tres acentos regionales (norte, centro y sur).
- Lectura de palabras y frases completas en inglés con voz vietnamita.
- 18 voces predefinidas (11 masculinas, 7 femeninas) seleccionables mediante vectores de estilo.
- Normalización de texto avanzada: números, fechas, unidades, divisas, abreviaturas, química y fórmulas matemáticas.
- Salida de audio mono a 24 kHz.
- Procesamiento por lotes y servidor con `torch.compile` para despliegues concurrentes.
- Exportación ONNX para inferencia en CPU.
- No dispone de tool calling, capacidades de agente ni visión; es un modelo exclusivamente de texto a voz.

## Casos de uso

- Audiolibros y narración en vietnamita: el modelo puede leer párrafos de varias frases con pausas y ritmo aprendidos en su fase de entrenamiento sobre multi-frase, adecuado para contenido largo narrado.
- Asistentes de voz para atención al cliente: con 18 voces y acentos regionales, permite asignar una voz coherente a cada marca o región, y su servidor por lotes soporta 144 flujos concurrentes en tiempo real en una RTX 3060.
- Locución de noticias y boletines: la normalización de números, fechas y unidades facilita la lectura de titulares económicos (por ejemplo, "Giá vàng tăng 1,5%") sin preprocesado manual.
- Accesibilidad y lectura de pantalla: la exportación ONNX con RTF de 0,46 en CPU a dos hilos permite integrar el modelo en aplicaciones de escritorio o dispositivos sin GPU.
- Contenido educativo bilingüe: al leer términos y frases en inglés dentro de textos vietnamitas, resulta útil para materiales de aprendizaje de idiomas.
- Doblaje y producción de vídeo: la generación rápida (95 ms para una frase de 15 palabras en RTX 3060) permite iterar sobre guiones y ajustar la voz por personaje.
- Pruebas de concepto y demos: su tamaño de 1,2 GB y su licencia Apache-2.0 lo hacen apto para prototipos comerciales sin coste de licencia.

## Benchmarks y rendimiento

Calidad medida como tasa de error de palabras (WER) por un modelo ASR (QUAN-Transcribe) sobre 23 frases de desafío reservadas:

| Modo | WER |
|---|---|
| Estilo por difusión (predeterminado) | 8,2% |
| Estilo por difusión, sin 2 elementos numéricos mal puntuados por formato | 6,5% |
| Grabaciones humanas, como referencia (frases distintas) | 6,0% |

Rendimiento de inferencia:

| Configuración | Resultado |
|---|---|
| RTX 3060, una petición a la vez | Frase de 15 palabras en 95 ms (p50); RTF 0,023 |
| RTX 3060, peticiones en paralelo una a una | 32 flujos concurrentes con tiempo hasta el primer audio p95 de 0,33 s |
| RTX 3060, por lotes + `torch.compile` | 144 flujos concurrentes en tiempo real (peor flujo RTF 0,88), 5 GB de VRAM |
| CPU, ONNX, 2 hilos | RTF 0,46 |
| CPU, PyTorch, 4 hilos | RTF 0,37 |

En un conjunto separado de 120 frases de texto difícil (fechas, unidades, teléfonos, fórmulas), los oyentes juzgaron correctas las lecturas; el grupo más débil son direcciones de correo, URL y números de teléfono.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5 GB en la configuración por lotes con `torch.compile` en RTX 3060; el modelo base de 82M es muy ligero en inferencia individual.
- GPU recomendadas: RTX 3060 como referencia de la model card; cualquier GPU Turing o posterior admite `torch.compile` (las anteriores ejecutan sin compilación). GPU de gama alta como A100 o H100 no se documentan, pero el modelo es sobradamente pequeño para ellas.
- Cabe en GPU de consumo: sí, en RTX 3060 y superiores; también en CPU mediante ONNX.
- Opciones de despliegue: servidor propio `code/bambu_server.py` (por lotes con `torch.compile`), inferencia CLI con `infer_st2.py` y exportación ONNX (`code/bambu_onnx.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS de este tipo.
- Latencia y throughput: 95 ms por frase de 15 palabras en RTX 3060 (RTF 0,023); 144 flujos concurrentes en tiempo real con 5 GB de VRAM; RTF 0,37-0,46 en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Notas |
|---|---|---|---|---|
| Bambu | ~82M | vi, en | Apache-2.0 | Ajuste fino de Kokoro-82M con StyleTTS 2; 18 voces vietnamitas; ONNX para CPU |
| Kokoro-82M (hexgrad) | ~82M | en y otros | Apache-2.0 | Modelo base; Bambu hereda su arquitectura y licencia |
| StyleTTS 2 | No disponible | en | No disponible | Receta de entrenamiento en la que se basa Bambu |

No se dispone de datos de benchmarks comparativos directos con otros modelos TTS en la información proporcionada.

## Limitaciones y advertencias

- Las fórmulas largas con corchetes anidados se leen demasiado rápido y sin pausas en los corchetes.
- Palabras reduplicativas poco frecuentes y algunos topónimos de las tierras altas centrales pueden pronunciarse mal.
- El inglés dentro de frases vietnamitas se lee con acento vietnamita.
- El WER de 8,2% en el conjunto de desafío es superior al de grabaciones humanas (6,0%), aunque las frases no son idénticas.
- Los grupos más débiles son direcciones de correo, URL y números de teléfono.
- El modelo se entrenó exclusivamente con audio sintético, lo que puede introducir artefactos o sesgos propios del generador de datos.
- No se documentan sesgos demográficos ni de otro tipo; no hay información al respecto.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Kokoro-82M.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un modelo recién publicado y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Achilles822/bambu
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
