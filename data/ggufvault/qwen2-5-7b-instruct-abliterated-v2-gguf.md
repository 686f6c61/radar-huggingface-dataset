# ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-GGUF

## Resumen

Qwen2.5-7B-Instruct-abliterated-v2-GGUF es una cuantización en formato GGUF del modelo huihui-ai/Qwen2.5-7B-Instruct-abliterated-v2, publicada por el usuario ggufvault. Se trata de una variante "abliterated" del Qwen2.5-7B-Instruct original de Alibaba Cloud, en la que se ha aplicado la técnica de abliteration para eliminar la dirección de rechazo en el espacio de activaciones, obteniendo un modelo conversacional sin los filtros de seguridad habituales del modelo instructivo original.

El modelo cuenta con 7.615.616.512 parámetros (7,62B) y una ventana de contexto máxima de 32.768 tokens bajo la arquitectura Qwen2ForCausalLM. La cuantización se ha realizado mediante K-Quants estáticos de llama.cpp en cuatro niveles: Q8_0, Q6_K, Q5_K_M y Q4_K_M. El repositorio ocupa 25,5 GB e incluye pesos listos para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

Su relevancia radica en que ofrece una alternativa desinhibida y de tamaño medio (7B) desplegable en GPU de consumo, con soporte multilingüe en ocho idiomas y plantilla ChatML con function calling, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 7.615.616.512 (7,62B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos de llama.cpp); IQ4_NL, IQ4_XS, IQ3_M en repositorio separado -i1-GGUF |
| Idiomas soportados | zho, eng, fra, spa, por, deu, ita, rus |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponible en transformers) |

Otros datos de la model card: plantilla de chat ChatML (heredada de huihui-ai/Qwen2.5-7B-Instruct-abliterated-v2, 2.508 caracteres, compatible con `--jinja`); tokens de parada `<|im_end|>` y `<|im_start|>`; parámetros de muestreo por defecto `temperature=0.7`, `top_p=0.8`, `top_k=20`, `repetition_penalty=1.05` (según generation_config.json de origen).

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-7B-Instruct, un transformer decoder-only denso de 7,62B parámetros con atención con sesgo QKV y 32K tokens de contexto. La variante "abliterated-v2" de huihui-ai se ha obtenido aplicando abliteration sobre el modelo instructivo original: una modificación de pesos que anula la dirección de rechazo en las activaciones internas, eliminando la tendencia a responder con negativas ante peticiones sensibles.

La cuantización de ggufvault utiliza K-Quants estáticos generados con llama.cpp y un corpus de calibración propietario (`bartowski_v6`, GGUFVault v6 Hybrid) que combina chat multi-turno, function calling, chain-of-thought matemático y fragmentos de código. La composición del dataset de calibración incluye `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Parámetros de calibración: `--chunks 40`, `--chunk 512` (aproximadamente 20.480 tokens). No se detallan en la información disponible datos sobre el preentrenamiento original, número de tokens de entrenamiento, ni si hubo RLHF/DPO en el modelo base de Qwen.

## Capacidades

- Generación de texto conversacional multi-turno en formato ChatML.
- Razonamiento y cadena de pensamiento, apoyado en el dataset de calibración que incluye CoT y GSM8K.
- Generación de código y resolución de problemas de programación.
- Matemáticas y problemas aritméticos.
- Soporte de function calling y tool calling mediante etiquetas XML `<tool_call></tool_call>` y el bloque `<tools>` en el prompt de sistema.
- Capacidades multilingües en 8 idiomas: chino (zho), inglés (eng), francés (fra), español (spa), portugués (por), alemán (deu), italiano (ita) y ruso (rus).
- Comportamiento desinhibido (abliterated): el modelo responde a peticiones que el Instruct original rechazaría; no dispone de filtros de rechazo activos.
- Compatible con motores de inferencia locales: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Atención al cliente automatizada: el modelo puede mantener conversaciones multi-turno con hasta 32K tokens de contexto, gestionando historiales largos e interacciones con varios turnos sin perder coherencia, mediante la plantilla ChatML y los tokens de parada `<|im_end|>`.
- Generación de código en producción: con soporte de tool calling y calibración en `python_code_instructions_18k_alpaca`, puede integrarse en pipelines de asistencia a la programación o de autocompletado, desplegado en llama.cpp o Ollama local.
- Agentes con function calling: el formato `<tools>` y `<tool_call>` permite construir agentes que invocan APIs externas, combinando el modelo con orquestadores que parsean llamadas en XML/JSON.
- Investigación sobre seguridad y alineación: al ser una variante abliterated, es útil para estudiar el efecto de eliminar direcciones de rechazo en la distribución de respuestas y comparar con el modelo Instruct original.
- Procesamiento multilingüe local: al cubrir ocho idiomas (incluido español), puede usarse para generación de contenido, traducción asistida o resúmenes en entornos con requisitos de privacidad donde no se puede usar API en la nube.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo en GPU de gama alta de consumo y equipos con poca VRAM, para prototipado, demos y pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye tablas de MMLU, HumanEval, GSM8K ni otros benchmarks para esta cuantización. Tampoco se comparan métricas frente al modelo base Instruct original o frente a la variante abliterated sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización, 7,62B parámetros):
  - Q8_0: aproximadamente 8-9 GB
  - Q6_K: aproximadamente 6,5-7,5 GB
  - Q5_K_M: aproximadamente 5,5-6,5 GB
  - Q4_K_M: aproximadamente 4,5-5,5 GB
- GPU recomendadas: encaja cómodamente en RTX 4090 (24 GB), RTX 4080, RTX 4070 Ti y similares; en A100 o H100 sobra ampliamente y se podrían ejecutar varias instancias en paralelo.
- Cabe en GPU de consumo: sí, en las cuantizaciones Q4_K_M y Q5_K_M incluso en tarjetas de 8 GB como RTX 3060 Ti, RTX 3070 o RTX 4060; Q8_0 requiere 12 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; también es posible la conversión o uso directo en transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-GGUF | 7,62B | 32.768 | Apache 2.0 | Hugging Face (GGUF, K-Quants) | Variante abliterated, multilingüe (8 idiomas) |
| huihui-ai/Qwen2.5-7B-Instruct-abliterated-v2 | 7,62B | 32.768 | Apache 2.0 | Hugging Face (pesos completos) | Modelo base sin cuantizar del que deriva este |
| Qwen/Qwen2.5-7B-Instruct | 7,62B | 32.768 | Apache 2.0 | Hugging Face, ModelScope | Instruct original con filtros de seguridad |
| ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-i1-GGUF | 7,62B | 32.768 | Apache 2.0 | Hugging Face | Variante con iQuants ponderados (IQ4_NL, IQ4_XS, IQ3_M) |

Nota: no se dispone de datos comparativos de rendimiento entre estas variantes en la información proporcionada, por lo que la comparativa se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Al ser una variante abliterated, el modelo no incorpora filtros de rechazo; puede generar contenido sensible, inapropiado o potencialmente dañino según el prompt, lo que exige controles externos en producción.
- Riesgo de alucinación inherente a un modelo de 7B parámetros; no se han publicado benchmarks que permitan cuantificarlo.
- La cuantización Q4_K_M y Q5_K_M introduce pérdida de precisión respecto a los pesos originales, lo que puede degradar levemente la calidad en tareas complejas de razonamiento o código.
- La licencia Apache 2.0 permite uso comercial, pero el modelo derivado de Qwen2.5-7B-Instruct está sujeto a las condiciones de esa licencia base; conviene verificar los términos del modelo original de Alibaba Cloud.
- Id está soportado el español (spa), aunque no se han publicado métricas específicas por idioma; el rendimiento en idiomas distintos del inglés y el chino podría ser inferior.
- El modelo base está entrenado para 32.768 tokens de contexto; superar ese límite no está soportado sin técnicas adicionales de extensión.
- No se han documentado sesgos específicos ni evaluaciones de seguridad del proceso de abliteration en la información disponible.
- La librería declarada es transformers, pero el formato proporcionado son archivos GGUF estáticos de llama.cpp; su uso en transformers requerirá la librería del runtime correspondiente.

## Enlaces

- Hugging Face (cuantización GGUF): https://huggingface.co/ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-GGUF
- Modelo base (abliterated v2): https://huggingface.co/huihui-ai/Qwen2.5-7B-Instruct-abliterated-v2
- Modelo Instruct original: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio de iQuants separado: https://huggingface.co/ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-i1-GGUF
- Perfil del autor ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
