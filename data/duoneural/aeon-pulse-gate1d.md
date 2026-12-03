# DuoNeural/aeon-pulse-gate1d

## Resumen

AEON-PULSE (`gate1d_77m_linear_T2048_cont`) es un artefacto científico experimental publicado por DuoNeural Lab, no un modelo destinado a producción. Se trata de un modelo híbrido de 77,67 millones de parámetros que combina un mecanismo de estado continuo basado en procesos de Ornstein-Uhlenbeck complejos (Complex OU) con atención de ventana deslizante con detuning KAM en una proporción 3:1. Fue entrenado sobre WikiText-103 con cero filtraciones entre particiones, empleando 106.145.050 tokens de entrenamiento.

El interés del modelo reside en su exploración arquitectónica: sustituye parte de las capas de atención por un mecanismo de memoria continua inspirado en dinámica estocástica, y evalúa la extrapolación de contexto más allá de la ventana nativa de 2048 tokens. Según la model card, alcanza una perplejidad de validación de 29,44 en T=2048 y mejora un 4,09% al comparar la perplejidad de los últimos 64 tokens entre T=256 y T=2048.

Es relevante ahora como banco de pruebas reproducible para investigadores interesados en arquitecturas híbridas atención-estado, extrapolación de contexto y dinámicas de representación (expansores de variedad, puentes de anclaje multiescala, ponderación adaptativa). No debe evaluarse como un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Complex Ornstein-Uhlenbeck + atención deslizante KAM-detuned (ratio 3:1) |
| Parametros totales | 77,67 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens nativos (extrapolación evaluada hasta 2048 desde T=256) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre WikiText-103, predominantemente inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio PyTorch, 0,9 GB) |

Parámetros arquitectónicos adicionales declarados: `L=16`, `D_s=512`, `d_ff=1408`, `W=2048`, `seq=2048`.

## Arquitectura y entrenamiento

El modelo es un transformer híbrido de 16 capas en el que tres de cada cuatro bloques emplean un mecanismo de estado continuo derivado de un proceso de Ornstein-Uhlenbeck complejo, mientras que el bloque restante usa atención de ventana deslizante con detuning KAM. La dimensión del modelo es 512, la dimensión de la capa feed-forward es 1408 y la ventana de atención es de 2048 tokens. La model card menciona además un expansor de variedad L1 intencional con exponente de Lyapunov `+0,846`, un puente de anclaje multiescala Z_3 con valores `[0,1771, 0,1288, 0,3077, 0,3864]` y una ponderación adaptativa con correlaciones `corr_k_entropy = +0,236` y `corr_k_ce = +0,131`.

El entrenamiento se realizó sobre WikiText-103 con cero filtraciones, totalizando 106.145.050 tokens de entrenamiento y 36.000 pasos. No se documenta en la información disponible el uso de RLHF, DPO ni otras fases de alineación; tampoco se detalla la composición exacta del dataset más allá de WikiText-103.

## Capacidades

- Modelado de lenguaje autorregresivo sobre texto tipo WikiText-103; no se documentan capacidades de instrucción ni de diálogo.
- Extrapolación de contexto: la model card reporta evaluación de T=256 a T=2048 con perplejidad de los últimos 64 tokens decreciente (28,31 → 27,15).
- Memoria de estado continuo vía Complex OU, orientada a capturar dependencias de largo alcance sin atención completa.
- Atención de ventana deslizante con detuning KAM para modelado local.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles; el corpus de entrenamiento es WikiText-103, de dominio mayoritariamente inglés.

## Casos de uso

- Investigación en arquitecturas híbridas atención-estado: sirve como referencia reproducible para comparar mecanismos Complex OU frente a atención completa en tareas de modelado de lenguaje, dado que la model card publica perplejidades por longitud de contexto.
- Estudio de extrapolación de contexto: permite analizar cómo evoluciona la perplejidad de los últimos 64 tokens al pasar de T=256 a T=2048, útil para validar técnicas de extensión de ventana.
- Análisis de dinámica de representaciones: los valores de Lyapunov y las correlaciones entre entropía y perplejidad permiten estudiar expansores de variedad y ponderación adaptativa en modelos pequeños.
- Benchmark de eficiencia en modelos de 77 M de parámetros: su tamaño reducido (repositorio de 0,9 GB) facilita experimentos de ablación en una sola GPU consumer.
- Reproducción científica: el repositorio enlazado en GitHub permite replicar el pipeline de entrenamiento sobre WikiText-103 con cero filtraciones.
- Docencia y formación: modelo pequeño y de licencia permisiva para ilustrar arquitecturas híbridas y métricas de perplejidad en cursos de aprendizaje profundo.
- Base para fine-tuning experimental: al ser Apache 2.0 y de tamaño contenido, puede adaptarse a dominios concretos en entornos de investigación, siempre con validación propia.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perplejidad validación T=2048 (nativa) | 29,44 |
| Cross-entropy validación T=2048 | 3,3825 |
| Perplejidad validación T=256 | 34,83 |
| Perplejidad últimos 64 tokens, T=256 | 28,31 |
| Perplejidad últimos 64 tokens, T=512 | 28,11 |
| Perplejidad últimos 64 tokens, T=1024 | 27,51 |
| Perplejidad últimos 64 tokens, T=2048 | 27,15 |
| Mejora relativa T=256 → T=2048 (últimos 64) | -4,09% |
| Exponente de Lyapunov | +0,846 |
| Correlación corr_k_entropy | +0,236 |
| Correlación corr_k_ce | +0,131 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 77,67 M de parámetros, en FP32 ocupa aproximadamente 0,31 GB de pesos; en FP16/BF16 unos 0,16 GB. El repositorio completo pesa 0,9 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer con al menos 2 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna es suficiente; para experimentación cómoda se sugiere RTX 3060, RTX 4090, A100 o H100, aunque el modelo no requiere hardware de gama alta.
- Cabe en GPU consumer: sí, en cualquier GPU con 2 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: al ser un repositorio PyTorch con arquitectura personalizada, la inferencia requiere el código del repositorio GitHub de DuoNeural; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AEON-PULSE (gate1d_77m) | 77,67 M | 2048 | Híbrido Complex OU + atención KAM | Apache 2.0 | Hugging Face + GitHub |
| GPT-2 small | 124 M | 1024 | Transformer denso | MIT | Hugging Face |
| Mamba-130M | 130 M | no disponible | SSM selectivo | Apache 2.0 | Hugging Face |
| RWKV-169M | 169 M | no disponible | Híbrido recurrente | Apache 2.0 | Hugging Face |

La comparación es orientativa por tamaño y categoría arquitectónica; no se dispone de resultados de perplejidad comparables en la información proporcionada para establecer una comparación cuantitativa directa.

## Limitaciones y advertencias

- La propia model card lo declara un artefacto científico experimental, no un modelo de producción.
- Entrenado exclusivamente sobre WikiText-103, un corpus de dominio limitado; el rendimiento fuera de ese dominio no está caracterizado.
- No se documentan capacidades de instrucción, diálogo, tool calling ni alineación (RLHF/DPO).
- Riesgo de alucinación no evaluado; al ser un modelo de modelado de lenguaje sin ajuste instructivo, la generación libre puede ser incoherente.
- Idiomas soportados no documentados; el corpus es predominantemente inglés.
- No se documentan tipos de cuantización ni compatibilidad con runtimes de inferencia estándar.
- Requiere código personalizado del repositorio GitHub para cargar la arquitectura; no es plug-and-play con `transformers`.
- Licencia Apache 2.0 permite uso comercial, pero al tratarse de un artefacto de investigación sin validación de producción, su uso comercial no está respaldado por evaluaciones.
- Los benchmarks publicados se limitan a perplejidad sobre WikiText-103; no hay evaluación en tareas downstream.

## Enlaces

- Hugging Face: https://huggingface.co/DuoNeural/aeon-pulse-gate1d
- GitHub: https://github.com/DuoNeural/AEON-PULSE
