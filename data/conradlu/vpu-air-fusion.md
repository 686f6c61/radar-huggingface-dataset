# conradlu/vpu-air-fusion

## Resumen

VPU + Air Microphone Fusion CNN es un modelo de mejora de voz (speech enhancement) desarrollado por el usuario conradlu que combina la señal de un microfono de aire con la de un sensor de conduccion osea VPU (vibration pickup unit) para reducir ruido en llamadas. El modelo estima una mascara espectral sobre la STFT del microfono de aire, guiandose por la informacion de la vibracion osea, y devuelve la forma de onda limpia del microfono de aire.

Se trata de una CNN muy compacta: el checkpoint contiene 4.961 parametros y opera con una latencia algoritmica de 100 ms en configuracion de streaming (bloques de 20 ms, 200 ms de historial y 80 ms de lookahead). El pipeline trabaja a 16 kHz con ventana STFT de 320 muestras, hop de 160 y FFT de 512 puntos, y ofrece un checkpoint en PyTorch y un export ONNX (opset 17) del estimador de mascara.

Su relevancia radica en que demuestra que un modelo de menos de 5.000 parametros puede superar a un modelo neuronal sin VPU en +0,915 dB de SI-SNR y reducir la latencia un 80,8 % respecto a una variante de 520 ms, lo que lo hace adecuado para auriculares, gafas o dispositivos vestibles con presupuesto de computo y latencia muy ajustados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de tres capas sobre caracteristicas espectrales de magnitud log1p |
| Parametros totales | 4.961 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; ventana de streaming con 200 ms de historial y 80 ms de lookahead |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch y ONNX en float32) |
| Idiomas soportados | zh, en |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt) y ONNX (opset 17) |

## Arquitectura y entrenamiento

El modelo procesa dos canales de caracteristicas: `log1p(abs(air_stft))` y `log1p(abs(vpu_stft))`, obtenidos con ventana de 320 muestras, hop de 160 y FFT de 512 puntos a 16 kHz. Una CNN de tres capas recibe el tensor de forma `[1, 2, 257, frames]` y predice una mascara sigmoidea acotada entre 0,05 y 1,0 que se multiplica por el espectro del microfono de aire antes de reconstruir con ISTFT. El pipeline completo incluye cancelacion de eco lejano opcional, normalizacion de ganancia comun, monitorizacion de silencio, clipping y senal constante del VPU, y conmutacion a denoising solo-aire cuando el VPU no es fiable.

El entrenamiento se realizo exclusivamente con datos sinteticos generados por el simulador acustico y de conduccion osea del proyecto: 50 enunciados TTS, tres tipos de ruido (viento, trafico y chatter), tres niveles de SNR (0, 10 y 20 dB) y dos realizaciones de ruido, en total 900 muestras divididas por voz fuente en 540 de entrenamiento, 180 de validacion y 180 de test. Las voces de entrenamiento son Microsoft Kangkang, Yaoyao y Zira Desktop; validacion con Huihui Desktop y test con Huihui. No se especifica el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Mejora de voz en tiempo real a partir de la fusion de microfono de aire y sensor de conduccion osea VPU.
- Estimacion de mascara espectral con salida acotada entre 0,05 y 1,0 para evitar atenuaciones excesivas.
- Operacion en streaming con bloques de 20 ms y latencia algoritmica de 100 ms.
- Conmutacion automatica a modo solo-aire cuando el VPU presenta silencio, clipping o senal constante.
- Cancelacion opcional de eco lejano usando la referencia de reproduccion.
- Normalizacion y restauracion de ganancia de entrada.
- Exportacion a ONNX para inferencia en CPU con ONNX Runtime.
- No soporta tool calling, agentes, vision ni audio generativo; es un modelo especifico de denoising.

## Casos de uso

- Auriculares y gafas con microfono de aire y sensor de conduccion osea: el modelo reduce ruido de viento y trafico en llamadas manteniendo la voz del usuario, con 100 ms de latencia y 4.961 parametros, compatible con DSP o MCU con aceleracion NPU.
- Dispositivos vestibles con presupuesto de computo minimo: al caber en menos de 5.000 parametros y exportarse a ONNX, puede ejecutarse en CPU de bajo consumo sin GPU dedicada.
- Llamadas en entornos con ruido de trafico: el modelo logra +3,617 dB de SI-SNR frente al microfono de aire bruto en ruido de trafico, lo que mejora la inteligibilidad percibida en escenarios urbanos.
- Comunicaciones en entornos con viento: en ruido de viento el modelo alcanza 17,981 dB de SI-SNR (+7,996 dB frente al aire bruto), adecuado para uso exterior.
- Sistemas de voz en entornos con chatter (conversaciones de fondo): con +1,425 dB de SI-SNR frente al aire bruto, ayuda a mantener la calidad en oficinas o espacios publicos.
- Integracion en pipelines de VoIP o telefonia: el pipeline incluye AEC opcional y monitorizacion de calidad del VPU, lo que permite integrarlo en cadenas de procesamiento de llamadas existentes.
- Evaluacion e investigacion en fusion de sensores acusticos y de conduccion osea: el repositorio incluye metricas por muestra, resumenes comparativos y validacion de paridad PyTorch/ONNX.

## Benchmarks y rendimiento

Evaluacion sobre 180 muestras sinteticas de test (60 de viento, 60 de trafico y 60 de chatter a 0, 10 y 20 dB de SNR). SI-SNR, STOI y PESQ son higher-is-better.

| Metodo | SI-SNR (dB) | STOI | PESQ | Ganancia SI-SNR vs aire bruto |
|---|---:|---:|---:|---:|
| Microfono de aire bruto | 9,982 | 0,9000 | 2,0921 | 0,000 dB |
| Denoising solo-aire | 12,164 | 0,9022 | 2,2589 | +2,182 dB |
| Fusion por reglas | 12,306 | 0,9045 | 2,2617 | +2,324 dB |
| Modelo neuronal sin VPU | 13,412 | 0,9022 | 2,3555 | +3,431 dB |
| Modelo dual-channel 520 ms | 14,364 | 0,9153 | 2,5244 | +4,382 dB |
| Modelo dual-channel 100 ms | 14,328 | 0,9124 | 2,5509 | +4,346 dB |

Rendimiento del modelo de 100 ms por tipo de ruido:

| Tipo de ruido | SI-SNR 100 ms (dB) | Ganancia vs aire bruto | Ganancia vs modelo neuronal sin VPU |
|---|---:|---:|---:|
| Viento | 17,981 | +7,996 dB | +0,639 dB |
| Trafico | 13,603 | +3,617 dB | +0,918 dB |
| Chatter | 11,401 | +1,425 dB | +1,189 dB |

El modelo de 100 ms supera en 0,915 dB de SI-SNR al modelo neuronal sin VPU y reduce la latencia un 80,8 % respecto al modelo de 520 ms, con un PESQ 0,026 superior a este ultimo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 4.961 parametros el modelo ocupa unos pocos kilobytes en float32 y puede ejecutarse en CPU.
- GPU recomendadas: no se requiere GPU; cualquier CPU moderna es suficiente para ONNX Runtime con CPUExecutionProvider.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) y tambien en dispositivos embebidos, aunque no es necesario.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider) para el estimador de mascara; PyTorch para el checkpoint completo; el pipeline de STFT, aplicacion de mascara, ISTFT, normalizacion y buffering de streaming permanece en el runtime anfitrion.
- Latencia: 100 ms algoritmicos en streaming (bloques de 20 ms, 200 ms de historial, 80 ms de lookahead). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Latencia | SI-SNR (dB) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| VPU + Air Fusion CNN 100 ms | 4.961 | 100 ms | 14,328 | MIT | Hugging Face y GitHub |
| VPU + Air Fusion CNN 520 ms | no disponible | 520 ms | 14,364 | MIT | Incluido en el mismo repo |
| Modelo neuronal sin VPU | no disponible | no disponible | 13,412 | MIT | Incluido en el mismo repo |
| Denoising solo-aire | no disponible | no disponible | 12,164 | MIT | Incluido en el mismo repo |

No se dispone de comparativas con modelos externos de speech enhancement en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado solo con datos sinteticos del simulador del proyecto; no incluye datos reales de Vibravox ni calibracion para hardware Pill 2, por lo que el rendimiento en dispositivos reales puede diferir.
- El checkpoint no incorpora entrenamiento con el dataset Vibravox de capturas reales con sensores de conduccion osea.
- Riesgo de sobreajuste a las voces TTS empleadas (Kangkang, Yaoyao, Zira Desktop, Huihui) y a los tres tipos de ruido simulados.
- Solo soporta chino e ingles segun los metadatos; no se documenta comportamiento en otros idiomas.
- La evaluacion se limita a 180 muestras sinteticas; no hay validacion en condiciones acusticas reales ni en dominios distintos.
- El modelo solo estima la mascara; la cancelacion de eco, la monitorizacion del VPU y el streaming deben implementarse en el runtime anfitrion.
- Licencia MIT: permite uso comercial sin restricciones, pero el autor no ofrece garantias ni soporte.
- No se han publicado datos de sesgo, robustez frente a clipping severo o comportamiento con VPU degradado mas alla de la conmutacion a modo solo-aire.

## Enlaces

- Hugging Face: https://huggingface.co/conradlu/vpu-air-fusion
- Repositorio GitHub: https://github.com/ConradLu2740/vpu-air-fusion-sim
- Paper Vibravox (arXiv:2407.11828): https://arxiv.org/abs/2407.11828
