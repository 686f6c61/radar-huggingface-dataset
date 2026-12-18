# BroomAI/Qwen4-35B-A3B-1.58-Bitnet-CPU

## Resumen

Qwen4-35B-A3B-1.58-Bitnet-CPU es una conversión a formato ternario de 1,58 bits del modelo base Qwen4-35B-A3B, realizada por BroomAI (fundador: kushagra singh). El modelo original es un Mixture-of-Experts de 35,04B parámetros totales que activa aproximadamente 3,32B por token (top-8 de 256 expertos enrutados más un experto compartido), y BroomAI lo ha empaquetado en un formato propietario denominado `.broom` junto con un motor de inferencia en C++ con soporte AVX2/OpenMP que funciona íntegramente en CPU, sin GPU ni CUDA.

La propuesta de valor es clara: un modelo de 35B parámetros que ocupa unos 10 GB en disco y se ejecuta en un equipo convencional con suficiente RAM. La arquitectura base es híbrida, con 40 capas (30 Gated DeltaNet y 10 de atención dispersa con indexer), hyper-connections de 4 flujos y un vocabulario de 248.320 tokens. El contexto declarado en la configuración alcanza 1.048.576 tokens, aunque en esta release solo se han probado contextos cortos.

Es relevante ahora porque demuestra que la cuantización agresiva a 1,58 bits combinada con arquitecturas MoE dispersas permite ejecutar modelos de escala 35B en hardware sin acelerador gráfico, algo impensable con pesos en FP16 o incluso INT4. La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text, si bien esta release es solo de texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con Gated DeltaNet y atención dispersa con indexer |
| Parámetros totales | 35,04B |
| Parámetros activos | ~3,32B por token (top-8 de 256 expertos + 1 experto compartido) |
| Longitud de contexto | Hasta 1.048.576 tokens declarados en configuración; solo probados contextos cortos |
| Tipos de cuantización | Ternaria de 1,58 bits (formato `.broom` v4) |
| Idiomas soportados | Inglés (en) e hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.broom` v4 (~10,3 GB) |
| Capas | 40 (30 Gated DeltaNet + 10 atención dispersa, patrón DDDA repetido) |
| Hidden size | 2048 |
| Expertos | 256 enrutados (top-8) + 1 compartido, ancho de experto 512 |
| Hyper-connections | 4 flujos |
| Vocabulario | 248.320 |
| Modalidad | Solo texto en esta release (módulos de visión no usados) |
| Librería | custom |
| Tamaño del repo | 10,6 GB |

## Arquitectura y entrenamiento

La arquitectura base es un Mixture-of-Experts híbrido con 40 capas que alternan dos tipos de bloque según un patrón DDDA repetido: 30 capas de Gated DeltaNet (un mecanismo de atención lineal con estado recurrente) y 10 capas de atención dispersa con un indexer que selecciona qué posiciones atender. Cada capa MoE dispone de 256 expertos enrutados con top-8 selección más un experto compartido, con ancho de experto 512, y el modelo incorpora hyper-connections de 4 flujos para la mezcla de representaciones residuales. El vocabulario es de 248.320 tokens.

BroomAI no entrenó el modelo base: su trabajo consiste en la conversión ternaria, el formato `.broom` y el runtime de CPU. No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en el modelo original. La innovación técnica destacable de esta release es el empaquetado ternario de 1,58 bits de los expertos, que reduce el modelo a ~10,3 GB, junto con un motor C++ que compila kernels AVX2/OpenMP en tiempo de ejecución y una caché de inferencia (`generate_cpu_cached`) que acelera la decodificación.

## Capacidades

- Generación de texto en inglés e hindi.
- Razonamiento y respuesta a preguntas conversacionales mediante plantilla de chat.
- Generación de código (el ejemplo de la model card incluye una función Python para invertir cadenas).
- Ejecución en CPU sin GPU, con requisitos de AVX2/FMA y suficiente RAM.
- Soporte de contextos largos a nivel de configuración (hasta 1.048.576 tokens), aunque no validado en esta release.
- Inferencia con caché de estado recurrente para las capas Gated DeltaNet.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modo de razonamiento explícito.
- No se documenta soporte de visión en esta release, pese a que el pipeline declarado es image-text-to-text.

## Casos de uso

- Prototipado y experimentación en equipos sin GPU: un desarrollador puede cargar un modelo de 35B en un portátil o servidor con ~10 GB de RAM y probar prompts, plantillas de chat y flujos de generación sin depender de CUDA ni de servicios en la nube.
- Educación e investigación sobre cuantización ternaria: el formato `.broom` y el motor C++ sirven como referencia práctica para estudiar cómo se comporta un MoE de 35B con pesos de 1,58 bits y qué penalización de calidad introduce.
- Inferencia en entornos con restricciones de hardware (edge, servidores antiguos, contenedores sin GPU): el modelo puede desplegarse en máquinas con AVX2 y RAM abundante para tareas de generación de texto de baja concurrencia.
- Generación de código asistida en local: el modelo puede producir funciones y fragmentos de código en Python y otros lenguajes, integrándose en editores o scripts de línea de comandos que no requieran baja latencia.
- Procesamiento de texto en inglés e hindi: útil para aplicaciones bilingües de resumen, reescritura o clasificación en entornos donde no se dispone de acelerador gráfico.
- Evaluación comparativa de motores de inferencia: el runtime permite medir tokens/s, desglose de tiempo por componente (MoE, DeltaNet, atención dispersa, hyper-connections, LM head) y comparar con otras implementaciones en CPU.
- Demostraciones y docencia: el notebook de Kaggle permite ejecutar el modelo en unos minutos sin configuración de GPU, lo que facilita talleres y pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento proporcionados son mediciones de velocidad en una VM de Kaggle con 4 vCPU, batch size 1 y estado estacionario:

| Métrica | Valor |
|---|---|
| Velocidad de decodificación | ~2,6 tokens/s (386 ms por token) |
| Velocidad de prefill | ~5,5 tokens/s (procesamiento token a token en esta versión) |
| RAM en uso tras la carga | ~7,8 GB |

Desglose del tiempo por token decodificado:

| Componente | ms por token |
|---|---|
| Sparse MoE + experto compartido | 142 |
| Gated DeltaNet (30 capas) | 90 |
| Atención dispersa (10 capas) | 59 |
| Hyper-connections | 43 |
| LM head | 37 |
| Otros | 15 |

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está diseñado para ejecutarse en CPU sin GPU.
- RAM estimada: ~7,8 GB en uso tras la carga, con un archivo de pesos de ~10,3 GB en disco.
- CPU: requiere AVX2 y FMA; el rendimiento escala con el número de núcleos y el ancho de banda de memoria.
- GPU recomendadas: no disponibles; el motor no usa CUDA.
- Cabe en consumer GPU: no aplica (no hay soporte GPU en esta release).
- Opciones de despliegue: motor propio `engine/broom_runtime.py` (compila kernels C++ con g++ y OpenMP), notebook de Kaggle, y ejecución local en Linux con Python 3.10+, PyTorch CPU y una build de transformers desde GitHub que incluya la arquitectura `qwen4_moe`.
- Latencia y throughput estimados: ~2,6 tokens/s de decodificación y ~5,5 tokens/s de prefill en una VM de 4 vCPU; en máquinas con más núcleos y mejor memoria se espera mayor velocidad, pero no se proporcionan cifras adicionales.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones de modelos comparables para establecer una comparativa cuantitativa fiable. Como referencia estructural, el modelo base Qwen4-35B-A3B comparte arquitectura MoE de 35B con ~3B activos, pero no se han facilitado cifras de otros modelos de la misma categoría (ternarios o MoE de escala similar) en esta búsqueda.

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-1.58-Bitnet-CPU | 35,04B totales / ~3,32B activos | Hasta 1.048.576 (declarado) | Apache 2.0 | `.broom` v4 | Hugging Face, Kaggle |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | No disponible | No disponible | No disponible | No disponible |
| Alternativas ternarias de escala similar | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo se han probado contextos cortos en esta release, pese a que la configuración declara hasta 1.048.576 tokens; el comportamiento en contextos largos no está validado.
- La modalidad es solo texto: los módulos de visión no se usan, aunque el pipeline declarado sea image-text-to-text.
- Idiomas soportados limitados a inglés e hindi; no hay evidencia de buen rendimiento en castellano ni en otros idiomas.
- El formato `.broom` es propietario y requiere el runtime de BroomAI; no es compatible con vLLM, llama.cpp, Ollama, TGI ni otras herramientas estándar.
- Requiere compilar kernels C++ en tiempo de ejecución (g++, AVX2/FMA, OpenMP) y una build de transformers desde GitHub con la arquitectura `qwen4_moe`, lo que añade fricción de despliegue.
- La cuantización ternaria de 1,58 bits puede degradar la calidad respecto al modelo base en tareas de razonamiento, matemáticas o código; no se han publicado benchmarks que cuantifiquen esta pérdida.
- Riesgo de alucinación no evaluado en la información disponible.
- El rendimiento en CPU (~2,6 tokens/s en 4 vCPU) es bajo para aplicaciones interactivas o de alta concurrencia.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y su procedencia deben verificarse por separado; BroomAI no entrenó el modelo original.
- Sesgos conocidos: no disponibles en la documentación proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/BroomAI/Qwen4-35B-A3B-1.58-Bitnet-CPU
- Notebook de inicio rápido en Kaggle: https://www.kaggle.com/kernels/welcome?src=https://huggingface.co/BroomAI/Qwen4-35B-A3B-1.58-Bitnet-CPU/resolve/main/Broom_Kaggle_Quickstart.ipynb
- Archivo de pesos: https://huggingface.co/BroomAI/Qwen4-35B-A3B-1.58-Bitnet-CPU/resolve/main/Qwen4-35B-A3B-1.58-Bitnet-CPU.broom
- No se han encontrado en la búsqueda web papers, blogs, repositorios adicionales ni demos más allá de los enlaces anteriores.
