# 122333e/50Mmodel

## Resumen

El modelo 122333e/50Mmodel es un modelo de lenguaje de tipo transformer decoder-only con 51.475.968 parametros (aproximadamente 51,5 millones) desarrollado por el usuario 122333e y publicado en Hugging Face. Se trata de un modelo de generacion de texto de escala muy reducida, entrenado desde cero con menos de 2000 millones de tokens (menos de 2B), lo que lo situa en la categoria de modelos "tiny" o "small" orientados a experimentacion, prototipado rapido y despliegue en entornos con recursos muy limitados.

El modelo se distribuye principalmente en formato GGUF, lo que facilita su ejecucion mediante llama.cpp u Ollama, y tambien incluye artefactos en ONNX. Su relevancia actual radica en que demuestra que es posible obtener un modelo conversacional funcional con un presupuesto de computo minimo, aunque con un rendimiento claramente inferior al de modelos de tamano similar mas cuidadosamente entrenados, como el Supra-50M-Base de SupraLabs, que el propio autor cita como referencia superior en todos los benchmarks reportados.

La model card es escueta y el autor no documenta la arquitectura exacta, la licencia ni los idiomas soportados. Los datos disponibles se limitan a los parametros totales, el volumen de entrenamiento, la mezcla de datasets y una serie de resultados de benchmarks que el propio autor presenta de forma comparativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (detalles no disponibles) |
| Parametros totales | 51.475.968 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato GGUF implica cuantizaciones tipo Q4, Q8, etc., pero no se documentan) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF, ONNX (tambien fp16 segun el autor) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de aproximadamente 51,5 millones de parametros. El autor indica que fue entrenado con menos de 2000 millones de tokens ("<2b tokens"), lo que supone una relacion tokens/parametros de aproximadamente 40:1, por debajo de las recomendaciones habituales de escalado (Chinchilla sugiere ~20:1, pero los modelos modernos suelen entrenarse con ratios muy superiores para mejorar la calidad). No se documenta el numero de capas, dimension oculta, numero de cabezas de atencion ni la funcion de activacion.

La mezcla de entrenamiento combina datos web educativos (HuggingFaceFW/fineweb-edu), enciclopedicos (wikimedia/wikipedia), sinteticos (HuggingFaceTB/cosmopedia), matematicos (HuggingFaceTB/finemath, meta-math/MetaMathQA, openai/gsm8k), cientificos (allenai/sciq), de conocimiento (natural-questions, trivia_qa) y una amplia seleccion de datasets de instrucciones y conversacion: smoltalk, ultrachat_200k, everyday-conversations-llama3.1-2k, no_robots, OpenHermes-2.5, SlimOrca, FineTome-100k, databricks-dolly-15k, alpaca-cleaned, Open-Platypus, tulu-3-sft-mixture, WizardLM_evol_instruct_V2_196k, ultrafeedback_binarized, Magpie-Pro-300K-Filtered, Capybara y OpenOrca. Esta composicion sugiere un entrenamiento en dos fases: preentrenamiento sobre datos web/educativos y posterior ajuste supervisado (SFT) sobre una mezcla amplia de instrucciones, posiblemente con una etapa de preferencias (ultrafeedback_binarized sugiere DPO o RLHF, aunque no se confirma). No se documenta ninguna innovacion tecnica destacable.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el ejemplo de chat incluido en la model card.
- Razonamiento basico y respuesta a preguntas de conocimiento general, entrenado sobre trivia_qa, natural-questions y wikipedia.
- Resolucion de problemas matematicos elementales, con datos de gsm8k y MetaMathQA en el entrenamiento.
- Razonamiento cientifico y de sentido comun, con datos de sciq y piqa.
- Capacidad de seguir instrucciones, gracias a la mezcla de datasets SFT (OpenHermes, SlimOrca, Tulu-3, etc.).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: no disponible (no documentado).
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Prototipado rapido de pipelines de generacion de texto: por su tamano de 51,5M de parametros y su formato GGUF, permite validar arquitecturas de aplicacion (APIs, cadenas de prompts, integracion con Ollama) sin incurrir en costes de GPU.
- Educacion y docencia sobre LLMs: sirve como ejemplo didactico para explicar el ciclo completo de entrenamiento (preentrenamiento, SFT, evaluacion con BLiMP, PIQA, HellaSwag) en un modelo que cabe en cualquier portatil.
- Despliegue en dispositivos de borde (edge): al ocupar 0,6 GB en el repositorio, puede ejecutarse en CPUs modestas, Raspberry Pi o telefonos mediante llama.cpp u ONNX Runtime para tareas de autocompletado o clasificacion ligera.
- Generacion de texto offline en entornos air-gapped: su reducido tamano permite distribuirlo embebido en aplicaciones de escritorio o moviles sin conexion.
- Filtrado y clasificacion de texto a gran escala: con un throughput muy alto en CPU, puede emplearse para tareas de etiquetado simple o generacion de plantillas a bajo coste.
- Base para fine-tuning experimental: al ser un modelo pequeno con licencia no especificada, es adecuado como punto de partida para investigar tecnicas de ajuste (LoRA, QLoRA) y comparar con variantes como Supra-50M-Base.
- Evaluacion comparativa de benchmarks: util como baseline de referencia en estudios sobre escalado de modelos pequenos, dado que el autor publica resultados de BLiMP, SciQ, ARC-easy, PIQA y HellaSwag.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (fp16, segun el propio autor):

| Benchmark | 122333e/50Mmodel | Supra-50M-Base |
|---|---|---|
| BLiMP | 73,2 % | 76,3 % |
| SciQ | 66,7 % | 77,2 % |
| ARC easy | 42,4 % | 52,0 % |
| PIQA | 60,8 % | 62,0 % |
| HellaSwag | 27,5 % | 32,0 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar en la informacion disponible. El propio autor reconoce que Supra-50M-Base supera a este modelo en todas las metricas reportadas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 (~103 MB solo pesos, mas overhead de contexto y runtime); en cuantizacion Q4, aproximadamente 30-40 MB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1050, RTX 2060, RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en GPUs integradas y en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU pura.
- Opciones de despliegue: llama.cpp, Ollama (el autor publica una version en ollama.com/122333e/50mmodel), ONNX Runtime, y potencialmente vLLM o TGI aunque no se documenta compatibilidad explicita.
- Latencia y throughput estimados: no disponible; por el tamano del modelo, se espera un throughput muy alto (cientos o miles de tokens por segundo en CPU moderna), aunque no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BLiMP | SciQ | ARC easy | PIQA | HellaSwag | Licencia |
|---|---|---|---|---|---|---|---|---|
| 122333e/50Mmodel | 51,5M | no disponible | 73,2 % | 66,7 % | 42,4 % | 60,8 % | 27,5 % | no disponible |
| Supra-50M-Base | ~50M | no disponible | 76,3 % | 77,2 % | 52,0 % | 62,0 % | 32,0 % | no disponible |
| Otros modelos ~50M | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa documentada es con Supra-50M-Base, que supera al modelo en todas las metricas. No se dispone de datos de otras alternativas de la misma categoria (por ejemplo, variantes pequenas de Pythia, GPT-2 small o TinyLlama) en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento inferior a alternativas del mismo tamano (Supra-50M-Base) en todos los benchmarks reportados.
- Entrenado con menos de 2000 millones de tokens, lo que limita su conocimiento factual y su capacidad de razonamiento profundo.
- Riesgo elevado de alucinacion en preguntas factuales, especialmente fuera de los dominios cubiertos por los datasets de entrenamiento.
- Longitud de contexto no documentada; se desconoce si soporta conversaciones largas.
- Idiomas soportados no documentados; probablemente centrado en ingles por la composicion del dataset, pero no confirmado.
- Licencia no disponible: no se puede garantizar el uso comercial sin consultar al autor.
- La model card incluye la etiqueta "not-for-all-adversaries", lo que sugiere que el modelo puede generar contenido inapropiado en determinados contextos; se recomienda moderacion en produccion.
- No se documentan tecnicas de alineacion (RLHF/DPO) mas alla de la inclusion de ultrafeedback_binarized en el dataset; el nivel de seguridad es incierto.
- El autor califica el ejemplo de chat como "cherry picked", por lo que no es representativo del rendimiento medio.
- No hay informacion sobre sesgos, evaluaciones de toxicidad ni auditorias de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/122333e/50Mmodel
- Version en Ollama: https://ollama.com/122333e/50mmodel
- Modelo de referencia Supra-50M-Base: https://huggingface.co/SupraLabs/Supra-50M-Base
- Imagen de ejemplo de chat: https://cdn-uploads.huggingface.co/production/uploads/683a1bafcd9194b03aacf83d/6HOTs6539npA_gXhDRKUz.png
