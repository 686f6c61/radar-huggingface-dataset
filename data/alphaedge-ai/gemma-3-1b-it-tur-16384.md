# alphaedge-ai/gemma-3-1b-it-tur-16384

## Resumen

`alphaedge-ai/gemma-3-1b-it-tur-16384` es una version reducida del modelo `google/gemma-3-1b-it` de Google, obtenida mediante la tecnica de *trimming* de vocabulario y optimizada para el idioma turco. El autor, alphaedge-ai, reduce el vocabulario original de 262.144 tokens a 16.384 tokens, lo que recorta el numero de parametros totales de 999.885.952 a 716.770.432 (un 28,31% menos) y disminuye la huella de memoria del modelo.

El modelo conserva la arquitectura y los pesos de la familia Gemma 3 (transformer decoder-only, 1B de parametros en su version original) y mantiene el formato conversacional de la variante `-it`, por lo que puede usarse con plantillas de chat. Su relevancia practica radica en que permite desplegar un modelo conversacional en turco con un consumo de memoria notablemente inferior al original, a costa de perder cobertura de otros idiomas cuyos tokens fueron eliminados del vocabulario.

La ficha se basa en los metadatos del Hub y en la model card del autor; no se han publicado datos detallados de arquitectura, entrenamiento ni benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer decoder-only (familia Gemma 3, variante `gemma3_text`) |
| Parametros totales | 716.770.432 (original: 999.885.952) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 1,4 GB) |
| Idiomas soportados | turco (`tr`) |
| Licencia | Gemma Terms of Use (`gemma`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de `google/gemma-3-1b-it`, un transformer decoder-only de la familia Gemma 3, y no se ha reentrenado desde cero: se trata de una reduccion del vocabulario mediante *trimming*, tecnica documentada en el blog de Hugging Face «Introduction to Trimming». El vocabulario pasa de 262.144 a 16.384 tokens (reduccion del 93,75%), lo que elimina los tokens poco frecuentes en turco y reduce el numero total de parametros en un 28,31%.

La seleccion de tokens se realizo a partir de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. No se dispone de informacion sobre el numero de tokens de entrenamiento original de Gemma 3 1B, la composicion del dataset de preentrenamiento, ni si hubo fases de RLHF o DPO; la model card no detalla innovaciones tecnicas adicionales mas alla del propio proceso de trimming.

## Capacidades

- Generacion de texto conversacional en turco, con soporte de plantilla de chat (`apply_chat_template`).
- Razonamiento basico y respuesta a instrucciones heredados de la variante `-it` de Gemma 3 1B.
- Generacion de codigo y matematicas: capacidad heredada del modelo base, aunque no verificada en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al turco; el autor advierte que el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens no frecuentes en turco.
- Capacidad especial: no se documenta modo thinking, vision ni audio en esta variante.

## Casos de uso

- Atencion al cliente en turco: el modelo puede gestionar conversaciones multi-turno mediante plantillas de chat, con un consumo de memoria reducido que facilita su despliegue en infraestructura modesta.
- Clasificacion y etiquetado de texto turco: al ser un modelo pequeno (716M parametros) y con vocabulario reducido, es adecuado para tareas de procesamiento por lotes de resenas, tickets o documentos en turco.
- Resumen de documentos en turco: la reduccion de vocabulario acelera la tokenizacion de texto turco y disminuye el coste computacional por documento.
- Generacion de respuestas en asistentes conversacionales embebidos: cabe en GPU de consumo y en CPU con cuantizacion, lo que permite integrarlo en aplicaciones de escritorio o edge.
- Prototipado rapido de pipelines de NLP en turco: sirve como modelo base ligero para experimentar con fine-tuning o para validar flujos de inferencia antes de escalar a modelos mayores.
- Traduccion asistida turco-ingles en entornos con recursos limitados: aunque no es su objetivo principal, puede usarse como base para tareas de traduccion con fine-tuning posterior, siempre que se valide su calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 1,4 GB en safetensors; en precision completa (fp32) el modelo requiere aproximadamente 2,9 GB de VRAM, en bf16/fp16 alrededor de 1,5 GB y en cuantizacion de 8 bits o 4 bits por debajo de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia en precision reducida; tarjetas como RTX 3060, RTX 4060 o superiores son suficientes. No requiere A100 ni H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas de VRAM; tambien es viable en CPU.
- Opciones de despliegue: transformers (libreria declarada en el Hub), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; no se documenta soporte explicito de llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-1b-it-tur-16384` | 716.770.432 | no disponible | turco | Gemma Terms of Use | Hugging Face (61 descargas) |
| `google/gemma-3-1b-it` | 999.885.952 | no disponible | multilingue | Gemma Terms of Use | Hugging Face |
| Otras variantes trimmed de Gemma 3 1B | no disponible | no disponible | segun variante | Gemma Terms of Use | Hugging Face |

La comparativa se limita al modelo base original, ya que no se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al derivar de Gemma 3 1B hereda los sesgos del modelo base.
- Riesgo de alucinacion: presente, como en cualquier modelo generativo de 1B parametros; no se han publicado evaluaciones de fidelidad.
- Limitaciones de idioma: el modelo esta optimizado exclusivamente para turco; el autor advierte que puede rendir mal en otros idiomas porque se eliminaron tokens del vocabulario.
- Limitaciones de contexto: la longitud de contexto no se documenta en la informacion disponible.
- Restricciones de licencia: el uso esta sujeto a los Gemma Terms of Use; es necesario revisar las condiciones de uso comercial y de redistribucion de dicha licencia. El modelo no esta afiliado ni respaldado por Google.
- Caveats para produccion: el modelo tiene solo 61 descargas y 0 likes en el Hub, lo que indica una validacion comunitaria muy limitada; se recomienda evaluar su calidad en el caso de uso concreto antes de desplegarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-1b-it-tur-16384
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog «Introduction to Trimming»: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Gemma 3 Technical Report (arXiv:2503.19786): https://arxiv.org/abs/2503.19786
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
