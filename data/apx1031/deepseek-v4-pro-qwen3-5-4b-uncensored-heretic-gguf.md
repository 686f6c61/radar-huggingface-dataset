# APX1031/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF es una distribucion de pesos en formato GGUF del modelo xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic, publicada por el usuario APX1031 y generada con las herramientas de cuantizacion de mradermacher. Se trata de un modelo de 4.326 millones de parametros (4,3B) construido sobre la familia Qwen3.5, con etiquetas que lo identifican como una destilacion de razonamiento orientada a matematicas y STEM, con ajuste fino supervisado (SFT) y modificaciones de tipo heretic/abliterated que eliminan total o parcialmente los rechazos de seguridad del modelo original.

El modelo combina varias senales en sus metadatos: la etiqueta qwen3_5 indica la arquitectura base, deepseek y distillation sugieren que el entrenamiento se inspiro en destilaciones de modelos DeepSeek, y mtp apunta a multi-token prediction. La model card es escasa: no documenta la longitud de contexto, el volumen de tokens de entrenamiento ni la composicion del dataset, por lo que buena parte de las especificaciones tecnicas debe marcarse como no disponible.

La relevancia practica de esta ficha es doble. Por un lado, ofrece una via sencilla de ejecutar un modelo de 4,3B con capacidades de razonamiento en hardware de consumo mediante llama.cpp u Ollama. Por otro, la naturaleza uncensored/abliterated implica riesgos de seguridad y de cumplimiento que deben evaluarse antes de cualquier despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen3.5 (según etiquetas del Hub); detalles internos no disponibles |
| Parametros totales | 4.326.350.848 (4,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; ademas mmproj-f16 y mmproj-Q8_0 (suplemento multimodal) |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 41,0 GB con todos los cuantizados); el modelo base se distribuye en formato transformers |

## Arquitectura y entrenamiento

Los metadatos identifican la arquitectura como Qwen3.5, es decir, un transformer decoder-only con atencion por causalidad estandar. Las etiquetas mtp (multi-token prediction) y reasoning sugieren que el entrenamiento incorporo objetivos auxiliares de prediccion de multiples tokens y datos de razonamiento, una practica habitual en destilaciones recientes. La etiqueta distillation y la referencia a DeepSeek en el nombre indican que el modelo se entreno probablemente destilando trazas de un modelo mayor, aunque la model card no detalla el profesor utilizado ni el volumen de tokens.

El ajuste incluye SFT y, segun las etiquetas heretic, uncensored, decensored y abliterated, se aplicaron tecnicas de abliteracion (proyeccion de direcciones de rechazo fuera de los pesos) para reducir la tendencia del modelo a negarse a responder. No se documentan fases de RLHF o DPO, ni la composicion del dataset, ni el numero de tokens de entrenamiento. Tampoco se especifica la innovacion tecnica concreta mas alla de las etiquetas mencionadas.

## Capacidades

- Generacion de texto conversacional multi-turno en seis idiomas (ingles, chino, coreano, japones, espanol y ruso).
- Razonamiento explicito: las etiquetas reasoning y la referencia a etiquetas think en la familia Qwen3.5 indican soporte de modo de pensamiento, aunque la model card no lo detalla.
- Matematicas y STEM: entrenamiento orientado a math y stem segun las etiquetas.
- Destilacion de razonamiento: capacidad de imitar cadenas de pensamiento de modelos mayores.
- Soporte multimodal parcial: el repo incluye ficheros mmproj (f16 y Q8_0), lo que sugiere capacidad de vision en el modelo base, aunque no se documenta su alcance.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo sin censura: responde a peticiones que el modelo original rechazaria, segun las etiquetas heretic y abliterated.

## Casos de uso

- Razonamiento matematico asistido: el modelo puede resolver problemas de algebra, calculo y demostraciones paso a paso, aprovechando su entrenamiento en math y stem y su modo de razonamiento. Es adecuado para entornos educativos o de investigacion donde se quiera un modelo pequeno y ejecutable en local.
- Generacion de codigo y scripts: con 4,3B parametros y cuantizacion Q4_K_M (2,9 GB), puede integrarse en editores o pipelines de CI/CD para autocompletar funciones, generar tests o explicar fragmentos de codigo, siempre con revision humana.
- Traduccion y asistencia multilingue: cubre ingles, chino, coreano, japones, espanol y ruso, lo que permite construir asistentes de traduccion o atencion al cliente en esos idiomas con un unico modelo.
- Experimentacion en investigacion de seguridad: al ser un modelo abliterated, sirve para estudiar como la eliminacion de direcciones de rechazo afecta al comportamiento, la calidad y los sesgos, comparandolo con el modelo base sin modificar.
- Prototipado rapido en hardware de consumo: gracias a sus cuantizaciones de 2,1 a 4,7 GB, se puede desplegar en portatiles con GPU de 6-8 GB o incluso en CPU con llama.cpp u Ollama para demos y pruebas de concepto.
- Generacion de contenido creativo sin restricciones: util en entornos controlados (ficcion, guiones, juegos de rol) donde se necesita un modelo que no bloquee temas sensibles, asumiendo la responsabilidad de moderar la salida.
- Analisis de documentos con componente visual: los ficheros mmproj permiten, en teoria, procesar imagenes junto a texto, aunque la falta de documentacion obliga a validar esta capacidad antes de usarla en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2,1 GB (Q2_K) y 4,7 GB (Q8_0) para los pesos; anadir aproximadamente 0,5-0,8 GB si se usa el suplemento multimodal mmproj, mas el espacio para el contexto KV.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas (RTX 3060, RTX 4060, RTX 4070) para cuantizaciones Q4-Q5; RTX 4090 o A100/H100 para f16 o para servir muchas peticiones concurrentes.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 6-8 GB de VRAM usando Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-inference (etiqueta tgi) y transformers con el modelo base. El formato GGUF es compatible con llama.cpp y derivados.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic (este) | 4,3B | no disponible | apache-2.0 | GGUF, transformers | Abliterated, multilingue (6 idiomas), con mmproj |
| Qwen3.5-4B (base de la familia) | ~4B | no disponible | apache-2.0 (segun familia) | safetensors, GGUF | Modelo original con alineamiento de seguridad intacto |
| Llama 3.2 3B Instruct | 3,2B | 128K | Llama 3.2 Community License | safetensors, GGUF | Menos idiomas, sin modo uncensored, licencia mas restrictiva |
| Phi-3.5-mini Instruct | 3,8B | 128K | MIT | safetensors, GGUF | Fuerte en razonamiento y codigo, sin variante abliterated documentada |

La comparativa es orientativa: no hay datos de benchmarks publicados para este modelo que permitan contrastar rendimiento real frente a las alternativas.

## Limitaciones y advertencias

- La model card no documenta contexto, dataset de entrenamiento ni evaluaciones, lo que impide garantizar calidad o comportamiento en produccion.
- Al ser un modelo abliterated/uncensored, puede generar contenido danino, ofensivo o ilegal; requiere moderacion externa y filtros propios.
- Riesgo elevado de alucinacion por el tamano reducido (4,3B) y por la falta de datos de evaluacion.
- La abliteracion puede degradar capacidades generales (razonamiento, coherencia, instruction following) respecto al modelo base; conviene comparar ambos antes de elegir.
- Licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantias y la responsabilidad legal del contenido generado recae en el desplegador.
- Cobertura limitada a seis idiomas; el espanol esta incluido pero no se documenta su calidad relativa.
- El repo ocupa 41,0 GB por incluir todos los cuantizados; descargar solo el fichero necesario.
- La fecha de creacion (2026-12-13) y la ausencia de descargas o likes indican que es un modelo muy reciente y sin validacion comunitaria.
- No se documenta soporte de tool calling ni de agentes; no asumir su disponibilidad sin probarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/APX1031/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- Cuantizados con imatrix (i1): https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
