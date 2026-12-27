# eyupcanakman/esp32-experts-33m

## Resumen

`esp32-experts-33m` es un modelo de lenguaje de tipo TinyStories desarrollado por Eyüp Can Akman, disenado especificamente para ejecutarse en un microcontrolador ESP32-WROOM-32 convencional. El modelo utiliza una arquitectura híbrida de tipo transformer con bloques al estilo llama2.c, donde una parte reducida de los parametros (221.892) se ejecuta directamente en el chip y el resto (33.554.432) se organiza como cuatro bancos de 65.536 expertos de una unidad cada uno, alojados en un servidor accesible por WiFi. El chip realiza el enrutamiento y todos los calculos sobre los pesos recibidos.

Con una ventana de contexto de 128 tokens y un vocabulario de 512 piezas (tokenizador llama2.c SentencePiece), el modelo genera historias infantiles cortas en ingles entrenadas sobre el conjunto de datos TinyStories. Su relevancia radica en que demuestra que un microcontrolador de bajo coste puede ejecutar inferencia de un modelo de lenguaje de 33,8 millones de parametros con decodificacion delegada a un servidor domestico, alcanzando 29,05 tokens por segundo en int8 sobre WiFi. La perdida de validacion sobre las 72.839 ventanas de TinyStories es de 0,8352 en coma flotante y 0,845 con los formatos numericos del chip.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo llama2.c con mezcla de expertos (MoE) y claves de producto |
| Parametros totales | 33.743.552 |
| Parametros activos | 221.892 en el chip; 33.554.432 en bancos de expertos (4 bancos de 65.536 expertos de 1 unidad) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | int8 (pesos y claves), bf16 (cache de atencion), fp32 (pesos de placa); expertos en 4 bits con escalas fp16 |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch), bin (firmware y bancos de servidor) |

## Arquitectura y entrenamiento

El modelo consta de cinco bloques al estilo llama2.c con anchura 64, 8 cabezas de atencion y 4 cabezas de clave-valor. Las capas 2 a 5 disponen cada una de un feed-forward de 64 unidades ocultas en el chip mas un banco de expertos. Los 65.536 expertos se nombran mediante pares de subclaves de 256 (claves de producto, tecnica de Lample et al., 2019), con enrutamiento por similitud coseno y temperatura aprendida: se seleccionan los 32 mejores por mitad y despues los 64 mejores de la rejilla 32 x 32. Las cuatro capas de expertos enrutan desde el estado normalizado que entra en el bloque 2, lo que permite una sola peticion por token al servidor, y los expertos de cada capa actuan sobre la entrada propia de esa capa.

El entrenamiento se realizo durante 100.000 pasos de 512 x 128 tokens (6.550 millones de tokens) con AdamW, tasa de aprendizaje 1e-3 con calentamiento y decaimiento coseno, sobre una Colab T4. El conjunto de datos es roneneldan/TinyStories. La cabeza de salida está atada a las incrustaciones de tokens, por lo que la carga de los pesos debe hacerse con `strict=False`.

## Capacidades

- Generacion de texto: historias infantiles cortas y simples en ingles, al estilo de cualquier modelo TinyStories.
- Razonamiento limitado al dominio de TinyStories (narrativa infantil breve).
- No dispone de soporte documentado de tool calling ni de function calling.
- No dispone de soporte documentado de agentes ni de razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles unicamente.
- Decodificacion por token con enrutamiento remoto: cada token requiere una peticion al servidor que aloja los bancos de expertos.
- Ejecucion en microcontrolador ESP32-WROOM-32 con aritmetica propia del chip.

## Casos de uso

- Demo educativa de inferencia de LLM en microcontroladores: el modelo permite mostrar en un aula o taller como un ESP32 ejecuta un transformer de 33,8 millones de parametros delegando los expertos a un servidor, con velocidad de 29,05 tok/s en int8.
- Generacion de historias infantiles en dispositivos empotrados: el chip puede generar cuentos cortos en ingles de forma interactiva con una latencia aceptable para aplicaciones de narrativa sencilla.
- Investigacion sobre arquitecturas MoE con claves de producto: el modelo sirve como banco de pruebas reproducible para estudiar enrutamiento por similitud coseno y seleccion top-k sobre rejillas de subclaves.
- Prototipado de sistemas cliente-servidor para LLM: permite evaluar el coste de una peticion por token sobre WiFi domestica y comparar formatos numericos (int8 frente a fp32) en el chip.
- Docencia de cuantizacion y formatos de peso: los ficheros de firmware y los bancos de expertos (4 bits con escalas fp16) ofrecen un ejemplo concreto de cuantizacion mixta en produccion.
- Pruebas de validacion de firmware: los ficheros `*_expected.json` permiten verificar que el chip produce exactamente los 256 tokens esperados para el prompt integrado, util en pipelines de CI de firmware.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Perdida de validacion, TinyStories, ventana 128, 72.839 ventanas (float) | 0,8352 |
| Perdida de validacion con los formatos numericos del chip | 0,845 |
| Modelo denso del doble del tamano del chip, misma receta | 1,1157 |
| stories260K en las mismas ventanas | 1,3028 |
| Velocidad en ESP32-WROOM-32 sobre WiFi domestica (int8) | 29,05 tok/s |
| Velocidad en ESP32-WROOM-32 sobre WiFi domestica (fp32) | 18,12 tok/s |
| stories260K en el mismo firmware (int8 / fp32) | 28,04 / 16,77 tok/s |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otras pruebas estandar.

## Requisitos de hardware

- Microcontrolador: ESP32-WROOM-32, con 221.892 parametros en el chip.
- Servidor de expertos: necesario para cada token; aloja los cuatro bancos `bank4_l1..4.bin` (65.536 registros de 68 bytes por capa de expertos). Sin los bancos el chip no puede ejecutar el modelo.
- Firmware: `g1_final.bin` (int8 con cache bf16, grabar en 0x110000), `g1_final_kv8.bin` (cache int8) y `g1_final_f32.bin` (pesos fp32).
- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible; el entrenamiento se realizo en una Colab T4.
- Opciones de despliegue: firmware propio en el ESP32 y servidor de bancos de expertos; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en el chip.
- Latencia y throughput: 29,05 tok/s en int8 y 18,12 tok/s en fp32 sobre WiFi domestica; la latencia por token no está desglosada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perdida de validacion (TinyStories) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| esp32-experts-33m | 33,8 M (221.892 en chip, 33,55 M en expertos) | 128 tokens | 0,8352 (float), 0,845 (formato chip) | MIT | Hugging Face + firmware + servidor |
| stories260K (llama2.c) | 260 K | No disponible | 1,3028 | No disponible | Repositorio llama2.c |
| Modelo denso del doble del tamano del chip | No disponible | No disponible | 1,1157 | No disponible | No disponible |

## Limitaciones y advertencias

- Solo genera historias infantiles cortas y simples en ingles, como cualquier modelo TinyStories.
- Requiere el servidor de bancos de expertos para cada token; sin los bancos el chip no puede ejecutar el modelo.
- Ventana de contexto muy reducida (128 tokens).
- Vocabulario de solo 512 piezas, lo que limita la expresividad y el vocabulario efectivo.
- Riesgo de alucinacion inherente a modelos de este tamano y dominio.
- Sesgos: no documentados en la informacion disponible.
- La cabeza de salida está atada a las incrustaciones, por lo que la carga con `strict=True` fallara.
- Licencia MIT: permite uso comercial, pero el autor no documenta garantias ni soporte.
- Repositorio recien creado (0 descargas, 0 likes) sin validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eyupcanakman/esp32-experts-33m
- Articulo y demo en navegador: https://lab.eyupcanakman.com/esp32llm/
- Codigo, firmware y registros: https://github.com/eyupcanakman/ai-ml-lab/tree/main/esp32
- Conjunto de datos TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
