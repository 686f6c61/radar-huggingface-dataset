# jmclean/esp32-word-predictor

## Resumen

ESP32 Word Predictor es un modelo de prediccion de siguiente palabra a nivel de palabra desarrollado por Justin McLean, disenado especificamente para ejecutarse en microcontroladores ESP32-S3 (en concreto, la placa M5Stack CoreS3 con pantalla tactil). El modelo implementa un LSTM de una sola capa con 1,36 millones de pesos y un vocabulario de 10.000 palabras, pensado para ofrecer una barra de cinco sugerencias de siguiente palabra similar a la de un teclado de movil, completamente en el chip y sin conexion a la nube.

La relevancia de este modelo radica en su caracter de inferencia en el borde (edge): con cuantizacion a 8 bits ocupa 1,5 MB y sugiere palabras en aproximadamente 70 ms en un ESP32-S3 a 240 MHz, lo que permite ahorrar dos tercios de las pulsaciones al escribir frases cotidianas. El modelo esta entrenado con el dataset SODA (dialogos cotidianos) y adaptado al ingles australiano en cuanto a ortografia y nombres propios.

No es un modelo de proposito general: no genera texto libre ni conoce hechos, sino que unicamente clasifica y ordena las palabras mas probables a continuacion de una secuencia dada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM de una capa con tabla de palabras compartida entre entrada y salida |
| Parametros totales | 1.357.362 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (operacion palabra a palabra con estado oculto recurrente) |
| Tipos de cuantizacion | int8 (redondeo a 8 bits por fila); pesos completos en safetensors |
| Idiomas soportados | ingles (australiano) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (precisión completa, 5,4 MB) y `words.bin` (dispositivo, 1,5 MB) |

## Arquitectura y entrenamiento

El modelo es un LSTM a nivel de palabra: cada palabra se representa con un vector de 96 dimensiones, pasa por una capa LSTM de 256 unidades, se proyecta de vuelta a 96 dimensiones y se puntua contra la misma tabla de palabras (10.000 entradas) mas un sesgo por palabra. La tabla de palabras es compartida entre entrada y salida y concentra 960.192 de los 1.357.362 pesos totales. El vocabulario incluye dos identificadores adicionales: inicio de frase (10.000) y palabra desconocida (10.001).

El entrenamiento se realizo con prediccion de siguiente palabra durante 10.000 pasos, con lotes de 256 x 32 palabras, optimizador AdamW, tasa de aprendizaje 3e-3 con 200 pasos de calentamiento, decaimiento de peso 0,01 y reduccion a la mitad cuando la validacion no mejoraba. Los datos provienen de SODA (146.000 dialogos cotidianos, 17,6 millones de palabras, en minusculas), complementados con 14.885 frases con lugares australianos extraidas de un shard de FineWeb y con nombres propios de NSW sustituidos en la mitad de las frases que contenian nombres. El entrenamiento completo llevo 23 minutos en un Apple M3 con PyTorch y MPS.

## Capacidades

- Prediccion de siguiente palabra: tras cada palabra sugiere las cinco mas probables.
- Filtrado por prefijo: al escribir letras, la barra se reduce a palabras que empiezan por ese prefijo sin volver a ejecutar el modelo.
- Vocabulario de 10.000 palabras con ortografia y palabras australianas (colour, mum, rubbish, holiday).
- Nombres propios: se ofrecen solo tras escribir dos de sus letras.
- Ejecucion completamente local en ESP32-S3 con 8 MB de PSRAM.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto libre.

## Casos de uso

- Teclados de dispositivos empotrados: integrar la barra de sugerencias en una pantalla tactil pequena (M5Stack CoreS3) para reducir pulsaciones al escribir mensajes o comandos, con inferencia local y sin red.
- Interfaces de acceso para usuarios con movilidad reducida: al ahorrar hasta un 68% de pulsaciones en frases cotidianas, el modelo facilita la escritura en dispositivos con teclados pequenos o incomodos.
- Terminales de campo sin conectividad: dispositivos de mano para registro de datos en entornos sin cobertura, donde la prediccion local evita depender de servicios en la nube.
- Aprendizaje y prototipado de IA en el borde: ejemplo didactico completo de entrenamiento, cuantizacion int8 y despliegue en microcontrolador, con scripts de exportacion y verificacion (`golden.txt`).
- Demos interactivas en navegador: la demo en Hugging Face Spaces ejecuta `words.bin` con la misma aritmetica que la placa, util para validar el comportamiento antes de flashear el firmware.
- Dispositivos de bajo consumo con requisitos de privacidad: al no salir el texto del chip, es adecuado para entradas que no deben enviarse a servidores externos.

## Benchmarks y rendimiento

Evaluacion sobre 300 frases reservadas de SODA (2.879 palabras), midiendo pulsaciones ahorradas frente a escribir todas las letras y el espacio:

| Metrica | Precisión completa | 8 bits (dispositivo) |
|---|---|---|
| Palabra correcta en la barra antes de escribir letras | 59,4% | 59,3% |
| Pulsaciones ahorradas solo con la barra | 41,5% | 41,4% |
| Pulsaciones ahorradas con barra y letras | 68,1% | 68,0% |

Tiempos medidos en ESP32-S3 a 240 MHz: 18 ms para ejecutar el LSTM tras una palabra y 56 ms para puntuar las 10.000 palabras (aproximadamente 70 ms en total).

## Requisitos de hardware

- Inferencia en dispositivo: ESP32-S3 (M5Stack CoreS3) con 8 MB de PSRAM; el modelo ocupa 1,5 MB en int8.
- Inferencia en ordenador: cualquier equipo con Python y PyTorch puede ejecutar los pesos en safetensors; no requiere GPU.
- No necesita GPU dedicada; no aplica el concepto de VRAM para el caso de uso principal.
- Despliegue en placa: PlatformIO (`pio run -t upload`) desde `firmware/esp32_wordpred`; el archivo `words.bin` se copia a la tarjeta SD en `/models/wordpred/words.bin` o se envia por USB con `tools/sd_upload.py`.
- Latencia: aproximadamente 70 ms por sugerencia en ESP32-S3 a 240 MHz; throughput no disponible.
- Opciones de servidor (vLLM, llama.cpp, Ollama, TGI): no aplicables, al no ser un transformer de proposito general.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo es una solucion especifica para prediccion de siguiente palabra en microcontroladores y no existen alternativas equivalentes documentadas en la informacion disponible.

## Limitaciones y advertencias

- Entrenado con dialogos generados por un modelo de lenguaje (SODA), mas ordenados que la escritura real; el rendimiento con texto escrito por personas seria inferior.
- SODA es estadounidense: se renombraron la ortografia y 112 palabras uno a uno, pero persisten giros estadounidenses.
- El vocabulario de 10.000 palabras no incluye jerga australiana como arvo, footy o reckon.
- No conoce hechos ni puede escribir de forma autonoma; solo ordena palabras probables.
- Riesgo de alucinacion no aplicable en el sentido habitual, pero las sugerencias pueden ser irrelevantes fuera de dominios conversacionales.
- La licencia CC BY 4.0 permite uso comercial con atribucion; los datos de entrenamiento tienen licencias propias (SODA CC BY 4.0, FineWeb ODC-By 1.0, nombres de NSW de data.nsw.gov.au) que deben respetarse.
- Solo soporta ingles; no hay capacidades multilingues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jmclean/esp32-word-predictor
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/jmclean/esp32-word-predictor-demo
- Codigo de inferencia (fork): https://github.com/justinmclean/esp32-ai
- Repositorio original: https://github.com/slvDev/esp32-ai
- Dataset SODA: https://huggingface.co/datasets/allenai/soda
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Paper SODA (Kim et al., 2023): https://arxiv.org/abs/2212.10465
