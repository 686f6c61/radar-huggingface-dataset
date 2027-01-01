# HelgeKeck/Nemotron-Labs-Cascade-3-30B-A3B-Nibbler

## Resumen

Nibbler es un modelo borrador (*draft model*) de decodificación especulativa para el modelo Nemotron-Labs-Cascade-3-30B-A3B. Lo desarrolla HelgeKeck como *fine-tuning* del DSpark drafter de NVIDIA para Nemotron 3.5 Lightning, reentrenado sobre respuestas generadas por Cascade-3. Su función es predecir los siguientes siete tokens de forma semi-autorregresiva para que el modelo grande los verifique en un solo paso, acelerando la inferencia sin alterar el texto final.

El modelo no genera texto por sí mismo: es un componente auxiliar que debe ejecutarse junto a Cascade-3 en un motor compatible (probado únicamente con Nibbler). Aporta una mejora medible frente al drafter original de NVIDIA: 2,09 tokens aceptados de 7 frente a 1,59 en diez *prompts* fuera del entrenamiento, y una media de 169 tokens por segundo frente a 138 sin drafter en una RTX Spark.

Es relevante ahora porque la decodificación especulativa se ha consolidado como técnica estándar para reducir la latencia en modelos MoE grandes, y este trabajo muestra que un ajuste específico del drafter al modelo objetivo (sobre solo 1,15 millones de tokens) mejora la tasa de aceptación sin tocar el modelo principal.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (draft model DSpark, generación semi-autorregresiva; etiqueta base `qwen3`) |
| Parámetros totales | no disponible (el recuento de parámetros del repo no está verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (4 bits) para los pesos; los pesos se redondearon a 4 bits durante el entrenamiento |
| Idiomas soportados | Inglés (mejor rendimiento); ~1 de cada 7 aciertos en otros 20 idiomas, nombres, fórmulas y códigos |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura DSpark (Confidence-Scheduled Speculative Decoding with Semi-Autoregressive Generation), un drafter que predice bloques de siete tokens de forma semi-autorregresiva y que el modelo objetivo verifica en paralelo. La configuración (`config.json`) y los nombres, formas y formatos de los tensores son idénticos a los del drafter DSpark de NVIDIA, de modo que cualquier motor capaz de ejecutar el original con Cascade-3 debería poder ejecutar este.

El entrenamiento se realizó sobre 1,15 millones de tokens generados por Cascade-3 en formato NVFP4, respondiendo a peticiones que el propio modelo inventó (código en varios lenguajes, explicaciones, prosa y razonamiento). No se usaron conversaciones de usuarios ni tareas de benchmarks; una de cada 25 respuestas se reservó para validación. El ajuste duró 2.000 pasos, aproximadamente una hora en la GPU de la RTX Spark. Los *embeddings* y las escalas de bloque de las matrices de 4 bits se conservaron de NVIDIA.

## Capacidades

- Predicción especulativa de los siguientes 7 tokens para Cascade-3; el modelo no genera texto por sí solo.
- Generación semi-autorregresiva de bloques con verificación en un solo paso por el modelo objetivo.
- Mejor tasa de aceptación en inglés y código (C++, Python, C#, JavaScript, SQL).
- Soporte de razonamiento (*thinking*) mediante etiquetas think, con la mejora más alta observada en tareas de planificación (202 tokens/s).
- Compatible con el motor Nibbler (v1.1.0 del kernel para Cascade-3).
- Capacidad multilingüe limitada: ~1 de cada 7 aciertos fuera del inglés.

## Casos de uso

- **Aceleración de asistencia de código en local**: integrar el drafter en un entorno de desarrollo con Cascade-3 desplegado en una GPU de portátil; la media pasa de 138 a 169 tokens/s, con picos de 181 tokens/s en C++.
- **Servidores de inferencia con cuantización NVFP4**: usar el par Cascade-3 + Nibbler como motor de generación en producción cuando se requiere baja latencia, sin cambiar el modelo generador.
- **Generación de explicaciones y documentación**: el drafter mantiene 169 tokens/s en tareas de explicación frente a 134 sin drafter, útil para resúmenes extensos.
- **Flujos de razonamiento y planificación**: en tareas de planificación con etiquetas think alcanza 202 tokens/s frente a 141 sin drafter; adecuado para pipelines de agentes que generan planes largos.
- **Depuración interactiva**: en tareas de detección de errores (*thinking, a bug*) sube a 156 tokens/s frente a 133 sin drafter, útil en entornos de desarrollo iterativo.
- **Generación SQL en herramientas de análisis**: 157 tokens/s frente a 136 sin drafter, adecuado para interfaces que traducen preguntas a consultas.
- **Evaluación comparativa de drafters**: servir como referencia para medir técnicas de decodificación especulativa (DSpark, DFlash 2) sobre Cascade-3.

## Benchmarks y rendimiento

Tokens aceptados de 7 comprobados con decodificación voraz:

| Prueba | DSpark de NVIDIA | Este modelo |
|---|---:|---:|
| Diez prompts fuera del entrenamiento | 1,59 | **2,09** |
| Respuestas no incluidas en el entrenamiento | 1,62 | **2,22** |

Tokens por segundo en portátil con RTX Spark, una petición, 512 tokens, media de dos ejecuciones:

| | Sin drafter | DFlash 2 | DSpark de NVIDIA | Este modelo |
|---|---:|---:|---:|---:|
| C++ | 138 | 162 | 160 | **181** |
| Python | 138 | 174 | 142 | **177** |
| C# | 137 | 145 | 153 | **177** |
| JavaScript | 136 | 162 | 152 | **170** |
| SQL | 136 | 149 | 155 | **157** |
| Explicación | 134 | 137 | 151 | **169** |
| Prosa | 133 | 133 | 134 | **144** |
| Carta | 157 | 156 | 156 | 157 |
| Razonamiento, plan | 141 | 183 | 171 | **202** |
| Razonamiento, bug | 133 | 137 | 148 | **156** |
| Media | 138 | 154 | 152 | **169** |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- No se dispone de la cifra de VRAM; el tamaño del repo es de 1,3 GB.
- La medición se realizó únicamente en una NVIDIA RTX Spark.
- No se ha medido en otras GPU. El autor recomienda DFlash 2 para Nibbler en portátiles con RTX 4070, ya que este drafter no se ha evaluado allí.
- Despliegue: motor Nibbler con el kernel v1.1.0 para Cascade-3 (`nibbler --model <carpeta de Cascade-3> --drafter <carpeta de este repo>`).
- Latencia y rendimiento: media de 169 tokens/s a 512 tokens en RTX Spark; versiones más recientes del kernel son más rápidas con cualquier drafter.

## Comparativa con modelos similares

| Modelo | Función | Tokens aceptados de 7 | Media (tokens/s, RTX Spark) | Licencia |
|---|---|---:|---:|---|
| Este modelo (Nibbler) | Drafter DSpark reentrenado | 2,09 (fuera de entrenamiento); 2,22 (validación) | 169 | OpenMDW 1.1 |
| DSpark de NVIDIA | Drafter DSpark original | 1,59; 1,62 | 152 | OpenMDW 1.1 (según el autor) |
| DFlash 2 | Drafter alternativo | no disponible | 154 | no disponible |
| Sin drafter | Inferencia directa de Cascade-3 | no aplica | 138 | no disponible |

## Limitaciones y advertencias

- El modelo no produce texto: solo acelera la generación cuando el motor verifica cada predicción, como hace Nibbler.
- Exactitud de predicción limitada fuera del inglés: en 20 idiomas adicionales y en nombres, fórmulas y códigos se acepta aproximadamente 1 de cada 7 conjeturas.
- Solo se ha probado con el motor Nibbler y en una RTX Spark; la compatibilidad con otros motores que ejecuten el DSpark original no está verificada.
- No se han publicado benchmarks estándar de calidad del modelo generador; las métricas proporcionadas son de velocidad y tasa de aceptación.
- No es una publicación oficial de NVIDIA («This is not an NVIDIA release»).
- La licencia OpenMDW 1.1 puede imponer condiciones adicionales al uso comercial; debe revisarse el archivo `LICENSE` del repositorio.
- El conjunto de entrenamiento son datos sintéticos generados por Cascade-3; los sesgos de ese modelo pueden reflejarse en el drafter.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HelgeKeck/Nemotron-Labs-Cascade-3-30B-A3B-Nibbler
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4-DSpark
- Modelo objetivo: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Drafter DFlash 2: https://huggingface.co/latencylabs/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2
- Kernel Nibbler para Cascade-3: https://github.com/HelgeMagnusKeck/Nibbler-Kernel-Nvidia-Nemotron-Labs-Cascade-3-30B-A3B
- Scripts de entrenamiento: https://github.com/HelgeMagnusKeck/Nibbler-Kernel-Nvidia-Nemotron-Labs-Cascade-3-30B-A3B/tree/main/tests/train
- Paper DSpark: https://huggingface.co/papers/2607.05147
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
