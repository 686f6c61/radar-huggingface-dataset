# mradermacher/BLACKBOX-Guard-8B-GGUF

## Resumen

BLACKBOX-Guard-8B es un modelo de moderacion de contenido y seguridad desarrollado por blackboxai-org, publicado originalmente en Hugging Face y cuantizado a GGUF por mradermacher. Se trata de un modelo de 8.190.735.360 parametros (aproximadamente 8,2 mil millones) orientado a tareas de clasificacion de seguridad, moderacion de contenido y evaluacion de riesgos en conversaciones, con etiquetas que lo vinculan a Qwen3 como arquitectura base y a GuardBench como referencia de evaluacion.

El modelo esta entrenado sobre una mezcla de datasets de seguridad reconocidos: Aegis-AI-Content-Safety-Dataset-2.0 de NVIDIA, BeaverTails y PKU-SafeRLHF de PKU-Alignment, toxic-chat de lmsys y Nemotron-Safety-Guard-Dataset-v3 de NVIDIA. Esta composicion lo posiciona como un guardrail especializado para filtrar contenido danino, detectar toxicidad y evaluar politicas de seguridad en sistemas conversacionales.

La relevancia de esta ficha radica en que la version GGUF permite ejecutar el modelo en hardware de consumo mediante llama.cpp y derivados, algo critico para desplegar capas de moderacion en local sin depender de APIs externas. La informacion disponible es limitada en cuanto a licencia, benchmarks y detalles de entrenamiento, por lo que varios apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer, segun etiqueta del modelo base) |
| Parametros totales | 8.190.735.360 (~8,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado desde safetensors del modelo base) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3, segun la etiqueta `qwen3` de la model card y el modelo base `blackboxai-org/BLACKBOX-Guard-8B`. Con 8,2 mil millones de parametros en precision completa, se trata de un transformer denso (no se indica que sea una mezcla de expertos). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Los datasets declarados en los metadatos son Aegis-AI-Content-Safety-Dataset-2.0, BeaverTails, toxic-chat, Nemotron-Safety-Guard-Dataset-v3 y PKU-SafeRLHF, todos ellos orientados a seguridad, toxicidad y alineacion. Esta mezcla sugiere un entrenamiento supervisado o de ajuste fino sobre datos de moderacion, aunque no se detalla el procedimiento. La cuantizacion GGUF la realiza mradermacher mediante conversion desde el formato Hugging Face (convert_type: hf) con quantize_version 2 y output_tensor_quantised 1. No se ofrecen cuantizaciones ponderadas/imatrix en el momento de la publicacion.

## Capacidades

- Moderacion de contenido y clasificacion de seguridad en conversaciones en ingles.
- Evaluacion de riesgo y deteccion de toxicidad, segun los datasets de seguridad declarados.
- Generacion de texto conversacional (etiqueta `conversational`).
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- Capacidad de actuar como guardrail en pipelines de LLM, evaluando entradas y salidas.
- No se documentan capacidades de codigo, matematicas, vision, audio ni tool calling en la informacion disponible.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Moderacion de entradas de usuario en chatbots: el modelo puede clasificar mensajes entrantes y bloquear contenido toxico o inseguro antes de que lleguen al LLM principal, gracias a su especializacion en datasets de seguridad.
- Filtrado de salidas de modelos generativos: se usaria como capa posterior para revisar respuestas y detectar contenido danino antes de mostrarlo al usuario final.
- Cumplimiento de politicas en plataformas UGC: permite evaluar comentarios y publicaciones en ingles contra politicas de contenido, integrándose en pipelines de moderacion automatizada.
- Guardrail en sistemas de agentes: al ser compatible con endpoints, puede desplegarse como servicio de evaluacion de seguridad entre el agente y las herramientas externas.
- Investigacion en seguridad de IA: util como modelo de referencia para experimentos de red-teaming y evaluacion de robustez frente a prompts adversariales.
- Despliegue local en entornos con requisitos de privacidad: la version GGUF permite ejecutar la moderacion en hardware propio sin enviar datos a APIs externas, relevante para sectores regulados.
- Evaluacion comparativa con GuardBench: el modelo esta etiquetado con `guardbench`, lo que lo hace adecuado para benchmarks de guardrails en investigacion academica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~3,4 GB; Q4_K_M ~5,1 GB; Q8_0 ~8,8 GB; f16 ~16,5 GB (tamanos de archivo del repo, no VRAM exacta).
- GPU recomendadas: no disponible de forma explicita. Por tamano, una RTX 4090 (24 GB) o A100/H100 ejecutan sin problemas las cuantizaciones Q4 a Q8; las cuantizaciones bajas (Q2-Q3) caben en GPUs de 6-8 GB.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas para cuantizaciones Q2-Q4; 8 GB o mas para Q5-Q6; 12 GB o mas para Q8_0.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros clientes GGUF; el modelo base es compatible con transformers y endpoints.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| BLACKBOX-Guard-8B-GGUF | ~8,2 B | no disponible | no disponible | GGUF | Moderacion en ingles |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse con datasets de seguridad en ingles, puede presentar sesgos propios de esas fuentes.
- Riesgo de alucinacion: no evaluado; como modelo de clasificacion de seguridad, puede producir falsos positivos o negativos en contenido ambiguo.
- Limitaciones de contexto o idioma: solo se declara soporte de ingles (`en`); el rendimiento en otros idiomas no esta garantizado.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede confirmar el uso comercial sin consultar el modelo base `blackboxai-org/BLACKBOX-Guard-8B`.
- Caveats para produccion: no hay benchmarks publicados que respalden el rendimiento; no se ofrecen cuantizaciones ponderadas/imatrix; el repo ocupa 73,4 GB en total por incluir todas las variantes, pero cada archivo individual es manejable.
- La model card es una plantilla generica de mradermacher; los detalles tecnicos del modelo base deben consultarse en su repositorio original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/BLACKBOX-Guard-8B-GGUF
- Modelo base: https://huggingface.co/blackboxai-org/BLACKBOX-Guard-8B
- Pagina de overview de cuantizaciones: https://hf.tst.eu/model#BLACKBOX-Guard-8B-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Datasets declarados: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0, https://huggingface.co/datasets/PKU-Alignment/BeaverTails, https://huggingface.co/datasets/lmsys/toxic-chat, https://huggingface.co/datasets/nvidia/Nemotron-Safety-Guard-Dataset-v3, https://huggingface.co/datasets/PKU-Alignment/PKU-SafeRLHF
