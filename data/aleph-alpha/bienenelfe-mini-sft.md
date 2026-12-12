# Aleph-Alpha/Bienenelfe-Mini-SFT

## Resumen

Bienenelfe-Mini SFT es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Aleph-Alpha, el laboratorio de investigación de Aleph Alpha. Se trata de la etapa de ajuste supervisado (SFT) del modelo Bienenelfe-Mini, entrenada a partir de Bienenelfe-Mini Base. Con 11.924.513.024 parámetros totales y un tamaño de repositorio de 23,9 GB en safetensors, el modelo está diseñado específicamente para investigación sobre modelos de lenguaje y arquitecturas MoE.

El modelo procesa texto en alemán e inglés y cuenta con una longitud de contexto nativa de 262.144 tokens, pudiendo procesar hasta 1.048.576 tokens aunque con posible degradación de calidad en tareas complejas más allá de la longitud nativa. Su propósito declarado es servir como base para pipelines de entrenamiento y ajuste fino, entornos de aprendizaje por refuerzo, evaluación comparativa y herramientas de interpretabilidad, así como para prototipar asistentes y flujos agénticos antes de migrar a modelos mayores.

Es relevante porque Aleph-Alpha publica un checkpoint tras cada etapa de entrenamiento (Base, SFT y RL), permitiendo a los investigadores estudiar qué cambia en cada fase y reutilizar los checkpoints como punto de partida para su propio SFT o RL. El modelo es lo suficientemente pequeño como para ejecutarse y entrenarse con hardware modesto, lo que lo hace accesible para experimentación académica. El autor advierte explícitamente que no está destinado a producción ni a integración en sistemas de IA desplegados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer |
| Parametros totales | 11.924.513.024 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.048.576 tokens con posible degradacion |
| Tipos de cuantizacion | no disponible (pesos en safetensors; existe version GGUF de la etapa RL) |
| Idiomas soportados | Aleman (de) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Bienenelfe-Mini SFT emplea una arquitectura Mixture-of-Experts (MoE) con 11.924.513.024 parámetros totales. El número de parámetros activos por token no se especifica en la información disponible. El modelo se entrena en tres etapas secuenciales: Base, SFT (esta ficha) y RL. La versión SFT se obtiene mediante ajuste supervisado a partir de Bienenelfe-Mini Base y, según el autor, no ha pasado por una fase de aprendizaje por refuerzo, lo que la diferencia del checkpoint final Bienenelfe-Mini (etapa RL).

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas como RLHF o DPO en esta etapa. La etapa RL posterior incorpora una variante con destilación on-policy (OPD) desde Bienenelfe 1.1. El modelo requiere el paquete `aleph-alpha-inference` (versión 3 o superior), que proporciona un plugin de vLLM con soporte para el parser de razonamiento y de tool calling `bienenelfe1`. El contexto nativo es de 262.144 tokens, ampliable hasta 1.048.576 tokens con posible pérdida de calidad en tareas complejas.

## Capacidades

- Generación de texto conversacional en alemán e inglés.
- Modo de razonamiento configurable mediante el parámetro `reasoning_effort` con cuatro niveles: `none`, `low`, `medium` y `high`, que determina cuánto "piensa" el modelo antes de responder.
- Soporte de tool calling / function calling mediante el parser `bienenelfe1` y la opción `--enable-auto-tool-choice` de vLLM.
- Soporte de flujos agénticos y razonamiento multi-paso, según el uso previsto declarado por el autor.
- Capacidad para prototipar asistentes, flujos agénticos y sistemas de recuperación (retrieval) antes de migrar a un modelo mayor.
- Procesamiento de contextos largos (hasta 262.144 tokens nativos).
- No se mencionan capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Investigación sobre arquitecturas MoE: el checkpoint SFT permite estudiar qué cambia respecto a la etapa Base y comparar con la etapa RL, al publicarse un checkpoint por fase.
- Punto de partida para ajuste fino supervisado propio: investigadores pueden reutilizar el modelo como base para su propio SFT sobre dominios específicos, aprovechando que es pequeño y entrenable con hardware modesto.
- Entornos de aprendizaje por refuerzo: el modelo sirve como política inicial en pipelines de RL, dado que el autor lo orienta explícitamente a este tipo de experimentos.
- Evaluación comparativa (benchmarking): útil como sujeto de pruebas en arneses de evaluación de modelos pequeños, con etiquetas de idioma EN/DE en los benchmarks publicados.
- Herramientas de interpretabilidad y análisis: los investigadores pueden inspeccionar el comportamiento interno y las salidas del modelo en estudios de análisis.
- Prototipado de asistentes y flujos agénticos: permite validar prototipos de asistentes o sistemas de recuperación antes de trasladarlos a un modelo mayor, con revisión humana obligatoria de las salidas antes de actuar sobre ellas.
- Experimentación con razonamiento configurable: el parámetro `reasoning_effort` permite estudiar el compromiso entre latencia y calidad de razonamiento en distintos niveles.

## Benchmarks y rendimiento

La model card incluye tablas de evaluación comparativa con modelos pequeños recientes (MoE de 0,6-1B de parámetros activos y modelos densos de 1,5B y 3-4B), pero los datos numéricos concretos de las tablas no están completos en la información proporcionada. Se indica que los benchmarks llevan etiqueta de idioma (EN o DE) y que los mejores valores por fila aparecen en negrita y subrayados por clase de peso. No se dispone de los valores numéricos específicos para presentar una tabla fiable, por lo que no se reproducen cifras que no constan en la información disponible.

No se han publicado resultados de benchmarks completos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 11.924.513.024 parámetros totales, en precisión completa (fp16/bf16) los pesos ocuparían aproximadamente 23,9 GB, por lo que se necesita una GPU con al menos 24 GB de VRAM (por ejemplo, RTX 4090 o A10G de 24 GB) para cargar los pesos, más memoria adicional para el contexto KV.
- Al ser un modelo MoE, el número de parámetros activos por token es menor que el total, lo que reduce el coste computacional por token, aunque la memoria para cargar todos los pesos sigue siendo la del total.
- GPU recomendadas: A100 (40/80 GB), H100 (80 GB) para servir con contextos largos; RTX 4090 (24 GB) para pruebas en consumer GPU con precisión reducida.
- Cabe en GPU de consumo como la RTX 4090 en bf16 ajustada, aunque los contextos largos (262.144 tokens) requieren memoria KV considerable y probablemente GPUs de mayor capacidad.
- Opciones de despliegue: vLLM con el paquete `aleph-alpha-inference>=3` (plugin `bienenelfe1` para razonamiento y tool calling), o la imagen de contenedor `ghcr.io/aleph-alpha/aleph-alpha-inference`. Existe una versión GGUF de la etapa RL (Bienenelfe-Mini-GGUF), no de esta etapa SFT.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

La model card compara Bienenelfe-Mini con modelos pequeños recientes, organizados por clase de peso: MoE con 0,6-1B de parámetros activos (incluyendo Gemma 4 E2B con 2,3B parámetros efectivos) y modelos densos de 1,5B y 3-4B. Los modelos sustancialmente mayores (Inkling 2 Mini, Bienenelfe 1.1 y Bienenelfe 1.0) quedan excluidos de la comparación. No se dispone de los valores numéricos de rendimiento de estos comparadores en la información proporcionada, por lo que no se puede elaborar una tabla comparativa con cifras verificables.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bienenelfe-Mini SFT | 11.924.513.024 | no disponible | 262.144 nativos | Apache 2.0 | Hugging Face |
| Bienenelfe-Mini (RL) | no disponible | no disponible | 262.144 nativos | Apache 2.0 | Hugging Face (incl. GGUF) |
| Gemma 4 E2B | no disponible | 2,3B efectivos | no disponible | no disponible | no disponible |
| Otros MoE 0,6-1B activos | no disponible | 0,6-1B | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor advierte explícitamente que el modelo no está destinado a integración en sistemas de IA, uso en producción ni ningún otro tipo de despliegue.
- Al ser un modelo SFT sin fase de aprendizaje por refuerzo, y por su tamaño, puede producir salidas inadecuadas, inseguras, dañinas o inapropiadas.
- No debe integrarse en sistemas de IA comercializados o puestos en servicio, ni usarse como componente de un sistema de apoyo a la decisión.
- En prototipos, una persona debe revisar la salida del modelo antes de actuar sobre ella.
- La calidad en tareas complejas puede degradarse con contextos superiores a 262.144 tokens; se recomienda no superar esa longitud nativa.
- Solo soporta alemán e inglés; no se mencionan otros idiomas.
- Riesgo de alucinación inherente a modelos de lenguaje pequeños sin RL; no se documentan sesgos específicos en la información disponible.
- Licencia Apache 2.0 permite uso comercial según los términos de la licencia, pero la model card restringe el uso previsto a investigación y prohíbe el despliegue en producción, lo que genera una tensión entre licencia y uso previsto que conviene revisar.
- Requiere el paquete propietario `aleph-alpha-inference` y la versión de vLLM que este soporta para funcionar con razonamiento y tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini-SFT
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini-Base
- Modelo tras RL: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini
- Versión GGUF (etapa RL): https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini-GGUF
- Variante RL con destilación on-policy: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini/tree/rl-opd-step2000-fp8
- Bienenelfe 1.1: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1
- Repositorio del paquete de inferencia: https://github.com/Aleph-Alpha/aleph-alpha-inference
- Imagen de contenedor: ghcr.io/aleph-alpha/aleph-alpha-inference
