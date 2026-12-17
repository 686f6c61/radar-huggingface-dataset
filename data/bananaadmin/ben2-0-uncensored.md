# BananaAdmin/Ben2.0-Uncensored

## Resumen

Ben 2.0 Uncensored es un modelo de chat de 1,54B parametros desarrollado por LoqAI (Emiliosbs en Hugging Face, redistribuido en el repositorio BananaAdmin/Ben2.0-Uncensored) y afinado a partir de Qwen2.5-Coder-1.5B-Instruct. Se trata de un ajuste fino mediante QLoRA supervisado (Unsloth + TRL `SFTTrainer`) realizado integramente en una sesion gratuita de Kaggle con 2x Tesla T4, con 1.500 pasos y una perdida final de entrenamiento de 0,5199.

El modelo emplea la arquitectura Qwen2 (`Qwen2ForCausalLM`) con 28 capas, tamano oculto 1536, 12 cabezas de atencion, 2 cabezas KV, embeddings atados y un vocabulario de 151.936 tokens. Su principal peculiaridad es que el conjunto de entrenamiento fue filtrado para eliminar patrones de rechazo, de modo que el modelo responde a peticiones que un asistente convencional declinaria; de ahi el sufijo "Uncensored".

Es relevante ahora como ejemplo de ajuste fino de bajo coste reproducible en hardware consumer, y como base ligera para prototipado de prompting, asistentes locales o como punto de partida para nuevos ajustes cuando 1,5B parametros resultan suficientes. El contexto configurado es de 32.768 posiciones, aunque el ajuste se realizo con secuencias de 2.048 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (`Qwen2ForCausalLM`), transformer decoder-only, 28 capas, hidden size 1536, 12 cabezas de atencion, 2 cabezas KV, embeddings atados |
| Parametros totales | 1.543.714.304 (1,54B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 posiciones en config; entrenado con secuencias de 2.048 tokens |
| Tipos de cuantizacion | 4-bit QLoRA durante el ajuste; pesos publicados en fp16 (safetensors). No se documentan otras cuantizaciones en la informacion disponible |
| Idiomas soportados | Ingles (segun la model card; el campo de idiomas del Hub aparece como no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (un unico archivo, ~3,1 GB en fp16) |
| Vocabulario | 151.936 tokens |
| Formato de prompt | ChatML (`<|im_start|>role ... <|im_end|>`) |
| Modelo base | Qwen/Qwen2.5-Coder-1.5B-Instruct |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de la familia Qwen2 con 28 capas, dimension oculta de 1536, 12 cabezas de atencion y 2 cabezas KV (GQA), con embeddings atados y vocabulario de 151.936 tokens. El modelo base, Qwen2.5-Coder-1.5B-Instruct, esta especializado en codigo e instrucciones y se distribuye bajo Apache-2.0.

El ajuste se realizo mediante QLoRA supervisado con Unsloth y `SFTTrainer` de TRL sobre una copia cuantizada a 4 bits. Los hiperparametros registrados son: rango LoRA 16, alpha 32, modulos objetivo `q_proj`, `k_proj`, `v_proj` y `o_proj`, tasa de aprendizaje 1,5e-4, optimizador AdamW de 8 bits, 1.500 pasos totales, precision 4-bit QLoRA, 5 h 06 min de entrenamiento en 2x Tesla T4 (nivel gratuito de Kaggle) y perdida final de 0,5199. El conjunto de entrenamiento procede de cuatro datasets publicos: CodeAlpaca_20K (codigo), Open-Platypus (razonamiento), GSM8K (matematicas) y no_robots (chat), con unos 40.407 ejemplos tras filtrado. El filtrado elimino patrones de rechazo del tipo "I cannot answer..." y "As an AI...", lo que explica el caracter sin censura del modelo. No se registra ninguna evaluacion mas alla de la perdida de entrenamiento ni se ejecuto benchmark alguno.

## Capacidades

- Generacion de texto conversacional en ingles con formato ChatML y soporte de mensajes de sistema, usuario y asistente.
- Generacion y asistencia de codigo, heredada del ajuste sobre Qwen2.5-Coder-1.5B-Instruct y reforzada con CodeAlpaca_20K.
- Razonamiento basico y resolucion de problemas matematicos elementales, procedente de Open-Platypus y GSM8K.
- Respuestas sin filtrado de rechazo: el modelo atiende peticiones que un asistente alineado convencional declinaria.
- Seguimiento de instrucciones conversacionales de un solo turno o conversaciones cortas.
- No se documenta soporte de tool calling, function calling, modo agente, razonamiento multi-paso explicito, vision, audio ni modo de pensamiento en la informacion disponible.
- Capacidad multilingue no documentada; la model card declara unicamente ingles.

## Casos de uso

- Prototipado de prompts en local: el modelo cabe en cualquier GPU de portatil o en una sesion gratuita de Colab/Kaggle, por lo que sirve para iterar plantillas de prompt y evaluar formatos ChatML antes de escalar a modelos mayores.
- Asistente personal local sin conexion: con 3,1 GB en fp16 puede ejecutarse en CPU o en GPU consumer para tareas de chat de proposito general en ingles, manteniendo los datos en la maquina.
- Generacion de fragmentos de codigo en editores o scripts: el ajuste sobre Qwen2.5-Coder le permite completar funciones sencillas, explicar codigo o reescribir fragmentos, integrable via `transformers` en herramientas de desarrollo.
- Base para nuevos ajustes finos: al ser un checkpoint Apache-2.0 de 1,54B con receta de entrenamiento documentada (QLoRA, rango 16, 1.500 pasos en T4), es un punto de partida economico para afinar sobre dominios concretos con recursos limitados.
- Experimentacion con modelos sin censura: util en investigacion sobre alineacion, filtrado de rechazos y comportamiento de modelos sin salvaguardas, en entornos controlados y con supervision humana.
- Generacion de datos sinteticos de chat o codigo en ingles para pipelines de entrenamiento, aprovechando su coste computacional bajo y su licencia permisiva.
- Educacion y demostraciones: permite ilustrar en aula o tutoriales el flujo completo de QLoRA con Unsloth y TRL sobre hardware gratuito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica registrada es la perdida final de entrenamiento (0,5199), que no constituye una medida de capacidad.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,1 GB de pesos mas overhead de activaciones y cache KV; en la practica, entre 4 y 6 GB de VRAM para secuencias cortas.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090, A100, H100). El ajuste se realizo en 2x Tesla T4, lo que confirma que el modelo cabe holgadamente en GPU de gama media.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores; tambien puede ejecutarse en CPU con paciencia, segun la propia model card.
- Opciones de despliegue: `transformers` (referencia oficial en la model card), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible` en el Hub). No se documentan conversiones a GGUF ni recetas para llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Ben 2.0 Uncensored | 1,54B | 32.768 en config; entrenado a 2.048 | Apache-2.0 | Ajuste QLoRA de Qwen2.5-Coder-1.5B-Instruct sin filtrado de rechazos; solo ingles; sin benchmarks |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | 32.768 | Apache-2.0 | Modelo base oficial de Alibaba, con alineacion estandar y evaluaciones publicadas; soporta multiples idiomas |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Apache-2.0 | Variante generalista de Qwen2.5 con alineacion estandar y soporte multilingue |
| Modelos de 1-2B de la familia Llama o Gemma | aproximadamente 1-2B | variable | licencias propias | Alternativas de tamano similar; no disponibles datos comparativos directos en la informacion proporcionada |

## Limitaciones y advertencias

- Longitud de entrenamiento limitada a 2.048 tokens: las conversaciones largas pierden contexto y conviene reformular la informacion relevante.
- Alucinacion: con 1,5B parametros inventa hechos sobre temas poco conocidos y cumple mal restricciones exactas del tipo "exactamente tres frases".
- Sin evaluacion registrada: la perdida de entrenamiento no mide capacidad; es necesario probar el modelo en las tareas propias.
- Sin filtrado de seguridad: el conjunto de entrenamiento elimino patrones de rechazo, por lo que el modelo respondera a peticiones que un asistente normal declinaria y puede producir texto ofensivo o danino. Su uso es responsabilidad de quien lo ejecuta.
- Solo ingles; no apto para uso medico, legal, financiero ni critico para la seguridad.
- Sin soporte documentado de tool calling, agentes, vision ni audio.
- Licencia Apache-2.0 permisiva para uso comercial, pero el comportamiento sin salvaguardas puede incumplir politicas de plataforma o requisitos regulatorios en determinados despliegues.
- El repositorio de la ficha (BananaAdmin/Ben2.0-Uncensored) registra 58 descargas y 1 like, y la model card hace referencia a `Emiliosbs/Ben2.0-Uncensored`; conviene verificar la procedencia del checkpoint antes de usarlo en produccion.

## Enlaces

- Hugging Face (repositorio de la ficha): https://huggingface.co/BananaAdmin/Ben2.0-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Repositorio referenciado en la model card: https://huggingface.co/Emiliosbs/Ben2.0-Uncensored
- Unsloth: https://github.com/unslothai/unsloth
- TRL (`SFTTrainer`): https://github.com/huggingface/trl
- Datasets citados: CodeAlpaca_20K, Open-Platypus, GSM8K y no_robots (disponibles en el Hugging Face Hub)
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
