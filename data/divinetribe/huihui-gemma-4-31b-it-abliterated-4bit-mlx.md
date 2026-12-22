# divinetribe/Huihui-gemma-4-31B-it-abliterated-4bit-mlx

## Resumen

Huihui-gemma-4-31B-it-abliterated-4bit-mlx es una conversión cuantizada a 4 bits en formato MLX del modelo Gemma 4 31B Instruct en su variante "abliterated" realizada por huihui-ai. La abliteración elimina la dirección de rechazo de los pesos, de modo que el modelo responde a instrucciones que un modelo instruct estándar declinaría, manteniendo coherencia en tareas ordinarias. divinetribe se encarga únicamente de la conversión a MLX, no de la abliteración.

El objetivo es ejecutar un modelo de 31B de parámetros completamente en local sobre Apple Silicon (M1 a M5), sin nube ni clave de API, con un tamaño en disco de 17,3 GB repartido en 4 shards. Está pensado para Macs con 32 GB de RAM unificada (24 GB para contextos cortos) y se integra en el ecosistema mlx-lm, LM Studio y el proyecto Claude Code Local del mismo autor.

La relevancia actual radica en la combinación de tres factores: un modelo de escala 31B, una cuantización 4-bit que lo hace viable en hardware de consumo Apple, y una variante sin censura orientada a usos donde los filtros de rechazo resultan restrictivos. La licencia declarada es Apache 2.0, aunque el modelo base es Gemma 4 de Google, lo que introduce una caveat importante que se detalla más abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (transformer; detalles internos no disponibles) |
| Parametros totales | 31B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine, group size 64 (via `mlx_lm.convert`) |
| Idiomas soportados | en |
| Licencia | apache-2.0 (declarada; ver advertencias sobre el modelo base) |
| Formato de pesos | MLX safetensors (4 shards, 17,3 GB en disco) |

## Arquitectura y entrenamiento

El modelo deriva de google/gemma-4-31b-it, un transformer de 31B de parámetros ajustado para instrucciones. Sobre esa base, huihui-ai aplicó una técnica de abliteración que ortogonaliza la dirección de rechazo fuera de los pesos, produciendo la variante Huihui-gemma-4-31B-it-abliterated. Posteriormente, divinetribe realizó la conversión a formato MLX con cuantización 4-bit affine y group size 64 mediante `mlx_lm.convert`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO en el modelo base. Tampoco se documentan innovaciones técnicas específicas más allá de la propia abliteración y la cuantización MLX. La model card no incluye detalles sobre atención lineal, decodificación especulativa ni otras optimizaciones.

## Capacidades

- Generación de texto conversacional en inglés (único idioma declarado).
- Responde a instrucciones que un modelo instruct estándar rechazaría, gracias a la abliteración de la dirección de rechazo.
- Mantiene coherencia en tareas ordinarias según la model card.
- Ejecución totalmente local en Apple Silicon mediante mlx-lm, LM Studio u otros lectores de modelos MLX.
- Integración con el servidor MLX-native compatible con la API de Anthropic del proyecto Claude Code Local.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se carga con mlx-lm o LM Studio y responde en local sin conexión ni clave de API, adecuado para entornos con requisitos de privacidad.
- Agente de código en local: a través de Claude Code Local, el modelo actúa como "fighter" en tareas de agente evaluadas por el sistema de ficheros, según el leaderboard Agent-12 del autor.
- Investigación sobre abliteración y seguridad: permite estudiar el comportamiento de un modelo sin dirección de rechazo en tareas controladas, comparándolo con la versión estándar de Gemma 4.
- Generación de contenido sin filtros de rechazo: escenarios creativos o de análisis donde los filtros de un modelo instruct estándar resultan limitantes, con la responsabilidad legal y ética en el usuario.
- Prototipado de aplicaciones de texto en Apple Silicon: sirve como backend local para pruebas de pipelines de generación de texto antes de migrar a infraestructura en la nube.
- Evaluación comparativa de cuantizaciones: el formato 4-bit MLX con group size 64 permite medir la degradación de calidad frente al modelo original de 31B en tareas de inglés.
- Despliegue en portátiles con 32 GB de RAM unificada: permite trabajar con un modelo de 31B en un MacBook sin GPU dedicada ni servidor externo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 17,3 GB en disco; 32 GB de RAM unificada recomendados, 24 GB para contextos cortos.
- GPU recomendadas: no aplica GPU dedicada; requiere Apple Silicon (M1, M2, M3, M4 o M5).
- Cabe en GPU de consumo: sí, en Macs con 32 GB de memoria unificada; no está pensado para GPUs NVIDIA/AMD ni para llama.cpp.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`, API Python `load`/`generate`), LM Studio y otros lectores de modelos MLX; el proyecto Claude Code Local ofrece un servidor compatible con la API de Anthropic.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| divinetribe/Huihui-gemma-4-31B-it-abliterated-4bit-mlx | 31B | no disponible | MLX safetensors 4-bit | apache-2.0 (declarada) | Hugging Face, 2087 descargas |
| huihui-ai/Huihui-gemma-4-31B-it-abliterated | 31B | no disponible | safetensors (sin cuantizar) | no disponible | Hugging Face (modelo base) |
| google/gemma-4-31b-it | 31B | no disponible | safetensors | licencia de Gemma (no confirmada) | Hugging Face (modelo original) |

No se dispone de datos de benchmarks ni de contexto para comparar el rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo sin censura: la abliteración elimina la dirección de rechazo, por lo que puede generar contenido que un modelo instruct estándar declinaría. El usuario es responsable del uso y del cumplimiento legal.
- Licencia: se declara apache-2.0, pero el modelo base es Gemma 4 de Google, cuya licencia puede imponer restricciones adicionales para uso comercial; conviene verificar la licencia del modelo original antes de producción.
- Idioma: solo se declara inglés; el rendimiento en castellano no está garantizado ni documentado.
- Contexto: la longitud de contexto no está disponible en la información proporcionada.
- Riesgo de alucinación: no se documenta; los modelos abliterated pueden mostrar una menor adherencia a salvaguardas, lo que puede aumentar el riesgo en dominios sensibles.
- Hardware: requiere Apple Silicon; no es compatible con llama.cpp, GGUF ni GPUs NVIDIA/AMD.
- Recuento de parámetros no verificado: el tamaño de 31B proviene del nombre del modelo, no de un recuento confirmado.
- La cuantización 4-bit puede degradar la calidad frente al modelo original sin cuantizar; no se aportan métricas de evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Huihui-gemma-4-31B-it-abliterated-4bit-mlx
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-gemma-4-31B-it-abliterated
- Modelo original: https://huggingface.co/google/gemma-4-31b-it
- Colección de modelos abliterated MLX: https://huggingface.co/collections/divinetribe/text-abliterated-mlx-apple-silicon-6a7ecb045065b03333496ccd
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
