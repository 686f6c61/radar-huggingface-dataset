# cbarkinozer/LFM3-1.7B-Turkish-SFT

## Resumen

LFM3-1.7B-Turkish-SFT es un ajuste fino del modelo LiquidAI/LFM3-1.7B, desarrollado por el usuario cbarkinozer, orientado a mejorar las capacidades en turco de un modelo pequeno disenado para agentes locales. El modelo parte del checkpoint post-entrenado de LiquidAI (no de la variante Base) y anade competencia en turco mediante preentrenamiento continuado y SFT por autodestilacion, manteniendo el rendimiento original en ingles, matematicas, codigo y tool calling. Cuenta con 1.728.801.536 parametros (1,73B) y conserva la arquitectura hibrida del original.

La propuesta es relevante porque demuestra que es posible mejorar un idioma concreto en un modelo de 1,7B sin sacrificar las habilidades transversales, usando las propias respuestas verificadas del modelo como datos de entrenamiento. Las ganancias en turco son medibles: gramatica TurBLiMP del 71,8% al 85,9%, lectura Belebele en turco del 35,2% al 48,7% y problemas matematicos verbales del 69,1% al 76,6%. El modelo mantiene el contexto nativo de 256K tokens del original, aunque el ajuste se hizo sobre secuencias de hasta 8.192 tokens.

Es una primera version con calidad absoluta modesta en turco: el propio autor advierte que el modelo todavia inventa palabras y comete errores factuales en escritura libre. Se posiciona como un mejor punto de partida para turco que el modelo original, no como un asistente turco terminado. La licencia es la LFM Open License v1.0, la misma del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 24 capas con 13 convoluciones cortas con compuerta, 5 atenciones de ventana deslizante y 6 atenciones globales |
| Parametros totales | 1.728.801.536 (1,73B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256K tokens en el modelo original; ajustado sobre secuencias de hasta 8.192 tokens, contextos mas largos no probados |
| Tipos de cuantizacion | GGUF Q4_K_M (1,1 GB) y Q8_0 (1,85 GB); otras cuantizaciones convertibles desde safetensors con llama.cpp |
| Idiomas soportados | Turco (tr) e ingles (en); otros idiomas del original no evaluados |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | safetensors (bfloat16, fusionados) y GGUF |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura hibrida del LFM3-1.7B original: 24 capas que combinan 13 convoluciones cortas con compuerta, 5 capas de atencion de ventana deslizante y 6 capas de atencion global. Esta mezcla busca eficiencia en inferencia local manteniendo capacidad de modelado de secuencias largas. El checkpoint de partida es la variante post-entrenada de LiquidAI, no la Base.

El entrenamiento consta de dos fases, ambas con LoRA y posterior fusion de pesos: primero un preentrenamiento continuado en turco y despues un SFT por autodestilacion, en el que el modelo se ajusta sobre sus propias respuestas verificadas. Esta tecnica busca anadir la habilidad del turco sin sobrescribir el comportamiento previo en ingles, tool calling y razonamiento. El resultado se distribuye en bfloat16 con pesos fusionados. El modelo mantiene la plantilla de chat original, con modo thinking activado por defecto (desactivable con `enable_thinking=False`), y requiere `trust_remote_code=True` por usar codigo personalizado. El modo thinking razona en ingles incluso para preguntas en turco.

## Capacidades

- Generacion de texto conversacional en turco e ingles.
- Razonamiento con modo thinking activado por defecto, con etiquetas think en la plantilla.
- Tool calling y function calling, con rendimiento medido en turco (87,5%) e ingles (91,3%).
- Salidas estructuradas, segun el uso previsto del modelo original.
- Matematicas de nivel escolar y problemas verbales, con mejora en turco.
- Capacidad de ajuste fino adicional (el autor lo presenta como base para seguir entrenando).
- Multilingue limitado a turco e ingles evaluados.
- Modelo solo texto: no soporta vision ni audio (no hay archivo mmproj).

## Casos de uso

- Agentes locales de asistencia en turco: el modelo cabe en 1,1 GB a 4 bits y puede ejecutarse en portatiles, gestionando conversaciones multi-turno con la plantilla de chat original y tool calling integrado.
- Automatizacion de tool calling en flujos turcos: con un 87,5% de acierto en llamadas a herramientas en turco, es adecuado para pipelines que invocan APIs o funciones estructuradas en ese idioma.
- Generacion de texto y redaccion asistida en turco: mejora la naturalidad (de 2,43 a 3,10 sobre 5) y reduce palabras inventadas (de 3,27 a 1,45 por respuesta), util para borradores y resumenes con revision humana.
- Correccion y practica gramatical: la mejora en TurBLiMP (85,9%) permite usarlo como apoyo en tareas de deteccion de agramaticalidad o ensenanza de turco.
- Razonamiento matematico basico en turco: con un 76,6% en problemas verbales, sirve para tutoria o resolucion de ejercicios escolares con verificacion posterior.
- Base para ajuste fino adicional: al mantener las habilidades del original y distribuirse en safetensors bf16, es un punto de partida para especializar en dominios turcos concretos.
- Despliegue en entornos con recursos limitados: los GGUF Q4_K_M y Q8_0 permiten inferencia en CPU o GPU de gama baja mediante llama.cpp.

## Benchmarks y rendimiento

Todos los numeros se midieron sobre pesos sin cuantizar, con el mismo sampler y correctores para ambos modelos, y thinking activado salvo indicacion. Son porcentajes de respuestas correctas (mayor es mejor), salvo las dos filas de sonda de escritura, marcadas. El autor advierte que diferencias de pocos puntos son ruido (hasta 7 puntos entre semillas en matematicas turcas).

| Benchmark | LFM3-1.7B original | Este modelo |
|---|---|---|
| TurBLiMP gramatica, 1.600 pares (thinking off) | 71,8% | 85,9% |
| Belebele lectura turca, 900 preguntas (thinking off; azar 25%) | 35,2% | 48,7% |
| Problemas verbales matematicos turcos, 152 items x 4 semillas | 69,1% | 76,6% |
| Matematicas escolares turcas, 100 items x 4 muestras | 76,3% | 78,2% |
| Tool calls en turco (80 items) | 82,5% | 87,5% |
| Sonda de escritura, naturalidad, valoracion IA 1-5 (mayor mejor), 40 prompts, thinking off | 2,43 | 3,10 |
| Sonda de escritura, palabras inventadas o erroneas por respuesta (menor mejor) | 3,27 | 1,45 |
| Sonda de escritura, correccion de tarea (si=1, parcial=0,5, no=0) | 0,34 | 0,39 (sin ganancia clara) |
| Belebele ingles | 67,0% | 70,0% |
| Matematicas escolares inglesas, 100 items x 4 muestras | 93,8% | 92,7% |
| Tool calls en ingles (80 items) | 95,0% | 91,3% |

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,5 GB en bfloat16 (1,73B parametros); unos 1,1 GB con GGUF Q4_K_M y 1,85 GB con Q8_0.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM para bf16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para mayor throughput. Tambien ejecutable en CPU con llama.cpp.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas, y en CPU gracias a los GGUF.
- Opciones de despliegue: transformers (con `trust_remote_code=True`), llama.cpp (build b12088 o superior con soporte LFM3), y herramientas compatibles con GGUF. No se confirma soporte de vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. Los archivos cuantizados solo se comprobaron con generaciones cortas.
- Parametros de muestreo recomendados: temperatura 0,1, top_k 50 y repetition penalty 1,1 para texto general; temperatura 1,0, top_p 0,95 y top_k 20 para matematicas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| LFM3-1.7B-Turkish-SFT | 1,73B | 256K (ajustado a 8K) | LFM Open License v1.0 | Mejora en turco sobre el original; tool calling y matematicas conservados |
| LiquidAI/LFM3-1.7B | 1,73B | 256K | LFM Open License v1.0 | Modelo base; peor turco (gramatica 71,8%, lectura 35,2%) pero mejor tool calling en ingles (95,0%) |
| Otros modelos turcos de ~1-3B | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Primera version con calidad absoluta modesta en turco: el modelo todavia inventa palabras y comete errores factuales en escritura libre.
- La correccion de tarea en la sonda de escritura no muestra ganancia clara (0,39 frente a 0,34).
- El modo thinking razona en ingles incluso para preguntas en turco, lo que puede afectar a la coherencia en ese idioma.
- Contexto: aunque el original soporta 256K tokens, el ajuste se hizo sobre 8.192 tokens y contextos mas largos no se probaron.
- Idiomas: solo turco e ingles evaluados; el rendimiento en otros idiomas del original es desconocido.
- No recomendado para coding agentico ni razonamiento multi-paso complejo por su tamano; el autor sugiere usar recuperacion o busqueda para tareas con mucho conocimiento.
- Riesgo de alucinacion en tareas factuales; conviene verificar salidas en produccion.
- Licencia LFM Open License v1.0: revisar las condiciones para uso comercial antes de desplegar.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; auditar antes de usar en entornos sensibles.
- Los benchmarks tienen ruido de hasta 7 puntos entre semillas en matematicas turcas; no interpretar diferencias pequenas como mejoras reales.
- Los archivos cuantizados solo se validaron con generaciones cortas; el rendimiento con cuantizacion no esta medido a fondo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cbarkinozer/LFM3-1.7B-Turkish-SFT
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/cbarkinozer/LFM3-1.7B-Turkish-SFT-Dataset
- Licencia LFM Open License v1.0: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
