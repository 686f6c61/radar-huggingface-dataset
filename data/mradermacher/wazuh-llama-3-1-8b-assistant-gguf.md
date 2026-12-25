# mradermacher/wazuh-llama-3.1-8b-assistant-GGUF

## Resumen

`wazuh-llama-3.1-8b-assistant-GGUF` es la version cuantizada en formato GGUF del modelo `pyToshka/wazuh-llama-3.1-8b-assistant`, un asistente conversacional especializado en ciberseguridad y analisis de alertas de Wazuh. El modelo original parte de Llama 3.1 8B y se ha afinado mediante LoRA/PEFT para tareas de deteccion de amenazas, analisis de eventos de seguridad y asistencia en operaciones SOC. La cuantizacion la firma mradermacher, quien publica 12 variantes GGUF con tamanos desde 3,3 GB (Q2_K) hasta 16,2 GB (f16).

Su relevancia practica radica en que permite desplegar un asistente de seguridad en hardware modesto (incluso consumer GPU o CPU) mediante llama.cpp, Ollama o vLLM, sin necesidad de infraestructura de gran escala. Al estar construido sobre Llama 3.1 8B, hereda la ventana de contexto larga de la familia y soporte conversacional multi-turno en ingles, ruso y espanol.

El repo ocupa 71,8 GB en total (suma de todas las cuantizaciones), con 480 descargas y 2 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama 3.1 8B base) con adaptador LoRA/PEFT |
| Parametros totales | no disponible (el modelo base es Llama 3.1 8B; el conteo exacto del repo no esta verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama 3.1 8B) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, ru, es |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | GGUF (documentados en la model card); el repo original se sirve como safetensors bajo transformers |

## Arquitectura y entrenamiento

El modelo deriva de Llama 3.1 8B, un transformer autoregresivo denso con atencion por grupos (GQA) y RoPE. Sobre esa base, el autor original `pyToshka` aplico un ajuste fino con LoRA/PEFT orientado a tareas de ciberseguridad: analisis de alertas de Wazuh, interpretacion de eventos, deteccion de amenazas y asistencia en investigacion de incidentes. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; los tags indican `peft` y `lora`, pero no se documenta el detalle del procedimiento.

mradermacher ha generado las cuantizaciones GGUF a partir del modelo en formato Hugging Face (`convert_type: hf`, `quantize_version: 2`), incluyendo una variante f16 de 16,2 GB y cuantizaciones k-quants e IQ. No se han publicado cuantizaciones ponderadas/imatrix por parte de este autor en el momento de la consulta.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, ruso y espanol.
- Analisis de alertas y eventos de Wazuh, interpretacion de logs de seguridad y clasificacion de incidentes.
- Asistencia en deteccion de amenazas y explicacion de tecnicas de ataque o indicadores de compromiso.
- Razonamiento tecnico sobre configuracion de reglas, decodificadores y casos de uso de Wazuh.
- Formato compatible con endpoints (tag `endpoints_compatible`), lo que facilita su despliegue detras de APIs compatibles con OpenAI.
- No se documentan capacidades de vision, audio, tool calling explicito ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Triaje de alertas SOC: el modelo recibe el texto de una alerta de Wazuh y genera un resumen, clasificacion de severidad y pasos sugeridos de investigacion. Es adecuado porque ha sido ajustado especificamente sobre ese dominio y cabe en GPU de gama media.
- Asistente para analistas junior: conversacion multi-turno para explicar el significado de reglas, decodificadores y campos de eventos de Wazuh, reduciendo el tiempo de formacion del equipo.
- Enriquecimiento de logs en pipelines: integrado como paso posterior a la generacion de alertas, resume cadenas de eventos correlacionados y propone etiquetas de incidente.
- Generacion de consultas y reglas: ayuda a redactar reglas personalizadas de Wazuh o consultas de busqueda a partir de descripciones en lenguaje natural.
- Soporte en centros de operaciones con requisitos de privacidad: al poder ejecutarse en local via llama.cpp u Ollama, evita enviar datos sensibles de seguridad a APIs externas.
- Documentacion y formacion: genera explicaciones de incidentes pasados a partir de logs anonimizados para crear material de formacion o informes post-incidente.
- Despliegue en entornos con recursos limitados: la variante Q4_K_M (5,0 GB) permite ejecutar el asistente en una estacion de trabajo con GPU consumer de 8 GB o en CPU con suficiente RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (solo pesos, sin overhead de contexto):
  - Q2_K: ~3,3 GB
  - Q3_K_S / Q3_K_M / Q3_K_L: 3,8-4,4 GB
  - IQ4_XS: ~4,6 GB
  - Q4_K_S / Q4_K_M: 4,8-5,0 GB
  - Q5_K_S / Q5_K_M: 5,7-5,8 GB
  - Q6_K: ~6,7 GB
  - Q8_0: ~8,6 GB
  - f16: ~16,2 GB
- Cabe en GPU consumer: Q4_K_M y Q5_K_M en tarjetas de 8 GB (RTX 3060/4060), Q6_K y Q8_0 en 12-16 GB (RTX 4070/4080), f16 en 24 GB (RTX 4090) o A100/H100.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (para variantes HF del modelo base), TGI (usando el repo original en safetensors).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wazuh-llama-3.1-8b-assistant-GGUF | 8B (base) | no disponible | Ciberseguridad / Wazuh | llama3.1 | GGUF (12 cuants) |
| Llama 3.1 8B Instruct | 8B | 128K | General | llama3.1 | HF, GGUF oficiales |
| Qwen2.5 7B Instruct | 7B | 128K | General | Apache 2.0 | HF, GGUF |
| Mistral 7B Instruct | 7B | 32K | General | Apache 2.0 | HF, GGUF |

Comparado con asistentes generalistas del mismo tamano, la ventaja de este modelo es el ajuste especifico a Wazuh y ciberseguridad; la contrapartida es que su rendimiento fuera de ese dominio no esta documentado con benchmarks publicos.

## Limitaciones y advertencias

- No hay benchmarks publicados, por lo que el rendimiento real frente a Llama 3.1 8B Instruct o modelos especializados en seguridad no esta verificado.
- Riesgo de alucinacion en explicaciones tecnicas de seguridad: como cualquier modelo de 8B, puede inventar nombres de reglas, CVE o comandos; conviene validar sus salidas en flujos de produccion.
- Cobertura idiomatica limitada declarada a en, ru y es; el espanol de Espana no esta explicitamente garantizado.
- La licencia Llama 3.1 Community License impone restricciones (umbral de usuarios mensuales, condiciones de atribucion y uso aceptable) que deben revisarse antes de uso comercial.
- Al ser cuantizaciones GGUF, las variantes de baja precision (Q2_K, Q3_K) degradan calidad; se recomienda Q4_K_M o superior para tareas de analisis.
- El modelo base es un 8B afinado con LoRA; no hereda necesariamente todas las capacidades de tool calling de Llama 3.1 Instruct salvo que el adaptador las haya preservado, y no se documenta.
- El autor de las cuantizaciones indica que no dispone de variantes ponderadas/imatrix; la calidad relativa entre cuantizaciones debe evaluarse empiricamente.

## Enlaces

- Repo GGUF: https://huggingface.co/mradermacher/wazuh-llama-3.1-8b-assistant-GGUF
- Modelo base: https://huggingface.co/pyToshka/wazuh-llama-3.1-8b-assistant
- Pagina de descargas y overview: https://hf.tst.eu/model#wazuh-llama-3.1-8b-assistant-GGUF
- Guia de uso GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafico de PPL por cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- nethype GmbH: https://www.nethype.de/
