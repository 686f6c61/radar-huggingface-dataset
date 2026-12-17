# mradermacher/hinglish-translator-0.6b-GGUF

## Resumen
hinglish-translator-0.6b-GGUF es la version cuantizada en formato GGUF del modelo altslate/hinglish-translator-0.6b, un modelo de traduccion especializado en hinglish (mezcla de hindi e ingles con texto en alfabeto latino) desarrollado por altslate y cuantizado por mradermacher. El modelo resuelve un problema especifico: la traduccion automatica de texto code-mixed romanizado, un fenomeno muy extendido en redes sociales y comunicaciones informales en India que los modelos de traduccion convencionales manejan mal.

Con 596.049.920 parametros (aproximadamente 0,6 mil millones), esta construido sobre una base de la familia Qwen3 segun las etiquetas del repositorio, y se distribuye bajo licencia Apache 2.0. Su relevancia radica en que ofrece una solucion ligera y desplegable en hardware modesto para un nicho linguistico que suele quedar fuera de los modelos multilingues generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3 segun etiquetas del repositorio) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, hi (con soporte de hinglish romanizado) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones del modelo base en safetensors) |

## Arquitectura y entrenamiento
El modelo parte de una arquitectura transformer de la familia Qwen3, con aproximadamente 596 millones de parametros. La model card no detalla el numero exacto de capas, dimensiones de atencion ni el regimen de entrenamiento, por lo que estos datos se consideran no disponibles.

Los conjuntos de datos declarados en la model card son LingoIITGN/PHINC, LingoIITGN/COMI-LINGUA y allenai/nllb. PHINC y COMI-LINGUA son corpus orientados a texto code-mixed y romanizado hindi-ingles, lo que indica que el entrenamiento se centro en la tarea de traduccion entre hinglish y otros idiomas. No se especifica el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades
- Traduccion de texto hinglish (romanizado) a ingles y hindi, y viceversa.
- Manejo de texto code-mixed, donde se alternan palabras en hindi romanizado e ingles dentro de la misma frase.
- Procesamiento de texto en alfabeto latino para hindi romanizado, un caso que los traductores habituales suelen fallar.
- Capacidad conversacional segun las etiquetas del repositorio.
- No dispone de vision, audio, tool calling ni modo de razonamiento extendido, al ser un modelo especializado en traduccion.

## Casos de uso
- Traduccion de publicaciones y comentarios en redes sociales: el modelo puede procesar texto informal en hinglish que aparece en plataformas como X, Instagram o WhatsApp, donde el code-mixing es habitual, y devolver una traduccion coherente al ingles o al hindi estandar.
- Moderacion de contenido en plataformas indias: permite normalizar mensajes en hinglish antes de pasarlos a un clasificador de toxicidad o spam, mejorando la cobertura en un segmento linguistico que los filtros convencionales no detectan.
- Atencion al cliente en chat: los usuarios indios suelen escribir en hinglish; este modelo puede traducir sus mensajes al ingles para que un sistema de tickets o un agente lo procese, y traducir la respuesta de vuelta.
- Analisis de sentimiento y mineria de opiniones: traduciendo primero el texto hinglish a un idioma estandar, se pueden reutilizar modelos de analisis de sentimiento entrenados en ingles o hindi.
- Traduccion de subtitulos y contenido audiovisual informal: util para videos de YouTube o reels donde los creadores hablan en hinglish y se necesita una transcripcion traducida al ingles o hindi formal.
- Normalizacion de datos para entrenamiento: convertir corpus en hinglish a hindi o ingles estandar para ampliar datasets de otros modelos o para tareas de anotacion.
- Despliegue en dispositivos con recursos limitados: con cuantizaciones de 0,4 a 0,7 GB, puede ejecutarse en portatiles, moviles de gama alta o entornos edge para tareas de traduccion offline.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: entre 0,4 GB (Q2_K) y 0,7 GB (Q8_0) para los pesos, mas el overhead de contexto y runtime; con f16 se situa en torno a 1,3 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria compartida. En entornos de servidor, A100 o H100 son innecesarias pero funcionales.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 2 GB de VRAM disponibles, y tambien en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF; el modelo base en safetensors puede servirse con transformers, vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano (0,6B) se espera una latencia muy baja en GPU consumer y aceptable en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hinglish-translator-0.6b | 596 M | no disponible | Traduccion hinglish/hindi/ingles | Apache 2.0 | GGUF y safetensors en HF |
| IndicTrans2 (distribuciones pequenas) | variable (200M-1B) | no disponible | Traduccion indico-ingles | MIT/Apache segun variante | HF y repos oficiales |
| NLLB-200-distilled-600M | 600 M | 1024 tokens | Traduccion multilingue general | CC-BY-NC 4.0 | HF |
| Qwen3-0.6B base | 0,6 B | no disponible | LLM generalista | Apache 2.0 | HF |

La principal diferencia frente a NLLB o IndicTrans2 es la especializacion en texto code-mixed romanizado, que los modelos multilingues generalistas suelen traducir de forma deficiente. Frente a Qwen3-0.6B base, este modelo esta afinado para la tarea de traduccion hinglish, aunque hereda la arquitectura y licencia permisiva.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan en la model card; al entrenarse con corpus de India, puede reflejar sesgos culturales y linguisticos de esas fuentes.
- Riesgo de alucinacion: presente como en cualquier modelo generativo de 0,6B; en tareas de traduccion puede inventar terminos o alterar el significado en frases ambiguas.
- Limitaciones de contexto o idioma: solo declara soporte para en e hi; no se especifica la longitud de contexto, lo que limita el procesamiento de documentos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los datasets de entrenamiento (PHINC, COMI-LINGUA, NLLB) por si imponen condiciones adicionales.
- Caveats para produccion: las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad de traduccion; se recomienda Q4_K_M o superior para uso real. No hay benchmarks publicados que permitan estimar la calidad frente a alternativas, por lo que se aconseja evaluar con un conjunto propio antes de desplegar.

## Enlaces
- Repositorio GGUF: https://huggingface.co/mradermacher/hinglish-translator-0.6b-GGUF
- Modelo base: https://huggingface.co/altslate/hinglish-translator-0.6b
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#hinglish-translator-0.6b-GGUF
- Dataset PHINC: https://huggingface.co/datasets/LingoIITGN/PHINC
- Dataset COMI-LINGUA: https://huggingface.co/datasets/LingoIITGN/COMI-LINGUA
- Dataset NLLB: https://huggingface.co/datasets/allenai/nllb
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
