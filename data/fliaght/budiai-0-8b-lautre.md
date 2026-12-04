# fliaght/BudiAI-0.8B-Lautre

## Resumen

BudiAI-0.8B-Lautre es un adaptador LoRA de tipo PEFT sobre el modelo base Qwen3.5-0.8B, desarrollado por el usuario fliaght, orientado a asistencia local en alemán para la ciudad de Kaiserslautern ("Lautern"). El modelo responde preguntas cotidianas sobre la ciudad e interpreta observaciones de movilidad y medio ambiente, con instrucciones explícitas para usar las mediciones proporcionadas, manejar lecturas ausentes o desactualizadas y evitar afirmaciones no respaldadas sobre causas, eventos futuros o personas individuales.

Se trata de un ajuste fino supervisado (SFT) con LoRA de rango 16 sobre el backbone en BF16, entrenado con Unsloth y TRL en una única NVIDIA DGX Spark. Solo se entrenaron 10.822.656 parámetros LoRA, lo que lo convierte en un artefacto muy ligero (0,1 GB en el repositorio) y fácil de desplegar sobre el modelo base. Su relevancia radica en demostrar que un adaptador de bajo coste puede transformar un modelo de 0,8B en un asistente de dominio muy específico, con una mejora de +73,0 puntos porcentuales sobre el base exacto en el benchmark propio del autor.

El modelo es de solo texto, no cuantizado, con contexto máximo de 2.048 tokens y licencia MIT declarada en la model card, aunque el modelo base subyacente sigue sujeto a Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5) con adaptador LoRA (PEFT) |
| Parametros totales | 0,8B (modelo base) + 10.822.656 parámetros LoRA entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (máximo de secuencia de entrenamiento e inferencia) |
| Tipos de cuantizacion | no disponible (el artefacto se distribuye en BF16 sin cuantizar) |
| Idiomas soportados | alemán (de) |
| Licencia | MIT (model card); modelo base Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA en FP32, backbone BF16) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (rango 16, alpha 32, dropout 0) aplicado sobre el backbone Qwen3.5-0.8B, un transformer decoder-only de 0,8B parámetros. El backbone se ejecuta en BF16 mientras que las matrices del adaptador permanecen en FP32. Se eliminó la torre de visión del modelo base para el despliegue, dejando un modelo estrictamente de texto. El entrenamiento se realizó con Unsloth y TRL sobre una única NVIDIA DGX Spark, con etiquetas solo en turnos del asistente, optimizador AdamW a 2e-4, batch efectivo de 16, schedule coseno y longitud máxima de secuencia de 2.048 tokens.

Los datos de entrenamiento consisten en 2.000 diálogos de entrenamiento y 200 diálogos de validación separados, procedentes de los datasets fliaght/BudiAI-Lautre-DE-v2 y fliaght/BudiAI-Lautre-SFT-DE-v2. Se realizaron 2 épocas y 250 pasos de optimizador, con un tiempo total de entrenamiento de 374,939 segundos. El mejor checkpoint de validación se guardó antes de desbloquear el benchmark. No se menciona RLHF ni DPO; el proceso es SFT puro con LoRA.

## Capacidades

- Generación de texto conversacional en alemán para asistencia local sobre Kaiserslautern.
- Interpretación de observaciones de movilidad y medio ambiente suministradas en el prompt.
- Manejo explícito de mediciones ausentes o desactualizadas, evitando inventar datos.
- Restricción para no emitir afirmaciones no respaldadas sobre causas, eventos futuros o personas individuales.
- Respuestas de dominio acotado: solo cubre Kaiserslautern; otros lugares quedan fuera de alcance.
- Capacidad de seguir un system prompt en alemán predefinido ("Lautern Copilot").
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio.
- No se documenta modo de razonamiento (thinking); el benchmark se ejecutó con thinking desactivado.

## Casos de uso

- Asistente ciudadano sobre Kaiserslautern: el modelo responde preguntas cotidianas sobre la ciudad usando el contexto de 2.048 tokens para incluir mediciones y datos locales en el prompt, adecuado por su ajuste específico al dominio.
- Interpretación de calidad del aire: dado un conjunto de lecturas de sensores, el modelo explica el estado actual y señala cuándo faltan datos o están desactualizados, evitando atribuir causas no demostradas.
- Panel de movilidad urbana: integrado en un dashboard, traduce observaciones de tráfico o transporte en respuestas en lenguaje natural para ciudadanos, aprovechando su entrenamiento en observaciones de movilidad.
- Prototipado rápido de asistentes locales: al ser un adaptador de 0,1 GB sobre un base de 0,8B, permite iterar y desplegar en hardware modesto para pruebas de concepto municipales.
- Educación y divulgación local: responde preguntas sobre la ciudad en alemán con un tono controlado y sin especulaciones, útil en kioscos o terminales informativas.
- Investigación sobre adaptación de dominio con LoRA: sirve como caso reproducible (con protocolo congelado y código de reproducibilidad) para estudiar cómo un adaptador pequeño especializa un modelo de 0,8B en un dominio geográfico concreto.
- Filtrado y validación de respuestas: su comportamiento conservador ante datos ausentes lo hace apto como componente de un pipeline que marca respuestas no fundamentadas antes de mostrarlas al usuario.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y la model card (evaluación con juez ciego Qwen3.5-9B, decodificación greedy, BF16, thinking off, presupuesto de 256 tokens de salida, 200 diálogos retenidos, 215 turnos por modelo):

| Modelo | Tasa de aprobación juzgada (%) | Latencia mediana de generación (s) |
|---|---:|---:|
| BudiAI-0.8B-Lautre | 92,0 (184/200) | 0,664 |
| Qwen3.5-0.8B base exacto | 19,0 | 1,113 |
| Qwen3.5-2B | 32,5 | 2,545 |
| Qwen3-1,7B | 43,0 | 1,225 |

La mejora sobre el base exacto es de +73,0 pp (intervalo de confianza bootstrap pareado del 95 %: +66,5 a +79,5 pp). El conocimiento local sigue siendo un punto débil: 66,7 % (20/30). Estas cifras son estimaciones juzgadas por modelo, no verificadas por humanos de forma independiente ni un ranking general de capacidades.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone de 0,8B en BF16 requiere aproximadamente 1,6 GB de pesos, más overhead de activaciones y contexto; el adaptador LoRA en FP32 añade unos 43 MB. En la práctica, cabe holgadamente en GPUs de consumo con 4-8 GB.
- GPU recomendadas: cualquier GPU CUDA con al menos 4 GB de VRAM; el autor entrenó en una NVIDIA DGX Spark. Para producción a escala, A100 o H100 no son necesarias por el tamaño del modelo.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: el artefacto se distribuye como adaptador PEFT y se carga con Transformers 5.2.0 y PEFT 0.18.1 sobre el base fijado en la revisión 23c69c53358a07516b5827588b3fdb12ae78fd65. El repositorio incluye un script inference.py. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia: mediana de 0,664 s por generación en el entorno de evaluación del autor (BF16, greedy, 256 tokens de salida). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tasa de aprobación (%) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| BudiAI-0.8B-Lautre | 0,8B + LoRA 10,8M | 2.048 | 92,0 | MIT (base Apache-2.0) | Hugging Face |
| Qwen3.5-0.8B base | 0,8B | no disponible | 19,0 | Apache-2.0 | Hugging Face |
| Qwen3.5-2B | 2B | no disponible | 32,5 | no disponible | Hugging Face |
| Qwen3-1,7B | 1,7B | no disponible | 43,0 | no disponible | Hugging Face |

La comparación debe interpretarse con cautela: las tasas corresponden al benchmark específico del autor (LauternBench-200-DE), no a capacidades generales. El modelo base y los alternativos no están ajustados al dominio, por lo que la ventaja refleja especialización, no superioridad general.

## Limitaciones y advertencias

- Ámbito geográfico restringido a Kaiserslautern; preguntas sobre otros lugares quedan fuera de alcance y no han sido probadas.
- El conocimiento local es un punto débil declarado: 66,7 % (20/30) en la categoría correspondiente; los hechos locales pueden ser erróneos o estar desactualizados.
- Las mediciones sintéticas y las plantillas de tarea compartidas limitan la generalización al mundo real.
- No debe usarse para inferir comportamiento individual a partir de lecturas agregadas de sensores.
- Riesgo de alucinación en datos locales y en la interpretación de observaciones si el prompt no incluye mediciones actuales explícitas.
- Es un asistente experimental de dominio local, no un servicio de sensores en vivo.
- La evaluación pendiente de residentes locales y de verificación humana independiente; los resultados son juzgados por modelo.
- La licencia MIT se declara solo en la model card del autor; el modelo base subyacente sigue sujeto a Apache-2.0 y los datasets de origen no tienen licencia explícita asignada.
- Solo soporta alemán; no se documentan capacidades multilingües.
- Contexto máximo de 2.048 tokens: la entrada más la salida solicitada deben caber en ese límite.
- Requiere la pila exacta probada (Unsloth/Zoo 2026.11.12, Transformers 5.2.0, PEFT 0.18.1) y la revisión fijada del base para reproducir el comportamiento entrenado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fliaght/BudiAI-0.8B-Lautre
- Dataset de origen: https://huggingface.co/datasets/fliaght/BudiAI-Lautre-DE-v2
- Dataset SFT: https://huggingface.co/datasets/fliaght/BudiAI-Lautre-SFT-DE-v2
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Dashboard interactivo en inglés: https://ft.yiluo-stratergy.com/#benchmark
- Documentación en el repositorio: OVERVIEW.md, DATASETS.md, TRAINING.md, BENCHMARK.md, REPRODUCING.md, LICENSE_STATUS.md (referenciados en la model card)
