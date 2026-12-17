# jmclean/esp32-bard-lite

## Resumen

ESP32 Bard Lite es un transformer decoder-only de 2,9 millones de parametros (1,1 millones en el nucleo) desarrollado por Justin McLean y entrenado desde cero sobre las obras completas de William Shakespeare. Su proposito es demostrar que un modelo de lenguaje generativo puede ejecutarse integramente en un microcontrolador ESP32-S3 (concretamente una placa M5Stack CoreS3 con 8 MB de PSRAM), escribiendo escenas teatrales inventadas a unos 23 tokens por segundo con pesos cuantizados a 4 bits (1,5 MB en dispositivo).

El modelo emplea una arquitectura compacta de 6 capas con anchura 96, 4 cabezas de atencion, embeddings por capa de anchura 128, SwiGLU y posiciones RoPE, con un tokenizador BPE a nivel de byte de 2.048 tokens y una ventana de contexto de 256 tokens. Es relevante como referencia practica de inferencia en el extremo (edge) para modelos de lenguaje: muestra el ciclo completo de entrenamiento, cuantizacion consciente de cuantizacion (QAT) e implementacion en firmware para un microcontrolador con recursos muy limitados.

No esta pensado para precision factual ni para uso en produccion: su interes es educativo y de demostracion de tecnicas de compresion y despliegue en hardware embebido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con embeddings por capa, SwiGLU, RoPE |
| Parametros totales | 2,9 millones (1,1 millones en el nucleo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | 4 bits (pesos en dispositivo); pesos completos en safetensors para fine-tuning |
| Idiomas soportados | Ingles (Early Modern English) |
| Licencia | MIT |
| Formato de pesos | `model.bin` (4 bits, 1,5 MB) y `bard-lite.safetensors` (precision completa, 11 MB) |

Especificaciones adicionales: 6 capas transformer, anchura 96, 4 cabezas de atencion, embeddings por capa de anchura 128, cabeza de salida atada al embedding de tokens, vocabulario de 2.048 tokens (BPE a nivel de byte).

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 6 capas con anchura 96 y 4 cabezas de atencion. Incorpora embeddings por capa de anchura 128 (en lugar de un unico embedding de entrada), feed-forward SwiGLU, codificacion posicional RoPE y una cabeza de salida atada al embedding de tokens. El tokenizador es un BPE a nivel de byte con 2.048 tokens aprendidos de las propias obras. El objetivo de entrenamiento es entropia cruzada de prediccion del siguiente token.

Los datos provienen de las obras completas de Shakespeare de Project Gutenberg (ebook 100, dominio publico). El pipeline de conversion conserva 29.711 parlamentos de 928 hablantes (4,4 MB), descartando portadas, listas de reparto, encabezados de acto y escena, acotaciones, sonetos y poemas, y la licencia de Gutenberg; normaliza comillas tipograficas, guiones y letras acentuadas a ASCII. Los textos se trocean en fragmentos de unos 600 caracteres terminados en token de fin de texto, sumando 1,5 millones de tokens; el ultimo 5 % (The Winter's Tale y parte de The Two Noble Kinsmen) se reserva para validacion.

El entrenamiento parte de pesos aleatorios durante 1.600 pasos (batch 16 x 256 tokens, aproximadamente 4 pasadas sobre los datos; AdamW, learning rate 1e-3 con 100 pasos de warmup y decaimiento coseno). Una ejecucion de 5.000 pasos mostro que la perdida en validacion era mejor hacia los 1.500 pasos y empeoraba despues por memorizacion, por lo que se detiene en 1.600. Los ultimos 300 pasos aplican cuantizacion consciente de cuantizacion (QAT): el forward y el backward usan los pesos redondeados a 4 bits tal como estaran en el dispositivo, mientras las actualizaciones se aplican a los pesos en precision completa. El entrenamiento completo lleva unos 4 minutos en un Apple M3 (PyTorch con MPS).

## Capacidades

- Generacion de texto autoregresiva en ingles de epoca moderna temprana (Early Modern English), con formato de escena teatral: nombre del hablante y dos puntos, lineas de dialogo, linea en blanco y siguiente hablante.
- Arranque desde el token de fin de texto, generando escenas de hasta 256 tokens.
- Inferencia en microcontrolador ESP32-S3 (M5Stack CoreS3) con 8 MB de PSRAM, a unos 23 tokens por segundo.
- Salida por USB como teclado HID: la placa escribe la escena en un ordenador a medida que el modelo la genera.
- No dispone de tool calling, function calling, soporte de agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue: no disponible; solo ingles.

## Casos de uso

- Demostracion educativa de inferencia LLM en microcontrolador: el modelo permite mostrar en una placa ESP32-S3 el ciclo completo de tokenizacion, forward pass cuantizado a 4 bits y decodificacion autoregresiva, con un coste de memoria de 1,5 MB de pesos.
- Generacion de escenas shakespearianas ficticias para entretenimiento: arrancando desde el token de fin de texto y con temperatura 0,8 y top-k 40, produce dialogos con estructura de obra teatral para demos y talleres.
- Prueba de concepto de teclado HID generativo: la M5Stack CoreS3 actua como periferico USB que escribe texto generado en un ordenador, util para instalaciones interactivas o exposiciones.
- Referencia para tecnicas de cuantizacion en edge: el entrenamiento con QAT en los ultimos 300 pasos y la exportacion a 4 bits sirven como plantilla reproducible para otros modelos que deban caber en PSRAM de 8 MB.
- Estudio de overfitting y memorizacion en modelos pequenos: el autor documenta que la perdida de validacion empeora tras unos 1.500 pasos, lo que convierte el modelo en un caso practico para analizar el equilibrio entre pasadas sobre datos y generalizacion.
- Evaluacion de calidad de generacion con metricas simples: el repositorio reporta metricas como porcentaje de palabras fuera del corpus (3,6 %) y ausencia de copia literal (ninguna de 1.516 secuencias de 8 palabras aparece en las obras), utiles como ejercicio de evaluacion en modelos de juguete.
- Fine-tuning experimental: los pesos en precision completa (`bard-lite.safetensors`, 11 MB) permiten reentrenar o adaptar el modelo a otro corpus pequeno con `training/weights.py` como punto de partida.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Perdida en validacion (held-out) | 3,99 |
| Perplejidad en validacion | 54 |
| Palabras fuera del corpus (12 escenas, 1.523 palabras) | 3,6 % (frente al 10 % de una primera version entrenada con tiny Shakespeare) |
| Copia literal (secuencias de 8 palabras) | 0 de 1.516 aparecen en las obras |
| Velocidad en dispositivo (ESP32-S3) | ~23 tokens/s |
| Tamano en dispositivo (4 bits) | 1,5 MB |
| Tiempo de entrenamiento | ~4 minutos en Apple M3 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Inferencia en dispositivo: ESP32-S3 con 8 MB de PSRAM (M5Stack CoreS3). Los pesos a 4 bits ocupan 1,5 MB y se flashean en la direccion 0x5A0000.
- Inferencia en ordenador: el modelo es lo bastante pequeno (11 MB en precision completa) para ejecutarse en CPU sin GPU; el demo en navegador usa el mismo fichero de modelo y la misma aritmetica.
- GPU recomendadas: no aplica; no se requiere GPU para inferencia ni para el entrenamiento (4 minutos en Apple M3 con MPS).
- Cabe en cualquier GPU de consumo e incluso en CPU; no hay requisitos de VRAM relevantes.
- Opciones de despliegue: firmware ESP32 via PlatformIO (`pio run -t upload_model` y `pio run -t upload` desde la carpeta `firmware/`), demo en navegador en Hugging Face Spaces, y ejecucion en PyTorch para fine-tuning.
- Latencia y throughput: unos 23 tokens por segundo en el ESP32-S3; no se reportan cifras para ordenador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| ESP32 Bard Lite | 2,9 M (1,1 M nucleo) | 256 tokens | MIT | ESP32-S3, navegador, PyTorch | Entrenado en Shakespeare; 4 bits en dispositivo |
| tiny Shakespeare (referencia del autor) | no disponible | no disponible | no disponible | no disponible | Version previa con una cuarta parte de texto; 10 % de palabras fuera del corpus |
| Modelos LLM de proposito general (p. ej. familias de 1-3 B) | orden de miles de millones | miles de tokens | variable | GPU/CPU | No comparables en recursos: no caben en un ESP32-S3 |

No se dispone de datos publicados de otros modelos de lenguaje para microcontroladores en la informacion proporcionada; la comparativa se limita a la version previa mencionada por el autor y a la diferencia de escala frente a LLM convencionales.

## Limitaciones y advertencias

- Las escenas dejan de tener sentido a partir de una o dos frases: las lineas suenan plausibles, pero el significado se dispersa.
- Aproximadamente una palabra de cada 30 (3,6 %) no existe en Shakespeare, y los nombres propios se mezclan entre si.
- Personajes de obras distintas aparecen en la misma escena.
- Refleja el lenguaje y las actitudes de las obras, de hacia 1600.
- No es apto para citas, apuntes de estudio ni para texto presentado como autentico de Shakespeare.
- Contexto muy limitado (256 tokens), lo que restringe la coherencia a escenas cortas.
- Solo ingles de epoca moderna temprana; no hay soporte multilingue.
- Licencia MIT: permite uso comercial, pero el modelo no es fiable para tareas que requieran precision factual.
- Recomendacion del autor: temperatura 0,8 y top-k 40 (los ajustes del dispositivo).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jmclean/esp32-bard-lite
- Repositorio del modelo: https://github.com/justinmclean/esp32-bard-lite
- Codigo de inferencia (fork): https://github.com/justinmclean/esp32-ai
- Codigo de inferencia original: https://github.com/slvDev/esp32-ai
- Demo en navegador: https://huggingface.co/spaces/jmclean/esp32-bard-lite-demo
- Corpus de origen (Project Gutenberg, ebook 100): https://www.gutenberg.org/ebooks/100
