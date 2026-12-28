# jayyun98/Nemotron-Labs-Dory2.0-4B-Draftfit-SelfDraft

## Resumen

Nemotron-Labs-Dory2.0-4B-Draftfit-SelfDraft es una variante experimental del modelo NVIDIA Nemotron Labs Dory2.0 4B publicada por el usuario de Hugging Face jayyun98. No es un modelo nuevo, sino una receta de decodificacion especulativa (SelfDraft, version J3) que combina una copia cuantizada Q4_K_M del modelo base como borrador y el GGUF BF16 original de NVIDIA en modo de dos bucles como verificador.

El problema que aborda es la latencia de inferencia de los modelos de profundidad recurrente: Dory2.0 4B puede ejecutar varios bucles sobre la misma pila, lo que mejora la calidad pero reduce el throughput. La propuesta usa un clasificador de 45 parametros entrenado con 100.000 pasos de AdamW para decidir cuando detener el borrador y verificar con el modelo BF16, logrando 32,47 tok/s frente a 20,72 tok/s (1,57x) en un Apple M5 Pro con coincidencia exacta de los 2.304 token IDs de salida.

Es relevante ahora porque demuestra que se puede acelerar la decodificacion de un modelo de razonamiento recurrente en hardware de consumo (Apple Silicon con Metal) sin cambiar los pesos verificados ni sacrificar fidelidad en decoding greedy, aunque el experimento es pequeno (36 prompts, 64 tokens de salida) y requiere un driver llama.cpp personalizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de profundidad recurrente (recurrent-depth), heredada de NVIDIA Nemotron Labs Dory2.0 4B; el paquete J3 anade un clasificador auxiliar de 45 parametros |
| Parametros totales | 4.116.202.816 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE); el clasificador de parada anade 45 parametros |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M para el borrador (`k1-q4km.gguf`, 2,69 GB); BF16 para el verificador (GGUF oficial de NVIDIA) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | OpenMDW 1.1 (`other`, `license_name: openmdw-1.1`) |
| Formato de pesos | GGUF (borrador Q4_K_M y verificador BF16) |

## Arquitectura y entrenamiento

El modelo base, NVIDIA Nemotron Labs Dory2.0 4B, emplea una arquitectura de profundidad recurrente: la misma pila de transformer se ejecuta reiteradamente, de modo que el numero de bucles funciona como un control implicito de computo por token. El experimento J3 explota esta propiedad para la decodificacion especulativa: un borrador Q4_K_M ejecuta un bucle para proponer tokens y el GGUF BF16 original ejecuta dos bucles para verificar.

El clasificador de parada (45 parametros) se entreno durante 100.000 pasos de AdamW y J3 usa el checkpoint del paso 32.500, compartido con la version J2. La heuristica de parada detiene el borrador cuando el producto acumulado de las puntuaciones de acuerdo predichas cae por debajo de 0,70 o cuando la cadena alcanza 12 tokens. Tras un rechazo, el siguiente lote de verificacion reconstruye hasta 16 tokens ya confirmados de estado. Los datos de ajuste citados en la model card son `openai/gsm8k`, `sahil2801/CodeAlpaca-20k` y `tatsu-lab/alpaca`, empleados para construir prompts de evaluacion por dominio (matematicas, codigo y general) y para el entrenamiento del clasificador. No se detalla el numero de tokens de preentrenamiento del modelo base en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva en ingles en modo conversacional.
- Razonamiento con modo de pensamiento: los benchmarks incluyen 64 tokens de salida que cuentan el razonamiento.
- Rendimiento destacado en matematicas (aceptacion de borrador del 87,87% en el dominio de math del benchmark J3).
- Generacion de codigo (aceptacion del 82,59% en el dominio de codigo).
- Decodificacion especulativa con verificacion exacta: los 2.304 token IDs de salida coinciden con el modelo de dos bucles en decoding greedy.
- Ejecucion en Apple Silicon mediante Metal y un driver llama.cpp personalizado (`./j3`).
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Aceleracion de inferencia local en Mac con Apple Silicon: usar el borrador Q4_K_M y el verificador BF16 con el driver `./j3` para pasar de 20,72 a 32,47 tok/s en generacion de 64 tokens con decoding greedy, manteniendo identicos los token IDs de salida.
- Generacion de codigo asistida en local: el dominio de codigo alcanza 31,63 tok/s frente a 20,83 tok/s (1,52x) con 4,61 tokens aceptados por ronda, adecuado para autocompletado interactivo en un Mac con 12 GB libres para los dos GGUF y la compilacion.
- Razonamiento matematico offline: el dominio de math logra 38,22 tok/s (1,87x) y un 87,87% de aceptacion, util para resolver problemas de tipo GSM8K en entornos sin GPU dedicada.
- Evaluacion y experimentacion en decodificacion especulativa: el repositorio incluye `results/j3-benchmark.json`, `results/j3-repeat.json` y `results/j3-ablation.json` para reproducir y comparar configuraciones de borrador y verificador.
- Prototipado de drivers llama.cpp personalizados: el codigo `j3.cpp`, el cuantizador `quant.cpp` y la receta `recipe-j3.json` sirven como base para integrar SelfDraft en pipelines propios de llama.cpp.
- Investigacion sobre modelos de profundidad recurrente: permite medir el efecto del numero de bucles (uno para borrador, dos para verificador) sobre throughput y aceptacion sin modificar los pesos verificados.
- Reproduccion de resultados con `prepare.py`, `build.sh` y `summary.py`: util para validar en un M5 Pro los tiempos de primera token (145 ms en dos bucles frente a 250 ms con SelfDraft) y decidir si la ganancia de decodificacion compensa respuestas muy cortas.

## Benchmarks y rendimiento

Los datos provienen de una pasada emparejada en Metal con 36 prompts repartidos a partes iguales entre tres dominios, decoding greedy y 64 tokens de salida incluido el razonamiento; las velocidades excluyen el procesamiento del prompt.

| Dominio | Dos bucles (tok/s) | SelfDraft J3 (tok/s) | Velocidad relativa | Aceptados / ronda | Aceptacion |
|---|---:|---:|---:|---:|---:|
| Math | 20,41 | 38,22 | 1,87x | 7,17 | 87,87% |
| Code | 20,83 | 31,63 | 1,52x | 4,61 | 82,59% |
| General | 20,92 | 28,89 | 1,38x | 3,89 | 76,00% |
| Todos | 20,72 | 32,47 | 1,57x | 4,94 | 82,06% |

Incluyendo el procesamiento del prompt, el throughput pasa de 20,09 a 29,21 tok/s (1,45x) y el tiempo medio hasta el primer token sube de 145 a 250 ms. En un conjunto separado de seis prompts ejecutados tres veces se midio 35,44 frente a 20,54 tok/s (1,73x) con 5,19 tokens de borrador aceptados por ronda y coincidencia de los 1.152 token IDs.

## Requisitos de hardware

- Espacio en disco: aproximadamente 12 GB libres para ambos GGUF (borrador Q4_K_M de 2,69 GB mas verificador BF16) y la compilacion; el tamano del repo es de 2,7 GB.
- Hardware validado: Apple M5 Pro con Metal; el autor cita Apple Silicon y llama.cpp como objetivo del experimento.
- VRAM/RAM estimada: no disponible de forma explicita; la model card indica que ambos contextos permanecen en memoria, lo que implica mantener cargados los dos modelos simultaneamente.
- GPU recomendadas: no disponible; solo se han publicado mediciones en Apple Silicon.
- Despliegue: driver llama.cpp personalizado (`j3.cpp`) compilado con CMake, Xcode Command Line Tools y Python 3.11+; el archivo JSON del clasificador no puede pasarse a `llama-server -md`, y ejecutar el GGUF solo no activa J3.
- Latencia: tiempo hasta el primer token medio de 250 ms con SelfDraft frente a 145 ms en dos bucles; el autor advierte que en respuestas muy cortas el coste de procesar el prompt en ambos modelos puede superar la ganancia de decodificacion.
- Throughput: 32,47 tok/s (excluyendo prompt) y 29,21 tok/s (incluyendo prompt) en el benchmark de 36 prompts.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Dory2.0-4B-Draftfit-SelfDraft (J3) | 4.116.202.816 (mas clasificador de 45 parametros) | No disponible | 32,47 tok/s frente a 20,72 tok/s (1,57x) en M5 Pro | OpenMDW 1.1 | GGUF Q4_K_M en Hugging Face; driver propio |
| NVIDIA Nemotron Labs Dory2.0 4B GGUF (BF16, modelo base) | 4.116.202.816 (segun metadatos del modelo derivado) | No disponible | 20,72 tok/s en dos bucles en el mismo benchmark | No disponible en la informacion | GGUF BF16 oficial de NVIDIA en Hugging Face |
| Draftfit SelfDraft J2 (version anterior, borrador BF16) | Mismo base | No disponible | 0,93x respecto a su linea base emparejada, con 5,56 tokens aceptados por ronda | OpenMDW 1.1 (mismo repositorio) | Revision anterior en el mismo repositorio de Hugging Face |

No se dispone de datos sobre otras alternativas comparables de decodificacion especulativa en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental: el propio repositorio lo etiqueta como `experimental`; no hay garantia de estabilidad del driver ni de soporte a largo plazo.
- Evaluacion reducida: 36 prompts y 64 tokens de salida, decoding greedy; el autor senala que no son evaluaciones de respuestas completas ni de muestreo, y que las repeticiones se hicieron sobre prefijos cortos en un solo Mac.
- El tiempo hasta el primer token empeora (145 ms a 250 ms) porque ambos modelos procesan el prompt; en respuestas muy cortas el resultado neto puede ser peor.
- Restriccion de despliegue: el clasificador `calibrator.json` no funciona con `llama-server -md`; se necesita el driver `./j3` compilado desde el repositorio Draftfit.
- El GGUF cuantizado por si solo no activa J3; la aceleracion depende del driver que fija un bucle para el borrador y dos para el verificador.
- Solo ingles (`en`); sin datos de contexto maximo ni de comportamiento multilingue.
- No hay documentacion sobre sesgos, tasa de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- Licencia OpenMDW 1.1: debe revisarse el texto completo en openmdw.ai para confirmar condiciones de uso comercial y obligaciones de atribucion del modelo base de NVIDIA.
- Verificador BF16: el despliegue mantiene dos pesos en memoria, lo que limita el uso en equipos con menos de aproximadamente 12 GB libres para archivos y compilacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jayyun98/Nemotron-Labs-Dory2.0-4B-Draftfit-SelfDraft
- Borrador Q4_K_M (GGUF, 2,69 GB): https://huggingface.co/jayyun98/Nemotron-Labs-Dory2.0-4B-Draftfit-SelfDraft/resolve/main/k1-q4km.gguf
- Modelo base NVIDIA NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Revision BF16 del modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF/tree/a08b6fd522cfca5b2a5d63cb075073da944125c9
- Proyecto Draftfit en GitHub: https://github.com/JayYun98/Draftfit
- Clasificador (calibrator.json): https://huggingface.co/jayyun98/Nemotron-Labs-Dory2.0-4B-Draftfit-SelfDraft/blob/main/calibrator.json
- Version J2 en el repositorio: https://huggingface.co/jayyun98/Nemotron-Labs-Dory2.0-4B-Draftfit-SelfDraft/tree/7e47373ebb909c7e899e8438de307afb8b1f26f5
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Resultados por prompt: https://huggingface.co/jayyun98/Nemotron-Labs-Dory2.0-4B-Draftfit-SelfDraft/blob/main/results/j3-benchmark.json
- Ejecuciones repetidas: https://huggingface.co/jayyun98/Nemotron-Labs-Dory2.0-4B-Draftfit-SelfDraft/blob/main/results/j3-repeat.json
- Ablaciones: https://huggingface.co/jayyun98/Nemotron-Labs-Dory2.0-4B-Draftfit-SelfDraft/blob/main/results/j3-ablation.json
- Metodo: https://huggingface.co/jayyun98/Nemotron-Labs-Dory2.0-4B-Draftfit-SelfDraft/blob/main/METHOD.md
- Codigo del driver: https://huggingface.co/jayyun98/Nemotron-Labs-Dory2.0-4B-Draftfit-SelfDraft/blob/main/j3.cpp
- Cuantizador: https://huggingface.co/jayyun98/Nemotron-Labs-Dory2.0-4B-Draftfit-SelfDraft/blob/main/quant.cpp
- Receta de cuantizacion: https://huggingface.co/jayyun98/Nemotron-Labs-Dory2.0-4B-Draftfit-SelfDraft/blob/main/recipe-j3.json
- Curva de entrenamiento: https://huggingface.co/jayyun98/Nemotron-Labs-Dory2.0-4B-Draftfit-SelfDraft/blob/main/results/training.json
- Resultados previos BF16: https://huggingface.co/jayyun98/Nemotron-Labs-Dory2.0-4B-Draftfit-SelfDraft/blob/main/results/benchmark.json
