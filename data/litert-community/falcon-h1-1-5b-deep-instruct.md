# litert-community/Falcon-H1-1.5B-Deep-Instruct

## Resumen

Falcon-H1-1.5B-Deep-Instruct es un modelo de lenguaje de 1.500 millones de parámetros desarrollado por el Technology Innovation Institute (TII) de Abu Dabi, en su variante "Deep" de la familia Falcon-H1. Su rasgo diferencial es una arquitectura totalmente híbrida: cada capa ejecuta en paralelo una rama de atención con query agrupada (GQA) y una rama de exploración selectiva Mamba2, y suma ambas salidas. La variante Deep prioriza la profundidad sobre la anchura, con 66 capas y un tamaño oculto de 1280.

La ficha corresponde a la conversión distribuida por la comunidad litert-community al formato `.litertlm`, el formato nativo del runtime LiteRT-LM de Google para inferencia en dispositivo. El archivo incluido cuantiza a int8 de forma dinámica las capas lineales y el embedding, y mantiene en coma flotante las convoluciones y el scan SSM. Ocupa 1,83 GB, lo que permite ejecutar el modelo en móviles Android, iPhone y placas como Raspberry Pi 5 sin GPU dedicada.

Su relevancia actual radica en que demuestra que una arquitectura híbrida atención/Mamba2 puede llevarse a hardware de consumo con un rendimiento utilizable (12 tok/s de decodificación en un Galaxy S26 con CPU, 16,5 tok/s en un iPhone 17 Pro con GPU Metal) y con una fidelidad numérica verificada frente a la implementación de referencia en PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida transformer: cada capa combina en paralelo atención con query agrupada (GQA) y scan selectivo Mamba2, con suma de salidas |
| Parametros totales | 1.500 millones (variante 1.5B de Falcon-H1; 66 capas, tamaño oculto 1280) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible de forma explícita; las firmas de prefill exportadas cubren longitudes de 1 a 1024 tokens |
| Tipos de cuantizacion | int8 dinámico en capas lineales y embedding; convoluciones y scan SSM en coma flotante; activaciones fp32 declaradas para la ruta GPU |
| Idiomas soportados | No disponible |
| Licencia | Falcon LLM License (`falcon-llm-license`, licencia "other") |
| Formato de pesos | `.litertlm` (formato nativo de LiteRT-LM) |

## Arquitectura y entrenamiento

Falcon-H1 emplea un diseño híbrido en el que cada una de las 66 capas procesa la misma entrada a través de dos ramas simultáneas: una rama de atención con query agrupada y una rama de scan selectivo Mamba2. Las salidas de ambas se suman. Como consecuencia, cada capa mantiene tanto una caché KV como un estado recurrente de tamaño constante formado por convolución y SSM. La variante Deep, al apostar por la profundidad (66 capas con dimensión oculta de 1280), acumula 264 búferes de estado (132 de convolución/SSM y 132 de KV), la cifra más alta de toda la familia Falcon-H1 para un mismo número de parámetros.

El proceso de conversión a LiteRT-LM incluye una verificación numérica frente al modelo original en PyTorch: la exportación en coma flotante coincide con el modelo de Hugging Face en 48 posiciones de decodificación forzada, con top-1 y top-5 idénticos en todas ellas, correlación media de logits de 1,0000 y divergencia KL media cercana a cero. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la model card disponible.

## Capacidades

- Generación de texto en modo conversacional, con plantilla ChatML de Falcon-H1 incluida en el archivo (actualizada el 21 de septiembre de 2026 para aceptar la forma de partes de contenido de LiteRT-LM 0.18; la forma de cadena no cambia).
- Razonamiento aritmético y de sentido común elemental (en las pruebas publicadas responde correctamente a preguntas como el capital de Francia, 17 × 23 = 391 o el color del cielo).
- Ejecución en dispositivo (on-device) mediante el runtime LiteRT-LM, con rutas de ejecución en CPU y GPU.
- Prefill por fragmentos de longitud múltiple (firmas de 1 a 1024 tokens) para que el runtime seleccione bloques ajustados.
- Tokenizador y metadatos del ejecutor embebidos en el propio archivo `.litertlm`.
- Soporte de plantilla de chat con roles de sistema y usuario (la prueba de persona pirata y de respuesta en una palabra demuestra que la plantilla se respeta).
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Asistentes conversacionales en móvil sin conexión: el archivo de 1,83 GB cabe en el almacenamiento de un smartphone y alcanza 12 tok/s de decodificación en la CPU de un Galaxy S26, suficiente para respuestas de asistente personal con latencia percibida aceptable (TTFT de 2,14 s).
- Funciones de accesibilidad y accesorios portátiles: la ejecución con Metal en un iPhone 17 Pro da 16,5 tok/s y TTFT de 1,19 s con un pico de 4,89 GB, viable para traducir o resumir texto en local sin enviar datos a la nube.
- Automatización industrial y domótica sobre Raspberry Pi 5: con 4 hilos de CPU rinde 2,0 tok/s de decodificación y 25 tok/s de prefill, adecuado para clasificar comandos, generar etiquetas o respuestas cortas en pasarelas de bajo consumo.
- Clasificación y enrutado de texto en el borde: el modelo puede ejecutarse en paralelo a otros procesos en un dispositivo Android para etiquetar correos, noticias o consultas entrantes antes de decidir si requieren un modelo mayor en servidor.
- Prototipado y evaluación de arquitecturas híbridas: al estar verificado frente a PyTorch con coincidencia top-1 y top-5 en 48 posiciones, sirve como banco de pruebas para medir el impacto de la cuantización int8 y de la delegación de operadores en GPU (10.451 operadores delegados en el Galaxy S26).
- Generación de texto corto en dispositivos de campo (sensores, equipos médicos portátiles, terminales de logística) donde no hay conectividad y se necesitan resúmenes o instrucciones generadas localmente.
- Demostraciones de privacidad por diseño: el modelo se ejecuta íntegramente en el dispositivo, por lo que conversaciones con datos personales o clínicos no salen del terminal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Los datos de rendimiento medidos que sí aparecen son los siguientes.

Rendimiento en Apple M4 Max (`litert-lm benchmark`, litert-lm 0.16.0, `-p 256 -d 256 --runs 3 --cache no`):

| Backend | Prefill (256 tok) | Decodificacion | TTFT |
|---|---|---|---|
| GPU | 1134 tok/s | 51,7 tok/s | 0,25 s |
| CPU | 192 tok/s | 22,7 tok/s | 1,38 s |

Rendimiento en dispositivo (arranque en frío, ejecuciones únicas, prompt compuesto de 146 tokens):

| Dispositivo | Backend | Prefill | Decodificacion | TTFT | Memoria pico |
|---|---|---|---|---|---|
| iPhone 17 Pro | GPU (Metal) | 140,3 tok/s | 16,5 tok/s | 1,19 s | 4,89 GB |
| iPhone 17 Pro | CPU | 103,2 tok/s | 9,9 tok/s | 1,53 s | 1,74 GB |
| Galaxy S26 | GPU (LiteRT-LM 0.16.0) | 121 tok/s | 6,0 tok/s | 1,92 s | no disponible |
| Galaxy S26 | CPU (LiteRT-LM 0.16.0) | 103 tok/s | 12,0 tok/s | 2,14 s | no disponible |
| Raspberry Pi 5 | CPU, 4 hilos | 25 tok/s | 2,0 tok/s | 10,90 s | no disponible |

Pruebas de corrección: 8/8 en todas las configuraciones (GPU y CPU, litert-lm 0.15.0 y 0.16.0), sin degeneración; barrido de longitud de prefill limpio en CPU (fragmentos de 12 a 51) y GPU (12 a 31); en iPhone 17 Pro con Metal, 8/8 en GPU y 8/8 en CPU con las mismas respuestas salvo una palabra funcional.

## Requisitos de hardware

- Tamaño del archivo: 1,83 GB para la variante int8; el repositorio completo ocupa 5,5 GB.
- Memoria pico medida: 1,74 GB en CPU y 4,89 GB en GPU Metal sobre iPhone 17 Pro. La ruta GPU ejecuta con activaciones fp32 declaradas, por lo que su consumo de memoria es notablemente superior al de la CPU.
- Cabe en GPU de consumo: no se ha validado con tarjetas gráficas de escritorio; la documentación disponible se refiere a Apple Silicon (M4 Max), GPU Metal de iPhone y CPU de móviles y Raspberry Pi 5.
- Plataformas soportadas: Android (GPU y CPU), iOS con Metal, macOS con Apple Silicon, Raspberry Pi 5 con CPU. Runtime requerido: litert-lm ≥ 0,15.
- Despliegue: LiteRT-LM (`litert-lm run ./Falcon-H1-1.5B-Deep-Instruct_int8.litertlm`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: TTFT de 0,25 s en M4 Max con GPU, 1,19 s en iPhone 17 Pro con GPU, 2,14 s en Galaxy S26 con CPU y 10,90 s en Raspberry Pi 5. Decodificación de 51,7 tok/s a 2,0 tok/s según plataforma.
- Nota de rendimiento: la profundidad de 66 capas penaliza la decodificación; en el Galaxy S26 la ruta CPU (12,0 tok/s) supera a la ruta GPU (6,0 tok/s), lo que sugiere problemas de ejecución de la ruta GPU en ese caso.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| litert-community/Falcon-H1-1.5B-Deep-Instruct (esta ficha) | 1.500 M | Híbrida GQA + Mamba2, 66 capas | No disponible (prefill 1-1024) | Falcon LLM License | LiteRT-LM (`.litertlm`) |
| litert-community/Falcon-H1-1.5B-Instruct | 1.500 M (variante estándar) | Híbrida GQA + Mamba2 | No disponible | Falcon LLM License | LiteRT-LM (`.litertlm`) |
| litert-community/Falcon-H1-0.5B-Instruct | 500 M | Híbrida GQA + Mamba2 | No disponible | Falcon LLM License | LiteRT-LM (`.litertlm`) |
| litert-community/Falcon-H1-3B-Instruct | 3.000 M | Híbrida GQA + Mamba2 | No disponible | Falcon LLM License | LiteRT-LM (`.litertlm`) |

Las cuatro variantes comparten receta de conversión y parche, según declara la model card. No hay datos de benchmarks comparativos entre ellas en la información disponible.

## Limitaciones y advertencias

- Botón de atención a la conversación: en litert-lm 0,18.0, reutilizar un mismo Engine para varias conversaciones hace que el runtime arranque una conversación nueva sobre el estado recurrente de la anterior, reutilizando tokens de prompt compartidos sin reiniciar el estado. En la prueba publicada, el modelo respondió en frases completas cuando el system prompt pedía una sola palabra. Se recomienda crear un Engine nuevo por conversación; el primer uso de un Engine no se ve afectado. El arreglo está en LiteRT-LM main desde el 3 de noviembre de 2026 (commit e1f86b05) y en la versión v0.20.0, pero este modelo no se ha probado con Engine compartido en v0.20.0.
- Ruta GPU en Android: la model card remite a "known runtime issues" para el caso de GPU en Android; en el Galaxy S26 la GPU rinde menos que la CPU en decodificación (6,0 frente a 12,0 tok/s).
- Requisito de versión: el archivo necesita litert-lm ≥ 0,15.
- Licencia: la Falcon LLM License (`https://falconllm.tii.ae/falcon-terms-and-conditions.html`) es una licencia "other" con condiciones propias; antes de usarla en producción comercial deben revisarse los términos de uso aceptable.
- Idiomas: no se declara qué idiomas soporta el modelo, por lo que no puede asumirse un rendimiento multilingüe fiable.
- Riesgo de alucinación: no se documentan evaluaciones de alucinación; con 1.500 millones de parámetros y 66 capas es previsible un razonamiento factual limitado en preguntas abiertas.
- Contexto: la ventana máxima no está documentada; las firmas de prefill exportadas cubren hasta 1024 tokens, lo que sugiere un contexto operativo reducido.
- Repositorio sin "likes" y con 1266 descargas en el momento de la consulta: la adopción es modesta y el soporte de la comunidad puede ser limitado.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/litert-community/Falcon-H1-1.5B-Deep-Instruct
- Modelo base: https://huggingface.co/tiiuae/Falcon-H1-1.5B-Deep-Instruct
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Informe de la ficha de compatibilidad en dispositivo: https://github.com/john-rocky/edge-compat/blob/main/cards/falcon-h1-1.5b-deep-instruct-int8/CARD.md
- Issue abierto sobre reutilización de Engine y estado recurrente: https://github.com/google-ai-edge/LiteRT-LM/issues/3165
- Commit del arreglo: https://github.com/google-ai-edge/LiteRT-LM/commit/e1f86b05bf8a731331622a2622440e9f93d9a9f5
- Nota de versión v0.20.0: https://github.com/google-ai-edge/LiteRT-LM/releases/tag/v0.20.0
- Términos de la licencia Falcon: https://falconllm.tii.ae/falcon-terms-and-conditions.html
- Variantes relacionadas: https://huggingface.co/litert-community/Falcon-H1-0.5B-Instruct · https://huggingface.co/litert-community/Falcon-H1-1.5B-Instruct · https://huggingface.co/litert-community/Falcon-H1-3B-Instruct
