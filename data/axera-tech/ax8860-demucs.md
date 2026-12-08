# AXERA-TECH/AX8860-Demucs

## Resumen

AX8860-Demucs es un paquete de despliegue del modelo HTDemucs (Hybrid Transformer Demucs) adaptado para ejecutarse en la NPU del SoC AX8860 de AXERA. El modelo original, desarrollado por Meta AI Research, realiza separación de fuentes musicales: toma una mezcla estéreo y la divide en cuatro pistas independientes (batería, bajo, otros instrumentos y voz). Este repositorio no contiene los pesos originales en PyTorch, sino un artefacto `.axmodel` ya compilado y cuantizado para el hardware objetivo.

El paquete lo publica AXERA-TECH, el fabricante del silicio, y está pensado para desarrolladores que quieran integrar separación de pistas en dispositivos de borde (edge) sin depender de una GPU. El modelo compilado ocupa aproximadamente 105,4 MB, usa cuantización BF16 y explota el doble núcleo de la NPU AX8860 en modo NPU4. La licencia es MIT.

La relevancia práctica está en el rendimiento medido: 5,8 segundos de extremo a extremo para 15 segundos de audio, con unos 104 ms de inferencia por fragmento de 5 segundos. Es una ficha de despliegue embedded, no un modelo de lenguaje, por lo que las métricas de benchmarks de texto no aplican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HTDemucs (Hybrid Transformer Demucs), compilado a AXMODEL para NPU AX8860 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de audio `mix[1,2,220500]` (5 s a 44,1 kHz) y `mag[1,4,2048,216]` |
| Tipos de cuantizacion | BF16 |
| Idiomas soportados | no disponible (tarea de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | AXMODEL (`.axmodel`, ~105,4 MB); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es HTDemucs, una arquitectura híbrida que combina un codificador/decodificador convolucional sobre la forma de onda con un transformer que opera sobre el espectrograma, y que fusiona ambas ramas para estimar las cuatro fuentes. El repositorio no documenta el proceso de entrenamiento del modelo original ni el dataset empleado; esa información corresponde a la publicación original de Demucs y no se reproduce aquí.

La aportación de este paquete es la cadena de compilación y cuantización a AXMODEL para la NPU AX8860. Según la model card, el modo NPU4 compila y ejecuta pero no alcanza la precisión requerida, por lo que la entrega usa el modelo NPU4 validado en silicio real (`AX8860P_CHIP`). Los informes de precisión indican correlación de 1,000000 frente a ONNX/PyTorch y de 0,996962 (`x`) y 0,999123 (`xt`) tras la cuantización BF16. El paquete incluye binarios C++ verificados, ejemplos de Python, servicio web sin dependencias y el proyecto de compilación reproducible (este último solo en la distribución de GitHub, no en Hugging Face).

## Capacidades

- Separación de audio estéreo en cuatro pistas: `drums`, `bass`, `other` y `vocals`.
- Procesamiento por fragmentos (chunks) de 5 segundos con inferencia en NPU.
- Entrada en WAV estéreo a 44,1 kHz; el servicio web convierte MP3, M4A y WAV a ese formato en el navegador antes del envío.
- Servicio web integrado con cola de tareas, visualización de progreso y descarga individual o en ZIP de las pistas.
- Interfaz de línea de comandos (`run.sh`) y API de Python de ejemplo.
- SDK en C++ con CMake para integración en aplicaciones propias.
- No soporta tool calling, agentes, visión ni texto; es exclusivamente audio-to-audio.

## Casos de uso

- Karaoke y eliminación de voz: el modelo aísla la pista `vocals` y permite generar versiones instrumentales o extraer la voz para remezclas, ejecutándose en la propia placa sin subir el audio a la nube.
- Producción musical en estudio: separar una mezcla para remezclar, aplicar procesado independiente a batería o bajo, o samplear stems concretos, con latencia de ~104 ms por fragmento.
- Edición de podcast y vídeo: aislar la voz del habla para reducir ruido de fondo o aplicar ecualización y compresión solo a la locución.
- Herramientas de aprendizaje musical: extraer la pista de batería o bajo para practicar sobre ella, en un dispositivo de bajo coste y consumo.
- Restauración y archivo: recuperar stems de grabaciones antiguas o de material del que solo se conserva la mezcla estéreo.
- Procesamiento en el borde con privacidad: al ejecutarse en la NPU local, el audio no sale del dispositivo, lo que encaja en entornos con requisitos de confidencialidad.
- Integración en pipelines automatizados: el binario C++ y la API de Python permiten encadenar la separación con etapas posteriores de transcripción o análisis musical.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los únicos datos cuantitativos son de validación de precisión y velocidad en hardware:

| Metrica | Resultado |
|---|---|
| Correlacion ONNX/PyTorch (`x`) | 1,000000 |
| Correlacion ONNX/PyTorch (`xt`) | 1,000000 |
| Correlacion tras cuantizacion BF16 (`x`) | 0,996962 |
| Correlacion tras cuantizacion BF16 (`xt`) | 0,999123 |
| Inferencia NPU por chunk de 5 s | ~104 ms |
| Tiempo extremo a extremo (audio de 15 s) | 5,835 s |
| Chip de validacion | AX8860P_CHIP |
| Salida verificada | 4 WAV estereo de 44,1 kHz, 15 s, no vacios |

## Requisitos de hardware

- Hardware objetivo: SoC AXERA AX8860 con NPU en modo NPU4 (doble núcleo). No está pensado para GPU de escritorio.
- VRAM: no aplica; el modelo se ejecuta en la NPU del SoC. El artefacto AXMODEL ocupa ~105,4 MB.
- GPU recomendadas: no aplica. Para ejecutar el modelo original de Demucs fuera de la NPU haría falta una GPU convencional, pero este paquete no la soporta.
- Consumer GPU: no procede; el despliegue es en placa AX8860.
- Opciones de despliegue: binario C++ incluido (`bin/`), servicio web (`web.sh`), script de línea de comandos (`run.sh`) y ejemplo de Python (`python/`).
- Latencia y throughput: ~104 ms por fragmento de 5 s en NPU; ~5,8 s para 15 s de audio de extremo a extremo (incluye conversión, segmentación, inferencia, codificación y empaquetado).

## Comparativa con modelos similares

| Modelo | Tipo | Salida | Contexto/entrada | Licencia | Despliegue |
|---|---|---|---|---|---|
| AX8860-Demucs (este) | HTDemucs compilado | 4 pistas | chunks de 5 s, 44,1 kHz estéreo | MIT | NPU AX8860 |
| Demucs / HTDemucs original (Meta) | PyTorch | 4 pistas (v4) | variable, 44,1 kHz | MIT | GPU/CPU |
| Spleeter (Deezer) | U-Net | 2 o 4 pistas | variable | MIT | TensorFlow, CPU/GPU |
| Open-Unmix (UMX) | LSTM | 4 pistas | variable | MIT | PyTorch, CPU/GPU |

La comparación es cualitativa: no se dispone de métricas SDR publicadas en este repositorio para contrastar con las alternativas. La diferencia clave de este paquete frente a los anteriores es el despliegue en NPU embedded con BF16, no la calidad de separación en sí.

## Limitaciones y advertencias

- Solo se ejecuta en la NPU AX8860; no es portable a otros aceleradores ni a GPU de consumo sin recompilar.
- El modo NPU4 no alcanza la precisión requerida según la model card; se entrega el modelo validado en silicio, con la correlación BF16 indicada (no es una igualdad exacta con el modelo original).
- La entrada debe ser WAV estéreo a 44,1 kHz; el servicio web hace la conversión, pero el uso por CLI exige ese formato.
- El procesamiento es por fragmentos de 5 s, lo que puede introducir artefactos en las uniones si el audio es largo.
- No hay información sobre sesgos, robustez ante géneros musicales concretos ni rendimiento en idiomas, porque la tarea no es lingüística.
- El proyecto de compilación reproducible (`model_convert/`) no está incluido en el paquete de Hugging Face, solo en el de GitHub.
- El servicio web no configura arranque automático; hay que lanzarlo manualmente y detener el proceso `web/server.py`.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo Demucs original de Meta si se redistribuye.

## Enlaces

- Hugging Face: https://huggingface.co/AXERA-TECH/AX8860-Demucs
- Repositorio de origen citado en la model card: `ml-inory/demucs.axera` (no se proporciona URL verificable en la información disponible)
- Demucs original (Meta AI Research): https://github.com/facebookresearch/demucs
- AXERA (fabricante): https://www.axera-tech.com
- No se han encontrado en la información disponible papers, blogs ni demos adicionales específicos de este paquete.
