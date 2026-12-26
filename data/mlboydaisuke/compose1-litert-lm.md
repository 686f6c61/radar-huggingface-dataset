# mlboydaisuke/compose1-LiteRT-LM

## Resumen
Compose1 — LiteRT-LM es una conversion cuantizada del modelo opencompose/compose1, un transformer de arquitectura Llama con 123 millones de parametros entrenado desde cero por el equipo de opencompose para generar respuestas breves de una o dos frases. El autor de esta version, mlboydaisuke, lo ha empaquetado en el formato `.litertlm` de LiteRT-LM (Google AI Edge) con cuantizacion dinamica int8, orientado a inferencia on-device en moviles y portatiles.

El archivo resultante, `compose1_int8.litertlm`, ocupa 127,8 MB (0,3 GB de repositorio) y destaca por su verificacion de fidelidad frente al modelo original en float32: 14 de 16 respuestas coinciden literalmente en CPU x86 y 3 de 4 en CPU movil. Su relevancia actual reside en demostrar un flujo completo de conversion de un modelo base a LiteRT-LM funcionando en CPU y GPU de telefonos Android (Pixel 8a, Galaxy S26), con metricas de velocidad publicadas.

Se trata de un experimento tecnico de cuantizacion y despliegue, no de un modelo de proposito general: el propio autor advierte de que el modelo base es diminuto y entrenado con un presupuesto de tokens reducido, y que sus respuestas son fluidas pero con frecuencia incorrectas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (modelo base opencompose/compose1) |
| Parametros totales | 123 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens en el modelo original; LiteRT-LM fija por defecto 4.096 tokens en este archivo |
| Tipos de cuantizacion | int8 dinamico (simetrico, por canal) con receta `dynamic_wi8_afp32` de ai-edge-quantizer 0.9.0 (pesos int8, activaciones float32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`), archivo unico de 127.819.312 bytes |

## Arquitectura y entrenamiento
El modelo base es un transformer autoregresivo de arquitectura Llama con 123 millones de parametros, entrenado desde cero por opencompose para producir respuestas cortas de una o dos frases. La version LiteRT-LM conserva el grafo del modelo base y aplica cuantizacion dinamica int8 a todos los operadores totalmente conectados: los 85 operadores FC del grafo de decodificacion usan activaciones float32 y pesos int8 para calculo entero hibrido en CPU. El tokenizador y la configuracion del modelo base (cabecera ChatML) se preservan; el autor verifica que el `tokenizer.json` extraido coincide byte a byte con el de la revision `032fbc447375c6024f6ed4b9060d219dc00986d5` de opencompose/compose1.

Sobre el entrenamiento del modelo base no se publican en esta ficha datos de tokens, composicion del dataset ni uso de RLHF/DPO; el autor indica unicamente que el presupuesto de tokens fue reducido. Como innovacion de despliegue, la conversion emplea la receta `dynamic_wi8_afp32` de ai-edge-quantizer 0.9.0 y sustituye una version anterior solo de pesos (`compose1_weight-only-int8.litertlm`) que fallaba con un segmentation fault en el backend GPU de un Pixel 8a. La validacion se hace por fidelidad exacta de texto frente al modelo float32, re-tokenizando las divergencias y comprobando el rango del token discrepante en los logits originales.

## Capacidades
- Generacion de texto breve en ingles, orientada a respuestas de una o dos frases a preguntas cortas.
- Inferencia on-device en CPU y GPU via LiteRT-LM, tanto en Android (Pixel 8a, Galaxy S26) como en macOS ARM64 y Linux x86.
- Aplicacion automatica del formato ChatML al pasar una pregunta plana a `--input_prompt`.
- Decodificacion codiciosa (top-k 1) es la configuracion validada; no hay datos sobre decodificacion especulativa.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Vision, audio o modo thinking: no disponible.
- Capacidades multilingues: no disponible (solo se documentan prompts en ingles).

## Casos de uso
- Prototipado de pipelines LiteRT-LM: sirve como modelo de referencia de baja huella (127,8 MB) para validar que la herramienta `litert_lm_main`, la API Python `litert-lm-api` y los delegates CPU/GPU funcionan en un dispositivo antes de desplegar modelos mayores.
- Asistente de respuestas cortas en movil Android: con 44,68 tokens/s de decodificacion en la CPU de un Galaxy S26, es viable para respuestas de una frase en escenarios de bajo consumo, siempre que la exactitud no sea critica.
- Test de regresion de cuantizacion: el autor publica un metodo reproducible (16 prompts, comparacion de texto y de tokens frente a float32) que puede reutilizarse para certificar futuras conversiones int8 de otros modelos pequenos.
- Generacion de texto en portatiles sin GPU dedicada: se ejecuta en CPU de Apple Silicon y de Intel Xeon/Core Ultra con 128 tokens maximos por respuesta, dentro de un consumo de memoria de cientos de megabytes.
- Ejemplo docente de despliegue edge: demuestra el ciclo completo descarga, cuantizacion, empaquetado `.litertlm` y ejecucion en terminal en un solo archivo.
- Base para fine-tuning experimental en dominios de frases cortas: al tener 123M de parametros y licencia Apache 2.0, puede ajustarse con datos propios para tareas de respuesta breve, aunque el modelo base parte de un presupuesto de entrenamiento limitado.
- Pruebas de backend GPU en Android: el GPU delegate de LiteRT-LM v0.19.0 procesa los 503 nodos de `prefill_128` y los 482 nodos de `decode` en este archivo, lo que lo convierte en un caso de prueba de correctitud del delegate.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos numericos son de fidelidad y velocidad:

| Prueba | Entorno | Resultado |
|---|---|---|
| Fidelidad vs float32 (16 prompts) | Linux, Intel Core Ultra 9 386H, `litert-lm-api` 0.18.0, 3 procesos | 14/16 coincidencias en cada proceso ("neighbor" y "rain" difieren) |
| Fidelidad vs float32 (16 prompts) | Linux, Intel Xeon Platinum 8488C, `litert-lm-api` 0.18.0, 3 procesos | 14/16 coincidencias ("map" y "rain" difieren) |
| Fidelidad vs float32 (4 prompts) | Pixel 8a y Galaxy S26, CPU, LiteRT-LM v0.19.0 | 3/4 coincidencias; 4/4 frente a la salida de Mac CPU |
| Fidelidad vs float32 (1 prompt, "map") | Pixel 8a y Galaxy S26, GPU, LiteRT-LM v0.19.0 | Coincidencia exacta con float32 |
| Velocidad | Galaxy S26, CPU, `litert_lm_main`, 2026-12-08 | Prefill: 166 tokens a 750,53 tokens/s; decodificacion: 63 tokens a 44,68 tokens/s |

## Requisitos de hardware
- VRAM/RAM estimada: el archivo pesa 127,8 MB; en CPU se usa memoria del sistema, y en GPU el delegate necesita asignar los pesos int8 y las activaciones float32 (no se publica el pico de memoria).
- GPU recomendadas: no se documentan modelos de GPU de escritorio; solo se verifico el GPU delegate en Pixel 8a y Galaxy S26 con LiteRT-LM v0.19.0.
- Cabe en cualquier GPU consumer por tamano, aunque no hay validacion publicada en RTX, A100 ni H100.
- Opciones de despliegue documentadas: `litert_lm_main` v0.19.0 (macOS ARM64, Linux, Android) y la API Python `litert-lm-api` 0.18.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 750,53 tokens/s de prefill y 44,68 tokens/s de decodificacion en CPU de Galaxy S26; sin datos de GPU, NPU ni iPhone (no probados).

## Comparativa con modelos similares
No se dispone en la informacion proporcionada de rendimiento comparable con otros modelos de 123M cuantizados a int8 en LiteRT-LM ni del modelo base en benchmarks estandar. La unica referencia interna es la version anterior del propio archivo:

| Version | Tamanos | Fidelidad | Backend GPU | Licencia |
|---|---|---|---|---|
| Compose1 — LiteRT-LM (`dynamic_wi8_afp32`) | 127.819.312 bytes | 14/16 en Linux x86; 3/4 en Android CPU | Funciona en Pixel 8a y Galaxy S26 | Apache 2.0 |
| `compose1_weight-only-int8.litertlm` (descartado) | no disponible | 16/16 en Linux | Segmentation fault en Pixel 8a | Apache 2.0 |
| opencompose/compose1 (float32 original) | no disponible | Referencia | No aplica | Apache 2.0 (heredada) |

## Limitaciones y advertencias
- El modelo base es diminuto y entrenado con un presupuesto de tokens reducido: las respuestas son fluidas pero frecuentemente inexactas, como demuestra la respuesta de ejemplo sobre mapas que repite la palabra "transportation" tres veces.
- El contexto real del modelo es de 512 tokens; los 4.096 configurados en LiteRT-LM son un valor por defecto no validado. El comportamiento cerca o por encima de 512 tokens de contexto total no se ha comprobado.
- Si LiteRT-LM devuelve `RESOURCE_EXHAUSTED`, hay que acortar el prompt o abrir una conversacion nueva; con LiteRT-LM 0.19.1 y otro modelo pequeno, dos mensajes cortos en la misma conversacion fallaron tras ese error.
- No probado: chat multi-turno, NPU, iPhone y GPU de otros dispositivos.
- Sesgos conocidos: no disponible; no se publica analisis de sesgos ni composicion del dataset.
- Riesgo de alucinacion: alto, por el tamano del modelo y el escaso presupuesto de entrenamiento; no usar en tareas donde la exactitud factual sea critica.
- Idiomas: no disponible; las pruebas solo cubren prompts en ingles.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base puede arrastrar condiciones propias; conviene verificar la ficha de opencompose/compose1 para el derivado.
- La ficha no documenta el entorno de conversion de forma completa y las velocidades estan en fase de ajuste segun el autor.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/compose1-LiteRT-LM
- Modelo base: https://huggingface.co/opencompose/compose1
- Revision del modelo base usada: https://huggingface.co/opencompose/compose1/tree/032fbc447375c6024f6ed4b9060d219dc00986d5
- LiteRT-LM (Google AI Edge): https://github.com/google-ai-edge/LiteRT-LM
- Release v0.19.0 de LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM/releases/download/v0.19.0/litert_lm_main.macos_arm64
