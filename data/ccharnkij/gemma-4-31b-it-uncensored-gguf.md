# ccharnkij/gemma-4-31B-it-Uncensored-GGUF

## Resumen

gemma-4-31B-it-Uncensored-GGUF es una distribucion en formato GGUF del ajuste fino gemma-4-31B-it-Uncensored, publicado por el usuario ccharnkij sobre el modelo base google/gemma-4-31B-it. El autor ha eliminado total o parcialmente los mecanismos de rechazo del modelo original (el denominado "uncensoring") y ofrece los pesos cuantizados en GGUF para su uso con herramientas de inferencia local tipo llama.cpp. El repositorio incluye tambien un fichero mmproj que habilita la comprension de imagenes, por lo que el pipeline declarado es image-text-to-text y el modelo se presenta como multimodal.

El modelo conserva la arquitectura y el tamano del original: 30.697.345.596 parametros (aproximadamente 31B), con capacidades declaradas de generacion de texto, razonamiento y vision. La licencia declarada es Apache 2.0 y el unico idioma listado es el ingles. El interes practico esta en disponer de una variante "sin censura" de un modelo de 31B en cuantizaciones GGUF, lo que permite ejecutarlo en hardware de consumo o en servidores modestos sin depender de infraestructura de precision completa.

La relevancia es doble: por un lado, para investigadores que necesitan estudiar el comportamiento de modelos sin capas de rechazo; por otro, como ejemplo de los riesgos de redistribuir pesos derivados de un modelo base con condiciones de uso propias. El autor advierte explicitamente de que el modelo es "zero-shot uncensored pero no garantizado al 100%", especialmente con el modo de razonamiento activado, y lo limita a fines de investigacion y educativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision), derivada de google/gemma-4-31B-it; detalles de atencion no disponibles |
| Parametros totales | 30.697.345.596 (aproximadamente 31B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones multiples; niveles concretos no detallados en la model card) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con fichero mmproj separado para vision); existe version safetensors en el repo del ajuste base |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del modelo base google/gemma-4-31B-it, del que hereda la arquitectura. La model card no detalla la arquitectura interna (tipo de atencion, uso de MoE, atencion lineal u otras innovaciones), por lo que no es posible confirmar si incorpora mecanismos como decodificacion especulativa o ventanas de contexto extendidas. El pipeline declarado, image-text-to-text, y la presencia de un fichero mmproj confirman que el modelo conserva el codificador visual del original y que la entrada multimodal se procesa mediante un proyector separado que debe cargarse junto con los pesos principales.

Respecto al entrenamiento, la informacion disponible es minima: no se especifica el numero de tokens, la composicion del dataset de ajuste ni si se emplearon tecnicas de RLHF o DPO para el "uncensoring". El autor describe el resultado como "zero-shot uncensored", es decir, que el ajuste elimina los rechazos sin necesidad de prompting especial, aunque admite que el efecto no es absoluto. No hay datos publicados sobre el proceso de cuantizacion (herramienta empleada, niveles ofrecidos, calibracion).

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento con modo "thinking" opcional (etiquetas think), aunque el autor indica que el modo sin razonamiento produce mejores resultados en el contexto del uncensoring.
- Comprension de imagenes cuando se carga el fichero mmproj junto con el GGUF principal.
- Respuestas sin rechazo en la mayoria de casos ("zero-shot uncensored"), con garantia no absoluta.
- Capacidades de codigo y matematicas heredadas del modelo base (no verificadas de forma independiente en la informacion disponible).
- Compatibilidad declarada con endpoints (tag endpoints_compatible) para despliegue como API conversacional.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas especificamente.
- Multilingue: limitado al ingles segun los metadatos.

## Casos de uso

- Investigacion sobre alineamiento y rechazo: el modelo permite estudiar como varian las respuestas de un mismo modelo base cuando se eliminan las capas de rechazo, comparando pares de prompts con la version original de google/gemma-4-31B-it.
- Analisis de contenido sensible en entornos controlados: investigadores en seguridad pueden generar respuestas que el modelo original bloquearia para analizar sesgos, toxicidad o patrones de evasion, siempre dentro de un marco etico y legal.
- Despliegue local de un modelo de 31B multimodal: gracias al formato GGUF, puede ejecutarse en estaciones de trabajo con GPU de consumo o incluso en CPU con cuantizaciones agresivas, sin depender de servicios en la nube.
- Prototipado de asistentes conversacionales en ingles: la ventana de contexto y el pipeline conversacional permiten construir demos multi-turno con soporte de imagenes mediante el fichero mmproj.
- Evaluacion comparativa de cuantizaciones: el repositorio permite medir la perdida de calidad entre distintos niveles GGUF frente a la version safetensors, un caso tipico de benchmarking de tecnicas de compresion.
- Educacion y divulgacion: uso en talleres sobre riesgos de modelos sin censura, mostrando de forma practica como un ajuste fino puede alterar el comportamiento de seguridad de un modelo.
- Generacion de datos sinteticos para pruebas: el modelo puede producir respuestas que sirvan como casos limite en pipelines de moderacion de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas multimodales, y tampoco se aportan comparaciones con el modelo base original.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa para 31B en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 18-20 GB y las de 8 bits en torno a 33-35 GB, aunque el autor no publica cifras.
- GPU recomendadas: no especificadas. Para cuantizaciones de 4 bits, una RTX 4090 (24 GB) o una A6000 (48 GB) serian opciones plausibles; para 8 bits, A100 40/80 GB o H100.
- Cabe en GPU de consumo: probablemente en RTX 3090/4090 con cuantizaciones de 4 bits o inferiores, sujeto a verificacion; no confirmado por el autor.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) por el formato GGUF; el tag endpoints_compatible sugiere compatibilidad con servidores de inferencia tipo TGI o vLLM, aunque no se detalla.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ccharnkij/gemma-4-31B-it-Uncensored-GGUF | 30,7B | no disponible | Si (mmproj) | apache-2.0 (declarada) | GGUF en HF |
| google/gemma-4-31B-it (base) | 30,7B | no disponible | Si | condiciones de uso de Gemma (no Apache 2.0) | safetensors en HF |
| ccharnkij/gemma-4-31B-it-Uncensored | 30,7B | no disponible | Si | apache-2.0 (declarada) | safetensors en HF |

La comparacion con otros modelos "uncensored" de tamano similar no esta disponible en la informacion proporcionada. Nota importante: el modelo base de Google se distribuye bajo las condiciones de uso de Gemma, no bajo Apache 2.0; la licencia Apache 2.0 que declara el autor del ajuste puede entrar en conflicto con esas condiciones, lo que conviene verificar antes de un uso comercial.

## Limitaciones y advertencias

- El "uncensoring" no es absoluto: el autor advierte de que el modelo puede seguir rechazando peticiones, especialmente con el modo de razonamiento activado, y recomienda regenerar la respuesta en ese caso.
- Riesgo elevado de contenido toxico, sesgado o danino: al eliminar los rechazos, el modelo puede producir respuestas inapropiadas sin las salvaguardas del original.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; al ser un ajuste fino no verificado, la tasa de alucinacion puede diferir de la del modelo base.
- Idioma: solo se declara ingles, por lo que el rendimiento en castellano no esta garantizado.
- Contexto: la longitud de contexto no se especifica en la model card, lo que impide planificar su uso en tareas de contexto largo.
- Licencia: la declaracion Apache 2.0 del autor puede no ser compatible con las condiciones de uso del modelo base de Google; es necesario revisar los terminos de Gemma antes de cualquier uso comercial.
- Uso previsto: el autor lo limita explicitamente a investigacion y educacion.
- Sin benchmarks ni evaluaciones de seguridad publicadas: no hay evidencia objetiva de calidad ni de comportamiento en produccion.
- Repositorio de 161 GB y solo 1 like: ecosistema de validacion muy limitado, con escasa comunidad que haya verificado el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ccharnkij/gemma-4-31B-it-Uncensored-GGUF
- Version safetensors del ajuste: https://huggingface.co/ccharnkij/gemma-4-31B-it-Uncensored
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Apoyo al autor: https://buymeacoffee.com/ccharnkij
