# flintglass/PrismCpp-9B

## Resumen

PrismCpp-9B es un adaptador LoRA de PEFT publicado por el usuario flintglass, derivado del modelo base Qwen/Qwen3.5-9B, especializado en programación de sistemas en C++20. El objetivo del ajuste fino es mejorar la generación de código C++ moderno que compile sin avisos bajo `-Werror` y pase validaciones de comportamiento indefinido con UBSan y `_GLIBCXX_DEBUG`. El repositorio contiene únicamente el adaptador (`adapter_model.safetensors`, Apache-2.0, 0,2 GB), no los pesos completos; para inferencia local autónoma existe una versión fusionada en GGUF Q4_K_M de 5,29 GB.

El modelo se entrena sobre el corpus sintético flintglass/PrismCpp-Hard-Corpus (3.200 ejemplos de entrenamiento, 300 de validación y 500 de test difícil reservado), con verificación en vivo mediante GCC `g++` bajo `-std=c++20 -O2 -Wall -Wextra -Werror -fsanitize=undefined -fno-sanitize-recover=all -D_GLIBCXX_DEBUG`. La relevancia actual reside en que un modelo de 9B parámetros alcanza en el conjunto `hard_test` un 56,80% de Pass@1 bajo estas condiciones estrictas, frente al 5,80% del modelo base sin ajustar y resultados comparables a modelos mucho mayores como Gemma-4-31B-IT (61,40%) o GPT-OSS-120B (57,60%), con una reducción del 36,3% en tokens de salida medios.

La ficha se basa exclusivamente en la información publicada en el repositorio y en la model card. No hay datos de arquitectura interna detallados más allá de que se trata de un LoRA sobre Qwen3.5-9B, ni de idiomas soportados, pipeline o resultados en benchmarks generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-9B) con adaptador LoRA PEFT |
| Parametros totales | 9B (modelo base; el adaptador LoRA ocupa 0,2 GB en disco) |
| Parametros activos | no disponible (no consta que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (disponible en la variante GGUF separable); el adaptador LoRA va en safetensors sin cuantizar |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF Q4_K_M en el repositorio PrismCpp-9B-GGUF |

## Arquitectura y entrenamiento

PrismCpp-9B es un ajuste fino mediante LoRA (PEFT) sobre Qwen/Qwen3.5-9B, un transformer de 9.000 millones de parámetros. El adaptador se carga sobre el modelo base con `peft.PeftModel.from_pretrained`. No se detalla en la información disponible la configuración del LoRA (rango, módulos objetivo, hiperparámetros de entrenamiento) ni el número exacto de tokens de entrenamiento del modelo base.

El entrenamiento utiliza el corpus flintglass/PrismCpp-Hard-Corpus, compuesto por problemas de programación en C++20 verificados de forma automática con GCC `g++` bajo las banderas `-std=c++20 -O2 -Wall -Wextra -Werror -fsanitize=undefined -fno-sanitize-recover=all -D_GLIBCXX_DEBUG`, incluyendo pruebas unitarias visibles y pruebas adversarias ocultas. El corpus se reparte en 3.200 ejemplos de entrenamiento, 300 de validación y 500 de `hard_test` reservado. La selección de checkpoint se hizo únicamente sobre `validation` (`best_epoch=2`). El corpus es sintético, generado con profesores Apache-2.0 y verificado en vivo; no se especifican técnicas de RLHF o DPO.

## Capacidades

- Generación de código C++20 conforme a STL pura, con requisito de compilación limpia bajo `-Werror` y ausencia de comportamiento indefinido detectado por UBSan y `_GLIBCXX_DEBUG`.
- Razonamiento de programación de sistemas: algoritmos, estructuras de datos, gestión de memoria y programación genérica en C++ moderno.
- Reducción de verbosidad: en el conjunto `hard_test`, la longitud media de salida baja de 1.329,9 a 847,3 tokens (-36,3%) respecto al modelo base.
- Capacidades heredadas del modelo base Qwen3.5-9B (generación de texto general, multilingüismo, tool calling, agentes): no constan documentadas en esta ficha.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think) específicas de este adaptador.

## Casos de uso

- Asistentes de código en IDE especializados en C++20: el adaptador produce funciones y cabeceras STL puras que compilan sin avisos bajo `-Werror`, lo que reduce el ciclo de corrección manual del desarrollador.
- Generación de código para pipelines de CI/CD con validación automática: al estar entrenado contra GCC con UBSan y `_GLIBCXX_DEBUG`, encaja como generador en un bucle de compilación y pruebas unitarias automáticas.
- Migración de código C++ antiguo a C++20: el modelo escribe código moderno conforme a STL, adecuado para propuestas de refactorización verificables con compilador.
- Educación y formación en C++: útil para explicar soluciones idiomáticas y detectar errores de comportamiento indefinido en ejemplos de alumnos.
- Evaluación comparativa de modelos de código: sirve como referencia de un modelo de 9B especializado frente a modelos generalistas mayores en tareas de C++ con criterios estrictos de compilación.
- Generación de pruebas unitarias y casos límite: el modelo ha visto pruebas visibles y ocultas adversarias, por lo que puede proponer casos de prueba para funciones C++.
- Prototipado de componentes de sistemas aislados: cabeceras autocontenidas y funciones de biblioteca de una sola unidad de traducción, que es la distribución sobre la que se ha evaluado.

## Benchmarks y rendimiento

Resultados en el conjunto `hard_test` (n=500) publicados en la model card. Todos los modelos se evalúan bajo las mismas condiciones: `-Werror`, UBSan y `_GLIBCXX_DEBUG`.

| Modelo | All-Cpp20 Pass@1 | Compilación sin avisos | Pass visible | Pass oculto | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT | 61,40% | 73,8% | 73,6% | 61,4% | 1323,0 |
| GPT-OSS-120B | 57,60% | 79,4% | 76,8% | 57,6% | 2090,0 |
| PrismCpp-9B | 56,80% | 76,4% | 70,0% | 56,8% | 847,3 |
| DeepSeek-V3.2 | 45,80% | 73,4% | 66,2% | 45,8% | 1200,9 |
| Qwen3.8-27B | 29,40% | 50,6% | 46,4% | 29,4% | 1621,9 |
| Qwen3.6-35B-A3B | 25,20% | 49,6% | 42,8% | 25,2% | 1432,6 |
| Qwen/Qwen3.5-9B (base) | 5,80% | 19,0% | 12,2% | 5,8% | 1329,9 |

No se han publicado en la información disponible resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K y similares).

## Requisitos de hardware

- Adaptador LoRA: 0,2 GB en disco; requiere cargar el modelo base Qwen3.5-9B.
- Modelo base en BF16: aproximadamente 18-20 GB de VRAM (9B parámetros × 2 bytes más overhead), no disponible como cifra oficial en la información.
- Variante GGUF Q4_K_M: 5,29 GB en disco según la model card; cabe en GPU de consumo con 8 GB o más de VRAM.
- GPU recomendadas para BF16: A100 40/80 GB, H100 80 GB o RTX 4090 24 GB. Para la variante Q4_K_M, cualquier GPU de 8-12 GB es suficiente y también puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: `transformers` + `peft` (carga del adaptador); `llama.cpp` u Ollama con el GGUF PrismCpp-9B-GGUF. No se documenta compatibilidad explícita con vLLM ni TGI para el adaptador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Pass@1 All-Cpp20 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismCpp-9B | 9B (base + LoRA) | no disponible | 56,80% | Apache-2.0 | Adaptador PEFT y GGUF Q4_K_M |
| Gemma-4-31B-IT | 31B | no disponible | 61,40% | no disponible | no disponible |
| GPT-OSS-120B | 120B | no disponible | 57,60% | no disponible | no disponible |
| DeepSeek-V3.2 | no disponible | no disponible | 45,80% | no disponible | no disponible |
| Qwen3.5-9B (base) | 9B | no disponible | 5,80% | Apache-2.0 | Pesos completos en Hugging Face |

La comparación se limita al único benchmark publicado en la materia. Los datos de contexto, licencia y disponibilidad de los modelos alternativos no figuran en la información proporcionada.

## Limitaciones y advertencias

- Distribución de evaluación acotada: el corpus solo cubre cabeceras C++20 autocontenidas de STL pura; proyectos CMake con múltiples unidades de traducción y bibliotecas C++ de terceros quedan fuera de la distribución evaluada, por lo que el rendimiento puede degradarse en esos contextos.
- Corpus sintético: el entrenamiento usa datos generados por profesores Apache-2.0, con el riesgo de sobreajuste a estilos o patrones sintéticos y de sesgos heredados del modelo base Qwen3.5-9B.
- Riesgo de alucinación de API o de comportamiento de bibliotecas no verificadas en compilación; el usuario debe ejecutar GCC con las banderas de verificación antes de aceptar código en producción.
- Licencia Apache-2.0 permite uso comercial, pero el adaptador no incluye los pesos del modelo base Qwen3.5-9B, cuyas condiciones propias deben cumplirse al distribuirlo.
- No se documentan idiomas soportados ni longitud de contexto; no se puede asumir cobertura multilingüe igual a la del modelo base sin verificación.
- Sin datos de benchmarks generalistas publicados: no hay evidencia aquí de que el modelo preserve capacidades fuera del dominio C++20.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; el mantenedor y la continuidad del proyecto no tienen respaldo comunitario observable.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/flintglass/PrismCpp-9B
- Variante GGUF Q4_K_M: https://huggingface.co/flintglass/PrismCpp-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCpp-Hard-Corpus
