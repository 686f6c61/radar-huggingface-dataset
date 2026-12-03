# davinci-prover/davinci-prover-8B-midtrain

## Resumen

DaVinci-Prover-8B-Midtrain es un checkpoint de preentrenamiento continuado (continued pretraining) construido sobre Qwen/Qwen3-8B-Base, desarrollado por el colectivo davinci-prover. El modelo está orientado a matematicas y demostración de teoremas, y se presenta como una etapa intermedia (midtrain) dentro de un pipeline de entrenamiento más amplio, no como un modelo final instruido o alineado. Cuenta con 8.190.735.360 parámetros totales en formato safetensors y un repositorio de 16,4 GB.

La relevancia técnica está en su mezcla de mid-training de 33.052 millones de tokens procesada durante una época completa, con secuencias empaquetadas de 32.768 tokens (32K) y una configuración YaRN con factor de escala 8 que declara una ventana de contexto configurada de 262.144 tokens. Esto lo sitúa como una base densa de 8B con contexto largo y sesgo matemático, pensada para ser afinada posteriormente (SFT, RL o entrenamiento con verificación de pruebas).

Al publicarse bajo licencia Apache 2.0 y con pesos en safetensors compatibles con transformers y text-generation-inference, es utilizable tanto para investigación en razonamiento formal como para servir como cimiento de modelos especializados en Lean, Isabelle o generación de pruebas matemáticas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-8B-Base) |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens configurados (YaRN, factor 8); entrenamiento con secuencias de 32.768 tokens |
| Tipos de cuantización | no disponible en la información proporcionada (pesos publicados en safetensors de precisión completa) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3-8B-Base, un transformer denso de 8B parámetros. Sobre esa base se aplicó un preentrenamiento continuado de una época sobre una mezcla de mid-training de 33.052 millones de tokens, con secuencias empaquetadas de 32.768 tokens. El checkpoint publicado corresponde al paso de optimizador 7.980. La configuración incorpora YaRN con factor de escala 8, lo que extiende la ventana de contexto configurada hasta 262.144 tokens, aunque el entrenamiento se realizó con longitudes efectivas de 32K.

No se detalla en la información disponible la composición exacta del dataset (proporción de matemáticas, código, lenguaje natural o datos formales), ni si hubo fases de RLHF, DPO o ajuste supervisado. Tampoco se especifican innovaciones adicionales como decodificación especulativa o atención lineal. El énfasis declarado en las etiquetas (mathematics, theorem-proving, continual-pretraining) sugiere un corpus con peso significativo de contenido matemático y de demostración formal, pero la mezcla concreta es no disponible.

## Capacidades

- Generación de texto autoregresiva como modelo base, sin alineación instruccional publicada.
- Razonamiento matemático y demostración de teoremas, según el enfoque declarado del proyecto.
- Preentrenamiento continuado sobre Qwen3-8B-Base, por lo que hereda las capacidades lingüísticas y de código de esa familia en la medida en que el mid-training no las haya desplazado.
- Ventana de contexto configurada de 262.144 tokens mediante YaRN (factor 8), con entrenamiento efectivo a 32K.
- Soporte de tool calling / function calling: no disponible (no se documenta en la model card).
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente; al ser un checkpoint base, no se garantiza comportamiento de agente sin ajuste posterior.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponibles; no se documentan.

## Casos de uso

- Investigación en demostración automática de teoremas: sirve como base para afinar con datos de Lean, Isabelle o Coq y evaluar la generación de pruebas formales, aprovechando el sesgo matemático del mid-training.
- Ajuste supervisado para asistentes matemáticos: al ser un checkpoint intermedio, es un punto de partida para SFT con pares pregunta-respuesta de razonamiento matemático antes de desplegar un modelo conversacional.
- Generación de soluciones paso a paso en entornos educativos: se puede afinar para producir explicaciones de problemas de matemáticas, usando la ventana de 32K entrenada para incluir enunciados largos y contexto de curso.
- Entrenamiento con verificación de recompensas (RLVR): útil como política inicial en pipelines de reinforcement learning con verificadores de pruebas, dado su dominio matemático.
- Procesamiento de documentos técnicos largos: la ventana configurada de 262.144 tokens permite, tras validar la degradación con YaRN, ingerir papers o especificaciones extensas en una sola pasada.
- Base para modelos de código con sesgo científico: afinable para generación de código numérico o simbólico (por ejemplo, scripts de álgebra computacional) partiendo del conocimiento heredado de Qwen3.
- Experimentación en investigación de contexto largo: permite estudiar extrapolación con YaRN factor 8 y comparar comportamiento entre 32K de entrenamiento y 262K configurados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 16,4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 20-24 GB como mínimo para contexto corto.
- Cuantización a 8 bits: alrededor de 8-9 GB de pesos; a 4 bits: alrededor de 4,5-5 GB, aunque el autor no publica versiones GGUF ni cuantizadas.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para contexto largo; RTX 4090 (24 GB) para BF16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en BF16 con contexto limitado, o en GPUs de 12-16 GB si se cuantiza (requiere generar las cuantizaciones, no incluidas).
- Opciones de despliegue: transformers, text-generation-inference (etiqueta endpoints_compatible), y previsiblemente vLLM y llama.cpp tras convertir pesos; no se publican artefactos GGUF ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DaVinci-Prover-8B-Midtrain | 8,19B | 262.144 configurados (32K entrenados) | Matemáticas / teoremas, midtrain | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B-Base | ~8B | contexto nativo de la familia Qwen3 (no detallado aquí) | Base generalista | Apache 2.0 | Hugging Face |
| DeepSeek-Prover (familia) | variable (7B en adelante) | no disponible | Demostración formal | licencia específica del proyecto | Hugging Face |
| Llama-3.1-8B | 8B | 128K | Base generalista | Llama 3.1 Community License | Hugging Face |

La comparación con DeepSeek-Prover y Llama-3.1-8B es orientativa: no se dispone de benchmarks del modelo evaluado que permitan contrastar rendimiento real frente a estas alternativas.

## Limitaciones y advertencias

- Es un checkpoint de mid-training, no un modelo instruido: no cabe esperar seguimiento fiable de instrucciones ni formato conversacional sin un ajuste posterior.
- No se documenta la composición del dataset de 33.052 millones de tokens, por lo que el riesgo de sesgos heredados de Qwen3-8B-Base y del corpus matemático no puede evaluarse.
- Riesgo de alucinación elevado en demostraciones formales: sin verificación simbólica, las pruebas generadas pueden ser plausibles pero incorrectas.
- La ventana de 262.144 tokens es una configuración YaRN; el entrenamiento se hizo a 32K, por lo que el rendimiento más allá de 32K puede degradarse y debe validarse empíricamente.
- Idiomas soportados no declarados: no se garantiza calidad multilingüe más allá de la herencia del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe asumir la responsabilidad de validar el modelo en su dominio y de cumplir las condiciones del modelo base si aplican.
- Con solo 50 descargas y 0 likes, es un artefacto de investigación con escasa validación comunitaria; no hay informes independientes de calidad.
- No se publican cuantizaciones oficiales ni resultados de benchmarks, lo que dificulta la planificación de despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/davinci-prover/davinci-prover-8B-midtrain
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- No se han encontrado en la búsqueda web papers, blogs, repositorios o demos adicionales asociados a este modelo.
