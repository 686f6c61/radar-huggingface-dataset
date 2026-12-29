# Kype720184/Corydoras-1-Mini-1.7B

## Resumen
Corydoras 1 Mini 1.7B es un ajuste fino conversacional de 1.711.378.432 parametros derivado de `unsloth/SmolLM2-1.7B`, publicado por el usuario Kype720184 bajo el sello Yukmo y entrenado con el dataset propio `Kype720184/CorydorasData1.1`. El modelo esta orientado a generacion de texto en ingles y se distribuye en formato `safetensors` compatible con transformers y text-generation-inference.

La propuesta de la serie Corydoras 1 (que incluye tambien variantes de 3B y 360M) es ofrecer modelos pequenos que puedan ejecutarse en moviles de gama media, VPS economicos, PC gaming o portatiles antiguos con GPU discreta, sacrificando capacidad para ganar portabilidad. El ajuste se realizo mediante QLoRA con una tasa de aprendizaje de 1.69e-5 y semilla 3407.

Es relevante ahora porque demuestra el patron habitual de finetuning ligero sobre modelos SmolLM2 con Unsloth, pero debe tratarse como un experimento de autor individual: no hay benchmarks publicados, las descargas y likes son cero y existe una discrepancia entre la licencia declarada en los metadatos del Hub (apache-2.0) y la que indica la model card (AGPLv3).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama (herencia de SmolLM2-1.7B); detalles de configuracion no disponibles |
| Parametros totales | 1.711.378.432 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (solo se confirma la distribucion en `safetensors`; el ajuste se hizo en QLoRA, lo que implica entrenamiento cuantizado) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Contradictoria: `apache-2.0` en los metadatos del Hub frente a AGPLv3 en la model card |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
La arquitectura hereda la del modelo base SmolLM2-1.7B, un transformer decoder-only con pesos en `safetensors` y configuracion de tipo `llama`, segun las etiquetas del repositorio. No se publican detalles sobre numero de capas, dimensiones ocultas, atencion o tipo de tokenizador en la informacion disponible.

El entrenamiento consistio en un ajuste fino breve con QLoRA sobre `unsloth/SmolLM2-1.7B`, usando el dataset `Kype720184/CorydorasData1.1` orientado a conversacion en ingles. Los hiperparametros declarados son semilla 3407, learning rate 1.69e-5, grad norm 0.438 y una perdida final de 1.7471. No se documentan numero de tokens de entrenamiento, composicion del dataset, ni fases de RLHF, DPO o alineacion adicional. La model card menciona a Unsloth como herramienta de ajuste y empaquetado, sin innovaciones tecnicas propias como decodificacion especulativa o atencion lineal.

## Capacidades
- Generacion de texto conversacional en ingles, segun el pipeline declarado (`text-generation`) y la etiqueta `conversational`.
- Compatibilidad directa con `transformers` y con endpoints compatibles (`endpoints_compatible`) y `text-generation-inference`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; no se declara ningun modo de razonamiento explicito.
- Capacidades multilingues: limitadas a ingles; no se declara soporte de castellano ni de otros idiomas.
- Vision, audio u otras modalidades: no disponibles; el modelo es exclusivamente textual.
- No se documentan capacidades de codigo, matematicas ni benchmarks que las respalden.

## Casos de uso
- Prototipado de chatbots conversacionales en ingles: el modelo encaja en entornos de desarrollo o demos donde se necesita un asistente textual ligero, con la ventaja de que el peso total del repositorio (3.4 GB) permite alojarlo en VPS modestos.
- Pruebas de pipelines de `text-generation-inference`: al ser compatible con TGI y con `transformers`, sirve para validar infraestructura de despliegue antes de migrar a modelos mayores.
- Educacion y aprendizaje de finetuning: su procedencia y sus hiperparametros publicados (QLoRA, semilla, learning rate, perdida) lo convierten en un caso practico para estudiar el flujo completo de ajuste con Unsloth y publicacion en el Hub.
- Ejecucion local en hardware limitado: disenado explicitamente para moviles de gama media, portatiles con GPU antigua y PC gaming, por lo que es util para probar inferencia offline sin depender de la nube.
- Generacion de texto de bajo riesgo en aplicaciones internas: completado y redaccion de textos cortos en ingles en herramientas privadas donde no se requiere alta precision.
- Base para nuevos ajustes comunitarios: al derivar de SmolLM2-1.7B y estar disponible en `safetensors`, puede servir como punto de partida para experimentos de fine-tuning adicionales, siempre que se resuelva la ambiguedad de licencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica declarada es la perdida de entrenamiento (1.7471), que no es comparable con evaluaciones estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- VRAM estimada para inferencia en `safetensors` sin cuantizar: aproximadamente 3,4-4 GB en funcion de la precision y del overhead de activaciones, coherente con un modelo de 1,71 mil millones de parametros.
- Con cuantizacion a 8 o 4 bits cabe en GPU consumer de 4-8 GB, aunque no se publican cuantizaciones GGUF oficiales en la informacion disponible.
- GPU recomendadas: por el perfil del proyecto, tarjetas modestas como una NVIDIA GTX 970M o superiores; tambien funciona en GPUs de datacenter (A100, H100) pero estaria infrautilizando el hardware.
- Opciones de despliegue: `transformers`, `text-generation-inference`, endpoints compatibles y plataformas integradas con Unsloth. No se confirma soporte de llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Corydoras 1 Mini 1.7B | 1,71 B | no disponible | apache-2.0 en metadatos / AGPLv3 en model card | Hub de Hugging Face, 0 descargas | Finetune QLoRA de SmolLM2-1.7B |
| SmolLM2-1.7B (modelo base) | 1,71 B | no disponible en esta ficha | no disponible en esta ficha | Hub de Hugging Face | Base oficial de Hugging Face; punto de partida del finetune |
| Corydoras 1 3B | no disponible | no disponible | no disponible | mencionado en la model card | Variante de la misma serie basada en SmolLM 3 3B |
| Corydoras 1 Nano 360M | no disponible | no disponible | no disponible | mencionado en la model card | Variante reducida orientada a dispositivos muy limitados |

## Limitaciones y advertencias
- Contradiccion de licencia: los metadatos del Hub declaran `apache-2.0`, mientras que la model card indica explicitamente AGPLv3, que impone obligaciones de copyleft sobre software derivado. Antes de cualquier uso comercial es imprescindible aclarar cual prevalece.
- Solo ingles declarado; no hay evidencia de calidad en castellano.
- Ausencia total de benchmarks publicados: no se puede estimar fiabilidad, calidad conversacional ni tendencia a la alucinacion.
- Repositorio sin traccion (0 descargas, 0 likes) y autor individual sin proceso de revision visible, lo que reduce la confianza en la reproducibilidad.
- Model card con inconsistencias internas: se presenta como "Corydoras 1 Nano" de 360M basado en "SmolLM 3 3B" dentro de un repositorio de 1,7B basado en SmolLM2-1.7B; conviene verificar el contenido real de los pesos.
- Sin documentacion de datos de entrenamiento (composicion, filtrado o licencias del dataset `CorydorasData1.1`), lo que impide evaluar riesgos de sesgo o de contaminacion de benchmarks.
- No se documentan medidas de seguridad, filtrado de salidas ni fases de alineacion, por lo que no se recomienda su uso directo en produccion con usuarios finales.
- Al ser un modelo de 1,7B parametros de una serie finetune, la capacidad de razonamiento, codigo y matematicas es previsiblemente limitada, aunque no hay datos para cuantificarlo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Kype720184/Corydoras-1-Mini-1.7B
- Modelo base: https://huggingface.co/unsloth/SmolLM2-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/Kype720184/CorydorasData1.1
- Sitio del autor (Yukmo): https://www.yukmo.com
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Imagen de Unsloth incluida en la model card: https://raw.githubusercontent.com/unslothai/unsloth/main/images/unsloth%20made%20with%20love.png
