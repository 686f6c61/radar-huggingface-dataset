# Egzakta/Kvark-Sparkle-1.5-27B-FP8

## Resumen

Kvark-Sparkle-1.5-27B-FP8 es la versión cuantizada en FP8 del modelo Kvark-Sparkle-1.5-27B, desarrollado por Egzakta. Se trata de un modelo multimodal de tipo image-text-to-text construido sobre la familia Qwen3.5 (tag `qwen3_5` en Hugging Face, referida como `qwen3.8` en los tags del autor), con 27.781.427.952 parámetros totales y pesos en formato safetensors. Esta variante FP8 aplica cuantización por bloques E4M3 a los pesos para su despliegue en vLLM y SGLang, manteniendo 407 tensores en E4M3 y 1.199 tensores en BF16, con un tamaño de repositorio de 30,9 GB repartido en 6 shards.

El modelo está claramente orientado a dos nichos: el razonamiento eficiente (con modo de pensamiento activado por defecto y reducción del número de tokens de razonamiento) y el multilingüismo en lenguas balcánicas (serbio, croata, bosnio, búlgaro, esloveno y macedonio, además de inglés). El autor declara mejoras frente a Qwen3.8-27B de +18,9 puntos porcentuales en RAG de documentos balcánicos con 100% de abstención, +9,4 puntos en agentes de código SWE y un 44,9% menos de tokens de pensamiento en seis lenguas balcánicas.

Su relevancia práctica radica en que combina un contexto de 131.072 tokens, decodificación especulativa MTP nativa, soporte de tool calling y un tamaño que cabe en una única GPU de 48 GB o superior. La licencia Apache 2.0 elimina restricciones para uso comercial, lo que lo hace atractivo para despliegues en producción sobre hardware de gama alta pero no exótico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5; cuantización FP8 por bloques E4M3 |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (según ejemplo de `--max-model-len 131072`) |
| Tipos de cuantizacion | FP8 E4M3 block-scaled (407 tensores E4M3 + 1.199 BF16); GGUF disponible en repo separado |
| Idiomas soportados | en, sr, hr, bs, bg, sl, mk |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (6 shards, 30,9 GB); GGUF en repo aparte |

## Arquitectura y entrenamiento

La información disponible indica que el modelo pertenece a la familia Qwen3.5 y que es multimodal (pipeline image-text-to-text), con 27.781 millones de parámetros. Esta variante FP8 no es un modelo entrenado desde cero, sino una cuantización del modelo base Egzakta/Kvark-Sparkle-1.5-27B: se aplica cuantización por bloques E4M3 a 407 tensores de pesos mientras que 1.199 tensores permanecen en BF16. El autor señala que todas las cifras de benchmark de la model card principal se midieron directamente sobre estos pesos FP8, con MTP=3 y caché KV en FP8.

En cuanto a innovaciones técnicas, el modelo incorpora decodificación especulativa MTP (multi-token prediction) nativa, configurable en vLLM mediante `--speculative-config '{"method":"mtp","num_speculative_tokens":3}'`, y un modo de razonamiento ("thinking") activado por defecto que puede desactivarse. El autor reporta una reducción del 44,9% en tokens de pensamiento en seis lenguas balcánicas, lo que sugiere un entrenamiento orientado a razonamiento eficiente. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento activable y desactivable mediante `chat_template_kwargs`.
- Comprensión de imágenes y texto (pipeline image-text-to-text).
- Razonamiento eficiente: reducción declarada del 44,9% en tokens de pensamiento en lenguas balcánicas.
- Tool calling y function calling: soporte nativo con `--enable-auto-tool-choice` y parser `qwen3_coder`.
- Agentes de código: orientado a coding agents y flujos SWE (tag `coding-agents`).
- RAG agéntico: tag `agentic-rag` y evaluación específica en RAG de documentos balcánicos.
- Multilingüismo centrado en los Balcanes: serbio, croata, bosnio, búlgaro, esloveno, macedonio e inglés.
- Decodificación especulativa MTP para acelerar la inferencia.
- Contexto largo de 131.072 tokens con caché KV en FP8.

## Casos de uso

- Atención al cliente en lenguas balcánicas: el modelo puede gestionar conversaciones multi-turno en serbio, croata, bosnio, búlgaro, esloveno y macedonio con un contexto de 131.072 tokens, lo que permite mantener historiales largos y documentación de referencia en la misma ventana.
- RAG documental sobre corpus balcánicos: el autor reporta +18,9 pp frente a Qwen3.8-27B en RAG de documentos balcánicos con 100% de abstención, lo que lo hace adecuado para asistentes que deben citar fuentes y abstenerse cuando no hay evidencia.
- Agentes de código en pipelines CI/CD: con soporte de tool calling y parser `qwen3_coder`, puede integrarse en flujos de revisión de código, generación de parches y ejecución de herramientas; el autor declara +9,4 pp en agentes de código SWE.
- Asistentes con razonamiento eficiente: al reducir tokens de pensamiento, es adecuado para despliegues donde el coste por consulta importa, manteniendo modo thinking opcional para tareas complejas.
- Procesamiento de documentos con imágenes: al ser image-text-to-text, puede extraer información de capturas, formularios escaneados o diagramas combinados con texto.
- Despliegue en una sola GPU de 48 GB: con FP8 y caché KV FP8 cabe en L40S, A6000 Ada, H100, H200 o B200, lo que facilita servir el modelo en infraestructura de gama alta sin clúster multi-GPU.
- Evaluación e investigación multilingüe: útil para estudiar rendimiento en lenguas de bajos recursos de los Balcanes con una licencia permisiva.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card y son declaraciones del autor, no verificables de forma independiente en la información proporcionada:

| Benchmark | Resultado declarado |
|---|---|
| RAG de documentos balcánicos (vs Qwen3.8-27B) | +18,9 pp, con 100% de abstención |
| Agentes de código SWE (vs Qwen3.8-27B) | +9,4 pp |
| Tokens de pensamiento en 6 lenguas balcánicas | 44,9% menos |
| Precisión pública (3.656 ítems emparejados) | 83,5% vs 83,4% de Qwen3.8-27B |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: el autor indica que cabe en una única GPU de 48 GB o superior con caché KV FP8 y contexto largo.
- GPU recomendadas: L40S, A6000 Ada, H100, H200 o B200.
- GPU de consumo: no se indica compatibilidad con GPUs de consumo; el tamaño de 30,9 GB en FP8 y el requisito de 48 GB sugieren que no cabe en RTX 4090 (24 GB) sin cuantizaciones adicionales.
- Opciones de despliegue: vLLM y SGLang para FP8; llama.cpp/Ollama mediante los GGUF del repo Kvark-Sparkle-1.5-27B-GGUF.
- Latencia y throughput: no disponibles; el uso de MTP=3 y caché KV FP8 está orientado a mejorarlos, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Kvark-Sparkle-1.5-27B-FP8 | 27,8B | 131.072 | Apache 2.0 | Multimodal, foco balcánico, MTP, FP8 |
| Qwen3.8-27B | no disponible | no disponible | no disponible | Referencia de comparación citada por el autor |
| Kvark-Sparkle-1.5-27B (BF16) | 27,8B | 131.072 | Apache 2.0 | Mismo modelo sin cuantizar |
| Kvark-Sparkle-1.5-27B-GGUF | 27,8B | 131.072 | Apache 2.0 | Cuantizaciones para inferencia local |

No se dispone de datos suficientes para comparar con otras alternativas de la misma categoría (modelos multimodales de ~27B con foco multilingüe) más allá de la referencia interna a Qwen3.8-27B.

## Limitaciones y advertencias

- Los benchmarks son declaraciones del autor y no se han verificado de forma independiente en la información disponible.
- El modelo está optimizado para lenguas balcánicas e inglés; el rendimiento en otras lenguas no está documentado.
- Riesgo de alucinación inherente a modelos generativos; el autor destaca una abstención del 100% en su benchmark de RAG, pero esto no garantiza el mismo comportamiento en dominios no evaluados.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- La cuantización FP8 puede introducir degradación respecto al modelo BF16 en tareas sensibles; el autor afirma que los benchmarks se midieron sobre FP8, pero no se ofrece comparación directa FP8 vs BF16.
- Requiere hardware de 48 GB o superior para el despliegue FP8 con contexto largo; no apto para GPUs de consumo sin cuantización adicional.
- Aunque la licencia es Apache 2.0, conviene revisar las obligaciones de atribución y las posibles restricciones heredadas del modelo base Qwen3.5.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Hugging Face (FP8): https://huggingface.co/Egzakta/Kvark-Sparkle-1.5-27B-FP8
- Modelo base BF16: https://huggingface.co/Egzakta/Kvark-Sparkle-1.5-27B
- GGUF: https://huggingface.co/Egzakta/Kvark-Sparkle-1.5-27B-GGUF

No se han encontrado en la información disponible enlaces a papers, blogs, repositorios de código o demos adicionales.
