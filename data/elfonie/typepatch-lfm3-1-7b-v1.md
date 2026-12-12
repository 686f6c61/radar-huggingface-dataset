# Elfonie/typepatch-lfm3-1.7b-v1

## Resumen

TypePatch 1.7B es un ajuste fino especializado del modelo LiquidAI/LFM3-1.7B desarrollado por Elfonie para la recuperación de tipos en binarios sin información de depuración (stripped binaries). Dado el código descompilado de una función y sus accesos a memoria, el modelo predice un parche estructurado para Ghidra que describe campos de estructuras, punteros, tablas virtuales y firmas de funciones. Resuelve un problema clásico de ingeniería inversa: la inferencia manual de tipos a partir de código descompilado es lenta y propensa a errores.

El modelo parte de la arquitectura LFM3 de 1.7B parámetros (1.990.945.600 pesos reales) y se distribuye exclusivamente en formato GGUF para su uso con llama.cpp. Se ha entrenado con ajuste supervisado de todos los parámetros seguido de aprendizaje por refuerzo con GRPO, partiendo de funciones descompiladas emparejadas con información de tipos recuperada de símbolos de depuración.

Su relevancia actual radica en que combina un modelo pequeño (apto para ejecución local en hardware modesto) con salidas estructuradas restringidas por esquema JSON y una integración directa como plugin de Ghidra y servidor MCP, lo que lo convierte en una herramienta práctica para analistas de seguridad y equipos de reversing.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de LiquidAI/LFM3-1.7B) |
| Parametros totales | 1.990.945.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (1.16 GiB), Q8_0 (1.98 GiB) |
| Idiomas soportados | no disponible |
| Licencia | LiquidAI LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo se basa en LiquidAI/LFM3-1.7B, un transformer de 1.7B parámetros. El ajuste fino partió de funciones descompiladas emparejadas con información de tipos recuperada de símbolos de depuración. El proceso de entrenamiento consistió en un ajuste supervisado de todos los parámetros (full-parameter SFT) seguido de aprendizaje por refuerzo con GRPO; el checkpoint publicado corresponde al paso 160 de GRPO. Los scripts de preparación de datos, entrenamiento y las funciones de recompensa están publicados en el repositorio del proyecto.

La innovación principal no reside en la arquitectura sino en el pipeline de inferencia: el cliente envía la arquitectura, la convención de llamada, el código descompilado, los accesos a memoria observados y las llamadas cercanas, y construye un esquema JSON por función que restringe la salida del modelo. Además, el sistema incorpora procesamiento entre funciones (stitching) para consolidar parches y una calibración específica publicada junto al modelo.

## Capacidades

- Predicción de parches de tipos estructurados para Ghidra: campos de estructura (offset, tamaño, tipo, puntero a, dimensión de array), punteros, tablas virtuales y firmas de funciones.
- Salida restringida por esquema JSON por función, lo que garantiza el formato del parche.
- Integración como plugin de Ghidra (requiere Ghidra 12.2 y JDK 25) y como servidor MCP.
- Procesamiento entre funciones para consolidar estructuras compartidas (con limitaciones, ver más abajo).
- Modo de chat general cuando se omite el contexto de descompilación.
- Soporte de decodificación con restricciones (constrained decoding) incluido en el servidor.
- No se documentan capacidades multilingües, de visión ni de audio.

## Casos de uso

- Recuperación de tipos en binarios C/C++ sin símbolos: el modelo recibe el código descompilado y los accesos a memoria y devuelve un parche con campos tipados que Ghidra aplica para mostrar `param_1->field_0x34` en lugar de aritmética de punteros.
- Análisis de malware: un analista puede procesar por lotes funciones descompiladas de muestras y obtener estructuras de datos parciales que aceleren la comprensión del binario, con revisión manual posterior.
- Auditoría de seguridad de software propietario: reconstruir estructuras internas de bibliotecas sin depuración para evaluar superficies de ataque y flujos de datos.
- Integración en pipelines de CI/CD de reversing: el servidor headless permite barridos automáticos sobre conjuntos de funciones, como el barrido de 200 funciones completado en 4m 45s en una A100.
- Asistencia a ingenieros de reversing en sesiones interactivas de Ghidra: el plugin sugiere parches sobre la función activa mientras el analista revisa y acepta los cambios.
- Investigación sobre descompilación y tipado: el modelo y sus scripts de entrenamiento sirven como base para experimentos de recuperación de tipos con RL y salidas estructuradas.
- Uso en entornos aislados: con `typepatch serve --no-download` y los archivos en caché, el modelo funciona completamente offline, adecuado para laboratorios sin conexión.

## Benchmarks y rendimiento

Evaluación sobre 200 funciones C++ optimizadas de Box2D y TinyXML2, ejecutadas en una A100 con cuatro workers, incluyendo las restricciones de decodificación y el procesamiento entre funciones de TypePatch:

| Metrica | TypePatch Q4 | LFM3 Q4 | Qwen4 35B (sin razonamiento) |
|---|---:|---:|---:|
| Precision de tipos de campo | 50.1% | 34.1% | 42.4% |
| Precision de punteros | 90.5% | 50.2% | 86.4% |
| Exhaustividad de punteros | 49.7% | 72.4% | 66.6% |
| F1 de punteros | 64.2% | 59.3% | 75.2% |
| VRAM pico | 2.37 GiB | 2.36 GiB | 26.41 GiB |

Además, sobre 433 funciones, tanto Q4 como Q8 obtuvieron un F1 de offset de byte del 90.1%; el F1 de punteros fue del 58.2% para Q4 y del 57.0% para Q8. El barrido de 200 funciones tardó 4m 45s con TypePatch, frente a 8m 32s de LFM3 y 18m 35s de Qwen4 sin razonamiento.

## Requisitos de hardware

- VRAM estimada: unos 2.37 GiB en pico con Q4_K_M, según la evaluación del autor; Q8_0 ocupa 1.98 GiB en disco.
- GPU recomendadas: cualquier GPU con al menos 3 GB de VRAM; el autor validó en una A100, pero el tamaño permite GPUs de consumo.
- Cabe en GPU de consumo: sí, en modelos con 4 GB o más de VRAM (por ejemplo, RTX 3050 en adelante); también puede ejecutarse en CPU mediante llama.cpp.
- Despliegue: llama.cpp con `llama-server`, el servidor `typepatch serve` (que descarga y verifica Q4 y el archivo de calibración), y el plugin de Ghidra.
- Requisitos de software: Python 3.12+, build reciente de llama.cpp, Ghidra 12.2 y JDK 25 para el plugin.
- Throughput: 200 funciones en 4m 45s con cuatro workers en una A100, lo que equivale a aproximadamente 1.4 segundos por función en ese entorno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 punteros (benchmark del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TypePatch 1.7B (Q4) | 1.7B | no disponible | 64.2% | LFM Open License v1.0 | GGUF en Hugging Face |
| LiquidAI/LFM3-1.7B (Q4) | 1.7B | no disponible | 59.3% | LFM Open License v1.0 | Hugging Face |
| Qwen4 35B (sin razonamiento) | 35B | no disponible | 75.2% | no disponible | no disponible |

TypePatch mejora la precisión de tipos de campo y la precisión de punteros respecto a su modelo base, con un coste de VRAM unas once veces menor que el del modelo de 35B, aunque con menor exhaustividad de punteros y menor F1 global que este último.

## Limitaciones y advertencias

- Los tipos inferidos deben revisarse antes de confiar en ellos: un parche puede superar la validación de esquema y de sintaxis C y aun así ser incorrecto o fallar al aplicarse en Ghidra.
- Las estructuras compartidas entre funciones se detectan mal: en la prueba local de 200 funciones C++, el stitcher recuperó solo el 9.2% de las fusiones esperadas.
- Las estimaciones de confianza no son fiables en Rust y son menos precisas en x86 de 32 bits; el barrido headless usa comentarios por defecto en binarios Rust detectados y omite binarios Go detectados.
- La exhaustividad de punteros es baja (49.7%), por lo que se pierden aproximadamente la mitad de los punteros reales.
- No se dispone de información sobre sesgos, idiomas soportados ni longitud de contexto.
- La licencia es la LiquidAI LFM Open License v1.0, no una licencia de código abierto estándar; deben revisarse sus condiciones antes de un uso comercial.
- El modelo está especializado en una tarea concreta; su uso como chat general no está evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Elfonie/typepatch-lfm3-1.7b-v1
- Repositorio del proyecto: https://github.com/Elfonie/TypePatchLLM
- Instalación del plugin: https://github.com/Elfonie/TypePatchLLM#install
- Informe completo de evaluación: https://github.com/Elfonie/TypePatchLLM/blob/main/benchmarks/RESULTS.md
- Demo: https://huggingface.co/Elfonie/typepatch-lfm3-1.7b-v1/resolve/main/assets/typepatch_demo.mp4
- Preparación de datos: https://github.com/Elfonie/TypePatchLLM/tree/main/data_factory
- Scripts de entrenamiento: https://github.com/Elfonie/TypePatchLLM/tree/main/train
- Funciones de recompensa GRPO: https://github.com/Elfonie/TypePatchLLM/blob/main/train/grpo_rewards.py
- Esquema de prompt y salida: https://github.com/Elfonie/TypePatchLLM/blob/main/serving/schema.py
- Ejemplo de función de entrada: https://github.com/Elfonie/TypePatchLLM/blob/main/examples/extracted_game_entity.json
- Instrucciones del plugin, wheel y agente: https://huggingface.co/Elfonie/typepatch-lfm3-1.7b-v1/blob/main/tools/README.md
- Calibración: https://huggingface.co/Elfonie/typepatch-lfm3-1.7b-v1/resolve/main/typepatch_v1_calibration.json
- Hashes SHA-256: https://huggingface.co/Elfonie/typepatch-lfm3-1.7b-v1/resolve/main/sha256.json
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia LFM: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- llama.cpp: https://github.com/ggml-org/llama.cpp/releases
