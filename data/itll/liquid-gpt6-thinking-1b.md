# ITLL/Liquid.GPT6.Thinking.1B

## Resumen

Liquid.GPT6.Thinking.1B es un ajuste fino derivado de LiquidAI/LFM2.5-1.2B-Thinking, desarrollado por WithinUsAI y publicado bajo el identificador ITLL. Se trata de un modelo de generacion de texto de aproximadamente 1.170 millones de parametros, orientado a razonamiento explicito ("thinking") y a tareas de codigo, depuracion y resolucion de problemas matematicos, entrenado mediante destilacion de trazas de razonamiento procedentes de multiples conjuntos de datos de terceros.

El modelo parte de la arquitectura LFM2 de Liquid AI y se ha ajustado en tres fases mediante LoRA (r=64, alpha=128, dropout=0.05) sobre las capas lineales de atencion, convolucion y MLP, con la base congelada en fp16. El resultado se fusiona en un modelo completo en bfloat16. El "thinking" esta permanentemente activado: la plantilla de chat prellena la etiqueta de apertura de razonamiento y selecciona el nivel de esfuerzo mediante la variable `reasoning_effort` (`med`, `high`, `xhigh`, `xhyper`), sin modo desactivado.

Su relevancia actual es limitada pero concreta: se trata de un experimento de destilacion de razonamiento sobre un modelo pequeno (1B) con soporte de tool calling en formato LFM, util para evaluar tecnicas de ajuste fino y para despliegues en hardware muy modesto. No obstante, la licencia LFM Open License v1.0 condiciona el uso comercial al umbral de ingresos de 10 millones de dolares, y no se han publicado benchmarks independientes del ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (transformer hibrido, segun modelo base LiquidAI/LFM2.5-1.2B-Thinking) |
| Parametros totales | 1.170.340.608 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (los ejemplos que lo superan se descartan, nunca se truncan) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (uso comercial condicionado a umbral de ingresos de 10M USD) |
| Formato de pesos | safetensors (bfloat16, 2340.7 MB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LFM2 del modelo base LiquidAI/LFM2.5-1.2B-Thinking, con atencion y capas convolucionales, y se ajusta mediante LoRA de rango 64 y alpha 128 sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `out_proj`, `in_proj`, `w1`, `w2` y `w3`. El entrenamiento se realizo en tres fases sobre GPU Kaggle T4 con `chunked_sdpa` y autocast fp16, con el adaptador en fp32 fusionado en el modelo completo bf16 en cada guardado.

La Fase 1 utilizo 5270 ejemplos y 330 pasos (7.610.734 tokens de perdida), con una perdida en held-out que bajo de 1,6476 a 1,4406. La Fase 2 empleo 12830 ejemplos y 802 pasos (801.475 tokens de perdida), reduciendo la perdida en held-out de 2,3226 a 0,6540. La Fase 3 conto con 1068 ejemplos y 67 pasos (118.185 tokens de perdida), con una perdida en held-out de 99 ejemplos que paso de 2,3351 a 1,9925 (-0,3427 nats). Los datos provienen de conjuntos como TeichAI, Roman1111111, empero-ai, techfren, greghavens, Kazuki1450, zai-org/AgentInstruct, FlaneAI y FVLabs, orientados a trazas de codigo, depuracion, agentes y razonamiento matematico. La perdida se calcula unicamente sobre el turno final del asistente y el token de fin, con la etiqueta de razonamiento sincronizada (una unica bloque de razonamiento por objetivo, razonamiento real cuando existe y bloque vacio cuando no).

## Capacidades

- Generacion de texto y razonamiento explicito con esfuerzo configurable (`med`, `high`, `xhigh`, `xhyper`).
- Generacion de codigo y depuracion, a partir de trazas de codigo y testgen.
- Resolucion de problemas matematicos con razonamiento paso a paso.
- Soporte de tool calling en formato LFM (se parsearon 3383 conjuntos de argumentos JSON en los datos de entrenamiento).
- Capacidades de agente y razonamiento multi-paso, heredadas de AgentInstruct y de trazas de trayectorias.
- Capacidades multilingues: no disponibles.
- Modo "thinking" permanente, sin opcion de desactivacion.

## Casos de uso

- Asistente de codigo en local para entornos con hardware limitado: con 1,17B parametros en bfloat16 (2,34 GB), el modelo puede ejecutarse en una GPU de consumo y generar codigo y explicaciones con razonamiento visible, aunque la calidad dependera del ajuste fino.
- Depuracion asistida en pipelines de desarrollo: el modelo puede recibir trazas de error y contexto de codigo (hasta 8192 tokens) y producir hipotesis de causa raiz con pasos de razonamiento, gracias a los datos de depuracion de greghavens.
- Generacion de tests unitarios: entrenado con trazas de testgen (Kazuki), puede proponer casos de prueba a partir de funciones y contexto.
- Agentes de un solo paso con tool calling: el soporte de formato LFM permite integrarlo en flujos que requieran llamadas a funciones estructuradas, aunque con las limitaciones propias de un modelo de 1B.
- Prototipado de tecnicas de destilacion de razonamiento: util para investigadores que quieran reproducir o comparar recetas de LoRA y sincronizacion de etiquetas de razonamiento sobre modelos pequenos.
- Educacion y tutoria matematica basica: puede mostrar razonamiento paso a paso en problemas de nivel escolar, aunque los datos sinteticos de FVLabs advierten de posibles errores de razonamiento.
- Evaluacion de despliegue en CPU/GPU modesta: al ser un modelo pequeno, sirve para probar integraciones con transformers, llama.cpp u Ollama antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las puntuaciones del modelo base describen al modelo fuente, no a este ajuste fino, hasta que una evaluacion independiente diga lo contrario. Solo se reportan perdidas en held-out (ver seccion de arquitectura y entrenamiento).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,4 GB en bfloat16 para los pesos; con cuantizacion a 8 bits o 4 bits (no publicada por el autor, pero factible con herramientas estandar) se reduciria a unos 1,2-0,7 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el entrenamiento se realizo en Kaggle T4 (16 GB).
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores, y potencialmente en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (libreria declarada), y previsiblemente llama.cpp, Ollama o vLLM si se generan conversiones GGUF, aunque no se documentan en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ITLL/Liquid.GPT6.Thinking.1B | 1,17B | 8192 | LFM Open License v1.0 | Ajuste fino de LFM2.5-1.2B-Thinking con thinking permanente |
| LiquidAI/LFM2.5-1.2B-Thinking | ~1,2B | no disponible | LFM Open License v1.0 | Modelo base; benchmarks propios no incluidos aqui |
| Qwen2.5-1.5B-Instruct | 1,5B | 32768 | Apache 2.0 | Alternativa generalista de tamano similar, sin thinking permanente |
| Llama-3.2-1B-Instruct | 1,23B | 131072 | Llama 3.2 Community License | Alternativa de 1B con contexto largo |

La comparativa se basa en datos publicos de los modelos citados; no se dispone de benchmarks del ajuste fino para comparar rendimiento real.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de datos sinteticos y destilados de terceros, puede heredar sesgos de esos conjuntos.
- Riesgo de alucinacion: alto en un modelo de 1B, agravado por el modo de razonamiento permanente y por datos sinteticos que la propia model card advierte que pueden contener errores de razonamiento (FlaneAI).
- Limitaciones de contexto: 8192 tokens; los ejemplos mas largos se descartan en entrenamiento, por lo que el modelo puede degradarse en contextos cercanos al limite.
- Limitaciones de idioma: no se especifican idiomas soportados; probablemente el entrenamiento sea mayoritariamente en ingles.
- Restricciones de licencia: LFM Open License v1.0 condiciona el uso comercial al umbral de 10 millones de dolares de ingresos; es necesario revisar el archivo LICENSE.
- Caveats para produccion: el "thinking" no se puede desactivar, lo que incrementa el coste de tokens y la latencia; no hay benchmarks independientes; el autor advierte que el repositorio se sobrescribe en cada guardado y solo contiene el ultimo modelo completo; la calidad del ajuste fino no esta validada mas alla de la perdida en held-out.

## Enlaces

- Hugging Face: https://huggingface.co/ITLL/Liquid.GPT6.Thinking.1B
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking
- Paper citado en metadatos: arxiv:2511.23404 (no se dispone de URL directa en la informacion proporcionada)
