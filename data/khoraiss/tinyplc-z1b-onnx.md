# khoraiss/tinyplc-z1b-onnx

## Resumen

TinyPLC (`tiny-z1-b`) es un modelo neuronal ligero de ocultación de pérdida de paquetes (PLC, *Packet Loss Concealment*) para audio de voz a 16 kHz, desarrollado por el usuario `khoraiss` en el marco de un proyecto de fin de grado de Ingeniería Informática de la Universidad de Mármara. Resuelve un problema clásico de VoIP y transmisión UDP: cuando se pierden paquetes en la red, el receptor debe sintetizar el audio ausente para evitar cortes audibles. El modelo es causal y en streaming, con 2,06 millones de parámetros y un artefacto ONNX de 7,9 MB que se ejecuta sin PyTorch.

La relevancia principal es su eficiencia y su rendimiento declarado: según la model card, supera a Opus 1.5.2 Deep PLC (16 kbps) en PESQ, STOI y PLCMOS sobre las 966 trazas reales de Microsoft Teams del INTERSPEECH 2022 PLC Challenge, con una latencia algorítmica de 10 ms y una velocidad declarada de 64× tiempo real en un solo hilo de CPU Apple Silicon (0,31 ms por trama, RTF 0,0155). No es un modelo de lenguaje: es un modelo de audio a audio entrenado específicamente para reconstruir tramas perdidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal causal en streaming con STFT de resolución múltiple y estado recurrente (hidden=384, layers=2, bands=8, compress=0.3) |
| Parametros totales | 2.063.266 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de procesamiento de 20 ms por paquete (320 muestras) con hop de 10 ms (160 muestras) |
| Tipos de cuantizacion | No disponible (artefacto ONNX de 7,9 MB en float32) |
| Idiomas soportados | No disponible (modelo de audio; entrenado con VCTK 0.92, inglés) |
| Licencia | MIT |
| Formato de pesos | ONNX (`weights/tinyplc_z1b.onnx`, 7,9 MB) |

Datos adicionales: frecuencia de muestreo de 16.000 Hz, latencia algorítmica de 10 ms (lookahead de solapamiento y suma de media trama) y paso directo bit-exacto en tramas limpias. Entradas del grafo ONNX: `spec_ri` (`float32[1,1,161,2]`), `flags` (`float32[1,1,2]`) y `state_in` (`float32[2,1,384]`). Salidas: `est_ri` y `state_out`.

## Arquitectura y entrenamiento

El modelo procesa tramas de STFT de 161 bins complejos (ventana sqrt-Hann de 320 muestras, hop de 160) y recibe dos indicadores binarios de pérdida (`prev_lost`, `lost`) junto con un estado recurrente de dos capas y dimensión oculta 384. La salida es la trama STFT reconstruida, que se devuelve al dominio temporal mediante IFFT y solapamiento y suma. El diseño es causal y en streaming, con estado recurrente explícito, lo que permite inferencia trama a trama sin ventanas futuras y con paso directo sin modificación en tramas recibidas correctamente.

El entrenamiento se realizó sobre VCTK 0.92 (36.646 enunciados de entrenamiento) durante 150.000 pasos en una NVIDIA A100, con una función de pérdida que combina STFT de resolución múltiple y pérdidas adversariales GAN con discriminadores de resolución múltiple y de periodo múltiple (MRD + MPD). La model card no detalla el uso de RLHF/DPO ni la composición completa del conjunto de datos más allá de VCTK.

## Capacidades

- Reconstrucción en tiempo real de audio perdido en flujos de voz a 16 kHz (PLC).
- Inferencia causal en streaming con estado recurrente, apta para procesamiento trama a trama.
- Paso directo bit-exacto en tramas sin pérdida.
- Ejecución sin PyTorch mediante ONNX Runtime en CPU.
- Integración con pipelines VoIP/UDP mediante indicadores de pérdida por trama.
- Latencia algorítmica de 10 ms compatible con conversación en tiempo real.
- No dispone de capacidades de texto, razonamiento, código, visión ni tool calling.

## Casos de uso

- VoIP y telefonía sobre IP: el modelo se integra en el receptor para sintetizar tramas perdidas en flujos PCM16 a 16 kHz, reduciendo artefactos audibles frente a repetir el último paquete.
- Comunicaciones UDP en tiempo real: en enlaces con pérdida variable, el receptor marca las tramas ausentes con `flags` y el modelo reconstruye la señal con 10 ms de latencia, adecuado para conversación interactiva.
- Atención al cliente por voz: en centralitas y agentes virtuales con redes inestables, mejora la inteligibilidad percibida (STOI 0,902 frente a 0,873 de repetir el último paquete en el benchmark declarado).
- Despliegue en dispositivos de borde: con 2,06 millones de parámetros y 7,9 MB en ONNX, cabe en dispositivos sin GPU y se ejecuta en CPU con un solo hilo.
- Telefonía móvil y redes móviles congestionadas: ayuda a mantener la calidad percibida en ráfagas de pérdida de hasta 320 ms, donde la model card reporta mejoras de PESQ, STOI y PLCMOS frente a la línea base.
- Evaluación e investigación en PLC: sirve como referencia reproducible para comparar algoritmos de ocultación de pérdida con las trazas del INTERSPEECH 2022 PLC Challenge.
- Puentes de audio para streaming: puede integrarse en servidores de medios que necesiten un componente de PLC sin dependencias de PyTorch, con verificación de integridad mediante `SHA256SUMS.txt`.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre las 966 trazas reales de Microsoft Teams del INTERSPEECH 2022 PLC Challenge (pérdida media del 18,3 %):

| Sistema | Bitrate | PESQ ↑ | STOI ↑ | PLCMOS ↑ | ΔPLCMOS vs. repetir |
|---|---:|---:|---:|---:|---:|
| Referencia limpia (`none`, PCM16) | 256,0 kbps | 4,644 | 1,000 | 4,351 | — |
| PCM16 + relleno con ceros | 256,0 kbps | 2,193 | 0,839 | 2,713 | -0,200 |
| PCM16 + repetir último paquete | 256,0 kbps | 2,376 | 0,873 | 2,913 | 0,000 |
| Opus 1.5.2 Classic PLC (16k) | 15,2 kbps | 2,393 | 0,850 | 3,107 | +0,194 |
| Opus 1.5.2 Deep PLC (16k) | 15,2 kbps | 2,518 | 0,871 | 3,150 | +0,237 |
| PCM16 + TinyPLC `tiny-z1-b` | 256,0 kbps | 2,587 | 0,902 | 3,249 | +0,336 |
| Opus 1.5.2 Classic PLC (32k) | 30,2 kbps | 2,502 | 0,862 | 3,292 | +0,379 |
| Opus 1.5.2 Deep PLC (32k) | 30,2 kbps | 2,633 | 0,882 | 3,343 | +0,430 |

Desglose por longitud de ráfaga en el conjunto de validación disjunto de 876 clips (pérdida media del 17,7 %):

| Rango de ráfaga | Clips | Pérdida media | Repetir (PESQ / STOI / PLCMOS) | `tiny-z1-b` (PESQ / STOI / PLCMOS) |
|---|---:|---:|---|---|
| Conjunto completo | 876 | 17,7 % | 2,397 / 0,878 / 2,929 | 2,609 / 0,906 / 3,272 |
| ≤ 120 ms | 484 | 9,3 % | 2,795 / 0,945 / 3,269 | 3,049 / 0,958 / 3,698 |
| 120-320 ms | 274 | 26,6 % | 1,909 / 0,821 / 2,473 | 2,090 / 0,860 / 2,787 |
| 320-1000 ms | 115 | 32,4 % | 1,828 / 0,733 / 2,539 | 1,937 / 0,795 / 2,607 |

Rendimiento en tiempo real declarado: 0,31 ms por trama de media y 0,33 ms en p95 en un hilo de CPU Apple Silicon, con RTF de 0,0155 (64× tiempo real). El bitrate del modelo es el del flujo PCM16 subyacente (256 kbps); no es un códec de compresión.

## Requisitos de hardware

- VRAM/CPU: no requiere GPU; el artefacto ONNX de 7,9 MB y 2,06 millones de parámetros se ejecuta en CPU con ONNX Runtime (`CPUExecutionProvider`).
- GPU recomendadas: no disponible; la model card solo reporta inferencia en CPU.
- Cabida en GPU de consumo: irrelevante para el despliegue previsto; el coste computacional es mínimo y apto para dispositivos de borde.
- Opciones de despliegue: ONNX Runtime en CPU; la model card no menciona soporte en vLLM, llama.cpp, Ollama ni TGI, que además no aplican a este tipo de modelo.
- Latencia y throughput: latencia algorítmica de 10 ms; 0,31 ms por trama en un hilo de CPU (RTF 0,0155).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / trama | Rendimiento declarado (PCM16 / PLC) | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| TinyPLC `tiny-z1-b` | 2,06 M | 20 ms, hop 10 ms, 16 kHz | PESQ 2,587 / STOI 0,902 / PLCMOS 3,249 (16 kbps Opus comparable: PESQ 2,518 / STOI 0,871 / PLCMOS 3,150) | MIT | Hugging Face, ONNX |
| Opus 1.5.2 Deep PLC (16k) | No disponible | Códec Opus, 20 ms | PESQ 2,518 / STOI 0,871 / PLCMOS 3,150 | BSD (según proyecto Opus) | Integrado en bibliotecas Opus |
| Opus 1.5.2 Deep PLC (32k) | No disponible | Códec Opus, 20 ms | PESQ 2,633 / STOI 0,882 / PLCMOS 3,343 | BSD (según proyecto Opus) | Integrado en bibliotecas Opus |
| Repetición del último paquete (línea base) | 0 | — | PESQ 2,376 / STOI 0,873 / PLCMOS 2,913 | No aplica | Implementación trivial |

No se dispone de comparativas con otros modelos neuronales de PLC en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en audio de voz a 16 kHz y en tramas de 20 ms; no es un modelo general de audio ni de texto.
- Sus ventajas se declaran frente a Opus 1.5.2 Deep PLC a 16 kbps; a 32 kbps, Opus Deep PLC obtiene PLCMOS superior (3,343 frente a 3,249), por lo que la mejora depende del caso de uso y del bitrate.
- En ráfagas largas (320-1000 ms) el rendimiento cae de forma notable (PLCMOS 2,607), lo que limita su uso en pérdidas prolongadas.
- El conjunto de entrenamiento es VCTK 0.92, en inglés, por lo que el comportamiento en otros idiomas y condiciones acústicas no está documentado.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución.
- El repositorio es reciente (diciembre de 2026), con 19 descargas y 0 likes; no hay validación independiente reportada más allá de las cifras de la model card.
- La card no detalla sesgos, riesgos de artefactos ni evaluaciones fuera del conjunto de validación declarado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/khoraiss/tinyplc-z1b-onnx
- Demo interactiva: https://huggingface.co/spaces/khoraiss/tinyplc-audio-plc-demo
- Proyecto hermano de visión en tiempo real por UDP: https://huggingface.co/khoraiss/visdrone-yolo11n-aerostream
