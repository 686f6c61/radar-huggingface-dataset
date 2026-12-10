# Dama12/spectrum-cnn-radioml2016

## Resumen

SpectrumCNN es una red neuronal convolucional 1D de muy baja complejidad (44.257 parámetros) desarrollada por DAMA Soumana en el marco de un máster en Redes Emergentes, IoT e Inteligencia Empotrada de la Université Joseph Ki-Zerbo (Uagadugú, Burkina Faso). El modelo resuelve un problema clásico de radio cognitiva: la detección ciega de presencia de usuario primario (hipótesis H1 frente a H0, ruido AWGN únicamente) sobre tramas I/Q de 128 muestras del conjunto de datos RadioML2016.10b.

La relevancia del modelo no reside en su tamaño ni en su contexto, sino en su eficiencia: con solo 177 KB en float32 y una latencia de 0,81 ms por trama en CPU (Intel Core i5-7200U), supera de forma clara al detector de energía clásico en condiciones de bajo SNR, con un AUC de 0,827 frente a 0,521 a -20 dB. Está pensado para despliegues de Edge AI en entornos con recursos limitados, como gateways Raspberry Pi con dongle SDR para acceso a TV White Spaces en zonas rurales.

Se distribuye bajo licencia MIT, con pesos en formato PyTorch (`cnn_spectrum.pt`) y código de referencia en un repositorio de GitHub. No es un modelo de lenguaje ni un modelo generativo: es un clasificador binario de señales de radiofrecuencia, por lo que las secciones de esta ficha se adaptan a esa naturaleza.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN 1D (3 bloques convolucionales + cabeza lineal) |
| Parámetros totales | 44.257 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada fija de 128 muestras I/Q) |
| Tipos de cuantización | no disponible (pesos en float32, ~177 KB) |
| Idiomas soportados | en, fr (documentación; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`cnn_spectrum.pt`, checkpoint con `state_dict` y `x_scale`) |

## Arquitectura y entrenamiento

La arquitectura es una CNN 1D con entrada `(B, 2, 128)` correspondiente a una trama I/Q compleja normalizada con un factor global `x_scale = 1.622625`. El extractor de características encadena tres bloques: `Conv1d(2→32, k=7, pad=3)` + BatchNorm + ReLU + MaxPool(2); `Conv1d(32→64, k=5, pad=2)` + BatchNorm + ReLU + MaxPool(2); y `Conv1d(64→128, k=3, pad=1)` + BatchNorm + ReLU + AdaptiveAvgPool(1). La cabeza de clasificación es `Linear(128→64)` + ReLU + Dropout(0.3) + `Linear(64→1)`, que produce un logit convertido a probabilidad mediante sigmoide.

El entrenamiento se realiza sobre RadioML2016.10b, que cubre 10 modulaciones y 20 niveles de SNR entre -20 dB y +18 dB. La tarea se reformula como clasificación binaria: H1 (usuario primario presente) frente a H0 (solo ruido AWGN complejo). La evaluación se hizo sobre 36.000 tramas de test con semilla fija (`SEED = 42`). No se detalla en la información disponible el número exacto de épocas, el optimizador ni si hubo aumentación de datos; tampoco se documenta RLHF ni DPO, algo esperable en un clasificador de este tipo.

## Capacidades

- Clasificación binaria de presencia de usuario primario (H1) frente a ruido (H0) sobre tramas I/Q de 128 muestras.
- Detección robusta en regímenes de bajo SNR: AUC de 0,827 a -20 dB y 0,873 a -14 dB.
- Resistencia a incertidumbre de ruido de ±1 dB, con AUC de 0,809 a -10 dB en ese escenario.
- Inferencia en CPU con latencia sub-milisegundo (0,8124 ms/trama con batch=1; 0,1334 ms/trama con batch=256).
- Funcionamiento como bloque de spectrum sensing en pipelines de radio cognitiva.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No dispone de modo thinking, visión ni audio.
- El etiquetado multilingüe (en, fr) se refiere a la documentación del repositorio, no a capacidades del modelo.

## Casos de uso

- Conectividad rural y TV White Spaces: desplegado en gateways de bajo coste (Raspberry Pi + dongle SDR) para detectar canales de TV libres en tiempo real sin interferir con emisoras activas, habilitando acceso a Internet de largo alcance en escuelas y centros de salud aislados.
- IoT industrial y agricultura inteligente: integrado en gateways edge (ISM, LoRa, Wi-Fi) para identificar microoportunidades de transmisión interweave hasta -10 dB, reduciendo colisiones de paquetes y extendiendo la vida útil de las baterías de los sensores.
- Monitorización y regulación del espectro: instalado en sondas distribuidas para que reguladores como ARCEP en Burkina Faso mapeen la ocupación real del espectro y detecten transmisiones no autorizadas o jamming con mayor precisión que las sondas basadas solo en energía.
- Redes de emergencia, defensa y ayuda humanitaria: habilita enlaces tácticos ad hoc resilientes y de baja potencia en condiciones de bajo SNR y con incertidumbre de ruido de ±1 dB, sin interrumpir comunicaciones prioritarias.
- Compartición dinámica de espectro en 5G/6G (DSS y Open RAN): actúa como bloque de sensing ligero para la coexistencia dinámica 4G/5G en estaciones base inteligentes.
- Prototipado e investigación en radio cognitiva: al ser un modelo de 44.257 parámetros con código PyTorch reproducible y licencia MIT, sirve como referencia para comparar detectores clásicos de energía frente a aproximaciones basadas en deep learning en entornos académicos.

## Benchmarks y rendimiento

Resultados de evaluación sobre 36.000 tramas de test (SEED = 42), precisión global del 88,06 % con umbral 0,5:

| SNR (dB) | AUC Energy | AUC SpectrumCNN | AUC Energy (±1 dB) | AUC SpectrumCNN (±1 dB) | Pd (Pfa=10%) Energy | Pd (Pfa=10%) CNN |
|---:|---:|---:|---:|---:|---:|---:|
| -20 | 0,521 | 0,827 | 0,514 | 0,585 | 0,000 | 0,453 |
| -14 | 0,674 | 0,873 | 0,590 | 0,655 | 0,004 | 0,534 |
| -10 | 0,870 | 0,887 | 0,671 | 0,809 | 0,403 | 0,681 |
| -6 | 0,994 | 0,988 | 0,846 | 0,993 | 0,998 | 0,969 |
| ≥ 0 | 1,000 | 1,000 | 1,000 | 1,000 | 1,000 | 1,000 |

Matriz de confusión global (umbral 0,5): `[[17092, 908], [3390, 14610]]`.

Latencia en CPU (Intel Core i5-7200U): 0,8124 ms por trama con batch_size=1 y 0,1334 ms/trama con batch_size=256.

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB en float32 (44.257 parámetros, ~177 KB de pesos); no requiere GPU dedicada.
- GPU recomendadas: no aplica para producción; cualquier GPU moderna (A100, H100, RTX 4090) ejecutaría el modelo sobradamente, pero es innecesaria.
- Cabe en cualquier GPU de consumo e incluso en CPU de gama baja; el autor reporta 0,81 ms/trama en un Intel Core i5-7200U.
- Opciones de despliegue: PyTorch nativo (script de ejemplo en la model card), exportación a TorchScript u ONNX viable por la simplicidad de la arquitectura; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: 0,8124 ms/trama (batch=1) y 0,1334 ms/trama (batch=256) en la CPU de referencia; throughput aproximado de 7.500 tramas/s en batch grande.
- Integración edge: adecuado para Raspberry Pi con dongle SDR según el autor, aunque no se aportan medidas específicas en esa plataforma.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SpectrumCNN (Dama12) | CNN 1D | 44.257 | (2, 128) I/Q | Detección binaria H1/H0 | MIT | Hugging Face + GitHub |
| Detector de energía clásico | Estadístico | 0 | (2, 128) I/Q | Detección binaria H1/H0 | no aplica | Referencia en el informe |
| Otras CNN sobre RadioML2016.10b | CNN | no disponible | (2, 128) I/Q | Clasificación de modulaciones | variable | no disponible en la información |

La comparación directa más relevante es frente al detector de energía, incluido en el propio informe del autor: SpectrumCNN lo supera en AUC en todos los SNR bajos (-20 dB: 0,827 frente a 0,521; -14 dB: 0,873 frente a 0,674) y mantiene la ventaja con incertidumbre de ±1 dB. A partir de -6 dB las curvas convergen. No se dispone de datos de otros modelos CNN comparables sobre el mismo dataset en la información proporcionada.

## Limitaciones y advertencias

- El modelo es un clasificador binario específico para detección de usuario primario; no clasifica modulaciones ni realiza otras tareas de radio cognitiva.
- Entrenado exclusivamente sobre RadioML2016.10b (10 modulaciones, SNR de -20 a +18 dB); el rendimiento fuera de esa distribución (otras bandas, hardware SDR real, condiciones de canal distintas) no está validado.
- A -6 dB y superiores, el detector de energía clásico iguala o supera ligeramente a SpectrumCNN en AUC sin incertidumbre (0,994 frente a 0,988); la ventaja del modelo se concentra en regímenes de bajo SNR.
- La resistencia a incertidumbre de ruido de ±1 dB reduce notablemente el AUC (por ejemplo, de 0,827 a 0,585 a -20 dB), por lo que en entornos con ruido no estacionario el margen frente al detector clásico se estrecha.
- No se documentan sesgos de datos más allá de la composición de RadioML2016.10b; no hay análisis de sesgo por modulación, banda o tipo de receptor.
- Riesgo de alucinación no aplica (no es un modelo generativo); el riesgo equivalente es la falsa detección (Pfa) o la omisión (Pd) en condiciones de SNR extremo.
- Licencia MIT permite uso comercial, modificación y redistribución con atribución; no se documentan restricciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño reportado es de 0.0 GB, lo que sugiere que los pesos podrían no estar efectivamente subidos o que el repo solo contiene la model card; conviene verificar antes de integrarlo en producción.
- No se especifican versiones de PyTorch ni dependencias exactas; el script de carga usa `weights_only=False`, lo que implica precauciones de seguridad al cargar checkpoints de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Dama12/spectrum-cnn-radioml2016
- Repositorio GitHub (código e informe): https://github.com/Damasoumana1/cognitive-radio-cnn-spectrum-sensing
- Dataset RadioML2016.10b: no disponible enlace directo en la información proporcionada
- Paper o publicación asociada: no disponible
