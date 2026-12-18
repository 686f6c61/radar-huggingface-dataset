# benjaminsinzore/basqui-4b-v1

## Resumen
`benjaminsinzore/basqui-4b-v1` es un ajuste fino (finetune) del modelo Qwen3-4B en su variante cuantizada en 4 bits de Unsloth (`unsloth/Qwen3-4B-unsloth-bnb-4bit`), publicado por el usuario benjaminsinzore en Hugging Face. Se trata de un modelo de generacion de texto conversacional de aproximadamente 4.022 millones de parametros, derivado de la familia Qwen3, con licencia Apache 2.0 y pesos en formato safetensors compatibles con `transformers` y text-generation-inference.

El modelo resuelve el caso de uso de disponer de una variante afinada de Qwen3-4B para tareas conversacionales, aunque la model card publicada es minima y no documenta el dataset de ajuste, el procedimiento de entrenamiento ni los objetivos concretos del finetune. Su relevancia actual es limitada: se trata de un modelo de nicho con 71 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados ni documentacion tecnica detallada.

La ficha se elabora a partir de los metadatos del Hub y de la model card disponible; cualquier dato no presente en esa informacion se indica explicitamente como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen3 (heredada del modelo base) |
| Parametros totales | 4.022.468.096 (~4,02 mil millones) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen3-4B soporta contextos largos, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | El modelo base de partida esta en 4 bits (bnb-4bit); los pesos publicados se distribuyen en safetensors, sin que se detallen otras cuantizaciones disponibles |
| Idiomas soportados | Ingles (`en`) segun los metadatos del Hub |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento
La arquitectura corresponde a la del modelo base Qwen3-4B, un transformer decoder-only de la familia Qwen3 con aproximadamente 4.022 millones de parametros. El ajuste fino se realizo presumiblemente con la libreria Unsloth (etiqueta `unsloth` en el Hub) sobre la variante `unsloth/Qwen3-4B-unsloth-bnb-4bit`, que es una version cuantizada en 4 bits del Qwen3-4B original.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de ajuste, la existencia de RLHF, DPO u otras tecnicas de alineacion, ni sobre innovaciones tecnicas especificas del finetune. La model card se limita a indicar el autor, la licencia y el modelo base.

## Capacidades
- Generacion de texto conversacional en ingles, segun la etiqueta `conversational` y el pipeline `text-generation`.
- Hereda las capacidades del modelo base Qwen3-4B (razonamiento, codigo, matematicas, soporte multilingue del base), aunque la model card no las documenta ni confirma que se conserven tras el finetune.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible (el base Qwen3 lo soporta, pero no se verifica en este finetune).
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: los metadatos solo declaran ingles (`en`).
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso
- Asistente conversacional en ingles: el modelo puede gestionar dialogos multi-turno basicos gracias a su naturaleza conversacional y a los ~4.000 millones de parametros, adecuado para prototipos y demos.
- Generacion de texto en pipelines de `transformers` o TGI: al estar en formato safetensors y ser compatible con text-generation-inference, puede desplegarse como endpoint de generacion de texto en entornos de prueba.
- Experimentacion academica con finetunes de Qwen3-4B: util como punto de partida para comparar el efecto de ajustes finos sobre el modelo base en tareas de conversacion.
- Inferencia en hardware de consumo: al derivar de una variante en 4 bits y tener ~4B de parametros, puede ejecutarse en GPUs consumer con VRAM moderada para pruebas locales.
- Base para nuevos finetunes: al estar bajo licencia Apache 2.0, puede servir como punto de partida para ajustes adicionales en dominios especificos en ingles.
- Evaluacion comparativa de finetunes comunitarios: util para estudiar la variabilidad de calidad entre finetunes no documentados frente al Qwen3-4B original.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de ~4B en fp16 se estiman del orden de 8-10 GB, y en cuantizaciones de 4 bits del orden de 3-4 GB, aunque estos valores son estimaciones generales y no estan confirmados en la informacion proporcionada.
- GPU recomendadas: no especificadas por el autor; por tamano, cabe en GPUs consumer como RTX 3060/4070/4090 con cuantizacion, y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: probablemente si, en funcion de la cuantizacion y la longitud de contexto, aunque no se detalla.
- Opciones de despliegue: `transformers`, text-generation-inference (etiqueta `text-generation-inference`), y presumiblemente llama.cpp/Ollama si se generan cuantizaciones GGUF, aunque no se confirma su disponibilidad.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| benjaminsinzore/basqui-4b-v1 | ~4,02B | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (71 descargas) |
| Qwen3-4B (modelo base) | ~4B | No disponible en esta ficha | Benchmarks publicados por el autor original | Apache 2.0 (segun el base) | Hugging Face |
| unsloth/Qwen3-4B-unsloth-bnb-4bit | ~4B (4 bits) | No disponible en esta ficha | Benchmarks del base | Apache 2.0 (segun el base) | Hugging Face |

La comparativa se limita al modelo base y a la variante cuantizada de Unsloth, ya que no se dispone de datos de rendimiento del finetune ni de otros modelos comparables documentados en la informacion proporcionada.

## Limitaciones y advertencias
- La model card es minima: no documenta dataset, procedimiento de entrenamiento, evaluacion ni casos de uso previstos, lo que dificulta evaluar su calidad y comportamiento.
- Sesgos conocidos: no disponibles; al heredar del modelo base Qwen3, es previsible que presente los sesgos del base, pero no se documenta.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Limitaciones de contexto o idioma: los metadatos solo declaran ingles (`en`); no se confirma el soporte multilingue tras el finetune.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen3-4B y de la variante de Unsloth.
- Caveat para produccion: con 71 descargas y 0 likes, es un modelo de nicho sin validacion comunitaria; no se recomienda su uso en produccion sin evaluacion propia.
- El finetune se realizo sobre una variante cuantizada en 4 bits, lo que puede afectar a la calidad respecto al base en precision completa.

## Enlaces
- Hugging Face: https://huggingface.co/benjaminsinzore/basqui-4b-v1
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-unsloth-bnb-4bit
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
