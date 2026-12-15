# minusgato/Minus-Qwen4-0.8B-GGUF

## Resumen

Minus-Qwen4-0.8B-GGUF es la distribucion en formato GGUF del modelo experimental Minus-Qwen4-0.8B, publicado por el usuario minusgato. Se trata de una conversion del modelo Qwen3.5-0.8B (de Qwen) hacia una arquitectura denominada Qwen4, realizada como parte de un proyecto personal para dotar de un "cerebro" local a Minus, un agente de IA con personalidad de gato negro antropomorfico que conversa en portugues y utiliza herramientas.

El modelo cuenta con 808.643.904 parametros (aproximadamente 0,8B) y esta orientado a generacion de texto conversacional en portugues e ingles. Su relevancia es limitada: el propio autor lo etiqueta como experimental y "not-for-use", y advierte explicitamente de que no esta listo para produccion, estudio ni decisiones reales. Se distribuye bajo licencia Apache 2.0, la misma que el modelo base original.

El repositorio ocupa 2,9 GB e incluye dos cuantizaciones GGUF: Q8_0 (876 MB) y Q4_K_M (584 MB). La conversion requiere una version reciente de llama.cpp con soporte para la arquitectura Qwen4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (conversion experimental a arquitectura Qwen4 desde Qwen3.5-0.8B) |
| Parametros totales | 808.643.904 (~0,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (876 MB), Q4_K_M (584 MB) |
| Idiomas soportados | Portugues (pt), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es una conversion experimental del Qwen3.5-0.8B de Qwen hacia la arquitectura Qwen4, segun indica la model card. No se proporcionan detalles sobre el proceso de entrenamiento, el numero de tokens utilizados, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor menciona que se trata de una "destilacion" (tag `distillation`), pero no se especifica el procedimiento ni el modelo profesor.

La model card indica que los pesos fueron modificados respecto al modelo original de Qwen. No se documentan innovaciones tecnicas concretas como decodificacion especulativa, atencion lineal u otras. El unico dato tecnico relevante es que la conversion requiere un llama.cpp reciente con soporte para Qwen4, y que ambos archivos GGUF cargan y generan texto, aunque la perdida de calidad por cuantizacion no ha sido medida.

## Capacidades

- Generacion de texto conversacional en portugues e ingles.
- Capacidad de usar herramientas (tool calling), segun la descripcion del agente Minus.
- Orientado a conversaciones multi-turno, aunque sin datos verificados de calidad.
- Capacidades de razonamiento, matematicas y codigo: presentes de forma muy limitada y con errores frecuentes segun el propio autor ("erra codigo quase sempre").
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Prototipado de agentes conversacionales locales: el modelo puede integrarse en un pipeline de agente con tool calling para experimentar con arquitecturas de asistente personal en portugues, siempre en entornos de desarrollo y sin expectativas de calidad.
- Pruebas de conversion de arquitectura: sirve como caso de estudio para desarrolladores interesados en convertir modelos Qwen3.5 a la arquitectura Qwen4 y empaquetarlos en GGUF.
- Experimentacion con llama.cpp: util para validar el soporte de Qwen4 en versiones recientes de llama.cpp en hardware modesto, dado su tamano reducido (584-876 MB).
- Educacion sobre cuantizacion GGUF: permite comparar el comportamiento de Q8_0 frente a Q4_K_M en un modelo pequeno, aunque la perdida de calidad no esta medida.
- Base para fine-tuning experimental: al ser Apache 2.0 y tener solo 0,8B de parametros, puede servir como punto de partida para experimentos de ajuste fino en portugues.
- Demostraciones de bajo coste: por su tamano, puede ejecutarse en CPU o GPU consumer para demostraciones de un asistente con personalidad, sin uso en produccion.

## Benchmarks y rendimiento

La model card menciona graficas de radar comparando Minus, Qwen3.5-0.8B y DeepSeek-V4.1-Flash en conocimiento, matematicas, codigo, agentes y SWE, pero los valores numericos no se incluyen en la informacion proporcionada. Ademas, esas mediciones se realizaron sobre el modelo en bf16, no sobre los archivos GGUF. No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB para Q8_0 y 0,6-0,7 GB para Q4_K_M, mas el overhead del runtime.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: llama.cpp (requiere version reciente con soporte a Qwen4), llama-cli con `-hf minusgato/Minus-Qwen4-0.8B-GGUF:Q8_0`; no se documenta soporte en vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Minus-Qwen4-0.8B-GGUF | ~0,8B | No disponible | Apache 2.0 | Experimental, no apto para uso |
| Qwen3.5-0.8B | ~0,8B | No disponible | Apache 2.0 | Modelo base estable |
| DeepSeek-V4.1-Flash | No disponible | No disponible | No disponible | Referencia en la model card |

El modelo base Qwen3.5-0.8B es la alternativa natural y mas fiable, ya que Minus es una conversion experimental con advertencias explicitas de no uso. No se dispone de datos de rendimiento comparativos numericos en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte explicitamente: "No use este modelo". No esta listo para produccion, estudio, decisiones ni consejos.
- Alucinacion de hechos: el modelo inventa informacion.
- Entra en bucles repetitivos durante la generacion.
- Errores frecuentes en codigo.
- La perdida de calidad por cuantizacion no ha sido medida.
- Soporte limitado a portugues e ingles; no se documentan otros idiomas.
- Requiere llama.cpp reciente con soporte a Qwen4; puede no funcionar en versiones antiguas.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el estado experimental desaconseja cualquier uso en produccion.
- No se documentan sesgos conocidos, pero al ser una conversion experimental de un modelo pequeno, es probable que herede sesgos del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/minusgato/Minus-Qwen4-0.8B-GGUF
- Modelo base (bf16): https://huggingface.co/minusgato/Minus-Qwen4-0.8B
- Modelo original Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia Apache 2.0 del modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
