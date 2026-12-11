# axom-ai/AxomAI-Zubeen

## Resumen

AxomAI-Zubeen es un ajuste fino (fine-tuning) del modelo Qwen2.5-Math-1.5B orientado a razonamiento matemático y científico en el ámbito STEM, con especial atención al asamés (una lengua indoaria hablada en Assam, India) y a otros idiomas índicos. Lo desarrolla el colectivo axom-ai y se publica bajo licencia Apache 2.0, aunque con acceso restringido (gated) en Hugging Face, lo que obliga a aceptar condiciones antes de descargarlo.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-Math-1.5B, con 1.543.714.304 parámetros totales (aproximadamente 1,54 mil millones), y se distribuye tanto en safetensors como en GGUF, lo que facilita su despliegue en llama.cpp y Ollama. Su propuesta diferencial es el razonamiento integrado con herramientas (tool-integrated reasoning) y el enfoque neuro-simbólico mediante SymPy: el modelo puede invocar un motor simbólico para verificar o resolver pasos algebraicos en lugar de limitarse a generar texto.

Es relevante ahora porque cubre un nicho poco atendido: razonamiento STEM de calidad en lenguas de bajos recursos como el asamés, con un tamaño que cabe en GPU de consumo y con formatos de cuantización listos para producción local. Aun así, el ecosistema de evaluación es muy limitado (1 descarga y 0 likes en el momento de la consulta), por lo que debe tratarse como un modelo experimental que requiere validación propia antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-Math-1.5B) |
| Parametros totales | 1.543.714.304 (~1,54 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF (cuantizaciones disponibles en el repo); safetensors en precision completa |
| Idiomas soportados | Ingles (en), assames (as), hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de unsloth/Qwen2.5-Math-1.5B, un transformer decoder-only de Qwen2.5 especializado en matemáticas, y se ajusta mediante el framework Unsloth (mencionado explícitamente en los tags). El entrenamiento se realizó sobre el dataset axom-ai/AxomAI-Zubeen-STEM-Dataset, un conjunto propio del autor centrado en problemas STEM, presumiblemente con instrucciones y soluciones paso a paso en los tres idiomas soportados (inglés, asamés e hindi). No se dispone de información pública sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO.

La innovación técnica destacable es el enfoque de razonamiento integrado con herramientas y neuro-simbólico: el modelo está entrenado para interactuar con SymPy, de modo que puede delegar cálculos simbólicos en el motor y usar el resultado para continuar el razonamiento. Esto reduce errores aritméticos típicos de los LLM pequeños en problemas de varias etapas. El repositorio incluye formatos GGUF y soporte declarado para llama.cpp y Ollama, lo que indica que el autor ha preparado el modelo para inferencia local eficiente.

## Capacidades

- Generación de texto conversacional en inglés, asamés e hindi.
- Razonamiento matemático de nivel escolar y preuniversitario: aritmética, álgebra, cálculo básico y problemas de varias etapas.
- Razonamiento científico y STEM (física, química, biología elemental) según el dataset de entrenamiento.
- Tool-integrated reasoning: invocación de herramientas externas, en particular SymPy, para cálculo simbólico y verificación de pasos.
- Enfoque neuro-simbólico: combinación de generación en lenguaje natural con ejecución simbólica.
- Soporte de conversación multi-turno en formato chat (etiqueta conversational).
- Despliegue en llama.cpp y Ollama gracias a los pesos GGUF.
- No consta soporte de visión, audio ni tool calling genérico más allá de la integración con SymPy.

## Casos de uso

- Tutor de matemáticas en asamés: el modelo puede explicar paso a paso la resolución de problemas en asamés, cubriendo un hueco que los modelos grandes rara vez atienden; su tamaño permite desplegarlo en servidores modestos para plataformas educativas regionales.
- Verificación de cálculos con SymPy: en un pipeline de corrección automática, el modelo puede plantear la expresión simbólica, delegar la evaluación en SymPy y devolver la solución con la justificación, reduciendo errores aritméticos frente a la generación pura.
- Asistente de estudio STEM para estudiantes índicos: con contexto conversacional, puede mantener sesiones de repaso de álgebra o física en hindi e inglés, adaptándose al idioma del alumno.
- Generación de problemas y soluciones para docentes: dado un temario, el modelo produce enunciados y soluciones paso a paso que el profesor puede revisar; útil para crear material en asamés donde escasean recursos.
- Despliegue local en entornos con pocos recursos: al ser un modelo de 1,5B con GGUF, puede ejecutarse en portátiles o mini-PC sin GPU dedicada mediante Ollama, lo que facilita su uso en escuelas con conectividad limitada.
- Prototipado de agentes neuro-simbólicos: sirve como base para experimentar con arquitecturas que combinan LLM y CAS (sistemas de álgebra computacional), integrando el modelo como planificador que decide cuándo llamar a SymPy.
- Investigación en lenguas de bajos recursos: como punto de partida para estudiar el rendimiento de modelos pequeños en asamés, con la posibilidad de hacer fine-tuning adicional sobre el mismo dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,1 GB en FP16 (tamaño del repo en safetensors); en torno a 1,0-1,1 GB con cuantización Q4_K_M en GGUF; alrededor de 0,8 GB en Q3 y 1,5 GB en Q8.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM para FP16 (GTX 1650, RTX 3050); para mayor throughput, RTX 4090, A100 o H100, aunque el modelo está sobredimensionado para estas últimas.
- Cabe en GPU de consumo: sí, en todas las GPU modernas con 4 GB o más; incluso en CPU con llama.cpp u Ollama a velocidad aceptable para uso interactivo.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con la API de endpoints (según el tag endpoints_compatible); también es posible cargarlo con transformers en safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño (1,5B) se espera una generación en tiempo real en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AxomAI-Zubeen | ~1,54B | No disponible | STEM + asamés + SymPy | Apache 2.0 | Gated en HF |
| Qwen2.5-Math-1.5B (base) | ~1,54B | No disponible en la informacion | Matemáticas, multilingüe | Apache 2.0 | Abierto en HF |
| Qwen2.5-1.5B-Instruct | ~1,54B | 32.768 tokens (según model card pública de Qwen) | Instrucciones generales | Apache 2.0 | Abierto en HF |
| DeepSeek-Math-7B | ~7B | 4.096 tokens (según model card pública) | Matemáticas | Licencia propia | Abierto en HF |

La comparación con Qwen2.5-Math-1.5B es la más directa: AxomAI-Zubeen añade cobertura de asamés y el flujo neuro-simbólico con SymPy, a costa de un acceso restringido y de una validación pública prácticamente inexistente. Frente a modelos de 7B como DeepSeek-Math, pierde capacidad bruta de razonamiento pero gana en requisitos de hardware y en soporte de lenguas índicas.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que puede complicar la automatización de descargas en CI/CD.
- Sesgos conocidos: al entrenarse sobre un dataset propio y pequeño, puede reproducir sesgos de sus fuentes y tener un conocimiento del mundo muy limitado fuera del dominio STEM.
- Riesgo de alucinación: en un modelo de 1,5B el riesgo es alto, especialmente en problemas matemáticos de varias etapas; la integración con SymPy mitiga pero no elimina los errores de planteamiento.
- Limitaciones de contexto e idioma: no se ha publicado la longitud de contexto; el soporte se limita a inglés, asamés e hindi, con calidad presumiblemente desigual entre ellos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones adicionales del acceso gated y la licencia del modelo base.
- Caveat para producción: con 1 descarga y 0 likes, no hay evidencia comunitaria de robustez; se recomienda evaluar con un conjunto propio antes de desplegarlo.
- No consta soporte de tool calling genérico ni de visión; no debe asumirse fuera de la integración documentada con SymPy.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axom-ai/AxomAI-Zubeen
- Dataset de entrenamiento: https://huggingface.co/datasets/axom-ai/AxomAI-Zubeen-STEM-Dataset
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Math-1.5B
- Framework de ajuste: https://github.com/unslothai/unsloth
- SymPy: https://www.sympy.org/
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com/
