# bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_f1df55e1

## Resumen

NovoMolGen (`qwen3`) es un modelo de lenguaje químico preentrenado de 158 millones de parámetros desarrollado por bisectgroup, orientado a la generación de moléculas representadas en formato SMILES. Se trata de un checkpoint de una familia de modelos de lenguaje aplicados a química computacional, construido sobre la arquitectura Qwen3 y entrenado bajo parameterización muP (maximal-update parameterization) con ancho base `d_base = 384`, lo que permite escalar el ancho del modelo sin reajustar hiperparámetros de forma manual.

El modelo está diseñado para tareas de generación molecular (diseño de compuestos, exploración de espacio químico, generación condicionada por propiedades), un caso de uso cada vez más relevante en descubrimiento de fármacos asistido por IA. Su tamaño compacto (158M parámetros) lo hace desplegable en hardware modesto, y su licencia Apache 2.0 facilita su integración en pipelines comerciales y de investigación.

La relevancia técnica inmediata del checkpoint reside en un detalle crítico de implementación: al haberse entrenado con muP y un ancho `d_model = 768` (distinto del ancho base 384), requiere aplicar un multiplicador de logits (`logit_mult = 384 / 768 = 0.5`) en la cabeza de salida. Cargarlo directamente con `AutoModelForCausalLM` produce una temperatura efectiva incorrecta, por lo que el autor exige usar `load_novomolgen`, que instala automáticamente el hook de escalado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia Qwen3), entrenado bajo muP |
| Parametros totales | 158.240.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio quimico, salida SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | text-generation |
| Tamano del repo | 9.5 GB |
| Ancho del modelo (d_model) | 768 |
| Ancho base muP (d_base) | 384 |
| Multiplicador de logits (muP) | 0.5 (384 / 768) |
| Carga recomendada | `load_novomolgen` (instala hook de escalado muP) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer causal decoder-only con atención estándar, adaptado al dominio químico mediante preentrenamiento sobre representaciones SMILES. El checkpoint pertenece a la familia NovoMolGen, que emplea parameterización muP con ancho base `d_base = 384`. Bajo muP, los hiperparámetros óptimos de entrenamiento (learning rate, inicialización) son transferibles entre anchos, lo que permite escalar el modelo sin reajustes costosos.

El identificador del checkpoint (`qwen3_157m_smiles_atomwise_f1df55e1`) sugiere un preentrenamiento sobre SMILES con un esquema de tokenización o supervisión "atomwise" (probablemente predicción a nivel de átomo en la secuencia SMILES) y un identificador de experimento (`f1df55e1`). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF, DPO o ajuste fino supervisado posteriores. Tampoco se documenta en la información disponible si existe decodificación especulativa, atención lineal u otras innovaciones de inferencia.

La innovación técnica destacable y documentada explícitamente es el escalado muP del readout: la cabeza de logits debe multiplicarse por `384 / d_model` (0.5 para `d_model = 768`). Este escalado es imprescindible para preservar la temperatura efectiva de muestreo; sin él, la distribución de probabilidad sobre tokens SMILES queda distorsionada y la calidad de las moléculas generadas se degrada de forma no trivial.

## Capacidades

- Generación de texto en dominio químico, específicamente secuencias SMILES que representan moléculas.
- Generación molecular no condicionada (muestreo de compuestos válidos en formato SMILES).
- Generación condicionada por prefijo o prompt (diseño guiado por fragmentos, scaffolds o propiedades codificadas en el prompt).
- Modelado de lenguaje autoregresivo estándar sobre vocabulario químico.
- Compatible con `text-generation-inference` y endpoints compatibles según los tags del Hub.
- Capacidad multilingüe: no disponible (modelo de dominio, no orientado a lenguaje natural general).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo "thinking": no disponible.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Diseño de bibliotecas de compuestos para cribado virtual: el modelo genera grandes volúmenes de SMILES válidos que alimentan pipelines de docking molecular o cribado de alto rendimiento, reduciendo el coste de enumerar el espacio químico de forma exhaustiva.
- Exploración de espacio químico alrededor de scaffolds conocidos: mediante generación condicionada por prefijo SMILES, se generan análogos estructurales de un compuesto líder para estudiar relaciones estructura-actividad.
- Generación de datos sintéticos para entrenar modelos predictivos de propiedades: los SMILES generados se etiquetan con predictores de ADMET, solubilidad o toxicidad para aumentar el dataset de entrenamiento de modelos downstream.
- Prior químico en optimización molecular (generative design): el modelo actúa como distribución previa que guía búsquedas bayesianas o de refuerzo hacia regiones del espacio químico con propiedades deseadas.
- Preentrenamiento base para ajuste fino en tareas específicas: al ser un checkpoint de 158M con licencia Apache 2.0, sirve como inicialización para fine-tuning en generación de moléculas con restricciones de dominio (por ejemplo, inhibidores de una diana concreta).
- Prototipado rápido en entornos con recursos limitados: su tamaño permite ejecutar generación en una GPU de consumo, facilitando experimentos exploratorios en investigación académica o validación de ideas antes de escalar a modelos mayores.
- Servicio de generación molecular vía API: los tags de `text-generation-inference` y `endpoints_compatible` permiten desplegarlo como endpoint HTTP para que aplicaciones de química computacional consuman moléculas bajo demanda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,32 GB solo para pesos (158M × 2 bytes), más overhead de activaciones y KV cache; en la práctica, menos de 2 GB para secuencias cortas.
- VRAM estimada en int8: alrededor de 0,16 GB de pesos; en int4: alrededor de 0,08 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A10, L4, A100 y H100 funcionan sin problema. También es viable en CPU para generación de baja latencia.
- Cabe holgadamente en GPU de consumo (RTX 3060 12 GB, RTX 4070, RTX 4090) y en GPUs de portátil con 6-8 GB.
- Opciones de despliegue: `transformers` con `load_novomolgen` (obligatorio para el escalado muP), `text-generation-inference` (tag oficial), endpoints compatibles del Hub. No se documenta soporte para llama.cpp, Ollama, vLLM ni TGI con cuantización GGUF en la información disponible.
- Latencia y throughput estimados: no disponibles. Dado el tamaño (158M) y la longitud típica de secuencias SMILES (decenas a pocos cientos de tokens), se espera throughput alto en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NovoMolGen qwen3 157M (este) | 158M | no disponible | Apache 2.0 | Hugging Face (`bisectgroup`) | Requiere `load_novomolgen` por muP |
| Modelos de generacion molecular basados en GPT/Transformer quimico (p. ej. ChemGPT, MolGPT) | 10M-100M | no disponible | variable (MIT/Apache) | Hugging Face / GitHub | No disponibles en la informacion proporcionada; comparacion cualitativa |
| Qwen3 base (modelo general) | 0,6B-235B | hasta 128K segun variante | Apache 2.0 (segun variante) | Hugging Face | Modelo generalista; no especializado en SMILES |

No se dispone de datos cuantitativos de benchmarks para establecer una comparativa de rendimiento con alternativas. La comparativa anterior es estructural; los modelos citados como alternativas no han sido verificados en la información proporcionada y deben contrastarse antes de usarse en decisiones de selección.

## Limitaciones y advertencias

- **Escalado muP obligatorio**: cargar el modelo con `AutoModelForCausalLM` sin aplicar `logit_mult = 0.5` produce una temperatura efectiva incorrecta y degrada la calidad de las moléculas generadas. Es un error fácil de cometer y no se detecta a simple vista.
- **Validez química de las salidas**: como todo modelo generativo de SMILES, puede producir secuencias sintácticamente inválidas o moléculas químicamente inestables; es imprescindible validar con RDKit u otro toolkit antes de usar las moléculas en pipelines downstream.
- **Sesgos del dataset de entrenamiento**: no se documenta la composición del corpus; es esperable sesgo hacia el espacio químico sobrerrepresentado en las fuentes (fármacos pequeños, compuestos orgánicos comunes) y menor cobertura de química inorgánica, organometálica o macromoléculas.
- **Riesgo de alucinación**: el modelo puede generar moléculas plausibles pero no sintetizables o con propiedades predichas inconsistentes; no debe usarse como sustituto de validación experimental.
- **Contexto e idiomas**: no se documenta la longitud de contexto soportada ni capacidades multilingües; el modelo está orientado a SMILES y no a lenguaje natural.
- **Licencia**: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, el autor no ofrece garantías sobre la idoneidad de las moléculas generadas para uso farmacéutico o clínico.
- **Madurez del checkpoint**: 11 descargas y 0 likes en el Hub, creado en diciembre de 2026; se trata de un checkpoint de investigación sin validación comunitaria extensa.
- **Dependencia de código externo**: el flujo de carga recomendado (`load_novomolgen`, `download_revision`) proviene de un módulo `src.utils.runtime` que no está empaquetado en el repo del modelo; el usuario debe obtenerlo del repositorio del proyecto NovoMolGen.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_f1df55e1
- Repositorio del proyecto NovoMolGen: no disponible en la informacion proporcionada
- Paper: no disponible en la informacion proporcionada
- Blog o demo: no disponible en la informacion proporcionada
