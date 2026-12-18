# frazer-nyambe/zambia-wikipedia-lead-llama3.2-3b-lora-crawl26-GGUF

## Resumen

`zambia-wikipedia-lead-llama3.2-3b-lora-crawl26-GGUF` es un ajuste fino (LoRA) del modelo Llama-3.2-3B-Instruct de Meta, publicado por el usuario `frazer-nyambe` y empaquetado en formato GGUF para su uso con llama.cpp y Ollama. El nombre sugiere que el ajuste se ha orientado a la generacion de introducciones (leads) de articulos de Wikipedia sobre Zambia, a partir de un corpus denominado crawl26. El modelo fue entrenado y convertido a GGUF mediante Unsloth.

El repositorio contiene un unico archivo cuantizado `Llama-3.2-3B-Instruct.Q4_K_M.gguf` y un Modelfile de Ollama, con un tamano total de 2,0 GB. Los metadatos del Hub indican 3.212.749.888 parametros de pesos completos, coherentes con la arquitectura de Llama-3.2-3B. No se han publicado datos sobre licencia, idiomas soportados, pipeline ni resultados de evaluacion, y el repositorio registra 0 descargas y 0 likes en el momento de la consulta.

Su relevancia es limitada y de nicho: se trata de una adaptacion experimental y muy especializada de un modelo pequeno, util como ejemplo de flujo de trabajo LoRA + Unsloth + GGUF, pero sin informacion publicada que permita evaluar su calidad o su idoneidad para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, segun el nombre del modelo) |
| Parametros totales | 3.212.749.888 (3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo GGUF publicado) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (llama.cpp); el ajuste se realizo con LoRA sobre Llama-3.2-3B-Instruct |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only denso de 3B parametros. Sobre esa base se aplico un ajuste fino con LoRA, segun indica el sufijo `lora` del identificador, y el resultado se convirtio a GGUF mediante Unsloth. La model card menciona que el entrenamiento fue "2x faster with Unsloth", pero no detalla el numero de tokens de entrenamiento, la composicion del dataset, la duracion del ajuste ni si se emplearon tecnicas de alineacion adicionales como RLHF o DPO.

El unico detalle tecnico adicional documentado es que el comportamiento del token BOS se ajusto para garantizar la compatibilidad con GGUF. No se describe ninguna innovacion arquitectonica propia; el modelo hereda la arquitectura y el tokenizador de Llama 3.2.

## Capacidades

- Generacion de texto conversacional, heredada de Llama-3.2-3B-Instruct.
- Ajuste orientado, por el nombre del repositorio, a la redaccion de introducciones de articulos de Wikipedia sobre Zambia.
- Uso mediante llama.cpp (`llama-cli`) y Ollama (incluye Modelfile).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con el modo `--jinja` de llama.cpp para plantillas de chat.
- Capacidades de tool calling, agentes, vision, audio o modo de razonamiento extendido: no disponibles o no documentadas en la informacion proporcionada.

## Casos de uso

- Generacion de borradores de introducciones para articulos de Wikipedia sobre Zambia: el modelo puede producir textos iniciales a partir de un titulo o unos pocos datos, aprovechando el ajuste especifico sobre el corpus crawl26.
- Prototipado de asistentes conversacionales en local: al estar en GGUF Q4_K_M, puede ejecutarse en equipos modestos con llama.cpp u Ollama para pruebas de chat sin conexion.
- Ejemplo didactico de flujo LoRA + Unsloth + GGUF: sirve como referencia reproducible para desarrolladores que quieran ajustar un modelo de 3B y exportarlo a llama.cpp.
- Experimentos de evaluacion de ajustes de dominio: util como punto de partida para comparar el efecto de un LoRA especializado frente al Llama-3.2-3B-Instruct original en tareas de redaccion enciclopedica.
- Generacion de contenido de bajo coste en entornos con recursos limitados: el tamano de 2,0 GB permite desplegarlo en portatiles o CPUs sin GPU dedicada.
- Integracion en pipelines de procesamiento de texto offline: mediante `llama-cli` o la API compatible de Ollama para tareas por lotes de redaccion o resumen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,5-3 GB para el archivo Q4_K_M de 2,0 GB, incluyendo overhead de contexto y runtime.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060); tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con al menos 4 GB de VRAM.
- Opciones de despliegue: llama.cpp (`llama-cli -hf ... --jinja`), Ollama (Modelfile incluido) y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| zambia-wikipedia-lead-llama3.2-3b-lora-crawl26-GGUF | 3B | No disponible | No disponible | GGUF Q4_K_M | Ajuste LoRA de nicho, sin benchmarks publicados |
| Llama-3.2-3B-Instruct (Meta) | 3B | 128K (segun documentacion de Meta) | Llama 3.2 Community License | Safetensors, GGUF | Modelo base; ampliamente evaluado y soportado |
| Qwen2.5-3B-Instruct | 3B | 32K (segun documentacion de Qwen) | Apache 2.0 (segun documentacion de Qwen) | Safetensors, GGUF | Alternativa generalista con licencia permisiva |

La comparativa con el modelo base y con Qwen2.5-3B-Instruct se basa en informacion publica general de esos modelos; no hay datos de rendimiento del modelo ajustado que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- No se ha publicado informacion sobre licencia; antes de cualquier uso comercial debe verificarse la licencia del modelo base Llama-3.2-3B-Instruct y los terminos del ajuste.
- No hay benchmarks ni evaluaciones publicadas, por lo que se desconoce la calidad real del ajuste y su posible degradacion respecto al modelo base.
- El ajuste esta muy especializado (introducciones de Wikipedia sobre Zambia), lo que puede reducir el rendimiento en tareas generales.
- Riesgo de alucinacion inherente a un modelo de 3B, especialmente en contenido factual enciclopedico.
- Solo se publica una cuantizacion (Q4_K_M), lo que limita el control sobre el equilibrio precision/rendimiento.
- El repositorio tiene 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad.
- No se documentan sesgos conocidos ni limitaciones de idioma, aunque el modelo base esta orientado principalmente al ingles.
- El ajuste del comportamiento del token BOS para GGUF puede introducir diferencias respecto al modelo original en algunas plantillas de chat.

## Enlaces

- [Hugging Face: frazer-nyambe/zambia-wikipedia-lead-llama3.2-3b-lora-crawl26-GGUF](https://huggingface.co/frazer-nyambe/zambia-wikipedia-lead-llama3.2-3b-lora-crawl26-GGUF)
- [Unsloth (repositorio oficial)](https://github.com/unslothai/unsloth)
