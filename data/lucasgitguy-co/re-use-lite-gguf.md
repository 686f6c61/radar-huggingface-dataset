# Lucasgitguy-co/RE-USE-Lite-GGUF

## Resumen

RE-USE Lite GGUF es la versión cuantizada en formato GGUF del modelo RE-USE Lite, un estudiante destilado no oficial del modelo universal de mejora de voz NVIDIA NemotronLabs RE-USE. Lo desarrolla el usuario independiente Lucasgitguy-co y resuelve tareas de mejora de habla: eliminación de ruido, desreverberación, declipping y extensión de ancho de banda, aceptando entradas de 8 a 48 kHz. Es relevante ahora porque demuestra un flujo de destilación y cuantización sobre una arquitectura híbrida basada en Mamba, empaquetada para inferencia ligera con audio.cpp.

El modelo mantiene el codificador y los decodificadores del profesor, pero reduce los bloques TFMamba de 30 a 4, pasando de 9.607.747 a 2.382.659 parámetros (4,0 veces más pequeño). La model card declara explícitamente que la puerta de calidad de la versión falló: en el conjunto degradado (reverberación, paso bajo y clipping) el PESQ cae al 78,3 % del profesor y el SI-SDR al 13,9 %, por lo que el autor recomienda usar el profesor cuando prime la calidad.

Esta ficha cubre la variante GGUF, que incluye pesos F32 (recomendado) y F16, y requiere una versión concreta de audio.cpp más un parche para aceptar 4 bloques en lugar de 30. Es un modelo de audio bidireccional offline, no un modelo de lenguaje, y solo declara soporte para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador y decodificadores del profesor RE-USE con 4 bloques TFMamba (Mamba) de los 30 originales |
| Parametros totales | 2.382.659 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio; procesa clips completos de forma bidireccional) |
| Tipos de cuantizacion | F32 y F16 en GGUF; Q8_0 descartado por deriva excesiva (25-35 dB frente a PyTorch) |
| Idiomas soportados | Inglés (en) |
| Licencia | openmdw-1.1 (etiquetada como "other" en los metadatos) |
| Formato de pesos | GGUF (audio.cpp); también existen versiones PyTorch safetensors y MLX |
| Frecuencia de entrada | 8 a 48 kHz; la salida conserva tasa, canales y longitud |
| Modelo base | nvidia/NVIDIA-NemotronLabs-RE-USE |
| Dataset de destilación | JacobLinCool/VoiceBank-DEMAND-16k con reverberación, paso bajo y clipping añadidos |
| Descargas en Hugging Face | 152 |
| Tamano del repositorio | 0,0 GB (redondeado) |

## Arquitectura y entrenamiento

La arquitectura parte del profesor RE-USE, un modelo universal de mejora de voz construido sobre bloques TFMamba (Mamba con atención temporal). El estudiante conserva el codificador y ambos decodificadores del profesor y selecciona 4 bloques TFMamba distribuidos uniformemente de los 30 originales. El entrenamiento se realizó en una GPU en la nube (Modal, NVIDIA L4) con destilación, ajustando la salida del estudiante a la del profesor sobre VoiceBank-DEMAND a 16 kHz con degradaciones añadidas de reverberación, paso bajo y clipping.

La model card define una puerta de calidad previa al entrenamiento que exigía que cada métrica alcanzase al menos el 95 % del profesor en los conjuntos vbd16, vbd8 y degradado, además de ser al menos 5 veces más rápido a 16 kHz. La velocidad se cumplió (5,51 veces a 16 kHz), pero las tres reglas de calidad fallaron, con especial severidad en el conjunto degradado. El autor publica el resultado tal cual para su inspección y recomienda el profesor para uso con requisitos de calidad. Los pesos GGUF incrustan su configuración y no requieren fichero externo.

## Capacidades

- Mejora de voz integral: reducción de ruido, desreverberación, declipping y extensión de ancho de banda en una sola pasada.
- Procesamiento de audio de 8 a 48 kHz, preservando la tasa de muestreo, los canales y la longitud de la señal de entrada.
- Salida audio-a-audio (pipeline `audio-to-audio`) con calidad medida a 8 y 16 kHz.
- Inferencia offline bidireccional sobre clips completos; no está diseñado para streaming en vivo.
- Formato GGUF autocontenido con configuración embebida, cargable mediante audio.cpp.
- No dispone de tool calling, function calling, razonamiento multi-paso ni capacidades de agente; no es un modelo de lenguaje.
- No soporta visión, audio de entrada más allá de la mejora de voz ni generación de texto.
- Capacidad multilingüe no disponible: solo se declara inglés y los datos de destilación son habla leída en inglés.

## Casos de uso

- Limpieza de grabaciones de voz para transcripción: el modelo puede preprocesar audio ruidoso de 8 a 48 kHz antes de pasarlo a un ASR, mejorando el SI-SDR de 8,4 dB a 18,4 dB en VoiceBank-DEMAND a 16 kHz, lo que reduce errores de reconocimiento en entornos con ruido de fondo.
- Restauración de archivos de audio históricos: la combinación de declipping y extensión de ancho de banda permite recuperar grabaciones con recorte y banda limitada, aunque en este escenario el SI-SDR cae a 0,5 dB frente a los 3,9 dB del profesor, por lo que conviene validar la calidad caso por caso.
- Preprocesado en pipelines de podcasts y reuniones: al conservar tasa, canales y longitud, el modelo se inserta como etapa previa a la codificación sin necesidad de remuestrear ni realinear el audio.
- Prototipado en navegador: existe una demo WebGPU publicada en un Space de Hugging Face que permite probar la mejora de voz sin instalación local, útil para evaluar el modelo antes de integrarlo.
- Despliegue en CPU con audio.cpp: el binario `audiocpp_cli` con backend CPU permite ejecutar la mejora en servidores sin GPU, adecuado para procesos por lotes de bajo coste.
- Evaluación de técnicas de destilación: al publicarse los resultados completos frente al profesor, sirve como referencia para estudiar el compromiso entre velocidad (5,51 veces a 16 kHz) y calidad en modelos Mamba de audio.
- Filtrado previo en conjuntos de datos de habla: para normalizar la calidad acústica de corpus antes de entrenar otros modelos, aceptando la pérdida de calidad en condiciones degradadas.

## Benchmarks y rendimiento

Resultados de la model card sobre VoiceBank-DEMAND (vbd16, vbd8 y conjunto degradado con reverberación, paso bajo y clipping):

| Conjunto | Metrica | Ruidoso | Profesor (30 bloques) | RE-USE Lite | Ratio |
|---|---|---:|---:|---:|---:|
| vbd16 | PESQ WB | 1,971 | 3,083 | 2,822 | 0,915 |
| vbd16 | ESTOI | 0,787 | 0,890 | 0,865 | 0,972 |
| vbd16 | SI-SDR (dB) | 8,445 | 19,152 | 18,425 | 0,962 |
| vbd16 | DNSMOS OVRL | 2,697 | 3,291 | 3,227 | 0,980 |
| vbd16 | DNSMOS SIG | 3,346 | 3,544 | 3,501 | 0,988 |
| vbd16 | DNSMOS BAK | 3,126 | 4,104 | 4,054 | 0,988 |
| vbd8 | PESQ NB | 2,946 | 3,907 | 3,668 | 0,939 |
| vbd8 | ESTOI | 0,786 | 0,887 | 0,862 | 0,972 |
| vbd8 | SI-SDR (dB) | 8,443 | 19,086 | 18,493 | 0,969 |
| vbd8 | DNSMOS OVRL | 2,050 | 2,269 | 2,262 | 0,997 |
| vbd8 | DNSMOS SIG | 2,549 | 2,494 | 2,506 | 1,004 |
| vbd8 | DNSMOS BAK | 2,541 | 3,741 | 3,708 | 0,991 |
| Degradado | PESQ WB | 1,392 | 2,546 | 1,994 | 0,783 |
| Degradado | ESTOI | 0,471 | 0,811 | 0,708 | 0,873 |
| Degradado | SI-SDR (dB) | -7,794 | 3,860 | 0,537 | 0,139 |
| Degradado | DNSMOS OVRL | 1,913 | 3,289 | 3,109 | 0,945 |
| Degradado | DNSMOS SIG | 2,346 | 3,540 | 3,395 | 0,959 |
| Degradado | DNSMOS BAK | 2,253 | 4,117 | 4,033 | 0,980 |

Velocidad y fidelidad de formatos:

| Metrica | Valor |
|---|---|
| Aceleración a 16 kHz (PyTorch, M4 GPU) | 5,51x |
| Aceleración a 8 kHz | 6,33x |
| Aceleración en conjunto degradado | 12,43x |
| Parametros frente al profesor | 2.382.659 vs 9.607.747 (4,0x menor) |
| GGUF F32 frente a PyTorch (peor fichero / media) | 61,6 dB / 70,9 dB |
| GGUF F16 frente a PyTorch (peor fichero / media) | 58,6 dB / 63,2 dB |
| MLX frente a PyTorch (peor fichero / media) | 51,1 dB / 66,9 dB |
| Navegador frente a PyTorch (peor fichero / media) | 59,5 dB / 69,1 dB |

## Requisitos de hardware

- VRAM estimada: no disponible; con 2,38 millones de parámetros, los pesos F32 ocupan unos 9,5 MB y los F16 unos 4,8 MB, por lo que el modelo cabe holgadamente en cualquier GPU.
- GPU recomendadas: no se especifican; el entrenamiento se hizo en una NVIDIA L4 y las mediciones de velocidad en una Apple M4 GPU.
- GPU de consumo: sí cabe en cualquier GPU de consumo actual e incluso en CPU; el cuello de botella es el procesamiento de audio, no la memoria.
- Opciones de despliegue: audio.cpp en el commit `a6e32214e762aca6126eb7206a5497f11d064303` con el parche `audiocpp-reuse-depth.patch` de 5 líneas, compilando con `-DAUDIOCPP_MODEL_SET=custom -DAUDIOCPP_MODELS=reuse`; también existen versiones PyTorch (safetensors), MLX para Apple Silicon y una demo WebGPU en el navegador.
- Latencia y throughput: 5,51 veces más rápido que el profesor a 16 kHz en PyTorch sobre M4 GPU; no se publican cifras absolutas de latencia ni de throughput en audio.cpp.
- Nota: audio.cpp estándar solo carga RE-USE con exactamente 30 bloques, de ahí la necesidad del parche para esta variante de 4 bloques.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Calidad (PESQ WB vbd16) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| RE-USE Lite GGUF | 2.382.659 | Audio 8-48 kHz | 2,822 | openmdw-1.1 | GGUF, PyTorch, MLX, WebGPU |
| NVIDIA NemotronLabs RE-USE (profesor) | 9.607.747 | Audio 8-48 kHz | 3,083 | No disponible en la informacion | Hugging Face (nvidia) |
| Modelos de mejora de voz comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al profesor, ya que la información proporcionada no incluye otros modelos de mejora de voz con los que contrastar parámetros, contexto o licencia.

## Limitaciones y advertencias

- La puerta de calidad de la versión falló: PESQ al 91,5 % (vbd16), 93,9 % (vbd8) y 78,3 % (degradado) del profesor; el autor recomienda usar el profesor cuando la calidad sea prioritaria.
- El SI-SDR en el conjunto degradado cae al 13,9 % del profesor (0,537 dB frente a 3,860 dB), lo que indica un rendimiento muy pobre con reverberación, paso bajo y clipping combinados.
- Los datos de destilación son VoiceBank-DEMAND, habla leída en inglés, por lo que otros idiomas, canto y grabaciones de campo muy ruidosas están menos probados que en el profesor.
- Modelo solo offline y bidireccional: no apto para streaming en vivo; puede suprimir hablantes solapados.
- Las cifras de velocidad provienen del port PyTorch con Mamba en PyTorch puro, sin `mamba_ssm` con CUDA, por lo que pueden no trasladarse a otros backends.
- La cuantización Q8_0 se descartó por deriva excesiva (25-35 dB frente a PyTorch); solo F32 y F16 se consideran válidos.
- Requiere una versión concreta de audio.cpp y un parche manual; no funciona con audio.cpp estándar.
- Es un modelo no oficial, no afiliado ni respaldado por NVIDIA; la licencia openmdw-1.1 debe revisarse antes de uso comercial.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí existe riesgo de artefactos o supresión de voz en condiciones acústicas adversas.
- No se han documentado sesgos específicos más allá de la limitación al inglés y al dominio de habla leída.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/Lucasgitguy-co/RE-USE-Lite-GGUF
- Versión PyTorch (safetensors): https://huggingface.co/Lucasgitguy-co/RE-USE-Lite
- Versión MLX para Apple Silicon: https://huggingface.co/Lucasgitguy-co/RE-USE-Lite-MLX
- Demo WebGPU: https://lucasgitguy-co-re-use-lite-web.static.hf.space/
- Página del Space: https://huggingface.co/spaces/Lucasgitguy-co/RE-USE-Lite-web
- Modelo base (profesor): https://huggingface.co/nvidia/NVIDIA-NemotronLabs-RE-USE
- Repositorio audio.cpp: https://github.com/0xShug0/audio.cpp
- Dataset de destilación: https://huggingface.co/datasets/JacobLinCool/VoiceBank-DEMAND-16k
- Paper de referencia 1: arxiv:2603.02641
- Paper de referencia 2: arxiv:2606.25621
