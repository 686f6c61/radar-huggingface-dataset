# ArchiveStudio/Bienenelfe-Mini-Base

## Resumen

Bienenelfe-Mini Base es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Aleph-Alpha, el laboratorio de investigación de Aleph Alpha. Se trata del checkpoint base (pre-entrenado y con extensión de contexto largo) de la familia Bienenelfe-Mini, que publica un modelo en cada etapa de entrenamiento: base, SFT y RL. El modelo procesa texto en alemán e inglés y está pensado exclusivamente para investigación sobre modelos de lenguaje y arquitecturas MoE.

Con aproximadamente 11.900 millones de parámetros totales y un tamaño de repositorio de 23,9 GB en safetensors, el modelo está diseñado para ser lo suficientemente pequeño como para ejecutarse y entrenarse con hardware modesto, lo que lo hace atractivo para experimentación académica. No incluye plantilla de chat: debe usarse con texto plano como entrada. Su licencia Apache 2.0 facilita su uso en pipelines de investigación, fine-tuning y entornos de evaluación.

La relevancia actual del modelo radica en su enfoque de publicación por etapas, que permite a los investigadores estudiar qué cambia en cada fase del entrenamiento (pre-entrenamiento, SFT, RL) y usarlo como punto de partida para sus propios procesos de ajuste supervisado o aprendizaje por refuerzo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer (detalles de capas y atención no disponibles) |
| Parametros totales | 11.924.513.024 (~11,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se menciona extensión de contexto largo sin cifra concreta) |
| Tipos de cuantizacion | no disponible (el checkpoint principal está en safetensors; existe una versión GGUF para la etapa RL) |
| Idiomas soportados | Aleman (de), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 23,9 GB); GGUF disponible solo para la etapa RL |

## Arquitectura y entrenamiento

Bienenelfe-Mini Base es un modelo MoE pre-entrenado seguido de una fase de extensión de contexto largo. El checkpoint principal (`main`) es una fusión de los últimos 17 checkpoints de mid-training (pasos 20.000 a 30.000) junto con los pasos 500, 1.000 y 1.491 de la extensión de contexto largo, lo que corresponde a un total de aproximadamente 12,1 billones de tokens procesados. El repositorio incluye además ramas con checkpoints intermedios: `pre-step291419-tokens10.0T` (final del pre-entrenamiento, 10 billones de tokens) y `mid-m20-step30000-tokens12.0T` (fusión de los últimos 20 checkpoints de mid-training, 12 billones de tokens).

El modelo no fue entrenado con plantilla de chat y debe recibir prompts en texto plano. No se dispone de información detallada sobre la composición del dataset de entrenamiento, el número exacto de expertos, la estrategia de enrutamiento ni si se aplicaron técnicas como RLHF o DPO en esta etapa base. La model card indica que el modelo no ha pasado por alineación de seguridad. La innovación técnica destacable es la publicación por etapas y la fusión de checkpoints de mid-training junto con la extensión de contexto largo, orientada a la experimentación reproducible.

## Capacidades

- Generación de texto en alemán e inglés como modelo base (sin plantilla de chat).
- Razonamiento y continuación de texto a partir de prompts en texto plano.
- Capacidad de servir como punto de partida para fine-tuning supervisado (SFT) y aprendizaje por refuerzo (RL).
- Adecuado para entornos de evaluación y benchmarking de modelos MoE.
- Soporte para herramientas de interpretabilidad y análisis de comportamiento.
- No dispone de soporte documentado de tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo base sin alineación).
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- Investigación sobre arquitecturas MoE: el modelo permite estudiar el comportamiento de expertos y enrutamiento en un modelo de ~12B parámetros totales, sirviendo como banco de pruebas para análisis de activaciones y especialización de expertos.
- Fine-tuning supervisado (SFT): investigadores pueden partir de este checkpoint base para entrenar sus propios modelos ajustados a tareas concretas en alemán o inglés, aprovechando la licencia Apache 2.0 y el tamaño manejable.
- Aprendizaje por refuerzo (RL): el checkpoint base es el punto de partida natural para entornos de RL, tal como indica la propia model card, permitiendo experimentar con recompensas y políticas sin partir de cero.
- Evaluación y benchmarking: el modelo puede integrarse en harnesses de evaluación para comparar su rendimiento frente a otros modelos pequeños en tareas de lenguaje en inglés y alemán.
- Análisis de interpretabilidad: investigadores pueden inspeccionar las representaciones internas y el comportamiento de los expertos en las distintas etapas de entrenamiento gracias a las ramas de checkpoints publicadas.
- Estudio de la extensión de contexto largo: las ramas `pre-step291419-tokens10.0T` y `long-m20-step1491-tokens12.1T` permiten comparar el efecto de la extensión de contexto sobre el rendimiento en tareas de contexto largo.
- Experimentación con despliegue en vLLM: el modelo se sirve mediante el plugin `aleph-alpha-inference` para vLLM, lo que permite probar pipelines de inferencia y latencia en entornos de investigación.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluación de pre-entrenamiento que compara Bienenelfe-Mini Base con varios modelos pequeños recientes (MoE de 0,6-1B de parámetros activos y modelos densos de 0,8-1,1B, 1,6-2,5B y 4B), con etiquetas de idioma EN y DE. Sin embargo, los valores numéricos concretos de esa tabla no están disponibles en la información proporcionada (la tabla aparece truncada). No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con ~11,9B parámetros totales en safetensors (23,9 GB), la inferencia en precisión completa requeriría al menos ~24 GB de VRAM; en cuantizaciones de 8 bits o 4 bits el requisito se reduciría aproximadamente a la mitad o a un cuarto, respectivamente (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible. Por tamaño, cabría esperar que funcione en GPU de 24 GB o más (RTX 4090, A100 40 GB, H100) en precisiones reducidas, pero el autor no lo especifica.
- ¿Cabe en GPU de consumo? No confirmado. El tamaño del repositorio (23,9 GB) sugiere que en cuantización de 4 bits podría caber en GPU de consumo de 24 GB, pero no hay datos oficiales.
- Opciones de despliegue: vLLM mediante el paquete `aleph-alpha-inference>=3` (plugin Bienenelfe) o la imagen de contenedor `ghcr.io/aleph-alpha/aleph-alpha-inference`. Para la etapa RL existe una versión GGUF, lo que sugiere compatibilidad con llama.cpp/Ollama para esa etapa, aunque no se detalla para el modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La model card compara Bienenelfe-Mini Base con modelos MoE de 0,6-1B de parámetros activos y modelos densos de 0,8-1,1B, 1,6-2,5B y 4B, incluyendo referencias como Gemma 4 E2B (2,3B parámetros efectivos) y Bienenelfe 1.1. Sin embargo, los nombres completos y los valores numéricos de la comparativa no están disponibles en la información proporcionada.

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Bienenelfe-Mini Base | ~11,9B | no disponible | Apache 2.0 | Hugging Face (Aleph-Alpha) |
| Gemma 4 E2B | no disponible (2,3B efectivos) | no disponible | no disponible | no disponible |
| Bienenelfe 1.1 | no disponible | no disponible | no disponible | Hugging Face (Aleph-Alpha) |

## Limitaciones y advertencias

- Modelo base sin alineación de seguridad: puede producir salidas inseguras, dañinas o inapropiadas. La model card advierte explícitamente que no debe integrarse en sistemas de IA comercializados ni en sistemas de apoyo a decisiones.
- No dispone de plantilla de chat: debe usarse con texto plano, lo que limita su uso directo en aplicaciones conversacionales sin un ajuste previo.
- Idiomas limitados a alemán e inglés; no se documenta soporte para otros idiomas.
- Riesgo de alucinación inherente a los modelos de lenguaje pre-entrenados, agravado por la ausencia de alineación.
- Sesgos conocidos: no documentados en la información disponible, pero esperables en un modelo pre-entrenado sin ajuste.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card restringe explícitamente el uso en sistemas comercializados y de apoyo a decisiones; conviene revisar la compatibilidad con el uso previsto.
- El despliegue requiere el paquete propietario `aleph-alpha-inference` y su plugin para vLLM, lo que añade una dependencia específica del ecosistema de Aleph-Alpha.
- Longitud de contexto no especificada numéricamente, lo que dificulta planificar aplicaciones de contexto largo.

## Enlaces

- [Hugging Face: ArchiveStudio/Bienenelfe-Mini-Base](https://huggingface.co/ArchiveStudio/Bienenelfe-Mini-Base)
- [Bienenelfe-Mini (etapa RL)](https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini)
- [Bienenelfe-Mini SFT](https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini-SFT)
- [Bienenelfe-Mini GGUF](https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini-GGUF)
- [Bienenelfe 1.1](https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1)
- [Repositorio aleph-alpha-inference](https://github.com/Aleph-Alpha/aleph-alpha-inference)
- [Imagen de contenedor aleph-alpha-inference](https://ghcr.io/aleph-alpha/aleph-alpha-inference)
