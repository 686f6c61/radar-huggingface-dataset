# Lucasgitguy-co/RE-USE-Lite

## Resumen

RE-USE Lite es un modelo de mejora del habla (speech enhancement) desarrollado por Lucasgitguy-co como estudiante destilado no oficial del modelo NVIDIA NemotronLabs RE-USE. Resuelve el problema de limpiar audio degradado: elimina ruido, reverberación, clipping y pérdida de ancho de banda, aceptando entradas de 8 a 48 kHz y midiendo la calidad a 8 y 16 kHz. Es relevante porque comprime un modelo de 9,6 millones de parámetros en 2,38 millones (4,0x más pequeño) manteniendo la arquitectura del profesor, con una aceleración de 5,51x a 16 kHz.

El modelo conserva el encoder y los dos decoders del profesor, pero reduce los 30 bloques TFMamba a solo 4. La arquitectura combina componentes de tipo Mamba con un transformer de audio bidireccional, lo que lo hace apto únicamente para procesamiento offline (no streaming). Aunque la compuerta de calidad fijada antes del entrenamiento no se superó, el modelo se publica para inspección y experimentación, no para producción.

La relevancia práctica radica en su tamaño reducido y sus múltiples formatos de despliegue (PyTorch, MLX para Apple Silicon, GGUF para audio.cpp y WebGPU en navegador), lo que permite ejecutarlo en hardware muy modesto. No obstante, para aplicaciones donde la calidad sea prioritaria, el autor recomienda explícitamente usar el modelo profesor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder + decoders del profesor con 4 bloques TFMamba (Mamba bidireccional) |
| Parametros totales | 2.382.659 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio por ventanas; offline) |
| Tipos de cuantizacion | f32 y f16 (variantes GGUF); safetensors en PyTorch; MLX |
| Idiomas soportados | en (ingles) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

El estudiante reutiliza el encoder y ambos decoders del profesor NVIDIA NemotronLabs RE-USE, sustituyendo los 30 bloques TFMamba originales por 4 bloques seleccionados de forma uniforme. Se trata de un modelo de audio bidireccional (no causal), pensado para procesamiento offline por lotes. La inferencia en PyTorch usa una implementación pura de Mamba sin `mamba_ssm` de CUDA, lo que simplifica el despliegue pero condiciona las cifras de velocidad publicadas.

El entrenamiento se realizó por destilación sobre VoiceBank-DEMAND (habla leída en inglés). Para cada clip de entrenamiento se generaron dos recortes aleatorios de 24.000 muestras a 8, 16, 24 y 48 kHz, añadiendo reverberación sintética, filtrado paso bajo y clipping. La función de pérdida combina términos de magnitud estilo SEMamba, fase anti-wrapping, complejo, tiempo y consistencia contra las salidas del profesor, más 0,3x de los mismos términos contra el habla limpia donde era válido. Se optimizó con AdamW y schedule coseno en una GPU NVIDIA L4 en Modal.

## Capacidades

- Eliminación de ruido de fondo en audio de voz.
- Reducción de reverberación (dereverberación).
- Reparación de clipping (recuperación de picos saturados).
- Extensión de ancho de banda (bandwidth extension) de 8 a 16 kHz y superiores.
- Acepta entradas de 8 a 48 kHz y preserva la frecuencia de muestreo, canales y longitud del audio.
- Salida audio-to-audio: no genera texto ni razonamiento; es exclusivamente un modelo de mejora de señal.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- Capacidad multilingüe: no disponible (entrenado solo con habla leída en inglés).
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Limpieza de grabaciones de voz para transcripción: el modelo elimina ruido y reverberación antes de pasar el audio a un sistema ASR, mejorando la precisión en entornos con ruido de fondo, gracias a su ventana de procesamiento offline por lotes.
- Restauración de archivos de audio históricos: la capacidad de declipping y extensión de ancho de banda permite recuperar grabaciones con saturación o baja frecuencia de muestreo, manteniendo la tasa original del archivo.
- Preprocesado en pipelines de podcasts y videollamadas grabadas: al ser offline, se puede aplicar sobre el archivo completo antes de la edición, reduciendo el ruido de ventiladores, teclados o reverberación de sala.
- Prototipado en navegador: la variante WebGPU permite probar la mejora de audio directamente en el navegador sin instalar dependencias, útil para demos y validación rápida.
- Despliegue en Apple Silicon: la variante MLX permite ejecutar el modelo en Macs con GPU integrada, adecuado para flujos de trabajo locales de edición de audio.
- Investigación en destilación de modelos de audio: el modelo sirve como caso de estudio reproducible de destilación con compuerta de calidad fallida, útil para analizar compromisos entre velocidad y fidelidad.
- Procesamiento por lotes en CPU: con solo 2,38 millones de parámetros y variantes GGUF f16/f32, puede ejecutarse en servidores sin GPU para limpiar grandes volúmenes de audio con requisitos de calidad moderados.

## Benchmarks y rendimiento

| Conjunto | Metrica | Ruidoso | Profesor (30 bloques) | RE-USE Lite | Ratio |
|---|---|---:|---:|---:|---:|
| VoiceBank-DEMAND 16 kHz | PESQ WB | 1,971 | 3,083 | 2,822 | 0,915 |
| VoiceBank-DEMAND 16 kHz | ESTOI | 0,787 | 0,890 | 0,865 | 0,972 |
| VoiceBank-DEMAND 16 kHz | SI-SDR (dB) | 8,445 | 19,152 | 18,425 | 0,962 |
| VoiceBank-DEMAND 16 kHz | DNSMOS OVRL | 2,697 | 3,291 | 3,227 | 0,980 |
| VoiceBank-DEMAND 8 kHz | PESQ NB | 2,946 | 3,907 | 3,668 | 0,939 |
| VoiceBank-DEMAND 8 kHz | ESTOI | 0,786 | 0,887 | 0,862 | 0,972 |
| VoiceBank-DEMAND 8 kHz | SI-SDR (dB) | 8,443 | 19,086 | 18,493 | 0,969 |
| Degradado (reverb/low-pass/clipping) | PESQ WB | 1,392 | 2,546 | 1,994 | 0,783 |
| Degradado | ESTOI | 0,471 | 0,811 | 0,708 | 0,873 |
| Degradado | SI-SDR (dB) | -7,794 | 3,860 | 0,537 | 0,139 |
| Degradado | DNSMOS OVRL | 1,913 | 3,289 | 3,109 | 0,945 |

Velocidad: 5,51x más rápido a 16 kHz, 6,33x a 8 kHz y 12,43x en el conjunto degradado (PyTorch, GPU Apple M4). Consistencia entre formatos frente a PyTorch en CPU (SI-SDR, mayor es mejor): MLX 66,9 dB de media (peor archivo 51,1 dB), GGUF f32 70,9 dB (61,6 dB), GGUF f16 63,2 dB (58,6 dB), navegador 69,1 dB (59,5 dB).

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en f32; el modelo pesa 2,38 millones de parámetros y el repositorio ocupa 0,0 GB.
- GPU recomendadas: cualquier GPU moderna es suficiente; el autor usó una NVIDIA L4 para entrenamiento y una Apple M4 para medir velocidad. Funciona en CPU.
- Cabe en cualquier GPU de consumo, incluidas GTX 1050, RTX 3060, RTX 4090 y GPUs integradas.
- Opciones de despliegue: script `inference.py` en PyTorch (CUDA, GPU Apple o CPU), MLX en Apple Silicon, GGUF mediante audio.cpp y WebGPU en navegador.
- Latencia y throughput: 5,51x más rápido que el profesor a 16 kHz en Apple M4; no se publican cifras absolutas de latencia por archivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | PESQ WB (VBD 16k) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| RE-USE Lite | 2,38 M | 8-48 kHz, offline | 2,822 | OpenMDW-1.1 | PyTorch, MLX, GGUF, WebGPU |
| NVIDIA NemotronLabs RE-USE (profesor) | 9,61 M | 8-48 kHz, offline | 3,083 | OpenMDW-1.1 | PyTorch |
| Modelos SEMamba (referencia en la loss) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La compuerta de calidad fijada antes del entrenamiento falló: PESQ 0,915 en vbd16, 0,939 en vbd8 y 0,783 en el conjunto degradado, por debajo del umbral del 95 %.
- Pérdida severa de SI-SDR en el conjunto degradado (ratio 0,139, de 3,860 dB a 0,537 dB), lo que indica un rendimiento pobre con reverberación, filtrado paso bajo y clipping combinados.
- Entrenado solo con habla leída en inglés de VoiceBank-DEMAND; otros idiomas, canto y grabaciones de campo muy ruidosas están menos probados que en el profesor.
- Solo procesamiento offline y bidireccional: no apto para streaming en vivo.
- Puede suprimir hablantes solapados.
- Las cifras de velocidad provienen del port en PyTorch con Mamba puro, sin `mamba_ssm` de CUDA; el rendimiento real puede variar.
- Licencia OpenMDW-1.1 con aviso de copyright de NVIDIA y NOTICE de Apache-2.0 para Mamba; revisar los términos antes de uso comercial.
- No está afiliado ni respaldado por NVIDIA.
- Riesgo de alucinación no aplica (modelo de audio), pero puede introducir artefactos o distorsión en la señal mejorada.

## Enlaces

- Hugging Face (PyTorch): https://huggingface.co/Lucasgitguy-co/RE-USE-Lite
- Hugging Face (MLX): https://huggingface.co/Lucasgitguy-co/RE-USE-Lite-MLX
- Hugging Face (GGUF): https://huggingface.co/Lucasgitguy-co/RE-USE-Lite-GGUF
- Demo WebGPU: https://lucasgitguy-co-re-use-lite-web.static.hf.space/
- Space page: https://huggingface.co/spaces/Lucasgitguy-co/RE-USE-Lite-web
- Modelo profesor: https://huggingface.co/nvidia/NVIDIA-NemotronLabs-RE-USE
- Repositorio de código: https://github.com/Gitguy268/re-use-lite
- Dataset: https://huggingface.co/datasets/JacobLinCool/VoiceBank-DEMAND-16k
