# duplicater/LBMCRN-v1.0

## Resumen

LBMCRN v1.0 es un modelo de mejora de voz y supresion de ruido estrictamente causal, disenado para audio mono a 16 kHz y orientado a despliegue en microcontroladores y CPUs. Lo desarrolla el autor independiente "duplicater" y se publica bajo licencia MIT. Su propuesta central es conseguir una relacion calidad/tamano poco habitual: la red troncal pura tiene solo 29.220 parametros y cero muestras de lookahead, lo que la hace apta para procesamiento en tiempo real en hardware muy limitado.

La arquitectura combina un codificador-decodificador convolucional causal con convoluciones separables en profundidad y dos bloques de cuello de botella que mezclan informacion en frecuencia y en tiempo, predicen una mascara de relacion compleja sobre la representacion STFT. El modelo se distribuye como `state_dict` de PyTorch en FP32 y como paquete INT16 para ESP-DL, pensado para ejecutarse en un Seeed Studio XIAO ESP32-S3.

Su relevancia actual reside en el nicho TinyML para audio: demuestra que una supresion de ruido neural causal puede correr por debajo del presupuesto de un salto de 16 ms en un microcontrolador de 240 MHz, con paridad entera exacta respecto a la inferencia de referencia. Es un modelo de senal, no un modelo de lenguaje: no genera texto ni razona.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador-decodificador convolucional causal (depthwise-separable) con cuello de botella de mezcla frecuencial de bajo rango y GRU temporal; prediccion de mascara de relacion compleja |
| Parametros totales | 29.220 (troncal puro) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; procesamiento por tramas con ventana STFT de 512 muestras e hop de 256 (32 ms / 16 ms) |
| Tipos de cuantizacion | FP32 (PyTorch) e INT16 (ESP-DL, perfil `all_psram`, `arithmetic_prelu`) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | `state_dict` PyTorch FP32 (`.pt`, 229.032 B) y paquete ESP-DL INT16 (`.espdl`, 133.680 B) |

## Arquitectura y entrenamiento

El modelo trabaja sobre una representacion STFT con ventana de analisis de 512 muestras y hop de 256 (ventana sqrt-Hann), comprimiendo las 257 bins en 129 bandas ERB (65 lineales + 64 triangulares). Sobre esa representacion, un codificador-decodificador convolucional causal con convoluciones separables en profundidad extrae y reconstruye caracteristicas, mientras que dos bloques de cuello de botella aplican mezcla frecuencial de bajo rango (33 → 8 → 33) y una GRU temporal con H = 24. La salida es una mascara de relacion compleja acotada mediante `2 * tanh(y)`. La causalidad es estricta, con cero muestras de lookahead, y el estado de streaming ocupa 6.288 elementos `float32` con memoria O(1).

La model card no detalla el numero de tokens de audio ni la composicion exacta del dataset de entrenamiento, ni si se emplearon tecnicas de ajuste fino o regularizacion especificas. La evaluacion se realiza sobre un benchmark emparejado de 1.792 enunciados con fuentes de ruido de FSD50K y DNS5, con y sin reverberacion. La innovacion tecnica destacable es la combinacion de bajo rango en frecuencia y GRU minima para mantener el coste computacional dentro del presupuesto de un microcontrolador, junto con una exportacion que preserva paridad entera exacta (0 LSB de error maximo en la mascara).

## Capacidades

- Supresion de ruido y mejora de voz en audio mono a 16 kHz.
- Procesamiento estrictamente causal en tiempo real, sin lookahead.
- Prediccion de mascara de relacion compleja para reconstruccion de la senal.
- Ejecucion en CPU y en microcontroladores ESP32-S3 mediante ESP-DL.
- Streaming con estado O(1), adecuado para audio continuo.
- Soporte de idiomas de entrada en ingles y chino (segun la model card).
- No soporta generacion de texto, razonamiento, codigo ni tool calling: es un modelo audio-a-audio.

## Casos de uso

- Auriculares y microfonos con cancelacion de ruido en el dispositivo: el modelo cabe en 133.680 B INT16 y procesa cada salto de 16 ms en 9,072 ms de mediana en un ESP32-S3, lo que permite integrarlo en perifericos de bajo consumo sin depender de la nube.
- Dispositivos IoT de voz siempre activos: la causalidad estricta y el estado O(1) facilitan el procesamiento continuo en microcontroladores con memoria limitada.
- Preprocesado para reconocimiento automatico de voz en el borde: la mejora de la relacion senal-ruido (SI-SDRi de +5,19 dB) puede aplicarse antes de un ASR local.
- Sistemas de videollamada o grabacion en movil y Raspberry Pi: la version PyTorch FP32 se ejecuta en CPU, adecuada para limpiar audio de entrada en tiempo real.
- Kits educativos y prototipos TinyML: el paquete ESP-DL y el repositorio de GitHub permiten reproducir el despliegue en hardware asequible.
- Limpieza de grabaciones de campo o entrevistas: el modelo reduce ruido de fondo de fuentes como FSD50K y DNS5 en audio previamente muestreado a 16 kHz mono.
- Wearables y audifonos de asistencia: el bajo consumo (56,82 % de un nucleo a 240 MHz) permite integrar la mejora de voz en dispositivos con bateria pequena.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el benchmark emparejado de desarrollo (1.792 enunciados, FSD50K + DNS5, con y sin reverberacion, cuantizacion PCM16):

| Modelo | STOI ↑ | ESTOI ↑ | WB-PESQ ↑ | SI-SDR (dB) ↑ | SI-SDRi (dB) ↑ |
|---|---:|---:|---:|---:|---:|
| LBMCRN v1.0 | 0,8216 | 0,6923 | 1,9751 | 13,21 | +5,19 |
| NSNet2 (ESP-SR) | 0,8219 | 0,6978 | 1,9978 | 11,05 | +3,03 |
| NSNet3 (ESP-SR) | 0,8448 | 0,7262 | 2,1640 | 13,72 | +5,70 |
| GTCRN (DNS3) | 0,8436 | 0,7273 | 2,1686 | 13,79 | +5,78 |

En el subconjunto DNS5 de 420 enunciados con SNR de entrada inferior a 6 dB, LBMCRN v1.0 obtiene STOI 0,7021, ESTOI 0,5028, WB-PESQ 1,4128 y SI-SDR 6,36 dB, por debajo de NSNet2 en inteligibilidad a bajo SNR.

Telemetria en Seeed Studio XIAO ESP32-S3 (240 MHz, PSRAM a 80 MHz, perfil `all_psram`):

| Metrica | LBMCRN v1.0 (INT16) |
|---|---:|
| Salto de audio | 16 ms (256 muestras a 16 kHz) |
| Tiempo de procesamiento mediano | 9,072 ms (p99 9,109 ms, max 9,615 ms) |
| Prueba continua de 10.000 tramas | 0 / 10.000 sobrepasos de 16 ms |
| Uso de CPU | 56,82 % CPU0, 0,12 % CPU1 |
| Tamano del paquete | 133.680 B |
| Paridad entera de mascara (64 tramas, 16.512 valores) | 0 LSB de error maximo |

## Requisitos de hardware

- Inferencia en CPU: la version FP32 (229.032 B de pesos) se ejecuta sin GPU; el estado de streaming ocupa 6.288 `float32`.
- Microcontrolador: Seeed Studio XIAO ESP32-S3 (240 MHz, PSRAM a 80 MHz) con el paquete INT16 de 133.680 B; requiere 27.584 B de PSRAM para los arreglos de la GRU y un incremento de heap de 560 B en SRAM interna y 279.656 B en PSRAM en el arranque en frio.
- VRAM en GPU: no disponible; el modelo no esta pensado para GPU.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente.
- Cabe en GPU de consumo: si, aunque es innecesario; el coste computacional es minimo.
- Opciones de despliegue: PyTorch (via `huggingface_hub` y el paquete `lbmcrn`), ESP-DL sobre ESP-IDF para ESP32-S3.
- Latencia y throughput: 9,072 ms de mediana por salto de 16 ms en ESP32-S3, con 0 sobrepasos en 10.000 tramas; en CPU la latencia sera muy inferior, aunque no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / trama | STOI | WB-PESQ | SI-SDRi (dB) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| LBMCRN v1.0 | 29.220 | 16 ms, causal estricto | 0,8216 | 1,9751 | +5,19 | MIT | Hugging Face, GitHub |
| NSNet2 (ESP-SR) | No disponible | No disponible | 0,8219 | 1,9978 | +3,03 | No disponible | ESP-SR |
| NSNet3 (ESP-SR) | No disponible | No disponible | 0,8448 | 2,1640 | +5,70 | No disponible | ESP-SR |
| GTCRN (DNS3) | No disponible | No disponible | 0,8436 | 2,1686 | +5,78 | No disponible | Checkpoint DNS3 |

LBMCRN v1.0 destaca por su tamano reducido y su causalidad estricta, con una calidad cercana a NSNet2 y algo por debajo de NSNet3 y GTCRN, que emplean mas capacidad o no son estrictamente causales.

## Limitaciones y advertencias

- Solo procesa audio mono a 16 kHz; no admite otras frecuencias ni canales sin remuestreo previo.
- Calidad inferior a NSNet3 y GTCRN en STOI, ESTOI y WB-PESQ; en el subconjunto de bajo SNR (inferior a 6 dB) queda por debajo de NSNet2 en inteligibilidad.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false`).
- No se detalla la composicion del dataset de entrenamiento ni posibles sesgos acusticos hacia las fuentes de ruido evaluadas (FSD50K, DNS5).
- Riesgo de artefactos o sobre-supresion en condiciones acusticas no representadas en el entrenamiento.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- El despliegue en ESP32-S3 depende del perfil `all_psram` y de ESP-DL; requiere validar el consumo de memoria en el hardware concreto.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/duplicater/LBMCRN-v1.0
- Demo interactiva: https://huggingface.co/spaces/duplicater/LBMCRN-v1.0-demo
- Repositorio GitHub: https://github.com/rayheto/LBMCRN
- Pagina del proyecto: https://rayheto.github.io/LBMCRN/
- Tabla de calidad interactiva: https://rayheto.github.io/LBMCRN/quality.html
- Release v1.0.0: https://github.com/rayheto/LBMCRN/releases/tag/v1.0.0
