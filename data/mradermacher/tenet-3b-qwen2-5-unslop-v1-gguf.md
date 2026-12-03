# mradermacher/Tenet-3B-Qwen2.5-Unslop-v1-GGUF

## Resumen

Tenet-3B-Qwen2.5-Unslop-v1-GGUF es la version cuantizada en formato GGUF del modelo Tenet-3B-Qwen2.5-Unslop-v1, desarrollado originalmente por mr-andrey-isachenko y convertido a GGUF por mradermacher. Se trata de un modelo de lenguaje de 3.085.938.688 parametros (aproximadamente 3.086 millones) construido a partir de la arquitectura Qwen2.5, afinado con tecnicas de RL (GRPO) sobre datasets propios orientados a uso agentico, tool-use y generacion de codigo. El modelo se distribuye bajo licencia Apache 2.0.

La relevancia de esta ficha reside en que el repositorio proporciona unicamente los pesos cuantizados estaticamente (Q2_K hasta f16), sin model card tecnica detallada del modelo base. La informacion disponible sobre arquitectura interna, contexto, datos de entrenamiento y benchmarks es muy limitada: la model card del repositorio GGUF se limita a listar los ficheros de cuantizacion y a remitir al modelo original. Por tanto, muchos campos de esta ficha se marcan como "no disponible" conforme a las reglas de no invencion de datos.

El modelo esta etiquetado por el autor con terminos como "abliterated", "uncensored", "agentic", "tool-use" y "coding", lo que sugiere un ajuste orientado a eliminar rechazos de seguridad y a potenciar capacidades de agente. Los idiomas declarados en los metadatos son ingles, chino y ruso. El repositorio tiene 2.526 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5, segun el nombre del modelo); detalles internos no disponibles |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, zh, ru (segun metadatos de la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

La arquitectura exacta no esta documentada en la informacion disponible. El nombre del modelo indica que deriva de Qwen2.5, por lo que se trata presumiblemente de un transformer decoder-only con atencion por ventanas deslizantes y RoPE, aunque no se confirma en la model card. El tamano de 3.086 millones de parametros es coherente con un modelo denso de la familia Qwen2.5 de 3B.

En cuanto al entrenamiento, los metadatos listan tres datasets propios del autor: `Tenet-Contrast-TriAnchor`, `Tenet-Unslop-Arena-Bench` y `Tenet-Incident-SQL-RLVR`, y la etiqueta `grpo` sugiere el uso de Group Relative Policy Optimization como metodo de ajuste por refuerzo. Las etiquetas `abliterated` y `uncensored` indican que se ha aplicado una tecnica de ablacion de direcciones de rechazo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni la existencia de fases de SFT o DPO. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, chino y ruso.
- Generacion de codigo (etiqueta `coding`).
- Tool calling y function calling (etiquetas `tool-use` y `agentic`).
- Razonamiento multi-paso orientado a agentes (etiqueta `agentic`).
- Ajuste por refuerzo con GRPO para tareas de SQL e incidentes (dataset `Tenet-Incident-SQL-RLVR`).
- Modelo "abliterated" y "uncensored": se ha reducido o eliminado el comportamiento de rechazo ante peticiones sensibles.
- Capacidad de ejecucion en vLLM y en OpenRouter (etiquetas `vllm` y `openrouter`).
- No se documentan capacidades de vision, audio ni modo "thinking" explicito.

## Casos de uso

- Agentes autonomos de codigo: el modelo puede integrarse en pipelines de generacion y revision de codigo donde se requiera tool calling, aprovechando su ajuste agentico y su tamano reducido para despliegue en una sola GPU.
- Automatizacion de consultas SQL: el dataset `Tenet-Incident-SQL-RLVR` sugiere un ajuste especifico para generar y corregir consultas SQL en escenarios de incidentes, util en herramientas de observabilidad y soporte a bases de datos.
- Asistente conversacional multilingue: con soporte declarado de ingles, chino y ruso, puede emplearse en atencion al cliente o soporte interno en entornos con esos idiomas.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M (2,0 GB) y Q5_K_M (2,3 GB) permiten ejecutar el modelo en GPUs consumer con 4-8 GB de VRAM mediante llama.cpp u Ollama.
- Prototipado rapido de agentes con tool use: al ser un modelo de 3B, permite iterar rapidamente en el diseno de flujos de function calling sin costes elevados de inferencia.
- Generacion de codigo en entornos con restricciones de privacidad: al poder ejecutarse localmente en formato GGUF, es apto para pipelines donde no se permite enviar codigo a APIs externas.
- Experimentacion con modelos sin censura: util para investigacion sobre comportamiento de rechazo y alineacion, dado su caracter "abliterated".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~1,4 GB; Q3_K_M ~1,7 GB; Q4_K_M ~2,0 GB; Q5_K_M ~2,3 GB; Q6_K ~2,6 GB; Q8_0 ~3,4 GB; f16 ~6,3 GB (tamanos de fichero, la VRAM real puede ser superior por el contexto y el overhead).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM para cuantizaciones Q4; 8 GB o mas para Q8_0 o f16. Para despliegue en servidor, A100 o H100 no son necesarias dado el tamano del modelo.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: llama.cpp, Ollama, y vLLM (etiqueta `vllm`); tambien compatible con endpoints (etiqueta `endpoints_compatible`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-3B-Qwen2.5-Unslop-v1-GGUF | 3,086 B | no disponible | Apache 2.0 | GGUF | Ajuste agentico/GRPO, abliterated |
| Qwen2.5-3B-Instruct | 3,09 B | 32.768 tokens (segun documentacion publica de Qwen) | Apache 2.0 | safetensors, GGUF | Modelo base de referencia, alineado |
| Llama-3.2-3B-Instruct | 3,21 B | 128.000 tokens (segun documentacion publica de Meta) | Llama 3.2 Community License | safetensors, GGUF | Alternativa de tamano similar con contexto largo |

La comparativa con Qwen2.5-3B-Instruct y Llama-3.2-3B-Instruct se basa en datos publicos de sus respectivas documentaciones; no se dispone de resultados de benchmarks del modelo Tenet para comparar rendimiento real.

## Limitaciones y advertencias

- Ausencia de model card tecnica: no se documentan contexto, datos de entrenamiento ni benchmarks, lo que dificulta evaluar su calidad de forma rigurosa.
- Riesgo de alucinacion: como todo modelo de 3B, la tasa de alucinacion puede ser elevada, especialmente en tareas de razonamiento complejo.
- Modelo "abliterated" y "uncensored": se ha reducido el comportamiento de rechazo, lo que implica un mayor riesgo de generar contenido inapropiado o inseguro; no se recomienda su uso en produccion orientada al publico sin filtros adicionales.
- Idiomas limitados: solo se declaran en, zh y ru; el rendimiento en castellano no esta garantizado ni documentado.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo.
- Contexto desconocido: al no documentarse la ventana de contexto, no se puede garantizar el rendimiento en conversaciones multi-turno largas.
- Fecha de creacion futura en los metadatos (2026-11-19): posible inconsistencia en el repositorio que conviene verificar.
- El repositorio GGUF solo contiene cuantizaciones estaticas; las cuantizaciones con imatrix estan en un repositorio separado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Tenet-3B-Qwen2.5-Unslop-v1-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-3B-Qwen2.5-Unslop-v1
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Tenet-3B-Qwen2.5-Unslop-v1-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Tenet-3B-Qwen2.5-Unslop-v1-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
