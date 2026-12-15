# JimmyJamJr/qwen3-1.7b-base-deeprd-curriculum-4branch-L32

## Resumen

`JimmyJamJr/qwen3-1.7b-base-deeprd-curriculum-4branch-L32` es un ajuste fino completo (full fine-tuning) del modelo base `Qwen/Qwen3-1.7B-Base`, publicado por el usuario JimmyJamJr en Hugging Face. No es un modelo de proposito general: es un experimento de investigacion centrado en una tarea sintetica de prediccion del siguiente paso en pruebas deductivas generadas con un generador DeepRD modificado.

El modelo se entrena con un curriculum de "lookahead" (horizonte de planificacion) por etapas: en cada etapa se muestran problemas cuyo lookahead crece de forma uniforme hasta un limite L_k = 8k, y se avanza a la siguiente etapa cuando la precision exact-match reciente es lo bastante alta. Esta instantanea corresponde a la etapa L = 32 (paso 2.050), con tamano de paso s = 8 y problemas de exactamente cuatro ramas al inicio, de las cuales solo una alcanza el objetivo.

Es relevante como ejemplo de entrenamiento con curriculum sobre razonamiento deductivo sintetico y de mezcla de datos especificos (25% texto general de Dolmino) para evitar olvido catastrofico, no como modelo listo para produccion. Cuenta con 1.720.574.976 parametros y un repositorio de 3,5 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-1.7B-Base) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion posterior no documentada) |
| Idiomas soportados | No disponibles (el entrenamiento usa problemas sinteticos en ingles y texto general de Dolmino) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-1.7B-Base |
| Biblioteca | transformers |
| Tamano del repositorio | 3,5 GB |

## Arquitectura y entrenamiento

La arquitectura corresponde al backbone de `Qwen/Qwen3-1.7B-Base`, un transformer decoder-only denso de 1.720.574.976 parametros. El ajuste es completo (no LoRA ni adaptadores): AdamW con tasa de aprendizaje constante de 5e-5 en precision bf16, con semilla 1234.

El entrenamiento sigue un curriculum sobre el lookahead de los problemas: la etapa k entrena con problemas cuyo lookahead se muestrea uniformemente hasta L_k = 8k, y el modelo avanza a la etapa k+1 cuando su precision exact-match reciente en entrenamiento supera un umbral. La instantanea publicada se guarda al completar la etapa L = 32 (paso 2.050). Cada problema tiene exactamente cuatro ramas al inicio, una de las cuales alcanza el objetivo. La tarea es answer-only: el objetivo es el siguiente atributo, sin texto de razonamiento intermedio. El 25% de los tokens de entrenamiento proviene de texto general de `allenai/dolma3_dolmino_mix-10B-1025` (web, codigo, matematicas, QA, datos de instruccion y trazas de razonamiento, todo como texto plano).

La evaluacion usa decodificacion greedy y compara la primera palabra delimitada por espacio o puntuacion de la continuacion con el atributo gold, sin distinguir mayusculas.

## Capacidades

- Prediccion del siguiente paso en pruebas deductivas sinteticas: dado un conjunto de reglas sobre atributos ficticios, un hecho inicial y un objetivo, el modelo emite el siguiente atributo en una prueba valida.
- Razonamiento deductivo de varios pasos con horizonte de planificacion de hasta 32 pasos (etapa L = 32 completada).
- Resolucion de problemas con cuatro ramas distractoras al inicio, donde solo una conduce al objetivo.
- Generacion de texto en modo continuacion sin plantilla de chat: se introduce el texto del problema terminado en el abridor de prueba y se lee la siguiente palabra.
- Capacidad residual de generacion de texto general por la mezcla del 25% de datos Dolmino, aunque no es el objetivo principal del ajuste.
- No consta soporte de tool calling, function calling, agentes, modo thinking, vision ni audio.

## Casos de uso

- Investigacion en razonamiento deductivo sintetico: sirve como banco de pruebas para estudiar como escala el rendimiento de un modelo pequeno cuando se aumenta el lookahead requerido, comparando curriculums de distinto tamano de paso.
- Estudio de curriculums de entrenamiento: permite reproducir y analizar el efecto de la etapa L = 32 frente a etapas anteriores (L = 8, 16, 24) sobre la precision exact-match.
- Evaluacion de tecnicas de mitigacion de olvido catastrofico: la mezcla del 25% con Dolmino facilita medir el equilibrio entre la tarea sintetica y el texto general.
- Generacion de datos de entrenamiento para tareas de prueba deductiva: el modelo puede usarse como generador de continuaciones de prueba sobre problemas DeepRD para filtrar o ampliar datasets.
- Analisis de robustez ante distractores: los problemas de cuatro ramas permiten evaluar la sensibilidad del modelo a hechos irrelevantes o trampas logicas.
- Base para experimentos de destilacion o ajuste posterior: al ser un full fine-tuning sobre Qwen3-1.7B-Base, puede servir como punto de partida para adaptar el modelo a dominios deductivos reales (verificacion de reglas, sistemas expertos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica documentada es la precision exact-match en entrenamiento usada para decidir el avance de etapa, sin valores numericos concretos publicados.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,4 GB solo de pesos, mas overhead de activaciones y cache KV (en torno a 4-5 GB en total para contextos cortos).
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1,7-2 GB; en 4 bits, alrededor de 1-1,5 GB (cuantizacion no documentada por el autor, valores estimados por tamano).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para bf16; RTX 3060, RTX 4060, RTX 4070 o superiores son suficientes. Para lotes grandes o mayor throughput, A100, H100 o L40S.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas en bf16 y en tarjetas con 4 GB o mas si se cuantiza.
- Opciones de despliegue: transformers (biblioteca declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; vLLM, llama.cpp u Ollama no estan documentados para este repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JimmyJamJr/qwen3-1.7b-base-deeprd-curriculum-4branch-L32 | 1.720.574.976 | No disponible | Prediccion de siguiente paso en pruebas deductivas sinteticas | No disponible | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3-1.7B-Base | 1.720.574.976 | No disponible | Modelo base de proposito general | No disponible en la informacion proporcionada | Hugging Face (modelo base publico) |
| Modelos DeepRD de referencia | No disponible | No disponible | Razonamiento deductivo sintetico | No disponible | No disponible |

La comparativa directa con alternativas de la misma categoria (modelos de razonamiento deductivo sintetico) no esta disponible en la informacion proporcionada. Frente a su modelo base, la diferencia es el ajuste completo con curriculum sobre la tarea DeepRD, a costa de especializacion.

## Limitaciones y advertencias

- Modelo altamente especializado: fuera de la tarea de prediccion de siguiente paso en problemas DeepRD, su utilidad es limitada y su calidad como modelo conversacional o de proposito general no esta documentada.
- Entrenado answer-only: no genera cadenas de razonamiento intermedias; si se espera texto explicativo, el comportamiento no esta garantizado.
- Requiere prompts en texto plano sin plantilla de chat: usar una plantilla de chat puede degradar el rendimiento.
- Licencia no disponible: no se puede confirmar si permite uso comercial; conviene consultar con el autor antes de cualquier despliegue en produccion.
- Idiomas no documentados: el entrenamiento se realiza sobre problemas sinteticos en ingles y texto de Dolmino; el soporte multilingue no esta verificado.
- Sesgos conocidos: no documentados. Al entrenar sobre atributos ficticios y datos web generales, puede heredar sesgos de Dolmino.
- Riesgo de alucinacion: en problemas fuera de distribucion (mas de cuatro ramas, lookahead mayor que 32, reglas no sinteticas) la precision exact-match no esta garantizada.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria ni resultados de evaluacion independientes.
- Longitud de contexto no documentada: no se puede asumir la ventana nativa de Qwen3-1.7B-Base sin verificar la configuracion del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JimmyJamJr/qwen3-1.7b-base-deeprd-curriculum-4branch-L32
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Dataset de mezcla de texto general: https://huggingface.co/datasets/allenai/dolma3_dolmino_mix-10B-1025
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
