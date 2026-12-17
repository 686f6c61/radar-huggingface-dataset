# conradlu/waven-vpu-airmic

## Resumen

Waven VPU + Air Fusion es un modelo de mejora de voz (speech enhancement) desarrollado por conradlu que combina la señal de un micrófono de aire con la de un sensor de vibración por conducción ósea (VPU) para reducir el ruido en llamadas. Su salida es la forma de onda del micrófono de aire ya mejorada, orientada a la cancelación de ruido en tiempo real y en modo streaming.

El checkpoint actual contiene 10.139 parámetros y opera con una latencia algorítmica de 100 ms, sustituyendo a la versión anterior de una sola CNN con 4.961 parámetros. La arquitectura combina tres expertos: una rama de seguridad que usa el micrófono de aire en bruto, una CNN air-only de 4.817 parámetros y un DeepFilterLite de 5.063 parámetros, todo gestionado por una MLP de compuerta de 259 parámetros.

Es relevante porque propone una fusión automática y ligera de sensores heterogéneos (aire y conducción ósea) para hardware de bajo consumo, con exportaciones ONNX por componente y una política de streaming explícita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fusión de tres expertos: rama raw air, CNN air-only y DeepFilterLite, con MLP de compuerta |
| Parametros totales | 10.139 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio en streaming; ventana STFT de 320 muestras, hop de 160, FFT de 512 a 16 kHz) |
| Tipos de cuantizacion | No disponible (se ofrecen pesos PyTorch y ONNX) |
| Idiomas soportados | zh, en (según metadatos del repositorio) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt) y ONNX (.onnx) por componente |

## Arquitectura y entrenamiento

El modelo fusiona tres expertos. La rama raw air actúa como salvaguarda de alto SNR; la CNN air-only (4.817 parámetros) estima una máscara sobre el espectro del micrófono de aire; y DeepFilterLite (5.063 parámetros) predice una máscara de ganancia y tres coeficientes de filtro complejos por debajo de 4 kHz. Una MLP de compuerta de 259 parámetros selecciona o mezcla los expertos a partir de 12 características de audio y de diferencias entre salidas. La política automática usa `gate_temperature=0.15`, `fusion_floor=0.5` y cinco bloques de suavizado de 20 ms.

El pipeline calcula una STFT con ventana de 320 muestras, hop de 160 y FFT de 512 puntos a 16 kHz; convierte los espectros de aire y VPU a características de magnitud `log1p`; ejecuta los tres expertos; calcula las 12 características de compuerta; y reconstruye la señal con ISTFT. En streaming emplea bloques de 20 ms, 200 ms de historial y 80 ms de lookahead. Opcionalmente se puede cancelar el eco del extremo lejano usando la referencia de reproducción. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; la evaluación se realizó sobre 180 muestras sintéticas (60 de viento, 60 de tráfico y 60 de conversación a 0, 10 y 20 dB SNR).

## Capacidades

- Mejora de voz en tiempo real a partir de la fusión de micrófono de aire y sensor VPU de conducción ósea.
- Reducción de ruido en llamadas mediante fusión automática de expertos.
- Inferencia en streaming con bloques de 20 ms, historial de 200 ms y lookahead de 80 ms.
- Cancelación opcional de eco del extremo lejano usando la referencia de reproducción.
- Exportación ONNX de los tres componentes aprendidos (DeepFilterLite, air-only y compuerta).
- Soporte para los idiomas zh y en según los metadatos, aunque el modelo opera sobre señal de audio y no genera texto.
- No dispone de tool calling, function calling, capacidades de agente, visión ni modo de razonamiento.

## Casos de uso

- Reducción de ruido en llamadas con auriculares de conducción ósea: el modelo combina la señal del VPU con la del micrófono de aire para atenuar ruido de viento y tráfico en tiempo real, con 100 ms de latencia algorítmica.
- Integración en firmware de auriculares o wearables: al tener 10.139 parámetros y exportaciones ONNX por componente, puede ejecutarse en DSP o NPU de bajo consumo, dejando STFT, suavizado e ISTFT en el runtime del host.
- Videollamadas en entornos ruidosos: la rama raw air actúa como salvaguarda en condiciones de alto SNR y la compuerta evita degradar la señal cuando los expertos no aportan.
- Preprocesado de audio para asistentes de voz: la señal mejorada puede alimentar un ASR posterior, reduciendo errores en escenarios de viento o conversación de fondo.
- Evaluación de pipelines de audio en investigación: el repositorio incluye métricas por muestra (`metrics.csv`, `metrics.json`) y resúmenes de robustez, útiles para reproducir experimentos de fusión de sensores.
- Prototipado de cancelación de eco y denoising conjunto: el pipeline admite AEC opcional con la referencia de reproducción antes de la STFT, adecuado para validar cadenas de audio completas en un entorno controlado.

## Benchmarks y rendimiento

Evaluación sobre 180 muestras sintéticas (60 de viento, 60 de tráfico, 60 de conversación a 0, 10 y 20 dB SNR):

| Metodo | SI-SNR (dB) | STOI | PESQ |
|---|---:|---:|---:|
| Microfono de aire en bruto | 9.982 | 0.9000 | 2.0921 |
| CNN air-only | 13.482 | 0.9023 | 2.3612 |
| DeepFilterLite solo | 15.552 | 0.92479 | 2.71918 |
| Compuerta automatica de tres expertos | 15.581 | 0.92492 | 2.71833 |

La compuerta automática cambia el SI-SNR en -0,002 dB a 0 dB, +0,0003 dB a 10 dB y +0,088 dB a 20 dB respecto a DeepFilterLite solo. Dos de las 180 muestras obtienen una puntuación inferior al microfono de aire en bruto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 10.139 parámetros el modelo es muy pequeño y cabe holgadamente en CPU.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer moderna es suficiente y no se requiere GPU dedicada.
- Cabe en GPU consumer: sí, en cualquier GPU consumer; también en CPU.
- Opciones de despliegue: PyTorch (checkpoint `neural_fusion_100ms.pt`), ONNX Runtime para los tres componentes (`deep_filter_lite.onnx`, `air_only.onnx`, `gate.onnx`); no se proporciona un grafo ONNX end-to-end.
- Latencia y throughput estimados: latencia algorítmica de 100 ms; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Waven VPU + Air Fusion (este) | 10.139 | No aplica (streaming, STFT 320/160/512) | SI-SNR 15,581 dB, STOI 0,92492, PESQ 2,71833 | MIT | Hugging Face (conradlu/waven-vpu-airmic) |
| DeepFilterNet (referencia del componente DeepFilterLite) | No disponible en la información | No disponible | No disponible | No disponible | No disponible |
| Versión anterior single-CNN del mismo autor | 4.961 | No aplica | No disponible | MIT (según repositorio) | Retirada (`fusion_cnn.onnx` eliminado) |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas de terceros.

## Limitaciones y advertencias

- El checkpoint está entrenado con datos sintéticos; el rendimiento en grabaciones reales no está validado.
- Los experimentos relacionados con Vibravox usan captadores de vibración de sien, no el VPU de clip de oreja Pill 2 objetivo.
- No se incluye calibración para el hardware objetivo ni validación en NPU.
- Existe inferencia en streaming en PyTorch y exportaciones ONNX por componente, pero no un grafo ONNX end-to-end.
- Dos de las 180 muestras evaluadas obtienen métricas inferiores al microfono de aire en bruto, por lo que la compuerta puede degradar casos aislados.
- La licencia MIT permite uso comercial, pero no hay garantías de rendimiento en producción ni datos de sesgo.
- La información disponible no detalla sesgos conocidos ni riesgo de alucinación (el modelo no genera texto).

## Enlaces

- Hugging Face: https://huggingface.co/conradlu/waven-vpu-airmic
- Paper relacionado (Vibravox): https://arxiv.org/abs/2407.11828
