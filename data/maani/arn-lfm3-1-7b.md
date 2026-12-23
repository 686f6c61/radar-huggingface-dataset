# Maani/ARN-LFM3-1.7B

## Resumen

ARN-LFM3-1.7B es una redistribución en formato GGUF del modelo LFM3-1.7B de LiquidAI, publicada por el usuario Maani en Hugging Face. El modelo original pertenece a la familia LFM3 (Liquid Foundation Models, tercera generación) de LiquidAI, una compañía especializada en arquitecturas "líquidas" orientadas a inferencia eficiente en dispositivo. Cuenta con 1.728.801.600 parámetros en total y está pensado para generación de texto conversacional con soporte multilingüe en 16 idiomas.

La relevancia de esta ficha radica en que ofrece una versión cuantizada lista para ejecutar en local con llama.cpp, LM Studio, Ollama o Llama.app, sin necesidad de GPU de gama alta. El repositorio ocupa 2,9 GB e incluye pesos GGUF derivados tanto de LFM3-1.7B como de LFM3-1.7B-NVFP4 (cuantizado con NVIDIA Model Optimizer). La licencia es lfm1.0 (etiquetada como "other" en el Hub), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia LFM3 de LiquidAI; no se detalla en la informacion proporcionada) |
| Parametros totales | 1.728.801.600 (~1,7 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (incluye Q4_K_M y NVFP4; el resto de variantes no se detalla) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (16 idiomas) |
| Licencia | lfm1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo más allá de su pertenencia a la familia LFM3 de LiquidAI y de las etiquetas del repositorio, que incluyen "liquid", "lfm3" y "llama.cpp". No se especifican el número de capas, el tipo de atención, la dimensión del estado oculto ni si emplea mecanismos híbridos o de estado recurrente. Tampoco se documentan el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

El repositorio ARN-LFM3-1.7B es una conversión a GGUF de los pesos originales de LiquidAI/LFM3-1.7B y de LiquidAI/LFM3-1.7B-NVFP4. Según la model card, los pesos GGUF provienen de LiquidAI/LFM3-1.7B-GGUF. En el caso del archivo NVFP4, los pesos feed-forward conservan la cuantización NVFP4 del checkpoint original y el resto de pesos se almacenan en Q8_0. No se describen innovaciones técnicas adicionales en la información proporcionada.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, etiqueta "conversational").
- Soporte multilingüe en 16 idiomas: inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, español, vietnamita, tailandés, indonesio, hindi, ruso y polaco.
- Ejecución local en CPU y GPU mediante llama.cpp, LM Studio, Ollama y Llama.app.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Parámetros de muestreo recomendados: temperatura 0,1, top_k 50 y repeat penalty 1,1 para uso general; temperatura 1,0, top_p 0,95 y top_k 20 para matemáticas y ciencias.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional local en escritorio: el modelo puede ejecutarse con Ollama (`ollama run lfm3`) o LM Studio en macOS, Windows y Linux, gestionando diálogos multi-turno sin conexión a la nube gracias a su tamaño de 1,7 B parámetros.
- Generación de texto en dispositivos con recursos limitados: al ocupar 2,9 GB el repositorio completo y ofrecer cuantizaciones GGUF como Q4_K_M, es adecuado para portátiles sin GPU dedicada o con GPU de gama media.
- Traducción y atención multilingüe: con 16 idiomas soportados, puede emplearse en tareas de traducción, resumen o clasificación de texto en contextos europeos y asiáticos.
- Prototipado rápido de aplicaciones de IA generativa: su compatibilidad con llama.cpp y endpoints permite integrarlo en pipelines de desarrollo antes de escalar a modelos mayores.
- Asistencia en tareas de matemáticas y ciencias: la model card recomienda parámetros de muestreo específicos (temperatura 1,0, top_p 0,95, top_k 20) para este tipo de consultas, lo que indica un uso previsto en razonamiento cuantitativo básico.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en local, permite procesar texto sensible sin enviar datos a servicios externos.
- Evaluación comparativa de cuantizaciones: el repositorio incluye variantes estándar y NVFP4, lo que facilita medir el impacto de la cuantización en calidad y velocidad de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia orientativa a partir de los 1,7 B parámetros, una cuantización Q4_K_M ocuparía del orden de 1 GB de pesos, aunque este dato no se confirma en la información proporcionada.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no se especifica, pero el tamaño del repositorio (2,9 GB) y el formato GGUF sugieren compatibilidad con GPU de gama media y con ejecución en CPU.
- Opciones de despliegue: llama.cpp (versión b11960 / v0.8.0 o superior), LM Studio (motor llama.cpp 2.65.1 o superior), Ollama (v0.40.12 o superior), Llama.app (llama.cpp v0.8.0 o superior). No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. La tabla siguiente recoge únicamente los datos confirmados del modelo base y sus variantes relacionadas:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| ARN-LFM3-1.7B (esta ficha) | ~1,7 B | no disponible | lfm1.0 | GGUF |
| LiquidAI/LFM3-1.7B | ~1,7 B | no disponible | lfm1.0 | safetensors |
| LiquidAI/LFM3-1.7B-NVFP4 | ~1,7 B | no disponible | lfm1.0 | NVFP4 |
| LiquidAI/LFM3-1.7B-GGUF | ~1,7 B | no disponible | lfm1.0 | GGUF |

No se identifican en la información disponible alternativas externas de la misma categoría con datos verificables.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información proporcionada.
- Riesgo de alucinación: no se cuantifica; al tratarse de un modelo de 1,7 B parámetros, es previsible una tasa de error superior a la de modelos de mayor tamaño, aunque no hay datos que lo confirmen.
- Limitaciones de contexto o idioma: la longitud de contexto no está disponible; el soporte multilingüe cubre 16 idiomas, pero no se detalla el nivel de calidad por idioma.
- Restricciones de licencia: la licencia lfm1.0 (etiquetada como "other") puede imponer condiciones al uso comercial; es necesario consultar el archivo LICENSE del repositorio antes de desplegar en producción.
- El repositorio es una redistribución de terceros (usuario Maani) de pesos de LiquidAI; conviene verificar la integridad y procedencia de los archivos antes de usarlos en entornos productivos.
- La model card indica que el archivo NVFP4 proviene de un checkpoint distinto (LiquidAI/LFM3-1.7B-NVFP4) y mezcla cuantizaciones (NVFP4 en feed-forward, Q8_0 en el resto), lo que puede afectar a la consistencia de resultados frente a las demás variantes.
- No se documentan capacidades de tool calling ni de agentes, por lo que no debe asumirse su disponibilidad en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Maani/ARN-LFM3-1.7B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Modelo base NVFP4: https://huggingface.co/LiquidAI/LFM3-1.7B-NVFP4
- GGUF oficial: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Blog de LiquidAI sobre LFM3: https://www.liquid.ai/blog/lfm3
- Documentación de LiquidAI: https://docs.liquid.ai/lfm/getting-started/welcome
- Guía de despliegue con llama.cpp: https://docs.liquid.ai/deployment/on-device/llama-cpp
- API de LiquidAI: https://console.liquid.ai/dashboard
- Playground: https://playground.liquid.ai/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- LM Studio: https://lmstudio.ai
- Ollama: https://ollama.com
- Llama.app: https://llama.app
