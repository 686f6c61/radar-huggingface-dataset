# enver/rootformer-omni-v25-arabic-code-27b-GGUF

## Resumen

Rootformer-Omni v25.3 (variante Arabic + Code, 27B) es un modelo de generacion de texto y codigo desarrollado por el usuario enver, distribuido en formato GGUF cuantizado a Q4_K_M. Se trata de la cuantizacion oficial de 4 bits del modelo base `enver/rootformer-omni-v25-arabic-code-27b`, orientada a inferencia local en una sola GPU de 24 GB (RTX 3090, 4090, 5090) o en Apple Silicon con 32 GB o mas de memoria unificada, mediante Ollama, llama.cpp y LM Studio.

El modelo se presenta como un sistema bilingue arabe-ingles con capacidades destacadas de traduccion (arabe moderno estandar y arabe clasico) y de ingenieria de software agentica. La model card lo vincula a la familia Qwen3.8-27B como base subyacente y lo acompana de un agente propio, KhalilSWE v4.4.0, disenado para resolver issues sobre repositorios Git reales y evaluado sobre un subconjunto de 100 tareas de SWE-bench Verified.

La relevancia actual del modelo radica en su doble enfoque: por un lado, cubre un nicho poco atendido como es la traduccion de arabe clasico a ingles con metricas publicadas sobre FLORES-200 y NTREX-128; por otro, ofrece un pipeline agentico completo (modelo + agente + pesos cuantizados) ejecutable en hardware de consumo. No obstante, conviene senalar una discrepancia importante: el campo de parametros reales en safetensors del repositorio indica 460.730.096 parametros, muy lejos de los 27B que sugiere el nombre, lo que debe tenerse en cuenta antes de cualquier despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con componentes SSM (Gated DeltaNet), segun referencias de la model card; detalles completos no disponibles |
| Parametros totales | 460.730.096 segun safetensors del repo; la model card declara 27B (discrepancia no resuelta) |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens (valor sugerido en los ejemplos de llama-server y LM Studio) |
| Tipos de cuantizacion | Q4_K_M (q6_K en capas criticas attn_v y ffn_down, f32 en normas y compuertas SSM); proyector de vision mmproj en BF16 |
| Idiomas soportados | Arabe (incluido arabe clasico), ingles y codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo principal Q4_K_M de 15,84 GiB y proyector de vision mmproj-BF16 de 888 MiB) |

## Arquitectura y entrenamiento

La model card describe el modelo como un transformer con modulos de espacio de estados (SSM) del tipo Gated DeltaNet, con compuertas preservadas en f32 dentro de la cuantizacion para no degradar su comportamiento numerico. Tambien menciona una tecnica de "orthogonal-merge" en las etiquetas, aunque no se detalla en que consiste ni en que fase del entrenamiento se aplica. El modelo base sin cuantizar se distribuye en BF16 (52,6 GB) y esta pensado para vLLM, SGLang y Transformers.

No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. La informacion disponible indica que el modelo parte de una base Qwen3.8-27B y que se ha especializado mediante un LoRA de codigo (denominado Stage 25.2 en las comparativas) y un ajuste posterior orientado a traduccion arabe-ingles y arabe clasico. La model card adjunta el codigo del agente KhalilSWE v4.4.0 y los JSON sin procesar de las evaluaciones SWE-100 y de los benchmarks en arabe, lo que facilita la reproducibilidad parcial.

## Capacidades

- Generacion de texto en arabe e ingles, con enfasis en traduccion bidireccional y en registro de arabe clasico.
- Traduccion de arabe moderno estandar y arabe clasico a ingles, evaluada sobre FLORES-200, NTREX-128 y un corpus de 200 capitulos clasicos de seis generos.
- Generacion de codigo y resolucion de issues sobre repositorios Git reales mediante el agente KhalilSWE v4.4.0.
- Soporte de tool calling y function calling, con verificacion local de generacion de llamadas a herramientas en Python.
- Razonamiento agentico multi-turno con modos de razonamiento configurables (por ejemplo, `--reasoning-mode qata`) y un maximo de turnos ajustable.
- Capacidades multimodales de vision a traves del proyector mmproj-BF16, utilizable con llama-mtmd-cli, LM Studio y Ollama.
- Modo de decodificacion con parametros recomendados de temperatura 0,25, top-p 0,95 y top-k 20.
- Servidor compatible con la API de OpenAI mediante llama-server.

## Casos de uso

- Traduccion de documentacion tecnica arabe-ingles: el modelo puede procesar textos de dominio tecnico en arabe moderno estandar y generar traducciones en ingles con calidad medida sobre FLORES-200 (BLEU 40,42), adecuado para localizacion de manuales y articulos.
- Traduccion de textos de arabe clasico: con metricas especificas sobre un corpus de 200 capitulos de seis generos (BLEU 28,54), resulta util para digitalizacion y estudio de patrimonio textual, un nicho con pocas alternativas abiertas.
- Resolucion automatica de issues en repositorios Git: combinado con KhalilSWE v4.4.0, el modelo puede recibir un issue y un repositorio, generar un parche y validarlo, con una tasa de resolucion del 63% sobre SWE-100 en la configuracion adaptativa K=2.
- Asistente de codigo local en estaciones de trabajo: al caber en 24 GB de VRAM, puede desplegarse con Ollama o llama-server como copiloto privado sin enviar codigo a servicios externos.
- Atencion al cliente bilingue arabe-ingles: el modelo puede gestionar conversaciones multi-turno con 16.384 tokens de contexto, suficiente para historiales de soporte y documentacion adjunta.
- Extraccion de informacion de documentos con imagenes: mediante el proyector de vision mmproj-BF16, puede procesar capturas o escaneos y responder preguntas sobre su contenido en arabe o ingles.
- Generacion de llamadas a herramientas en pipelines de automatizacion: su soporte de tool calling permite integrarlo en flujos que consulten APIs o ejecuten acciones sobre sistemas internos.
- Prototipado de agentes de ingenieria de software: el codigo del agente y los JSON de evaluacion publicados permiten reproducir y extender el pipeline sin depender del autor.

## Benchmarks y rendimiento

Los datos siguientes corresponden al modelo padre sin cuantizar en BF16/FP8, segun indica la propia model card. No se han publicado resultados especificos para la version Q4_K_M.

| Sistema | SWE-100 resueltas | Unseen-76 | Parches no vacios |
|---|---|---|---|
| Qwen3.8-27B base + ReAct estandar (K=1) | 10/100 (10,0%) | 6/76 | no disponible |
| Stage 25.2 aislado (LoRA de codigo 4 bits) + v3.6 | 49/100 (49,0%) | 35/76 | no disponible |
| Qwen3.8-27B base + KhalilSWE v3.6 (K=1) | 60/100 (60,0%) | 47/76 | no disponible |
| Rootformer-Omni v25.3 + KhalilSWE v4.1 (K=1, T=16) | 62/100 (62,0%) | 48/76 | 86/100 |
| Rootformer-Omni v25.3 + KhalilSWE v4.4.0 (K=2 adaptativo, T=20) | 63/100 (63,0%) | 48/76 (63,2%) | 95/100 |

| Benchmark de traduccion | BLEU | chrF++ |
|---|---|---|
| FLORES-200 (MSA a ingles, N=1.012) | 40,42 | 64,52 |
| NTREX-128 (MSA a ingles, N=1.997) | 34,09 | 60,34 |
| Arabe clasico, 200 capitulos, 6 generos | 28,54 | 53,97 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 16,7 GB para el archivo Q4_K_M (15,84 GiB) mas el proyector de vision opcional (888 MiB) y el espacio de contexto y cache KV.
- GPU recomendadas: RTX 3090, RTX 4090 y RTX 5090 de 24 GB; el modelo esta disenado para caber en una sola GPU de 24 GB.
- Apple Silicon: requiere 32 GB o mas de memoria unificada.
- Despliegue: Ollama (`ollama run hf.co/enver/rootformer-omni-v25-arabic-code-27b-GGUF:Q4_K_M`), llama.cpp con llama-server (compatible con API de OpenAI), LM Studio y llama-mtmd-cli para vision.
- Parametros de ejecucion sugeridos: `--ctx-size 16384`, `--n-gpu-layers 99`, `--flash-attn on`, temperatura 0,25, top-p 0,95, top-k 20.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Despliegue local |
|---|---|---|---|---|---|
| Rootformer-Omni v25.3 Arabic + Code (Q4_K_M) | 27B declarados; 460,7M en safetensors | 16.384 | Traduccion arabe-ingles y codigo agentico | Apache 2.0 | Si, 24 GB VRAM |
| Qwen3.8-27B base | 27B | no disponible | Proposito general y codigo | no disponible | Si |
| Stage 25.2 (LoRA de codigo) | no disponible | no disponible | Codigo | no disponible | Si |
| KhalilSWE v3.6 sobre Qwen3.8-27B | 27B | no disponible | Codigo agentico | no disponible | Si |

La comparativa se limita a los sistemas citados en la propia model card, ya que no se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Discrepancia critica de parametros: el nombre y la model card indican 27B, pero el campo de parametros reales en safetensors del repositorio es de 460.730.096. Es imprescindible verificar el contenido real del checkpoint antes de usarlo en produccion.
- Los benchmarks publicados corresponden al modelo padre sin cuantizar; no hay mediciones del rendimiento de la version Q4_K_M, por lo que puede existir una degradacion no cuantificada.
- El modelo se evalua sobre un subconjunto propio de 100 tareas de SWE-bench Verified (66 Django y 34 SymPy), no sobre el conjunto completo, lo que limita la comparabilidad con resultados publicos de otros sistemas.
- El conjunto Unseen-76 tambien es de construccion propia y no esta estandarizado.
- Riesgo de alucinacion en traduccion de arabe clasico y en terminologia tecnica especializada; no se documentan evaluaciones de fidelidad mas alla de BLEU y chrF++.
- No se detalla la composicion del dataset de entrenamiento ni los sesgos conocidos, lo que dificulta evaluar riesgos en dominios sensibles.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B puede tener condiciones adicionales que conviene revisar.
- El contexto de 16.384 tokens es limitado para tareas de ingenieria de software sobre repositorios grandes; el agente compensa con busqueda y multiples turnos.
- La informacion sobre arquitectura y entrenamiento es escasa y parcialmente inferida de las etiquetas, no de una descripcion tecnica completa.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/enver/rootformer-omni-v25-arabic-code-27b-GGUF
- Modelo base sin cuantizar: https://huggingface.co/enver/rootformer-omni-v25-arabic-code-27b
- Codigo del agente KhalilSWE (GitHub): https://github.com/ihyatafsir/rootformer-code-v25
- Demo interactiva en Hugging Face Spaces: https://huggingface.co/spaces/enver/rootformer-code-v25-showcase
- Resultados de busqueda web: no se han encontrado enlaces relevantes al modelo; los resultados obtenidos corresponden a entidades no relacionadas (estudio de videojuegos, plataforma energetica y articulos biograficos).
