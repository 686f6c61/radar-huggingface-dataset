# EliovpAI/Qwen4-35B-A3B-W3A8-Paiton-RDNA4

## Resumen

Qwen4-35B-A3B-W3A8-Paiton-RDNA4 es una cuantización de 3 bits del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado originalmente por Alibaba Qwen. La versión publicada por EliovpAI está optimizada específicamente para ejecutarse en una única GPU AMD Radeon AI PRO R9700 de 32 GB mediante el runtime Paiton y kernels HIP propios, servida sobre vLLM 0.29 con un plugin dedicado. El objetivo es claro: hacer viable un modelo MoE de gran tamaño en hardware de consumo profesional AMD, un ecosistema tradicionalmente menos cubierto que el de NVIDIA.

El modelo base Qwen4-35B-A3B activa una fracción reducida de sus parámetros por token (arquitectura MoE), lo que permite un throughput alto con un coste computacional contenido. Esta cuantización mantiene los expertos enrutados en 3 bits (con las proyecciones down de las capas 20 a 39 en 4 bits, unos 3,29 bits por peso de experto) y deja la atención, el experto compartido y el resto de pesos densos en fp8 e4m3. El resultado son 41,2 GB de pesos que caben en una GPU de 32 GB junto con caché KV.

La relevancia actual del modelo reside en su combinación de contexto muy largo (499.712 tokens por petición), soporte de visión opcional, decodificación especulativa integrada y unas cifras de rendimiento notables en una sola tarjeta: 333,6 tok/s en decodificación con una petición y 677,7 tok/s con ocho en vuelo. La licencia Apache 2.0 facilita su uso comercial, aunque el despliegue exige el runtime propietario del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con capa de predicción multi-token (MTP) |
| Parámetros totales | 1.534.110.464 (según safetensors del repo; discrepancia con el nombre del modelo "35B-A3B", ver limitaciones) |
| Parámetros activos | No disponible (el nombre indica A3B, ~3B activos, pero no se confirma en la información) |
| Longitud de contexto | 499.712 tokens por petición; caché KV de 685.440 tokens en total (573.376 con `--vision`) |
| Tipos de cuantización | Expertos enrutados a 3 bits (down projections de capas 20-39 a 4 bits, ~3,29 bits/peso); atención, experto compartido y densos en fp8 e4m3 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Paiton propietario, con `FORMAT.md` y `manifest.json`) |

## Arquitectura y entrenamiento

El modelo es una cuantización del Qwen4-35B-A3B original, un transformer de mezcla de expertos. La estructura de pesos se organiza en ficheros por capa del decodificador (`layers/`), una capa MTP separada (`mtp/`) y componentes comunes (`common/`) que incluyen una tabla n-gram (PLE) y las partes en 16 bits compartidas entre los dos conjuntos de pesos publicados (3 y 4 bits). La cuantización emplea códigos de 3 bits con grupos de escala de 64 pesos para los expertos enrutados, 4 bits para las proyecciones down de las capas 20 a 39, y fp8 e4m3 con una escala por fila para atención y pesos densos.

No se dispone de información sobre el proceso de entrenamiento original (número de tokens, composición del dataset, RLHF/DPO) en la documentación proporcionada. La innovación técnica destacable de esta release es el stack de inferencia: kernels HIP propios, decodificación especulativa mediante el drafter Paiton-Q4-35B-Draft (activado por defecto) y una capa MTP que acelera la generación. La fidelidad de la cuantización se midió con KL divergence respecto al modelo de 16 bits (0,0593 [0,0537, 0,0652], frente a 0,0142 del 16 bits contra sí mismo) y con una coincidencia del 90,65 % en el token top-1.

## Capacidades

- Generación de texto conversacional y razonamiento, con modo de pensamiento opcional activable por petición mediante `chat_template_kwargs` con `enable_thinking`.
- Razonamiento matemático: 94,2 % en GSM8K con el drafter activado.
- Generación de código: 98,8 % en HumanEval con thinking y drafter activados.
- Conocimiento general y razonamiento avanzado: 84,5 % en MMLU-Pro (subconjunto emparejado).
- Soporte de visión opcional: al arrancar el servidor con `--vision` se pueden enviar imágenes; los ficheros del procesador de imagen están en el repositorio.
- Decodificación especulativa integrada mediante el drafter Paiton-Q4-35B-Draft, activado por defecto.
- Predicción multi-token (capa MTP) para acelerar la generación.
- Servidor compatible con la API de OpenAI en el puerto 8000 (nombre de modelo `qwen4`).
- Soporte de tool calling y agentes: no confirmado explícitamente en la información disponible, aunque el modelo base Qwen4 lo soporta y la model card menciona conversaciones de agente en la evaluación.

## Casos de uso

- Asistencia conversacional de contexto largo: con 499.712 tokens por petición, el modelo puede mantener conversaciones multi-turno o procesar documentos extensos sin truncar, adecuado para atención al cliente con historial completo o análisis de contratos.
- Generación de código en producción: el 98,8 % en HumanEval y el soporte de servidor compatible con OpenAI permiten integrarlo en pipelines de CI/CD o asistentes de IDE que necesiten completar y revisar código con baja latencia.
- Razonamiento matemático y análisis cuantitativo: el 94,2 % en GSM8K lo hace apto para tutoría, resolución de problemas financieros o verificación de cálculos en herramientas internas.
- Procesamiento de documentos con imágenes: con `--vision` activado, puede extraer información de capturas, diagramas o formularios escaneados combinándola con texto largo.
- Despliegue on-premise en hardware AMD: pensado para organizaciones con GPUs Radeon AI PRO R9700 que quieran servir un MoE grande sin depender de NVIDIA; una sola tarjeta de 32 GB basta.
- Agentes multi-paso y automatización: la ventana de contexto y la velocidad de lectura de prompt (9.624 tok/s con 23.560 tokens) permiten agentes que consulten herramientas y mantengan estado extenso.
- Evaluación e investigación de cuantización: el repositorio incluye métricas de fidelidad (KL, coincidencia top-1) útiles para estudiar el impacto de la cuantización de 3 bits en MoE.

## Benchmarks y rendimiento

Resultados de tareas (thinking activado, comparando 3 bits frente a 4 bits, con y sin drafter):

| Tarea | 3 bits, drafter on / off | 4 bits, drafter on / off |
|---|---|---|
| GSM8K (1.319 preguntas) | 94,2 / 94,1 % | 93,3 / 94,0 % |
| HumanEval (164) | 98,8 / 97,0 % | 95,7 / 95,7 % |
| MMLU-Pro (subconjunto emparejado) | 84,5 / 84,5 % | 84,2 / 83,8 % |

Ninguna diferencia es estadísticamente significativa (todos los intervalos del 95 % contienen cero). MMLU-Pro compara solo las preguntas completadas en ambos brazos (1.306 para 3 bits, 1.193 para 4 bits).

Rendimiento de inferencia en una R9700 (BetterBench 0.6.0, temperatura 0,7, thinking off, drafter on, imagen r2.1, tarjeta a 300 W):

| Métrica | Valor |
|---|---|
| Decodificación, 1 / 2 / 4 / 8 peticiones | 333,6 / 382,6 / 540,4 / 677,7 tok/s |
| Lectura de prompt (1.528 / 5.906 / 11.813 / 23.560 / 47.028 tokens) | 10.005 / 9.911 / 9.752 / 9.624 / 9.421 tok/s |
| Primer token, prompt corto / 113.994 tokens | 54 ms / 12,6 s |
| Decodificación tras prompt de 28.230 / 113.994 tokens, 1 petición | 201,3 / 188,8 tok/s |

Fidelidad respecto al modelo de 16 bits: KL de 0,0593 [0,0537, 0,0652]; coincidencia del token top-1 del 90,65 %; diferencia de log-verosimilitud de +0,0015 [-0,0017, +0,0045] sobre 118 conversaciones (169.310 tokens puntuados).

## Requisitos de hardware

- VRAM: los pesos ocupan 41,2 GB, por lo que requieren una GPU de al menos 48 GB o una R9700 de 32 GB con el runtime Paiton, que gestiona la caché KV en fp8 QSA pages (685.440 tokens en total, 573.376 con visión).
- GPU recomendada: AMD Radeon AI PRO R9700 (32 GB) es el objetivo de diseño; no se documenta soporte para otras GPU AMD ni NVIDIA.
- GPU de consumo: cabe en la R9700, una tarjeta profesional de consumo; no se confirma funcionamiento en GPUs de consumo de gama alta con menos VRAM.
- Despliegue: exclusivamente mediante el runtime Paiton (imagen Docker con vLLM 0.29 + plugin `paiton-vllm-plugin`); no carga en vLLM estándar.
- Latencia y throughput: 333,6 tok/s en decodificación con una petición y 677,7 tok/s con ocho; primer token en 54 ms con prompt corto y 12,6 s con 113.994 tokens.
- Arranque: `bash models/Qwen4-35B-A3B/run-qwen4-35b.sh` desde el checkout del plugin, que verifica cada fichero con `SHA256SUMS` y levanta un servidor OpenAI en el puerto 8000.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (16 bits) | ~35B (A3B) | No disponible | Apache 2.0 | Hugging Face | Modelo base de referencia; mayor precisión, más VRAM |
| Qwen4-35B-A3B-W3A8 (4 bits, mismo autor) | ~35B (A3B) | No disponible | Apache 2.0 | Hugging Face | Alternativa de 4 bits; ligeramente más lenta pero similar en precisión |
| Este modelo (3 bits) | 1.534.110.464 en safetensors | 499.712 | Apache 2.0 | Hugging Face | Optimizado para una R9700 con runtime propietario |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no se puede establecer una comparación de rendimiento cuantitativa más allá de las cifras del propio repositorio.

## Limitaciones y advertencias

- Discrepancia de parámetros: el nombre del modelo indica "35B-A3B", pero el recuento de safetensors del repositorio es de 1.534.110.464 parámetros; conviene verificar el recuento real antes de dimensionar el despliegue.
- Dependencia del runtime Paiton: los pesos no cargan en vLLM estándar ni en llama.cpp, Ollama o TGI; el despliegue queda atado al plugin y la imagen del autor.
- Hardware restringido: diseñado para una AMD Radeon AI PRO R9700; no se documenta soporte para otras GPU, lo que limita la portabilidad.
- Pérdida de fidelidad por cuantización: KL de 0,0593 frente al 16 bits y solo 90,65 % de coincidencia en el token top-1; puede afectar a tareas sensibles a la precisión.
- Idiomas no especificados: la model card no detalla la cobertura lingüística; el rendimiento en castellano no está verificado.
- Riesgo de alucinación: inherente a los modelos generativos; no se documentan medidas específicas de mitigación.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Uso comercial: la licencia Apache 2.0 lo permite, pero el runtime Paiton y los kernels HIP propios pueden tener condiciones adicionales no detalladas.
- Visión opcional: requiere arrancar con `--vision`, lo que reduce la caché KV disponible (573.376 frente a 685.440 tokens).
- Modo de pensamiento desactivado por defecto: hay que activarlo explícitamente por petición.
- Fecha de creación futura (2026-12-04) en los metadatos: conviene tratar las cifras como provisionales hasta verificación independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EliovpAI/Qwen4-35B-A3B-W3A8-Paiton-RDNA4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Plugin de vLLM (Paiton): https://github.com/Eliovp-BV/paiton-vllm-plugin
- Guía del modelo: https://github.com/Eliovp-BV/paiton-vllm-plugin/blob/qwen4-35b-a3b-rocm10-vllm029-20261207-r2.1/models/Qwen4-35B-A3B/README.md
