# mastic-choi/Alpamayo-1.5-10B-W2-INT8

## Resumen

Alpamayo-1.5-10B-W2-INT8 es una cuantificación solo de pesos (weight-only) del modelo base nvidia/Alpamayo-1.5-10B, un modelo de visión-lenguaje-acción (VLA) orientado a conducción autónoma que recibe 4 cámaras y el historial del ego y produce un texto de razonamiento Chain-of-Causation junto con una trayectoria de 6,4 s. La cuantificación la publica el usuario mastic-choi y reduce el peso de los pesos de 20,6 GiB en BF16 a 7,77 GiB, permitiendo ejecutar el modelo en dispositivos con 16 GB de memoria como la Jetson Orin NX 16GB, donde la versión oficial queda fuera de memoria.

La cuantificación es data-free (round-to-nearest sobre los pesos originales, sin entrenamiento ni datos), con formatos mixtos: las capas MLP del LM (la mitad de los pesos) usan 2-bit en gate/up y 4-bit en down, mientras que atención, lm_head, embeddings, encoder de visión y action expert usan INT8. El cómputo permanece en BF16 (los pesos se descomprimen al usarse), por lo que el beneficio es de memoria, no de velocidad.

El repositorio ocupa 8,2 GB y se distribuye bajo la licencia OpenMDW-1.1 heredada del modelo base, con la advertencia explícita de que es para investigación y no para conducir un vehículo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) sobre transformer con LM, encoder de visión y action expert (detalle de capas no disponible) |
| Parametros totales | 10B (según nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2-bit (group 32), 4-bit (group 128), INT8 (group 128); RTN asimétrico con escala y cero FP16 por grupo |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors (3 shards, 7,62 GiB) |

## Arquitectura y entrenamiento

El modelo base es un VLA de NVIDIA que combina un modelo de lenguaje, un encoder de visión (que procesa 4 cámaras) y un action expert que genera una trayectoria de 6,4 s; la salida incluye además un texto de razonamiento Chain-of-Causation. La cuantificación de este repositorio no modifica la arquitectura: mantiene la estructura del modelo base y sustituye los tensores grandes por representaciones empaquetadas (códigos, escala y cero por módulo) que se descomprimen a BF16 durante la inferencia.

No se ha realizado entrenamiento ni calibración con datos: la cuantización es round-to-nearest (RTN) asimétrica sobre los pesos originales. Las capas MLP del LM (gate/up a 2-bit con grupo 32, down a 4-bit con grupo 128) concentran la mayor compresión; atención, lm_head, embedding, lineales y merger del encoder de visión, action expert y proyecciones de entrada/salida de acción usan INT8 con grupo 128. Las normas, sesgos y patch embedding no se almacenan en este repo y se leen del modelo base en BF16. El autor indica que publicará por separado un adaptador LoRA para recuperar el daño de la cuantización a 2-bit, una vez reentrenado con datos públicos.

## Capacidades

- Generación de trayectorias de conducción de 6,4 s a partir de 4 cámaras y del historial del ego.
- Razonamiento textual Chain-of-Causation que acompaña a la trayectoria.
- Procesamiento multimodal de visión (4 flujos de cámara) integrado con el modelo de lenguaje.
- Salida de acciones mediante un action expert dedicado (pipeline de robótica/autonomous-driving).
- Ejecución en dispositivos con 16 GB de memoria gracias a la cuantización mixta.
- Compatible con el entorno oficial NVlabs/alpamayo1.5 (Python 3.12, torch 2.8.0, transformers 4.57.1, atención sdpa).
- No se documentan capacidades de tool calling, agentes multi-paso ni multilingüismo en la información disponible.

## Casos de uso

- Investigación en conducción autónoma en hardware limitado: permite ejecutar el VLA de 10B en una Jetson Orin NX 16GB para experimentación en vehículo o banco de pruebas, algo imposible con los 20,6 GiB en BF16.
- Evaluación de políticas de conducción en simulación: el modelo genera trayectorias de 6,4 s y texto de razonamiento que pueden registrarse y compararse frente a la política oficial en BF16.
- Prototipado de sistemas de asistencia en dispositivos embebidos: con 7,77 GiB de pesos y un pico medido de 9,14 GiB bajo un límite de 16 GiB, cabe en plataformas de robótica con memoria restringida.
- Estudio de cuantización extrema en VLAs: el repositorio sirve como referencia reproducible de cuantización RTN mixta (2/4/8 bits) sin datos, útil para investigar el impacto del 2-bit en el MLP.
- Base para fine-tuning con LoRA: el autor prevé un adaptador LoRA para recuperar la precisión perdida, por lo que este checkpoint puede servir como punto de partida para investigación en recuperación de calidad tras cuantización.
- Despliegue en pipelines de robótica con el entorno oficial: al cargarse dentro de NVlabs/alpamayo1.5 y usar el loader MIT de mastic-choi/alpamayo-2bit, se integra en flujos existentes de evaluación del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La única métrica de rendimiento proporcionada es de memoria, medida en una RTX A5000 con `torch.cuda.set_per_process_memory_fraction`:

| Metrica | BF16 base | Este modelo |
|---|---:|---:|
| Pesos | 20,6 GiB | 7,77 GiB |
| Bajo límite de 16 GiB | out of memory | ejecuta |
| Pico asignado (límites de 16 y 12 GiB) | - | 9,14 GiB |
| Memoria de proceso en `nvidia-smi` (incluye contexto CUDA) | - | 9.782 MiB |

El pico se midió con el adaptador LoRA de 0,14 GiB adjunto, por lo que es una cota superior. No se ha medido en Jetson.

## Requisitos de hardware

- VRAM estimada: 7,77 GiB de pesos; pico asignado medido de 9,14 GiB y 9.782 MiB de memoria de proceso en `nvidia-smi` (incluye contexto CUDA).
- GPU recomendadas: RTX A5000 (medición realizada); objetivo declarado Jetson Orin NX 16GB. No se especifican otras GPU.
- Cabe en GPU de consumo con 12-16 GB de VRAM según las mediciones del autor (ejecuta bajo límites de 16 y 12 GiB); no se detallan modelos concretos.
- Opciones de despliegue: loader propio en mastic-choi/alpamayo-2bit (MIT) dentro del entorno oficial NVlabs/alpamayo1.5 (Python 3.12, torch 2.8.0, transformers 4.57.1, atención sdpa). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor indica que el cómputo sigue en BF16 (descompresión al uso), por lo que el modelo usa menos memoria pero no es más rápido.
- Requiere descargar también el modelo base nvidia/Alpamayo-1.5-10B para las partes no cuantizadas (normas, sesgos, patch embedding).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alpamayo-1.5-10B-W2-INT8 (este) | 10B | no disponible | 7,77 GiB (2/4/8-bit) | OpenMDW-1.1 | Hugging Face, loader MIT en GitHub |
| nvidia/Alpamayo-1.5-10B (base) | 10B | no disponible | 20,6 GiB (BF16) | OpenMDW-1.1 | Hugging Face, repo oficial NVlabs/alpamayo1.5 |
| Otros VLA de conducción | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación relevante es frente al modelo base: misma arquitectura y licencia, con una reducción de pesos de 20,6 a 7,77 GiB a cambio de pérdida de precisión no cuantificada en benchmarks y sin ganancia de velocidad.

## Limitaciones y advertencias

- La cuantización a 2-bit en gate/up del MLP introduce degradación de calidad no medida; el autor reconoce "daño" del 2-bit y planea un LoRA para recuperarlo.
- Cuantización data-free (RTN) sin calibración: no hay garantía de que la distribución de activaciones reales se represente bien.
- El cómputo permanece en BF16, así que no hay aceleración; solo ahorro de memoria.
- Requiere el modelo base completo para las partes no cuantizadas, por lo que el despliegue necesita ambos repositorios.
- Licencia OpenMDW-1.1 heredada del base: revisar condiciones para uso comercial; NVIDIA no respalda esta derivada.
- Uso declarado solo para investigación; explícitamente no apto para conducir un vehículo real.
- No medido en Jetson todavía; las cifras de memoria son de una RTX A5000.
- Idiomas soportados y longitud de contexto no documentados.
- Riesgo de alucinación en el texto de razonamiento Chain-of-Causation no evaluado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de la pérdida de precisión frente al BF16.

## Enlaces

- Hugging Face: https://huggingface.co/mastic-choi/Alpamayo-1.5-10B-W2-INT8
- Modelo base: https://huggingface.co/nvidia/Alpamayo-1.5-10B
- Código del loader (MIT): https://github.com/mastic-choi/alpamayo-2bit
- Repositorio oficial del modelo base: https://github.com/NVlabs/alpamayo1.5
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
