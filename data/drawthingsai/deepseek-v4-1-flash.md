# drawthingsai/DeepSeek-V4.1-Flash

## Resumen

DeepSeek-V4.1-Flash es un modelo multimodal de tipo Mixture-of-Experts (MoE) desarrollado por DeepSeek AI, distribuido en Hugging Face a traves de la cuenta drawthingsai. Con 552B parametros en el backbone, procesa de forma nativa imagenes y texto, y genera texto de forma autorregresiva. Su propuesta principal es la compresion agresiva de la cache KV: reduce el footprint global a unos 890 bytes por token, aproximadamente una cuarta parte del de DeepSeek-V4-Flash y 437 veces menos que DeepSeek-V1.

La arquitectura se basa en un Causal Encoder-Decoder (CED) de 40 capas (20 de encoder causal y 20 de decoder), lo que permite activar solo 8B parametros por token durante el prefill y 16B durante el decode. Incorpora ademas Compressed Sparse Attention 2 (CSA2), un indexador jerarquico disperso, cache KV principal en FP4, memoria condicional Engram de 196B parametros y decodificacion especulativa DSpark. El modelo soporta contextos de hasta un millon de tokens y fue entrenado desde cero sobre 45T tokens multimodales.

Es relevante ahora porque ataca uno de los cuellos de botella practicos de los modelos de contexto largo en produccion: el coste de memoria y de computo asociado a la cache KV. Su receta de post-entrenamiento hace enfasis en tareas agenticas sintetizadas automaticamente, y ofrece un control entero de esfuerzo de razonamiento (1-100) que permite ajustar el coste de inferencia a la precision requerida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Encoder-Decoder (CED), Transformer de 40 capas (20 encoder causal + 20 decoder), MoE con atencion dispersa CSA2 |
| Parametros totales | 552B en el backbone; 196B adicionales en memoria condicional Engram |
| Parametros activos | 8B por token en prefill, 16B por token en decode |
| Longitud de contexto | Hasta 1.000.000 tokens |
| Tipos de cuantizacion | Cache KV principal en FP4 (formato E2M1, una escala E4M3 por cada 16 canales); no se detallan otras cuantizaciones de pesos |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 685,5 GB en transformers; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Causal Encoder-Decoder en la que la cache KV global del decoder se proyecta desde los estados ocultos finales del encoder, en lugar de derivarse de los estados ocultos de cada capa del decoder. Esto es lo que permite activar solo 8B parametros por token en prefill y 16B en decode. La tecnica SWA Bounded Replay reconstruye los estados KV de ventana deslizante que faltan replicando solo los ultimos n_win tokens, lo que evita persistir esa cache en SSD y reduce el footprint persistente a aproximadamente 1/8 del de DeepSeek-V4-Flash.

CSA2 asigna a cada capa de atencion uno de tres modos estaticos (Full, Reindex o Reuse) para compartir la KV principal y la K del indexador entre capas y reutilizar los indices Top-K de atencion dispersa. En el decoder, un indexador jerarquico disperso restringe las capas de indexacion posteriores a un pool de candidatos construido por la primera capa en modo Full, acotando el coste del indexador con independencia de la longitud de contexto. La cache KV principal en FP4 (E2M1 con una escala E4M3 por cada 16 canales) lleva el footprint global a 890 bytes por token.

El bloque MoE usa 1 experto compartido y 384 expertos enrutados por capa, activando 6 expertos enrutados por token. Se suman Single-Pass mHC (mezcla revisada del flujo residual con un kernel Mega-mHC eficiente), memoria condicional Engram de 196B parametros con acceso disperso por lookup basado en token, y decodificacion especulativa DSpark (generacion de borradores semiautorregresiva con verificacion programada por confianza). El componente multimodal consta de un encoder visual DeepSeek-ViT, entrenado desde cero con 2D-RoPE y downsampling 3x3 pixel-unshuffle, y un proyector MLP de dos capas que convierte las imagenes en embeddings visuales procesados junto al texto desde el inicio del preentrenamiento.

El preentrenamiento se realizo desde cero sobre un corpus multimodal de 45T tokens, con la atencion dispersa entrenada a longitud de secuencia de 64K y el contexto extendido a 1M tokens a partir de 34T tokens. El post-entrenamiento sigue el paradigma estandar SFT, RL y destilacion on-policy (OPD) sin modificaciones algoritmicas; los cambios sustantivos estan en el pipeline de datos, con sintesis automatizada a gran escala de tareas y entornos agenticos y escalado progresivo de datos, tareas y rollouts.

## Capacidades

- Generacion de texto autorregresiva con contextos de hasta un millon de tokens.
- Procesamiento nativo de imagenes y texto (pipeline image-text-to-text).
- Razonamiento con esfuerzo continuo y controlable mediante un entero de 1 a 100 que intercambia coste de inferencia por precision.
- Capacidades agenticas: el post-entrenamiento se centra en tareas y entornos agenticos sintetizados automaticamente.
- Decodificacion especulativa DSpark para acelerar la generacion.
- Memoria condicional Engram con acceso disperso por token.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido con etiquetas think: no se detalla en la informacion proporcionada.

## Casos de uso

- Agentes de codigo sobre repositorios completos: con 1M tokens de contexto y un coste de prefill de solo 8B parametros activos por token, el modelo puede ingerir arboles de repositorio, historiales de issues y documentacion en una sola pasada y razonar sobre ellos sin trocear el contexto.
- Analisis de documentos extensos con imagenes intercaladas: informes financieros, patentes o expedientes con graficos y tablas se procesan de forma conjunta como texto e imagen, aprovechando el encoder DeepSeek-ViT y el contexto largo.
- Pipelines de atencion al cliente multi-turno: la reduccion de la cache KV persistente a 1/8 del modelo anterior permite mantener sesiones largas en memoria con menor coste de infraestructura, y el control de esfuerzo de razonamiento permite bajar el coste en consultas simples.
- Automatizacion de tareas agenticas multi-paso: gracias al entrenamiento con entornos y tareas agenticas sintetizadas, es adecuado para flujos que requieren planificacion, uso de herramientas y verificacion de resultados a lo largo de muchas interacciones.
- Procesamiento por lotes de entradas masivas (input-heavy): el modo prefill con 8B parametros activos abarata cargas de trabajo donde el coste dominante es la lectura de contexto, como clasificacion o extraccion sobre corpus grandes.
- Investigacion sobre compresion de cache KV y atencion dispersa: al ser un modelo con licencia MIT y tecnicas documentadas (CSA2, SWA Bounded Replay, FP4 KV), sirve como base para experimentos de eficiencia en inferencia de contexto largo.
- Asistentes sobre imagen y texto en aplicaciones de accesibilidad: descripcion y razonamiento sobre capturas, diagramas o documentos escaneados combinados con instrucciones textuales largas.

## Benchmarks y rendimiento

La model card incluye una seccion de resultados de evaluacion ("Evaluation Results") para el modelo base, pero el contenido proporcionado se interrumpe antes de mostrar las tablas de puntuaciones. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 685,5 GB y el backbone tiene 552B parametros, mas 196B de Engram, por lo que la inferencia en precision completa exige agregados multi-GPU de gran capacidad; no se detallan requisitos oficiales.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, el despliegue realista requiere nodos con multiples aceleradores de clase数据中心 (A100/H100 o superiores); no hay datos oficiales que lo confirmen.
- Compatibilidad con GPU de consumo: no disponible. Con 552B parametros totales, no es viable en GPU de consumo en precision completa; no se documentan cuantizaciones de pesos que lo permitan.
- Opciones de despliegue: la libreria indicada es transformers. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La model card afirma mejoras de coste por la activacion de 8B/16B parametros por token y la decodificacion especulativa DSpark, pero no aporta cifras de latencia o tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cache KV por token | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash | 552B backbone (+196B Engram) | 1M tokens | 890 bytes (FP4) | MIT | Hugging Face (drawthingsai) |
| DeepSeek-V4-Flash | no disponible | no disponible | ~4x mayor que V4.1-Flash (aprox. 3.560 bytes) | no disponible | no disponible |
| DeepSeek-V1 | no disponible | no disponible | 437x mayor que V4.1-Flash (aprox. 389 KB) | no disponible | no disponible |

No se dispone de datos de parametros, contexto ni rendimiento de los modelos comparados mas alla de las ratios de cache KV citadas en la model card. No se han identificado en la informacion proporcionada otras alternativas multimodales MoE de contexto millon con las que comparar de forma rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; como modelo generativo autorregresivo, es susceptible de alucinar, especialmente en tareas de contexto muy largo.
- Idiomas soportados: no disponibles; no se puede confirmar la calidad multilingue ni el soporte del castellano.
- Contexto: aunque soporta hasta 1M tokens, el entrenamiento de atencion dispersa se realizo inicialmente a 64K y la extension a 1M se aplico a partir de 34T tokens; el rendimiento efectivo en el extremo del contexto no esta cuantificado en la informacion disponible.
- Licencia MIT: permite uso comercial, pero conviene verificar los terminos del repositorio y de los pesos distribuidos por la cuenta drawthingsai, que no es la cuenta oficial de DeepSeek AI.
- Requisitos de hardware: el tamano del repo (685,5 GB) y los 552B parametros implican una infraestructura de despliegue muy costosa; no hay guias oficiales de cuantizacion o despliegue eficiente en la informacion proporcionada.
- Madurez del artefacto: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card esta incompleta (la seccion de evaluacion queda truncada), lo que limita la validacion independiente.
- Ausencia de datos sobre tool calling, idiomas y formatos de pesos: conviene confirmarlos antes de integrar el modelo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/drawthingsai/DeepSeek-V4.1-Flash
- Informe tecnico (referenciado en la model card): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf
- Web oficial de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Organizacion DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
- Twitter de DeepSeek AI: https://twitter.com/deepseek_ai
