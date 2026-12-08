# fzkun/mini-qwen4-moe-80m

## Resumen

Mini-Qwen4-MoE-80M es un modelo de lenguaje compacto entrenado desde cero por el desarrollador independiente fzkun, publicado bajo licencia Apache 2.0. Se trata de una reproducción a escala reducida de la arquitectura Qwen4-MoE (clase `Qwen4MoeForCausalLM`), inspirada en el modelo Qwen/Qwen4-35B-A3B, con 82.998.259 parámetros totales según los pesos en safetensors y aproximadamente 35,68M parámetros activos por token gracias a su capa de mezcla de expertos dispersa.

El modelo emplea una arquitectura híbrida de atención en proporción 3:1 que combina capas Gated DeltaNet con capas QSA (atención completa), junto con conexiones residuales de tipo GatedResidual, memoria condicional PLE/Engram en la capa 2 y un bloque MoE con 16 expertos enrutados Top-2 más un experto compartido. Fue entrenado en una única GPU Tesla T4 de Google Colab en aproximadamente 2,6 horas, usando 38,58M de tokens empaquetados para el preentrenamiento y 80.000 diálogos para el ajuste supervisado (SFT).

Su relevancia es fundamentalmente educativa y de investigación: permite estudiar en un solo dispositivo de consumo el comportamiento de componentes arquitectónicos modernos (DeltaNet, MoE disperso, memoria condicional) y sirve como banco de pruebas para técnicas de entrenamiento from-scratch. No está pensado como modelo de producción generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención 3:1 (3 × Gated DeltaNet + 1 × QSA) × 2, MoE disperso, GatedResidual, PLE/Engram |
| Parametros totales | 82.998.259 (79,72M según model card) |
| Parametros activos | 35,68M (expertos enrutados 50,33M, PLE/Engram 9,75M) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en float16 en el ejemplo de uso) |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura híbrida de 8 capas organizadas como (3 × Gated DeltaNet + 1 × QSA) × 2, es decir, tres capas de atención lineal con estado recurrente DeltaNet por cada capa de atención completa QSA. Incorpora conexiones residuales GatedResidual con `hc_count=4` y `hc_lowrank=64`, una capa de memoria condicional PLE/Engram en la posición 2 (con n-gramas de 2 y 3, y 8 cabezas de hash con números primos) y un bloque MoE con 16 expertos enrutados de dimensión 256 con activación Top-2 más un experto compartido de dimensión 256. El tokenizador es un ByteLevel BPE de 6.400 tokens derivado de MiniMind-3, preparado para las etiquetas think y de tool calling.

El entrenamiento se realizó íntegramente desde cero sobre los datasets de MiniMind. La fase de preentrenamiento consumió 38,58M de tokens empaquetados y terminó con una pérdida de 2,4135; la fase de SFT usó 80.000 diálogos y alcanzó una pérdida final de 1,2838. Todo el proceso se completó en una única Tesla T4 en aproximadamente 2,6 horas. No se documentan fases de RLHF ni DPO. La rama `pretrain` del repositorio contiene el checkpoint base y la rama `main` el modelo ajustado para chat.

## Capacidades

- Generación de texto conversacional multi-turno en chino e inglés, con plantilla de chat integrada.
- Razonamiento básico y respuesta a instrucciones tras el ajuste supervisado con 80.000 diálogos.
- Soporte preparado para etiquetas think (modo de razonamiento) y de tool calling a nivel de tokenizador, aunque no se documenta su fiabilidad.
- Generación de código y matemáticas elementales, limitada por el tamaño del modelo y el vocabulario reducido de 6.400 tokens.
- Capacidad multilingüe restringida a chino e inglés.
- No dispone de visión, audio ni otras modalidades.

## Casos de uso

- Investigación educativa sobre arquitecturas híbridas: permite estudiar en una sola GPU de consumo cómo se comportan las capas Gated DeltaNet frente a QSA y el enrutamiento MoE Top-2, sirviendo como material didáctico para cursos de sistemas de IA.
- Prototipado rápido de pipelines de entrenamiento from-scratch: con 2,6 horas de entrenamiento en una T4, es adecuado para validar recetas de preentrenamiento y SFT antes de escalar a modelos mayores.
- Banco de pruebas de tokenizadores y plantillas de chat: su tokenizador ByteLevel BPE de 6.400 tokens permite experimentar con formatos de prompt, etiquetas think y tool calling sin coste elevado.
- Experimentación con memoria condicional PLE/Engram: sirve para medir el impacto de la memoria n-grama en tareas de recuperación de contexto corto en entornos controlados.
- Generación de texto de bajo coste en entornos con recursos mínimos: al caber en cualquier GPU moderna e incluso en CPU, puede usarse para demos interactivas o pruebas de integración de endpoints compatibles con la API de transformers.
- Docencia y divulgación: su naturaleza compacta y su repositorio con visualizador de arquitectura lo hacen útil para explicar el funcionamiento interno de un LLM moderno paso a paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float16 (82,99M de parámetros), por lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: Tesla T4 (sm_75, requiere `use_kernels=False`), L4, A100 y H100 (sm>=80, permiten `use_kernels=True`). Cualquier RTX moderna es suficiente.
- Cabe en GPU de consumo: sí, en todas las RTX y GTX con al menos 2 GB de VRAM; también puede ejecutarse en CPU.
- Opciones de despliegue: transformers >= 5.27.0 (requisito del autor); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. El entrenamiento completo en una T4 sugiere una huella computacional muy reducida, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mini-Qwen4-MoE-80M | 82,99M | 35,68M | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (referencia) | 35B (aprox.) | 3B (aprox.) | no disponible | no disponible | Hugging Face |
| MiniMind (base de datos) | no disponible | no disponible | no disponible | no disponible | GitHub |

La comparación directa con Qwen4-35B-A3B solo es válida a nivel arquitectónico, ya que Mini-Qwen4-MoE-80M es una reproducción a escala reducida y no comparte rendimiento. No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas de tamaño similar.

## Limitaciones y advertencias

- Modelo de muy pequeño tamaño (83M de parámetros): la calidad de generación, el razonamiento y el conocimiento factual son muy limitados en comparación con LLM convencionales.
- Riesgo elevado de alucinación y de respuestas incoherentes, especialmente fuera de los dominios cubiertos por los 80.000 diálogos de SFT.
- Vocabulario reducido de 6.400 tokens: puede fragmentar agresivamente texto técnico, código y términos poco frecuentes.
- Idiomas limitados a chino e inglés; no se garantiza un comportamiento correcto en castellano.
- Longitud de contexto no documentada, lo que impide planificar su uso en tareas que requieran ventanas largas.
- El soporte de tool calling y de etiquetas think está preparado a nivel de tokenizador, pero no se documenta su fiabilidad ni se han publicado evaluaciones.
- Entrenado en una única T4 con datos de MiniMind: probable presencia de sesgos heredados del dataset y ausencia de alineación mediante RLHF o DPO.
- Aunque la licencia Apache 2.0 permite uso comercial, el rendimiento del modelo hace desaconsejable su uso en producción real.
- Requiere transformers >= 5.27.0 y gestión manual del flag `use_kernels` según la arquitectura de la GPU.

## Enlaces

- Hugging Face: https://huggingface.co/fzkun/mini-qwen4-moe-80m
- Repositorio GitHub y visualizador de arquitectura: https://github.com/fzkun/mini-qwen4
- Modelo de referencia Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Datasets MiniMind: https://github.com/jingyaogong/minimind
- SwanLab Pretrain: https://swanlab.cn/@fzkun/Mini-Qwen4-Pretrain/runs/hl8wi27e
- SwanLab Full SFT: https://swanlab.cn/@fzkun/Mini-Qwen4-SFT/runs/rupz56zd
