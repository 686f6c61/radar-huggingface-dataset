# FactorialGenrativeModals/zeta-24b

## Resumen

Zeta 24B es una redistribución renombrada de Mistral Small 3.2 24B Instruct 2506, publicada por el usuario FactorialGenrativeModals en Hugging Face. No se trata de un modelo original ni de un fine-tune: los pesos son exactamente los de Mistral Small 3.2 24B Instruct 2506, convertidos a formato GGUF mediante la conversión de unsloth y empaquetados con un system prompt propio que instruye al modelo a identificarse como "Zeta 24B". El repositorio incluye los pesos Q4_K_M, el proyector visual en F16 y un Modelfile para Ollama.

El modelo base es un transformer denso de 23.572.403.200 parámetros (aproximadamente 24B) con capacidad multimodal de imagen y texto, ventana de contexto de hasta 128K tokens en el modelo original y licencia Apache 2.0. Esta redistribución fija por defecto un contexto de 16.384 tokens y una configuración de muestreo concreta (temperatura 0.3, top-p 0.9), orientada a equilibrar velocidad y calidad en inferencia local.

Su relevancia práctica es limitada como "modelo nuevo": el valor real está en el empaquetado listo para usar con Ollama y llama.cpp, incluyendo el proyector visual necesario para entrada de imágenes. Cualquier evaluación de capacidades debe remitirse al modelo upstream, ya que el renombrado y el cambio de prompt afectan a la identidad y el estilo, no al rendimiento técnico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto e imagen), basado en Mistral Small 3.2 24B Instruct 2506 |
| Parametros totales | 23.572.403.200 (aprox. 24B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 128K en el modelo upstream; 16.384 tokens en la configuración por defecto de esta distribución |
| Tipos de cuantizacion | Q4_K_M (GGUF) para los pesos; proyector visual en F16 |
| Idiomas soportados | No disponible (la model card no detalla idiomas; los tags mencionan "greek" de forma no aclarada) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (zeta-24b-Q4_K_M.gguf y zeta-24b-mmproj-F16.gguf) |

## Arquitectura y entrenamiento

La arquitectura corresponde íntegramente a Mistral Small 3.2 24B Instruct 2506: un transformer denso de aproximadamente 24B parámetros con capacidades multimodales de texto e imagen, entrenado por Mistral AI. Esta distribución no añade entrenamiento, fine-tuning ni RLHF adicional; se limita a la conversión a GGUF (realizada por unsloth) y a la inclusión de un system prompt personalizado y unos valores de muestreo por defecto. El proyector visual se distribuye en F16 para permitir la entrada de imágenes en runtimes compatibles.

No se dispone de información sobre la composición del dataset de entrenamiento, el número de tokens utilizados ni las técnicas de alineación (RLHF/DPO) aplicadas en el modelo original dentro de la información proporcionada. Tampoco se documentan innovaciones técnicas específicas de esta redistribución más allá del empaquetado para Ollama y llama.cpp. La model card indica explícitamente que no hay modo de razonamiento extendido ("extended-thinking"): las respuestas se generan de forma directa.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes (image-text-to-text) mediante el proyector visual mmproj.
- Razonamiento y análisis de contexto largo hasta 128K tokens en el modelo upstream (16K por defecto en esta configuración).
- Generación y asistencia en código complejo, según declara la model card.
- Identidad configurada mediante system prompt para responder como "Zeta 24B".
- Sin modo de razonamiento extendido: no emplea etiquetas think ni cadenas de pensamiento explícitas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el tag "greek" no se explica en la model card.
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente.

## Casos de uso

- Asistente conversacional local con Ollama: el Modelfile incluido permite desplegar el modelo con un solo comando (`ollama create` y `ollama run`), adecuado para prototipos y uso personal en máquinas con suficiente memoria.
- Análisis de documentos e imágenes: gracias al proyector visual F16 y a la ventana de contexto configurable hasta 128K, puede procesar capturas, diagramas o documentos escaneados junto con instrucciones textuales en un mismo prompt.
- Asistencia en programación: la model card lo orienta a "complex coding"; puede integrarse en editores o terminales mediante llama.cpp para autocompletado y explicación de código, aunque sin garantías de tool calling documentadas.
- Procesamiento por lotes en CPU o GPU modesta: al estar cuantizado en Q4_K_M (repo de 15,2 GB), es viable ejecutarlo en estaciones de trabajo sin GPUs de gama alta, con latencia mayor pero sin dependencia de servicios en la nube.
- Evaluación y experimentación con modelos multimodales: sirve como banco de pruebas para comparar el comportamiento de Mistral Small 3.2 24B en formato GGUF frente a otras cuantizaciones o runtimes.
- Despliegue en entornos con requisitos de licencia permisiva: al heredar Apache 2.0 del modelo upstream, puede usarse en productos comerciales respetando las obligaciones de atribución recogidas en LICENSE y NOTICE.
- Chat con contexto largo para análisis de contratos o informes: configurando el contexto hasta 128K tokens (con el coste de memoria asociado), puede resumir o extraer información de documentos extensos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica "Benchmark pending" y advierte que, cuando existan, procederán de una única máquina con CPU y variarán según el hardware.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa aproximadamente 15,2 GB en el repositorio; se necesita memoria suficiente para los pesos más el proyector visual F16 y la caché KV, por lo que se recomiendan al menos 18-20 GB de VRAM o memoria unificada para contexto moderado.
- GPU recomendadas: A100, H100 o GPUs con 24 GB o más (RTX 3090, RTX 4090, L40S) para contexto largo; para contexto de 16K puede ser suficiente con 24 GB.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con contexto moderado; en GPUs de 16 GB probablemente requiera descarga parcial a RAM del sistema o una cuantización menor no incluida en este repo.
- Opciones de despliegue: Ollama (Modelfile incluido), llama.cpp (llama-cli con --mmproj para imágenes). Otros runtimes compatibles con GGUF no se mencionan en la model card.
- Latencia y throughput: no disponibles; la model card solo advierte que las mediciones, si existen, provienen de una máquina solo-CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Zeta 24B (esta ficha) | ~24B | 128K upstream / 16K por defecto | Apache 2.0 | GGUF Q4_K_M | Redistribución renombrada de Mistral Small 3.2 24B Instruct 2506 |
| Mistral Small 3.2 24B Instruct 2506 | ~24B | 128K | Apache 2.0 | Safetensors (original) | Modelo upstream, mismas capacidades sin renombrado |
| Mistral Small 3.2 24B Instruct 2506 GGUF (unsloth) | ~24B | 128K | Apache 2.0 | GGUF (varias cuantizaciones) | Conversión original de la que deriva este repo |
| Otras alternativas de ~24B | No disponible | No disponible | No disponible | No disponible | Sin datos en la información proporcionada |

## Limitaciones y advertencias

- El renombrado y el system prompt cambian la identidad y el estilo, no la capacidad: el rendimiento es el de Mistral Small 3.2 24B Instruct 2506, sin mejoras.
- La cuantización Q4_K_M introduce una pérdida de calidad respecto a los pesos originales en precisión completa.
- No hay modo de razonamiento extendido ni etiquetas think; el modelo responde de forma directa.
- El autor advierte que los benchmarks, cuando existan, procederán de una sola máquina con CPU y no serán representativos de otros entornos.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones adicionales.
- Idiomas soportados no documentados; el tag "greek" no se explica y no debe interpretarse como soporte específico del griego.
- Soporte de tool calling y de agentes no documentado; no debe asumirse en producción.
- Uso comercial permitido por Apache 2.0, pero con obligaciones de atribución y aviso de cambios recogidas en LICENSE y NOTICE; el autor declara no estar afiliado ni respaldado por Mistral AI.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FactorialGenrativeModals/zeta-24b
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506
- Conversión GGUF de referencia: https://huggingface.co/unsloth/Mistral-Small-3.2-24B-Instruct-2506-GGUF
