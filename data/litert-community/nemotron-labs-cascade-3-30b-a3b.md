# litert-community/Nemotron-Labs-Cascade-3-30B-A3B

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B es un modelo de lenguaje de tipo mixture-of-experts (MoE) con arquitectura híbrida Mamba2, desarrollado por NVIDIA (equipo Nemotron Labs) y redistribuido cuantizado por la comunidad litert-community en formato LiteRT-LM para su ejecución en Apple Silicon. Con 30.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, resuelve el problema de desplegar modelos de razonamiento de gran tamaño en hardware de consumo, concretamente en GPU de Macs con chips M-series.

Esta ficha se centra en la variante LiteRT-LM publicada por litert-community, un paquete de 77,3 GB en el repositorio que incluye una cuantización int4 optimizada para GPU de 15,9 GB de tamaño. El archivo ofrece 8.192 tokens de ventana de contexto compartida entre prompt y respuesta, con modo de razonamiento activable o desactivable y una velocidad medida de 136,2 tokens/s en generación y 1.906 tokens/s de lectura de prompt sobre un M5 Max.

Su relevancia actual radica en que demuestra que un MoE híbrido de 30B puede ejecutarse en un Mac con GPU sin sacrificar demasiado rendimiento: obtiene 1.189 respuestas correctas sobre 1.319 preguntas de GSM8K sin razonamiento (90,1 %) y 278 sobre 300 con razonamiento activado (92,7 %), lo que lo convierte en una opción práctica para uso local en entornos Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba2 + MoE (transformer híbrido) |
| Parametros totales | 30.000 millones (30B) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, no confirmado en la información) |
| Longitud de contexto | 8.192 tokens (prompt + respuesta) |
| Tipos de cuantizacion | int4 (archivo principal, 15,9 GB); variantes previas en GPU no especificadas |
| Idiomas soportados | inglés (en); el autor advierte que en árabe la versión nueva es más débil que la v2 |
| Licencia | openmdw-1.1 |
| Formato de pesos | LiteRT-LM (.litertlm), cuantizado para GPU |

## Arquitectura y entrenamiento

El modelo base, `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`, es una arquitectura híbrida que combina capas Mamba2 (state space models) con capas de atención y mezcla de expertos (MoE). Este diseño reduce el coste compute por token al activar solo una fracción de los 30B parámetros, y la componente Mamba2 permite un procesamiento secuencial más eficiente que un transformer denso a igualdad de ventana. No se dispone de detalles sobre el número total de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en la información disponible.

La versión publicada por litert-community es una cuantización int4 del modelo base destinada a **GPU de Apple Silicon** mediante LiteRT-LM. El archivo `Nemotron-Labs-Cascade-3-30B-A3B_int4_gpu_8k_v0210.litertlm` (15,9 GB) soporta 8.192 tokens de contexto compartida yrequiere LiteRT-LM 0.21.0 o superior. El autor advierte de que abrir el archivo con LiteRT-LM 0.19.1 produce errores de cálculo silenciosos. Existe modo de razonamiento con presupuesto de tokens (por defecto hasta 4.096 tokens en pruebas del autor). Las llamadas a herramientas (tool calls) se devuelven como texto en la versión anterior, aunque no se han probado en la nueva.

## Capacidades

- Generación de texto en inglés.
- Razonamiento paso a paso activable o desactivable (modo thinking con presupuesto de tokens).
- Resolución de problemas aritméticos y de palabra (GSM8K), con 90,1 % de acierto sin razonamiento y 92,7 % con razonamiento en la variante nueva.
- Generación de código (ejemplo en la model card: función Python de año bisiesto).
- Procesamiento de prompts largos (prueba exitosa con una lista de ~7.500 tokens).
- Llamadas a herramientas (tool calls) devueltas como texto (en la versión anterior, no probado en la nueva).
- Conversaciones multi-turno (probadas hasta 6 turnos con razonamiento).
- Capacidad multilingüe limitada: inglés como idioma principal; árabe con menor rendimiento en la versión nueva que en la v2.
- No soporta visión ni audio en esta variante: la model card indica explícitamente "GPU only, text only".

## Casos de uso

- **Ejecución local de razonamiento en Mac**: un desarrollador con un Mac M4 Max o M5 Max puede cargar el archivo de 15,9 GB y usar `litert-lm run` con backend GPU para resolver problemas matemáticos o generar código sin enviar datos a la nube. La ventaja es que el archivo cabe en 64 GB de memoria con un pico de 17,2 GB.
- **Generación de código asistida en entornos Apple**: la función de generación de código (ejemplo de año bisiesto) y el modo de razonamiento permiten integrarlo en asistentes de programación locales, evitando la latencia de red y la dependencia de API externas.
- **Procesamiento de documentos técnicos largos**: los 8.192 tokens de contexto compartida permiten pasar un documento completo (por ejemplo, un informe de ~7.500 tokens) y hacer preguntas sobre él; el autor verificó la recuperación de tres valores numéricos concretos.
- **Chatbots multi-turno offline**: las pruebas con conversaciones de tres y seis turnos (con y sin razonamiento) demuestran que es viable para interfaces conversacionales locales, siempre que se gestione la ventana compartida entre prompt y respuesta.
- **Benchmarking y comparación de cuantizaciones**: los datos publicados (GSM8K, velocidad de lectura/escritura) permiten evaluar la pérdida de precisión de int4 frente a las versiones previas y decidir qué archivo desplegar según prioridad (velocidad, árabe o precisión aritmética).
- **Prototipado de agentes con tool calls básicos**: aunque los tool calls se devuelven como texto (no estructurados), puede usarse en prototipos donde un parser postprocesa la salida para invocar funciones locales, sin pretender orquestación robusta.
- **Investigación en modelos híbridos Mamba2/MoE**: el repositorio sirve como referencia práctica para estudiar la inferencia cuantizada de arquitecturas híbridas en hardware de consumo, con mediciones reproduccibles en A100 y M-series.

## Benchmarks y rendimiento

| Benchmark / Métrica | Archivo nuevo (int4_gpu_8k_v0210) | GPU file v2 | GPU file v1 |
|---|---|---|---|
| GSM8K test (1.319 preguntas, think off, M5 Max) | 1.189 correctas (90,1 %) | 1.203 | 1.213 (92,0 %) |
| GSM8K train subset (1.319, think off, NVIDIA A100) | 1.201 | 1.204 | no disponible |
| GSM8K primeros 300 test (think on, ≤3.000 tokens, M5 Max) | 278 (92,7 %) | 270 | no disponible |
| Velocidad lectura de prompt (M5 Max, tokens/s) | 1.906 | 1.264 | no disponible |
| Velocidad escritura de respuesta (M5 Max, tokens/s) | 136,2 | 114,9 | no disponible |
| Memoria pico (M5 Max) | 17,2 GB | 21,5 GB | no disponible |

Nota del autor: sin razonamiento, la diferencia del archivo nuevo frente a v1 es estadísticamente significativa (p = 0,016); frente a v2, todas las diferencias pueden ser azar (p = 0,21, 0,84 y 0,096). Con razonamiento activado, 17 respuestas del archivo nuevo no terminaron dentro de 3.000 tokens frente a 24 de v2.

## Requisitos de hardware

- **VRAM / memoria estimada**: 15,9 GB de archivo más caché; pico medido de 17,2 GB en M5 Max con contexto 8.192.
- **GPU recomendadas**: Apple Silicon M4 Max (128 GB) y M5 Max (64 GB), los dos únicos modelos probados por el autor. El archivo más pequeño probado tenía 64 GB de memoria unificada.
- **Cabe en GPU de consumo**: sí, en Macs con al menos 64 GB de memoria unificada; no hay datos de GPU dedicadas (NVIDIA/AMD) para esta variante LiteRT-LM.
- **Opciones de despliegue**: LiteRT-LM 0.21.0 o superior (CLI `litert-lm run --backend gpu` y API Python `litert_lm.Engine` con `Backend.GPU()`). No hay soporte documentado de vLLM, llama.cpp, Ollama o TGI para este formato.
- **Latencia y throughput**: 1.906 tokens/s de lectura de prompt y 136,2 tokens/s de generación en M5 Max (benchmark de LiteRT-LM 0.21.0, 1.024 tokens in / 256 out, contexto 2.048, caché GPU desactivada).
- **Espacio en disco**: 15,9 GB para el archivo más otro tanto para caché.
- **No probado**: Macs distintos de M4 Max y M5 Max; GPU en Windows; CPU (requiere el archivo antiguo de 20,6 GB con LiteRT-LM 0.19.1 o 0.20).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K (think off) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B int4 (nuevo) | 30B totales / ~3B activos (nombre) | 8.192 | 90,1 % (1.189/1.319) | openmdw-1.1 | LiteRT-LM en HF |
| Nemotron-Labs-Cascade-3-30B-A3B int4 GPU file v1 | 30B totales | 4.096 | 92,0 % (1.213/1.319) | openmdw-1.1 | LiteRT-LM en HF (20,6 GB) |
| Nemotron-Labs-Cascade-3-30B-A3B int4 GPU file v2 | 30B totales | 4.096 | 91,2 % (1.203/1.319) | openmdw-1.1 | LiteRT-LM en HF (20,1 GB) |
| Nemotron-Labs-Cascade-3-30B-A3B (base NVIDIA) | 30B totales / ~3B activos (nombre) | no disponible | no disponible | no disponible | Hugging Face NVIDIA |

No se dispone de comparativa con modelos de otros fabricantes de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- **Solo GPU y solo texto**: la variante LiteRT-LM no soporta CPU ni otros backend; el autor indica "GPU only, text only". No tiene visión ni audio.
- **Versión de LiteRT-LM obligatoria**: requiere 0.21.0 o superior para los archivos GPU. Abrir los archivos con 0.19.1 puede no dar error pero calcular probabilidades incorrectas.
- **Ventana de contexto reducida**: 8.192 tokens compartidos entre prompt y respuesta. Si un mensaje no cabe en lo restante, hay que iniciar una conversación nueva (en Python, con un nuevo `Engine`).
- **Caché obligatoria**: el primer arranque escribe archivos de caché junto al modelo; con los archivos v1 y v2 el autor recomienda desactivarla.
- **Rendimiento inferior en árabe** frente a GPU file v2.
- **Respuestas sin terminar con razonamiento**: 17 de 300 en el archivo nuevo y 24 en v2 no completaron dentro de 3.000 tokens.
- **Tool calls como texto**: las llamadas a herramientas no se devuelven estructuradas, lo que limita la integración en agentes automatizados.
- **Chats con razonamiento**: LiteRT-LM relee el mensaje y la respuesta completa tras cada turno (observado en el archivo antiguo).
- **Riesgo de alucinación**: no documentado cuantitativamente por el autor; el modelo es de 30B con ~3B activos, por lo que la precisión factual fuera de dominios evaluados (GSM8K) es desconocida.
- **Licencia openmdw-1.1**: es una licencia distinta a Apache 2.0; revisar los términos del enlace antes de uso comercial. La model card indica `license: other` con `license_name: openmdw-1.1`.
- **Datos de entrenamiento no publicados**: no se conoce la composición del dataset ni técnicas de alineamiento (RLHF/DPO) en la información disponible.
- **Hardware no validado**: solo probado en M4 Max y M5 Max; no hay datos de otros Macs ni de GPU Windows.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/Nemotron-Labs-Cascade-3-30B-A3B
- Modelo base NVIDIA: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Instalación de uv (requerida para LiteRT-LM): https://docs.astral.sh/uv/getting-started/installation/
- Versión anterior del README del archivo LiteRT-LM (referencia): https://huggingface.co/litert-community/Nemotron-Labs-Cascade-3-30B-A3B/blob/d2047cdedbd2a33beef9ce4b60d5b3d61b86610c/README.md
