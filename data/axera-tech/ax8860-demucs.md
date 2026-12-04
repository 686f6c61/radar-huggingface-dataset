# AXERA-TECH/AX8860-Demucs

## Resumen

AX8860-Demucs es un paquete de despliegue (delivery package) publicado por AXERA-TECH que contiene el modelo HTDemucs compilado y cuantizado para ejecutarse en la NPU del SoC AX8860 de Axera Semiconductor. No se trata de un modelo de pesos en formato convencional, sino de un artefacto AXMODEL de aproximadamente 105,4 MB, acompañado de binarios C++ verificados, ejemplos en Python, un servicio web sin dependencias y los informes de validación en placa real. Su función es la separación de fuentes musicales en cuatro pistas: batería, bajo, otros y voz.

El modelo resuelve un problema concreto de despliegue en el borde: llevar un separador de audio de calidad (la familia Demucs) a un chip de inferencia de bajo consumo, con cuantización BF16 y planificación en los dos núcleos de la NPU del AX8860. La relevancia actual está en que permite separación de pistas en tiempo casi real sobre hardware embebido, sin GPU dedicada: el autor reporta 5,8 segundos de extremo a extremo para un audio de 15 segundos y unos 104 ms de inferencia NPU por fragmento de 5 segundos.

La ficha se basa exclusivamente en la model card y en los datos públicos del repositorio. No hay información sobre el proceso de entrenamiento original de Demucs, sobre el dataset empleado ni sobre resultados de benchmarks de calidad de separación (SDR, SIR, SAR); el autor solo publica métricas de fidelidad de la conversión y de latencia en placa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HTDemucs (Demucs híbrido transformer) compilado a AXMODEL para NPU AX8860 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de audio `mix[1,2,220500]` y `mag[1,4,2048,216]` |
| Tipos de cuantizacion | BF16 |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | AXMODEL (artefacto compilado para NPU AX8860); no se distribuyen safetensors ni GGUF |
| Tamano del artefacto | ~105,4 MB (AXMODEL); repositorio de 0,1 GB |
| Hardware objetivo | AX8860, modo NPU2, chip verificado AX8860P_CHIP |
| Entradas | `mix[1,2,220500]`, `mag[1,4,2048,216]` |
| Salidas | `x[1,4,4,2048,216]`, `xt[1,8,2205,100]` |
| Pistas separadas | drums, bass, other, vocals |
| Frecuencia de muestreo | 44,1 kHz, estéreo |
| Pipeline | audio-to-audio |

## Arquitectura y entrenamiento

El modelo subyacente es HTDemucs, la variante híbrida de la familia Demucs que combina un codificador-decodificador convolucional en el dominio de la forma de onda con un componente de atención tipo transformer sobre representaciones espectrales. El paquete incluye dos tensores de entrada: la mezcla estéreo en el dominio temporal (`mix`) y una representación de magnitud (`mag`), lo que confirma el enfoque híbrido tiempo-frecuencia. La salida `x` codifica las cuatro pistas y `xt` una representación auxiliar de la rama temporal.

No se dispone de información sobre el dataset de entrenamiento original, el número de tokens o horas de audio, ni sobre si hubo ajuste fino con RLHF o preferencias; esos datos corresponden al modelo Demucs original y no se documentan en esta entrega. La innovación técnica relevante aquí es de despliegue: compilación del grafo a AXMODEL, cuantización BF16 y reparto del cómputo entre los dos núcleos de la NPU del AX8860. El autor indica que la variante NPU4 compila y ejecuta, pero no alcanza la precisión requerida, por lo que la entrega usa NPU2, validada en silicio real.

## Capacidades

- Separación de audio estéreo en cuatro pistas independientes: batería, bajo, otros y voz.
- Procesamiento por fragmentos (chunks) de audio con solapamiento gestionado por el pipeline de inferencia.
- Conversión automática de formatos de entrada (MP3, M4A, WAV) a WAV estéreo de 44,1 kHz en el navegador, dentro del flujo web incluido.
- Servicio web integrado con cola secuencial de tareas, visualización de progreso y descarga individual o en ZIP de las pistas.
- Interfaz de línea de comandos (`run.sh`) y API en Python para integración en scripts.
- SDK en C++ con CMake para incorporar la inferencia en aplicaciones propias.
- No soporta tool calling, function calling, agentes, visión, audio-texto ni generación de lenguaje; es un modelo puramente audio-a-audio.

## Casos de uso

- Producción musical y remezclas: separar una mezcla en stems para editar niveles, aplicar efectos por pista o construir versiones instrumentales y a capela sin acceso a las pistas originales.
- Karaoke y entretenimiento en dispositivos: extraer la voz de una canción en una placa AX8860 integrada en un equipo de audio doméstico, con latencia de ~104 ms por fragmento de 5 segundos.
- Análisis musical y musicología computacional: obtener pistas aisladas de batería y bajo para transcripción rítmica o análisis armónico automatizado en entornos sin GPU.
- Postproducción de vídeo en el borde: separar diálogo y música de una banda sonora para sustituir o atenuar la música manteniendo la voz, ejecutado localmente en un dispositivo de captura.
- Archivística y restauración de audio: aislar la voz de grabaciones con acompañamiento musical para tareas de limpieza o transcripción posterior.
- Educación y práctica instrumental: generar pistas de acompañamiento sin el instrumento del estudiante (por ejemplo, quitar el bajo o la batería) en un dispositivo de bajo coste.
- Prototipado de productos de audio embebidos: usar el paquete como referencia reproducible (binarios verificados, informes de precisión y proyecto de compilación) para evaluar el AX8860 antes de diseñar un producto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de separación (SDR, SIR, SAR) en la información disponible. El autor solo documenta métricas de fidelidad de conversión y de latencia en placa real:

| Metrica | Resultado |
|---|---|
| Fidelidad ONNX frente a PyTorch (`x`) | 1,000000 |
| Fidelidad ONNX frente a PyTorch (`xt`) | 1,000000 |
| Fidelidad tras cuantización BF16 (`x`) | 0,996962 |
| Fidelidad tras cuantización BF16 (`xt`) | 0,999123 |
| Chip de validación | AX8860P_CHIP |
| Salida en placa real | 4 WAV estéreo de 44,1 kHz, no vacíos, 15 s |
| Tiempo extremo a extremo (audio de 15 s) | 5,835 s |
| Inferencia NPU por fragmento de 5 s | ~104 ms |

## Requisitos de hardware

- Hardware obligatorio: SoC AX8860 de Axera con NPU en modo NPU2; el artefacto AXMODEL no es portable a otras NPU ni ejecutable en CPU/GPU convencionales.
- VRAM: no aplica; el modelo se ejecuta sobre la memoria del SoC, no sobre memoria de GPU.
- GPU recomendadas: ninguna; no hay ruta de ejecución en GPU para este paquete.
- Cabe en GPU de consumo: no, el formato es específico de la NPU AX8860.
- Despliegue: binarios C++ incluidos en `bin/`, servicio web en `web/` (Python sin dependencias), ejemplos en `python/` y SDK C++ en `cpp/` con CMake. No se ofrece soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~104 ms por fragmento de 5 s en NPU2; 5,835 s de extremo a extremo para 15 s de audio, incluyendo conversión, troceado, inferencia, codificación y empaquetado. Las tareas del servicio web se procesan en cola secuencial, sin paralelismo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Formato | Hardware |
|---|---|---|---|---|---|
| AX8860-Demucs | no disponible | audio estéreo 44,1 kHz, fragmentos de 5 s | MIT | AXMODEL | NPU AX8860 |
| Demucs / HTDemucs original (Meta) | no disponible en la información | audio estéreo | MIT | PyTorch | CPU/GPU |
| Otras variantes Demucs compiladas para NPU | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con el Demucs original no puede cuantificarse porque esta ficha no dispone de sus parámetros ni de sus métricas de separación. La diferencia esencial es el formato: el paquete de AXERA-TECH es un artefacto de despliegue cerrado a una NPU concreta, mientras que el modelo original se distribuye como pesos PyTorch ejecutables en CPU y GPU.

## Limitaciones y advertencias

- Dependencia total del hardware: el AXMODEL solo se ejecuta en la NPU del AX8860 en modo NPU2; no hay versión para CPU, GPU ni otras NPU.
- La variante NPU4 compila y arranca, pero el autor confirma que su precisión no cumple, por lo que no debe usarse en producción.
- No se publican métricas de calidad de separación (SDR, SIR, SAR); la validación se limita a fidelidad numérica frente a PyTorch y a la existencia de salidas no vacías en placa.
- Entrada restringida a WAV estéreo de 44,1 kHz; el flujo web convierte otros formatos en el navegador, pero la API y la CLI esperan ese formato.
- El procesamiento web es secuencial, sin paralelismo; la latencia crece de forma lineal con la duración del audio y con la cola de tareas.
- El servicio web no configura el arranque automático; hay que lanzarlo manualmente y detener el proceso `web/server.py` para pararlo.
- El paquete de Hugging Face no incluye el proyecto de compilación (`model_convert/`), que solo está en el paquete completo de GitHub, lo que limita la reproducibilidad desde este repositorio.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar los términos de los componentes de terceros incluidos en los binarios.
- Riesgo de artefactos y alucinaciones auditivas (separación imperfecta, sangrado entre pistas) no cuantificado en la documentación disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AXERA-TECH/AX8860-Demucs
- Axera Semiconductor (sitio corporativo): https://axera-tech.com/en
- Producto M57 de Axera: https://www.axera-tech.com/en/product/2826.html
- Origen declarado del modelo: `ml-inory/demucs.axera` (referenciado en la model card; no se proporciona URL directa)
- Paquete completo con el proyecto de compilación: referenciado como paquete de GitHub en la model card; URL no disponible en la información proporcionada
