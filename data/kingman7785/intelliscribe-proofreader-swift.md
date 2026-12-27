# kingman7785/intelliscribe-proofreader-swift

## Resumen
intelliscribe-proofreader-swift es un modelo de correccion de texto en ingles derivado de facebook/bart-base, desarrollador por el usuario kingman7785 (proyecto IntelliScribe). Parte de la arquitectura encoder-decoder de BART (6 capas de encoder y 3 de decoder) y se ha ajustado (fine-tuning) para devolver una copia corregida del texto recibido, modificando unicamente errores reales.

El modelo esta pensado para ejecutarse en el navegador sobre el procesador del usuario mediante ONNX Runtime Web (WebAssembly), con pesos exportados a ONNX e cuantizados a int8. De este modo, el texto que se revisa no sale del dispositivo y no se requiere GPU ni servidor. Su caso de uso principal es la revision ortografica y gramatical de redacciones de estudiantes dentro de la aplicacion IntelliScribe.

Su relevancia radica en la combinacion de un tamano reducido (repo de 0,2 GB en total), licencia permisiva Apache-2.0 y ejecucion completamente local en cliente. No obstante, el propio autor advierte de que las tres piezas ONNX se cargan mediante codigo propio de IntelliScribe, por lo que no es un pipeline drop-in de transformers.js.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (BART: 6 capas de encoder, 3 de decoder) |
| Parametros totales | No disponible (modelo base facebook/bart-base; el repo ocupa 0,2 GB con pesos int8) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (la aplicacion envia fragmentos cortos de texto) |
| Tipos de cuantizacion | int8 (encoder y decoder en int8; embedding en ONNX sin cuantizar) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (embed.onnx, encoder_int8.onnx, decoder_int8.onnx) y tokenizer.json |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura BART-base de facebook/bart-base, un transformer encoder-decoder con 6 bloques de encoder y 3 de decoder, ajustado para la tarea de prueba de correccion (proofreading): recibe un texto y devuelve una version corregida. Tras el fine-tuning se exporto a ONNX con cuantizacion int8 en encoder y decoder (38,8 MB el modulo de embedding, 51,4 MB el encoder int8 y 69,9 MB el decoder int8).

El autor indica que no se empleo texto real de estudiantes en el entrenamiento. Los datos se construyeron sinteticamente: texto limpio de C4 `en` (split de validacion, ODC-BY 1.0) al que se anadieron errores mediante codigo propio y un pequeno modelo SmolLM2-360M; correcciones generadas por Gemma 4 26B y por un Qwen2.5-1.5B-Instruct ajustado por el autor; y parrafos con estilo de estudiante generados por modelos docente como Gemma 4 E4B y Qwen2.5-14B-Instruct. Todos los modelos auxiliares citados se distribuyen con licencia Apache-2.0. No se detallan el numero de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades
- Correccion de texto en ingles: devuelve una copia corregida de la entrada modificando solo errores reales.
- Deteccion de errores gramaticales y ortograficos en redacciones de estudiante (tarea de proofreading).
- Ejecucion local en navegador via ONNX Runtime Web (WebAssembly) sobre CPU, sin servidor.
- Integracion en aplicacion propia con filtros de seguridad y un comprobador basado en reglas que prioriza en caso de solapamiento.
- Revision por fragmentos cortos: la aplicacion envia un pasaje cada vez y valida la respuesta palabra a palabra contra una copia del texto.
- Capacidad multimodal: no (modelo solo de texto).
- Tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.

## Casos de uso
- Revision de redacciones escolares en navegador: la aplicacion envia fragmentos breves y el modelo devuelve una version corregida que el estudiante acepta clic a clic, con los datos permaneciendo en el dispositivo.
- Privacidad en correccion de textos sensibles: al ejecutarse en WebAssembly sobre CPU local, no hay envio de contenido a servidores, lo que encaja con entornos educativos con requisitos de privacidad.
- Asistente de escritura en aplicaciones web ligeras: un editor puede invocar el modelo para obtener sugerencias puntuales de ortografia y gramatica en ingles sin dependencia de API externa.
- Correccion offline en dispositivos con recursos limitados: modelos de ~0,2 GB y ejecucion CPU permiten incluir la correccion en portatiles modestos o sistemas sin GPU.
- Filtro previo en pipelines de correccion: puede combinarse con el comprobador basado en reglas del autor, que resuelve solapamientos, para reducir falsos positivos en produccion.
- Evaluacion y generacion de conjuntos sinteticos de errores: el planteamiento de inyeccion de errores del autor puede reutilizarse para entrenar o validar otros correctores en ingles.
- Uso como componente en prueba de concepto de edicion asistida para estudiantes no nativos, siempre que se acepte el idioma ingles y el preaviso de errores residuales.

## Benchmarks y rendimiento
Resultados publicados por el autor en sus propios conjuntos de prueba de IntelliScribe (comando `npm run bench:all`), con el comprobador basado en reglas por delante del modelo y un ajuste de "calmness" de -2:

| Metrica | Resultado |
|---|---|
| Errores plantados detectados | 84,4% de 553 errores en 4 conjuntos ciegos de parrafos (76,3% con la correccion correcta) |
| Oracion correctas dificiles modificadas | 3 de 98 |
| Oraciones correctas cotidianas modificadas | 25 de 638 |
| Oraciones correctas cotidianas modificadas (segundo conjunto) | 0 de 80 |

Estos numeros proceden de conjuntos propios del autor y no constituyen comparativa con otros productos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no aplica en modo navegador; la inferencia se realiza en CPU via WebAssembly. Los pesos int8 suman aproximadamente 160 MB (embedding 38,8 MB + encoder 51,4 MB + decoder 69,9 MB).
- GPU recomendadas: no disponibles ni necesarias para el uso previsto en navegador.
- Cabida en GPU consumer: no aplica; el despliegue objetivo es CPU.
- Opciones de despliegue: ONNX Runtime Web en IntelliScribe; el autor advierte que las tres piezas ONNX se cargan con codigo propio y no con un pipeline directo de transformers.js.
- Latencia y throughput estimados: no disponibles.
- Memoria del repositorio completo: 0,2 GB.

## Comparativa con modelos similares
| Modelo | Arquitectura | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| intelliscribe-proofreader-swift | BART-base (6 enc + 3 dec), int8 ONNX | No disponible | 84,4% deteccion en conjuntos propios del autor | Apache-2.0 | ONNX en HF, integracion solo en IntelliScribe |
| facebook/bart-base | BART-base | 1024 tokens (por la arquitectura BART; no detallado en la ficha) | No disponible | Apache-2.0 | Hugging Face, transformers |
| HuggingFaceTB/SmolLM2-360M | Causal LM pequeno | No disponible | No disponible | Apache-2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | Causal LM | No disponible | No disponible | Apache-2.0 | Hugging Face |

La comparativa directa es limitada: los modelos auxiliares citados por el autor son modelos generalistas usados en la generacion de datos, no correctores especializados con benchmark publico comparable.

## Limitaciones y advertencias
- Solo soporta ingles; no hay indicacion de otros idiomas.
- No es un pipeline drop-in de transformers.js: requiere el cargador propio de IntelliScribe.
- Datos de entrenamiento completamente sinteticos (sin redaccion real de estudiantes), por lo que pueden existir sesgos de dominio frente a textos reales.
- Riesgo de alucinacion y de correcciones innecesarias: el autor reporta 3 cambios en 98 frases correctas dificiles y 25 en 638 frases cotidianas correctas.
- No se ofrece benchmark independiente; las metricas son del propio autor y no comparables con otros productos.
- Distancia de contexto y manejo de textos largos: no disponibles; la aplicacion envia fragmentos breves, por lo que su comportamiento con pasajes largos es desconocido.
- Licencia Apache-2.0: uso comercial permitido siempre que se mantengan los creditos y se cumpla el aviso de atribucion.
- Conviene combinar con el comprobador basado en reglas y filtros de seguridad, tal como hace el autor, para reducir falsos positivos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/kingman7785/intelliscribe-proofreader-swift
- Modelo base: https://huggingface.co/facebook/bart-base
- Modelos auxiliares citados: https://huggingface.co/HuggingFaceTB/SmolLM2-360M y https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct (y Qwen2.5-14B-Instruct)
- Repositorio IntelliScribe (mencionado en la model card): no disponible URL directa en la informacion proporcionada.
