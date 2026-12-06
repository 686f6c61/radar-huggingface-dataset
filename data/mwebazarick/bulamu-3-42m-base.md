# mwebazarick/BULaMU-3-42M-Base

## Resumen

BULaMU-3-42M-Base es un modelo de lenguaje de tipo transformer decoder-only, entrenado desde cero por el desarrollador independiente mwebazarick (Rick Mwebaza) como modelo base de la tercera iteración de la familia BULaMU. Con 42.082.816 parámetros, se enmarca en la categoría de modelos "tiny" y su objetivo declarado es proporcionar capacidades de generación de texto en seis lenguas de África Oriental (suajili, luganda, luo, amárico, somalí y kinyarwanda) junto con inglés, un ámbito escasamente cubierto por los modelos comerciales dominantes.

El modelo se entrenó sobre 10.000 millones de tokens, de los cuales aproximadamente el 90 % corresponden a las lenguas de África Oriental y el resto a inglés. La arquitectura y los scripts de entrenamiento derivan del repositorio llama2.c de Andrej Karpathy, adaptados por el autor. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

Su relevancia actual radica en la escasez de modelos abiertos que cubran lenguas africanas de bajos recursos con licencias permisivas y pesos publicados en safetensors. No obstante, por su tamaño (42M de parámetros) sus capacidades son muy limitadas en razonamiento, código y conocimiento factual; debe considerarse una pieza de investigación o un componente para tareas acotadas, no un asistente de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (estilo llama2.c) |
| Parametros totales | 42.082.816 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF no publicadas por el autor) |
| Idiomas soportados | Suajili, luganda, luo, amárico, somalí, kinyarwanda e inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only derivada de los scripts de llama2.c, el proyecto educativo de Karpathy que implementa una variante simplificada de Llama en C puro. No se dispone de información detallada sobre número de capas, dimensión oculta, número de cabezas de atención, tipo de normalización ni estrategia posicional (RoPE u otra); la model card no los especifica y remite al white paper alojado en Zenodo para más detalles técnicos.

El entrenamiento se realizó desde cero sobre 10.000 millones de tokens, con una composición en la que las seis lenguas de África Oriental representan cerca del 90 % del corpus y el inglés el 10 % restante. No se menciona en la información disponible el uso de RLHF, DPO, SFT ni ninguna etapa de alineación posterior al preentrenamiento, lo que es coherente con la etiqueta "Base" del nombre. Tampoco se documentan innovaciones técnicas como decodificación especulativa, atención lineal o arquitecturas híbridas.

## Capacidades

- Generación de texto autoregresiva en suajili, luganda, luo, amárico, somalí, kinyarwanda e inglés.
- Modelo base sin instrucciones: no está ajustado para seguir instrucciones ni para formato conversacional, por lo que requiere prompting de completación o un ajuste fino posterior.
- Capacidad multilingüe limitada a los siete idiomas del corpus de entrenamiento; el resto de idiomas no están cubiertos.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, visión, audio ni otras modalidades.
- Por su tamaño (42M de parámetros), las capacidades de razonamiento, matemáticas y código son marginales y no están evaluadas en la información disponible.

## Casos de uso

- Completación de texto en lenguas de África Oriental: el modelo puede usarse para autocompletar frases o párrafos cortos en suajili, luganda o amárico en aplicaciones de escritura asistida, aprovechando que cerca del 90 % del corpus de entrenamiento corresponde a estas lenguas.
- Generación de cuentos y textos divulgativos breves: el autor publica una demo interactiva orientada a "tiny African stories", lo que sugiere su uso para generar microrelatos o contenido educativo corto en lenguas africanas.
- Investigación en lingüística computacional de bajos recursos: sirve como baseline reproducible (código derivado de llama2.c, pesos abiertos, licencia permisiva) para experimentos de tokenización, curriculum de datos o evaluación de modelos pequeños en lenguas africanas.
- Prototipado de correctores o sugeridores ortográficos: al ser un modelo de completación, puede integrarse en editores de texto para sugerir continuaciones en contextos donde no hay modelos mayores disponibles para esos idiomas.
- Filtrado y clasificación ligera de texto: con un ajuste fino supervisado sobre las representaciones del modelo base, puede emplearse para tareas de clasificación de documentos cortos en entornos con recursos de cómputo mínimos (CPU o GPU de gama baja).
- Despliegue en dispositivos de borde: con 42M de parámetros y pesos en safetensors de aproximadamente 0,2 GB, es viable ejecutarlo en Raspberry Pi, móviles o navegador mediante conversión a GGUF u ONNX, para aplicaciones offline en zonas con conectividad limitada.
- Educación y experimentación docente: su tamaño reducido y su linaje llama2.c lo hacen adecuado para cursos sobre entrenamiento de LLM, donde los estudiantes pueden inspeccionar la arquitectura y reproducir el pipeline completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,17 GB (42M parámetros × 4 bytes); en fp16, unos 0,08 GB; en cuantización de 8 bits, alrededor de 0,04 GB. Cabe holgadamente en cualquier GPU consumer, incluida una GTX 1050 o una iGPU moderna.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU sin problemas. Cualquier GPU con al menos 1 GB de memoria libre es suficiente.
- Cabe en GPU consumer: sí, en todas las gamas, incluidas integradas.
- Opciones de despliegue: los pesos están en safetensors y la arquitectura deriva de llama2.c, por lo que es directamente compatible con el runner original de Karpathy (run.c) y, previsiblemente, con llama.cpp tras conversión a GGUF (no se proporciona el script de conversión en la información disponible). vLLM y TGI no están confirmados para esta arquitectura simplificada.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, se espera decodificación de cientos a miles de tokens por segundo en CPU moderna, pero es una estimación no verificada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| BULaMU-3-42M-Base | 42,08 M | no disponible | 6 lenguas de África Oriental + inglés | Apache 2.0 | safetensors |
| TinyLlama-1.1B | 1.100 M | 2.048 tokens | Inglés principalmente | Apache 2.0 | safetensors, GGUF |
| SmolLM-135M | 135 M | 2.048 tokens | Inglés | Apache 2.0 | safetensors, GGUF |
| AfroLM (base) | 111 M | 512 tokens | 17 lenguas africanas | no disponible | safetensors |

La comparación es orientativa: BULaMU-3-42M-Base es entre 2,5 y 26 veces más pequeño que las alternativas, lo que limita su calidad absoluta, pero ofrece una cobertura específica de lenguas de África Oriental que TinyLlama y SmolLM no tienen. AfroLM es el competidor más cercano en propósito multilingüe africano, aunque con mayor tamaño y un conjunto de idiomas distinto. No se dispone de datos de benchmarks para comparar rendimiento de forma cuantitativa.

## Limitaciones y advertencias

- Modelo base sin alineación: no sigue instrucciones, no mantiene conversaciones y puede producir texto incoherente o repetitivo si se usa con prompts de tipo chat sin ajuste fino previo.
- Tamaño muy reducido (42M de parámetros): capacidad de razonamiento, conocimiento factual y coherencia a largo plazo muy limitadas; no apto para tareas que requieran precisión factual.
- Riesgo elevado de alucinación: al ser un modelo pequeño entrenado sobre un corpus especializado, generará afirmaciones plausibles pero falsas con frecuencia.
- Cobertura lingüística restringida: fuera de los siete idiomas del corpus, el rendimiento será deficiente o directamente inutilizable.
- Longitud de contexto no documentada: se desconoce la ventana máxima soportada, lo que dificulta planificar su uso en tareas con contexto largo.
- Sesgos desconocidos: no se ha publicado ninguna evaluación de sesgos, toxicidad o calidad diferencial entre idiomas; el desequilibrio del corpus (90 % lenguas africanas frente a 10 % inglés) puede producir comportamientos asimétricos.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución sin restricciones adicionales, pero el autor no ofrece garantías ni soporte.
- Documentación escasa: la model card no detalla arquitectura interna, tokenizador, contexto ni proceso de entrenamiento; para producción sería necesario consultar el white paper y validar empíricamente el comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/mwebazarick/BULaMU-3-42M-Base
- White paper (Zenodo): https://zenodo.org/records/17271688
- Demo interactiva: https://tinyafricanstories.streamlit.app/
- Repositorio llama2.c de referencia: https://github.com/karpathy/llama2.c
- Cuenta del autor en X: https://x.com/MwebazaRick
