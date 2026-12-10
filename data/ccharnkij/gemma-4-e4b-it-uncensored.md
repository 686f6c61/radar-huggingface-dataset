# ccharnkij/Gemma-4-E4B-it-Uncensored

## Resumen

Gemma-4-E4B-it-Uncensored es un ajuste fino mediante LoRA del modelo multimodal google/gemma-4-E4B-it, publicado por el usuario ccharnkij en Hugging Face. Su proposito es eliminar los filtros de seguridad y los comportamientos de rechazo del modelo base, permitiendo conversaciones abiertas, incluido contenido para adultos. El modelo conserva la naturaleza multimodal del original (texto e imagen) y la capacidad de razonamiento con modo thinking.

El modelo cuenta con aproximadamente 8.000 millones de parametros almacenados en safetensors (7.996.156.490 exactamente), lo que lo situa en la gama de modelos densos de tamano medio, desplegables en hardware de consumo con cuantizacion. El repositorio ocupa 16 GB e incluye pesos en formato safetensors, y el autor publica ademas una version GGUF para llama.cpp, Ollama y text-generation-webui.

Es relevante para investigadores que necesitan estudiar el comportamiento de modelos sin alineacion de seguridad, o para desarrolladores que requieren generacion de contenido sin restricciones tematicas en entornos controlados. La licencia Apache 2.0 facilita su uso, aunque el propio autor restringe la finalidad a investigacion y educacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base gemma-4-E4B-it); ajuste fino LoRA |
| Parametros totales | 7.996.156.490 (~8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF disponible en repositorio separado; safetensors en BF16/FP16 presumiblemente |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; GGUF en repo auxiliar |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un transformer multimodal que procesa texto e imagenes. Sobre esa base se aplico un ajuste fino mediante LoRA (Low-Rank Adaptation), una tecnica de adaptacion de bajo rango que modifica un subconjunto reducido de pesos para alterar el comportamiento del modelo sin reentrenar todos los parametros. El objetivo del ajuste fue eliminar los rechazos y filtros de seguridad del modelo original.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset de ajuste ni si se emplearon tecnicas de RLHF o DPO adicionales. El autor indica que el modelo es "zero-shot uncensored" pero no garantiza al 100% la ausencia de rechazos, especialmente con el modo thinking activado, y recomienda regenerar la respuesta si aparece una negativa. Senala tambien que el modo sin thinking produce mejores resultados para temas sensibles.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Procesamiento de imagenes junto con texto (image-text-to-text), heredado del modelo base.
- Razonamiento con modo thinking (etiquetas think) segun la model card, aunque el autor advierte que el modo sin thinking funciona mejor para contenido sensible.
- Generacion de contenido sin filtros de seguridad, incluido contenido para adultos.
- Capacidad de responder a prompts que el modelo base rechazaria.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explicitamente.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar como se comporta un modelo sin filtros frente a uno alineado, comparando tasas de rechazo y tipos de respuesta en entornos de laboratorio.
- Generacion creativa de ficcion para adultos: el modelo puede producir narrativa sin las restricciones tematicas del base, util para escritores que trabajan generos maduros en un pipeline editorial controlado.
- Analisis de sesgos y contenido: investigadores pueden emplearlo para generar y clasificar contenido sensible a gran escala y estudiar patrones.
- Prototipado de asistentes conversacionales sin restricciones: en entornos internos de pruebas donde se requiere explorar respuestas abiertas sin bloqueos del sistema.
- Descripcion de imagenes en dominios sensibles: gracias a su naturaleza multimodal, puede procesar imagenes que otros modelos rechazarian, util en catalogacion de contenido para adultos o moderacion interna.
- Evaluacion comparativa de cuantizaciones: la disponibilidad de GGUF permite medir la degradacion de calidad y la tasa de rechazo segun el nivel de cuantizacion en llama.cpp u Ollama.
- Experimentacion con LoRA y fine-tuning: sirve como referencia de como un ajuste LoRA de bajo rango altera el comportamiento de seguridad de un modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB en BF16/FP16 para los ~8B parametros; unos 5-6 GB en cuantizacion Q4_K_M (GGUF); unos 8-9 GB en Q8_0.
- GPU recomendadas: A100 o H100 para despliegue en precision completa y alto throughput; RTX 4090 (24 GB) para BF16; RTX 3090/4080 para cuantizaciones altas.
- Cabe en GPU de consumo: si, en tarjetas con 8-12 GB o mas usando cuantizacion GGUF Q4/Q5; en 16 GB o mas se puede usar Q8.
- Opciones de despliegue: llama.cpp, Ollama y text-generation-webui mediante el repo GGUF; vLLM o TGI para safetensors (sujeto a soporte de la arquitectura gemma-4 en esas herramientas).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma-4-E4B-it-Uncensored | ~8B | no disponible | Si (texto+imagen) | Apache 2.0 | Ajuste LoRA sin filtros |
| google/gemma-4-E4B-it (base) | ~8B | no disponible | Si (texto+imagen) | Gemma terms | Modelo original con filtros |
| Gemma-4-E4B-it-Uncensored-GGUF | ~8B | no disponible | Si | Apache 2.0 | Misma variante cuantizada |

Alternativas de la misma categoria (modelos ~8B sin censura) no se detallan en la informacion disponible.

## Limitaciones y advertencias

- Ausencia de filtros de seguridad: puede generar contenido ofensivo, ilegal o danino; el autor lo restringe a investigacion y educacion.
- Rechazos residuales: el autor advierte que no es 100% sin censura y que puede rechazar prompts, especialmente con thinking activado.
- Solo ingles: no se declaran otros idiomas, por lo que el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: inherente a modelos de este tamano; sin datos de evaluacion especificos.
- Sesgos: heredados del modelo base y del dataset de ajuste, no documentados.
- Contexto: longitud no especificada en la informacion disponible.
- Uso comercial: la licencia Apache 2.0 lo permite, pero el disclaimer del autor limita la finalidad a investigacion y educacion, lo que genera ambiguedad juridica.
- Trazabilidad limitada: autor individual, pocas descargas (72) y sin documentacion de entrenamiento detallada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ccharnkij/Gemma-4-E4B-it-Uncensored
- Version GGUF: https://huggingface.co/ccharnkij/Gemma-4-E4B-it-Uncensored-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
