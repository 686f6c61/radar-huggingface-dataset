# dreamcun/DeepSeek-V4.1-Flash

## Resumen

DeepSeek-V4.1-Flash es un modelo multimodal de tipo Mixture-of-Experts (MoE) publicado en el repositorio `dreamcun/DeepSeek-V4.1-Flash` de Hugging Face, con licencia MIT y pipeline `image-text-to-text`. Segun la model card, el modelo cuenta con 552B parametros de backbone, procesa de forma nativa imagenes y texto, y soporta contextos de hasta un millon de tokens. Su propuesta principal es la compresion agresiva de la KV cache: la model card cifra el coste en 890 bytes por token, aproximadamente una cuarta parte del de DeepSeek-V4-Flash.

La arquitectura descrita es un Causal Encoder-Decoder (CED) de 40 capas (20 de encoder causal y 20 de decoder), con atencion dispersa CSA2, un indexador jerarquico disperso, memoria condicional Engram de 196B parametros y decodificacion especulativa DSpark. El modelo se entrena desde cero sobre un corpus multimodal de 45T tokens y se ajusta con SFT, RL y destilacion on-policy.

Es relevante ahora porque ataca el cuello de botella de coste en cargas de trabajo agenticas con entradas muy largas: segun la model card, activa solo 8B parametros por token en prefill y 16B en decode, y ofrece un esfuerzo de razonamiento continuo y controlable (entero de 1 a 100) para ajustar coste frente a precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Encoder-Decoder (CED), Transformer de 40 capas (20 encoder causal + 20 decoder), MoE con atencion dispersa CSA2 |
| Parametros totales | 552B de backbone (mas 196B en memoria condicional Engram, segun la model card) |
| Parametros activos | 8B por token en prefill; 16B por token en decode (segun la model card) |
| Longitud de contexto | Hasta 1.000.000 de tokens |
| Tipos de cuantizacion | FP8 (etiqueta del repo); KV cache principal en FP4 (formato E2M1 con una escala E4M3 por cada 16 canales) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Causal Encoder-Decoder: un encoder causal de 20 capas y un decoder de 20 capas. En este diseno, la KV cache global del decoder se proyecta desde los estados ocultos finales del encoder, en lugar de derivarse de los estados ocultos de cada capa del decoder. La model card indica que esto permite activar 8B parametros por token en prefill y 16B en decode. Ademas, SWA Bounded Replay reconstruye los estados KV de ventana deslizante ausentes reproduciendo solo los `n_win` tokens mas recientes, lo que evita persistir esa KV en SSD y reduce la huella persistente a aproximadamente 1/8 de la de DeepSeek-V4-Flash.

La atencion usa Compressed Sparse Attention 2 (CSA2), que asigna a cada capa de atencion uno de tres modos estaticos (Full, Reindex o Reuse) para compartir la KV principal y la K del indexador entre capas, y reutilizar indices de atencion dispersa Top-K. En el decoder, un indexador jerarquico disperso restringe las capas de indexacion posteriores a un conjunto de candidatos construido por la primera capa en modo Full, acotando el coste del indexador independientemente de la longitud del contexto. Con la KV cache principal en FP4 (E2M1, una escala E4M3 por cada 16 canales), la model card cifra la KV global en 890 bytes por token, unas 4 veces menos que DeepSeek-V4-Flash y 437 veces menos que DeepSeek-V1.

Otros componentes citados son Single-Pass mHC (mezcla revisada del flujo residual con el kernel Mega-mHC), memoria condicional Engram de 196B parametros con acceso disperso por lookup de tokens, y decodificacion especulativa DSpark (generacion de borradores semiautoregresiva con verificacion programada por confianza). Cada capa MoE usa 1 experto compartido y 384 expertos enrutados, activando 6 expertos enrutados por token. Para vision, un encoder DeepSeek-ViT entrenado desde cero con 2D-RoPE y reduccion 3x3 de pixel-unshuffle, junto con un proyector MLP de dos capas, convierte las imagenes en embeddings visuales que se procesan conjuntamente con el texto desde el inicio del preentrenamiento.

El preentrenamiento se realiza desde cero sobre un corpus multimodal de 45T tokens, con atencion dispersa entrenada a 64K de secuencia y extension de contexto a 1M tokens en el punto de 34T tokens. El postentrenamiento sigue el paradigma SFT, RL y destilacion on-policy (OPD), sin modificaciones algoritmicas; los cambios sustantivos estan en el pipeline de datos, con sintesis automatizada a gran escala de tareas y entornos de agente. El modelo soporta un ajuste de esfuerzo de razonamiento continuo y controlable (entero de 1 a 100).

## Capacidades

- Generacion de texto autoregresiva con contexto de hasta 1M tokens.
- Procesamiento multimodal nativo de imagen y texto (pipeline `image-text-to-text`).
- Razonamiento con esfuerzo controlable mediante un parametro entero de 1 a 100 que intercambia coste de inferencia por precision.
- Cargas de trabajo agenticas y razonamiento multi-paso, con tareas de agente sintetizadas durante el postentrenamiento.
- Decodificacion especulativa integrada (DSpark) para reducir la latencia de generacion.
- Memoria condicional Engram con acceso disperso por tokens.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Soporte explicito de tool calling o function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos con imagenes intercaladas: el modelo acepta hasta 1M tokens de contexto y procesa texto e imagen de forma conjunta, lo que permite cargar informes completos con graficos y tablas sin troceado previo.
- Agentes de codigo sobre repositorios grandes: la combinacion de contexto de 1M tokens y postentrenamiento con tareas de agente sintetizadas encaja con flujos que leen muchos ficheros y ejecutan pasos intermedios.
- Pipelines de atencion al cliente con historial largo: la KV cache de 890 bytes por token reduce el coste de mantener conversaciones multi-turno con contexto extenso en memoria.
- Procesamiento por lotes de entradas masivas: al activar solo 8B parametros por token en prefill, las cargas dominadas por entradas largas y salidas cortas (clasificacion, extraccion, resumen) tienen un coste de computo menor que el de un modelo denso equivalente.
- Razonamiento con presupuesto ajustable: el parametro de esfuerzo de razonamiento (1-100) permite fijar un coste bajo en tareas simples y subirlo en tareas de matematicas o planificacion.
- Revision visual automatizada: con el encoder DeepSeek-ViT y el proyector MLP, se pueden construir flujos de inspeccion de imagenes acompanadas de instrucciones textuales largas.
- Despliegue en entornos con memoria limitada: la reduccion de la KV cache persistente a 1/8 mediante SWA Bounded Replay facilita servir sesiones largas sin almacenar estados KV en disco.

## Benchmarks y rendimiento

La model card incluye una seccion de resultados de evaluacion ("Evaluation Results", subseccion "Base Model") y referencias a figuras de rendimiento agentico, pero los valores numericos no estan presentes en la informacion proporcionada. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parametros del repositorio no esta verificado y la model card no publica cifras de memoria por configuracion; el tamano del repo es de 510,3 GB.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Viabilidad en GPU de consumo: no disponible; con 552B parametros de backbone y pesos en FP8, el modelo no es desplegable en GPU de consumo sin cuantizacion adicional no documentada.
- Opciones de despliegue: el repo declara la libreria `transformers` y la etiqueta `endpoints_compatible`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card cita decodificacion especulativa DSpark y una KV cache de 890 bytes por token, pero sin cifras de latencia o tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KV cache por token | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash | 552B backbone (8B activos en prefill, 16B en decode) | 1M tokens | 890 bytes (FP4) | MIT | Repositorio `dreamcun/DeepSeek-V4.1-Flash` en Hugging Face |
| DeepSeek-V4-Flash | No disponible | No disponible | Aproximadamente 4 veces la de V4.1-Flash, segun la model card | No disponible | No disponible |
| DeepSeek-V1 | No disponible | No disponible | Aproximadamente 437 veces la de V4.1-Flash, segun la model card | No disponible | No disponible |

Los unicos datos comparativos presentes en la informacion son las reducciones de KV cache frente a DeepSeek-V4-Flash y DeepSeek-V1. No hay datos de parametros, contexto ni licencia de esos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio pertenece al usuario `dreamcun`, no a la organizacion `deepseek-ai` que aparece en los enlaces de la model card; la procedencia real de los pesos no esta verificada en la informacion disponible.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- El modelo tiene 35 descargas y 0 likes, y fue creado y actualizado en la misma fecha (2026-12-21), sin historial de mantenimiento.
- El tamano del repositorio (510,3 GB) es incompatible con un despliegue en hardware de consumo.
- No se documentan los idiomas soportados, lo que impide garantizar calidad multilingue en produccion.
- No se documenta soporte de tool calling ni de function calling, pese a que la model card destaca cargas agenticas.
- No hay resultados numericos de benchmarks en la informacion proporcionada, por lo que no se pueden validar las afirmaciones de rendimiento de la model card.
- La licencia MIT permite uso comercial, pero el origen de los pesos y la exactitud de la model card no estan contrastados con fuentes independientes.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada.
- Las figuras y el informe tecnico enlazados en la model card apuntan a rutas y URLs que no se han podido verificar en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dreamcun/DeepSeek-V4.1-Flash
- Informe tecnico citado en la model card: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf
- Organizacion DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
- Web oficial: https://www.deepseek.com/
- Chat: https://chat.deepseek.com/
- Twitter: https://twitter.com/deepseek_ai
