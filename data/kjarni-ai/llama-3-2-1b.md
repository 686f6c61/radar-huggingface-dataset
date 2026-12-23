# kjarni-ai/Llama-3.2-1B

## Resumen

`kjarni-ai/Llama-3.2-1B` es un espejo byte a byte de los pesos originales de `meta-llama/Llama-3.2-1B` (revisión `4e20de362430cd3b72f300e6b0f18e50e7166e08`), el modelo base preentrenado de 1.235.814.400 parámetros publicado por Meta en septiembre de 2024. No incorpora ningún ajuste fino, cambio de tokenizador ni modificación de arquitectura: el único contenido distinto respecto al repositorio original es el README que sustituye a la model card de Meta y un fichero `NOTICE` añadido.

El propósito del repositorio es operativo, no de investigación: sirve para que las pruebas de paridad de Kjarni (comparación capa por capa frente a la implementación de PyTorch) puedan descargar los pesos sin requerir cuenta ni token de Hugging Face. Se trata, por tanto, de un checkpoint de continuación de texto, no de un modelo de chat: no sigue instrucciones y debe usarse la variante `kjarni-ai/Llama-3.2-1B-Instruct` para ese fin.

Su relevancia actual es doble: por un lado, ofrece un punto de acceso sin fricción a un modelo multilingüe de 1,24 B parámetros con ventana de 128 000 tokens y licencia Llama 3.2; por otro, documenta un caso de uso poco habitual en el ecosistema, la verificación numérica de un runtime propio (en este caso, escrito en Rust) frente a la referencia de PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, modelo base preentrenado) |
| Parametros totales | 1.235.814.400 (1,24 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 000 tokens (según model card de Meta) |
| Tipos de cuantizacion | no disponible en la model card; los pesos publicados están en safetensors sin cuantizar |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th (8 idiomas oficiales) |
| Licencia | Llama 3.2 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors (repositorio de 2,5 GB) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 1B: un transformer decoder-only con atención por grupos (GQA), normalización RMSNorm y activaciones SwiGLU, en la configuración de 1,24 B parámetros. No hay innovaciones añadidas por el autor del repositorio: el modelo es exactamente el checkpoint base de Meta, sin destilación, sin poda y sin cuantización aplicada a los ficheros publicados. El repositorio omite la carpeta `original/` con el checkpoint de PyTorch porque los safetensors contienen el mismo modelo.

Según la model card de Meta referenciada, el preentrenamiento se realizó sobre hasta 9 billones (9 T) de tokens, con una ventana de contexto de hasta 128 000 tokens. No se detalla en la información disponible la composición del dataset, la mezcla de idiomas ni si hubo fases de RLHF o DPO; al tratarse de un modelo base preentrenado, lo esperable es que no las haya, pero no se confirma explícitamente. Tampoco se documentan técnicas de decodificación especulativa ni mecanismos de atención lineal.

## Capacidades

- Generación de texto autoregresiva por continuación de secuencia (no es un modelo de instrucciones).
- Razonamiento y conocimiento general heredados del preentrenamiento de Llama 3.2 1B.
- Capacidad multilingüe oficial en inglés, alemán, francés, italiano, portugués, hindi, español y tailandés.
- Contexto largo de hasta 128 000 tokens, útil para tareas de continuación sobre documentos extensos.
- No soporta tool calling ni function calling de forma nativa: es un modelo base sin ajuste de instrucciones.
- No soporta agentes ni razonamiento multi-paso guiado, por la misma razón.
- No dispone de modo de razonamiento explícito (thinking mode), visión, audio ni otras modalidades.
- La decodificación puede controlarse con greedy decoding o muestreo con temperatura, top-k y top-p, además de penalización por repetición (1.1 por defecto en la CLI de Kjarni).

## Casos de uso

- Verificación de paridad de runtimes propios: el caso de uso declarado por el autor. Un desarrollador que implemente inferencia de Llama 3.2 en Rust, C++ o Go puede descargar este repositorio sin token y comparar capa por capa la salida frente a PyTorch, usando decodificación greedy para obtener resultados deterministas y reproducibles.
- Evaluación de infraestructura de descarga y caché: al ser un checkpoint de 2,5 GB sin autenticación, sirve para probar pipelines de descarga, verificación de integridad y almacenamiento en entornos de CI donde no se pueden gestionar credenciales de Hugging Face.
- Generación de texto de dominio general en inglés: continuación de párrafos, titulares, descripciones de producto o resúmenes extractivos cuando no se requiere seguir instrucciones y se acepta el formato de completion.
- Completado de texto en aplicaciones de escritura asistida: con 128 000 tokens de contexto, el modelo puede continuar textos largos manteniendo coherencia local, siempre que la aplicación gestione el prompt como texto plano y no como conversación.
- Prototipado de aplicaciones multilingües: al cubrir ocho idiomas, permite experimentar con continuación de texto en español, francés, alemán, italiano, portugués, hindi y tailandés antes de invertir en un modelo ajustado.
- Base para ajuste fino posterior: al ser un checkpoint base limpio y sin modificar, es un punto de partida adecuado para SFT o LoRA sobre datos propios, evitando los sesgos de formato conversacional de una variante instruct.
- Benchmark de latencia en hardware modesto: con 1,24 B parámetros, permite medir throughput y latencia de runtimes (Kjarni, llama.cpp, vLLM) en GPU de consumo o incluso CPU, como referencia de escalado frente a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de este repositorio remite explícitamente a la model card de `meta-llama/Llama-3.2-1B` para datos de entrenamiento, benchmarks, uso previsto y evaluaciones de seguridad, pero no reproduce ninguna cifra.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 2,5 GB solo para pesos, más overhead de KV cache; con 128 000 tokens de contexto la KV cache crece de forma significativa y puede superar los pesos en configuraciones de contexto máximo.
- VRAM estimada en cuantización de 8 bits: en torno a 1,3-1,5 GB de pesos; en 4 bits, alrededor de 0,7-0,9 GB. Estas cifras son estimaciones por tamaño de parámetros, no datos publicados por el autor.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM para contexto corto en BF16; A100, H100 o L40S para contextos largos y serving concurrente.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, e incluso en GPUs de 4-6 GB con cuantización.
- Opciones de despliegue: el runtime nativo es Kjarni (versión 0.9.5 probada), con CLI y binding en Rust; también es compatible con el ecosistema estándar de Llama 3.2 (llama.cpp, Ollama, vLLM, TGI) al tratarse de pesos safetensors sin modificar, aunque esto último no se documenta en la model card.
- Latencia y throughput estimados: no disponibles; no se publican mediciones en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| kjarni-ai/Llama-3.2-1B | 1,24 B | 128 000 | Llama 3.2 Community License | Hugging Face, sin token | Espejo exacto del base de Meta; 292 descargas, 0 likes |
| meta-llama/Llama-3.2-1B | 1,24 B | 128 000 | Llama 3.2 Community License | Hugging Face, requiere aceptar licencia | Repositorio original de Meta; incluye model card completa |
| kjarni-ai/Llama-3.2-1B-Instruct | 1,24 B | 128 000 | Llama 3.2 Community License | Hugging Face | Variante ajustada para instrucciones y chat del mismo autor |
| Qwen2.5-1.5B | 1,5 B | 32 768 (versión base) | Apache 2.0 | Hugging Face | Alternativa de tamaño comparable con licencia permisiva; datos de rendimiento no disponibles en esta ficha |

La diferencia principal frente al repositorio de Meta no es técnica sino de acceso: este espejo evita el proceso de aceptación de licencia y el token de Hugging Face, a costa de perder la model card original y las evaluaciones de seguridad.

## Limitaciones y advertencias

- No es un modelo de chat: no sigue instrucciones, no mantiene formato conversacional y no debe usarse como asistente sin un ajuste previo o sin cambiar a la variante Instruct.
- Riesgo de alucinación inherente a un modelo base de 1,24 B parámetros: la continuación de texto puede producir afirmaciones falsas con fluidez, especialmente en contextos largos.
- Sesgos conocidos: no se documentan evaluaciones de sesgo en la información disponible; al heredar el preentrenamiento de Llama 3.2, arrastra los sesgos de su corpus, que no se detallan aquí.
- Limitaciones de idioma: los ocho idiomas oficiales son los soportados por Meta; el rendimiento fuera de esa lista no está garantizado.
- Restricciones de licencia: la Llama 3.2 Community License impone obligaciones (incluida la Acceptable Use Policy de Meta) y condiciones específicas para uso comercial a gran escala; es necesario revisar `LICENSE.txt` y `USE_POLICY.md` antes de desplegar en producción.
- El autor del repositorio (Kjarni) no está afiliado ni respaldado por Meta; la licencia se mantiene igual para quien descargue el modelo desde aquí.
- La model card de este repositorio no incluye información sobre datos de entrenamiento, evaluaciones de seguridad ni benchmarks; para eso hay que consultar el repositorio original de Meta.
- El repositorio omite la carpeta `original/` con el checkpoint de PyTorch; quien necesite ese formato deberá descargarlo de `meta-llama/Llama-3.2-1B`.
- El número de descargas (292) y de likes (0) indica un uso muy limitado; no hay evidencia comunitaria de validación en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/Llama-3.2-1B
- Modelo base original: https://huggingface.co/meta-llama/Llama-3.2-1B
- Variante instruct del mismo autor: https://huggingface.co/kjarni-ai/Llama-3.2-1B-Instruct
- Sitio de Kjarni: https://kjarni.ai
- Script de instalación de Kjarni: https://kjarni.ai/install.sh
