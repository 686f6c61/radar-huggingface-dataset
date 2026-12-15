# mradermacher/ThoxPhi-3.8B-GGUF

## Resumen

ThoxPhi-3.8B-GGUF es la version cuantizada en formato GGUF de ThoxPhi-3.8B, un modelo de lenguaje de 3.836.021.856 parametros (~3,8B) derivado de la familia Phi y publicado por el usuario mradermacher a partir del modelo base Thox-ai/ThoxPhi-3.8B. El modelo original ha sido ajustado mediante SFT (supervised fine-tuning) sobre el dataset Thox-ai/thox-factory-sft-v5 y esta orientado a despliegue local y edge-AI, con etiquetas que lo describen como "flagship", "merged", "local-first" y compatible con Ollama.

El repositorio ofrece exclusivamente cuantizaciones estaticas en GGUF (desde Q2_K hasta f16), lo que permite ejecutar el modelo en hardware de consumo mediante llama.cpp, Ollama u otros runtimes compatibles con GGUF. La licencia es MIT y el unico idioma declarado es el ingles. No se dispone de informacion sobre arquitectura interna, longitud de contexto ni resultados de benchmarks en la documentacion proporcionada.

La relevancia de esta ficha radica en que permite evaluar rapidamente un modelo pequeno (~3,8B) cuantizado para entornos locales, aunque la ausencia de datos tecnicos detallados y de benchmarks obliga a tratar muchas especificaciones como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de la familia Phi, segun etiquetas) |
| Parametros totales | 3.836.021.856 (~3,8B) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base Thox-ai/ThoxPhi-3.8B) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la documentacion proporcionada. Las etiquetas del repositorio indican que deriva de la familia Phi ("phi"), que es un modelo "merged" y que ha recibido ajuste supervisado (SFT) sobre el dataset Thox-ai/thox-factory-sft-v5. El modelo base es Thox-ai/ThoxPhi-3.8B, del que este repositorio es una cuantizacion estatica realizada por mradermacher.

No consta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). La cuantizacion se realizo con convert_type hf y quantize_version 2, segun los metadatos del README.

## Capacidades

- Generacion de texto conversacional en ingles (etiqueta "conversational").
- Ajuste mediante SFT, orientado a tareas de instruccion.
- Despliegue local y edge-AI (etiquetas "edge-ai", "local-first", "ollama").
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede ejecutarse en un portatil o estacion de trabajo mediante Ollama o llama.cpp usando cuantizaciones Q4_K_M (2,6 GB), lo que permite mantener conversaciones multi-turno sin conexion a la nube.
- Prototipado rapido de aplicaciones de IA generativa: al ser un modelo de ~3,8B con licencia MIT, es adecuado para integrar en pipelines de desarrollo y validar flujos conversacionales antes de escalar a modelos mayores.
- Despliegue en dispositivos edge con recursos limitados: las cuantizaciones Q2_K (1,8 GB) y Q3_K_S (2,0 GB) permiten ejecutar el modelo en hardware con poca memoria, como mini-PC o dispositivos embebidos compatibles con llama.cpp.
- Generacion de texto en entornos con requisitos de privacidad: al ejecutarse localmente, los datos no salen del dispositivo, lo que encaja en escenarios donde no se permite enviar informacion a APIs externas.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes de cuantizacion, lo que permite medir el compromiso entre calidad y tamano para un mismo modelo base en tareas de generacion.
- Integracion en herramientas compatibles con GGUF: el formato permite usar el modelo en clientes como Ollama, llama.cpp o interfaces que consumen GGUF, facilitando su incorporacion en flujos de trabajo existentes.
- Fine-tuning posterior o experimentacion academica: la licencia MIT y el modelo base en safetensors permiten reentrenar o adaptar el modelo para tareas especificas en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,8 GB con Q2_K, 2,6 GB con Q4_K_M, 3,3 GB con Q6_K, 4,2 GB con Q8_0 y 7,8 GB con f16 (tamanos de archivo del repositorio; la VRAM real anade overhead de contexto y runtime).
- GPU recomendadas: no disponible en la documentacion. Por tamano, el modelo cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 (8 GB) o RTX 4090 (24 GB) con cuantizaciones Q4_K_M o superiores.
- Cabe en consumer GPU: si, en la mayoria de GPUs con 4 GB o mas de VRAM usando cuantizaciones Q4_K_M o inferiores; las cuantizaciones f16 requieren ~8 GB.
- Opciones de despliegue: llama.cpp, Ollama (etiqueta "ollama"), y cualquier runtime compatible con GGUF. El modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales frente a alternativas de tamano similar en la familia Phi.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ThoxPhi-3.8B-GGUF | ~3,8B | no disponible | MIT | GGUF | Cuantizaciones estaticas Q2_K a f16; solo ingles |
| Phi-3-mini (Microsoft) | ~3,8B | 128K (segun documentacion publica de Phi-3) | MIT | safetensors, GGUF | Modelo base de referencia de la familia Phi |
| Phi-3.5-mini (Microsoft) | ~3,8B | 128K (segun documentacion publica de Phi-3.5) | MIT | safetensors, GGUF | Version posterior de la familia Phi |

Nota: los datos de Phi-3-mini y Phi-3.5-mini provienen de conocimiento general de la familia Phi y no de la informacion proporcionada en esta busqueda; deben verificarse en las fichas oficiales. No se dispone de benchmarks de ThoxPhi-3.8B para comparar rendimiento.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- No se han publicado benchmarks, por lo que el rendimiento real en tareas de razonamiento, codigo o matematicas es desconocido.
- Riesgo de alucinacion: no cuantificado; al ser un modelo pequeno (~3,8B) ajustado por SFT, es esperable una tasa de alucinacion mayor que en modelos mayores, aunque no hay datos que lo confirmen.
- Sesgos conocidos: no documentados en la informacion disponible.
- Longitud de contexto: no disponible, lo que impide planificar casos de uso que requieran ventanas largas.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base y el dataset de SFT pueden tener condiciones adicionales no detalladas en esta ficha; conviene revisar las fichas de Thox-ai/ThoxPhi-3.8B y Thox-ai/thox-factory-sft-v5.
- Las cuantizaciones Q2_K y Q3_K_S tienen calidad reducida; el propio autor recomienda Q4_K_S y Q4_K_M como opciones rapidas y recomendadas.
- No hay cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion, segun el README.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion comunitaria.
- El campo pipeline aparece como "no disponible", lo que puede complicar la integracion automatica en algunos flujos de transformers.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/ThoxPhi-3.8B-GGUF
- Modelo base: https://huggingface.co/Thox-ai/ThoxPhi-3.8B
- Dataset de SFT: https://huggingface.co/datasets/Thox-ai/thox-factory-sft-v5
- Pagina de descargas del autor: https://hf.tst.eu/model#ThoxPhi-3.8B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
