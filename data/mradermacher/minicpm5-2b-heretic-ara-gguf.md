# mradermacher/MiniCPM5-2B-heretic-ara-GGUF

## Resumen
MiniCPM5-2B-heretic-ara-GGUF es la version cuantizada en formato GGUF del modelo fesfes1/MiniCPM5-2B-heretic-ara, una variante "abliterated" (descensurada) de la familia MiniCPM5 de 2B de parametros, orientada a generacion de texto en dispositivo y contextos largos. La cuantizacion la publica mradermacher, que ofrece un abanico de 12 variantes GGUF desde Q2_K (1,1 GB) hasta f16 (5,1 GB), facilitando su despliegue en hardware de consumo.

El modelo base se apoya en la arquitectura MiniCPM5 (etiquetada como llama en los metadatos) y se presenta como compatible con tool calling y uso en edge AI. Su licencia Apache 2.0 permite uso comercial. Los idiomas declarados son ingles y chino, y no se proporcionan datos de contexto maximo ni de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo MiniCPM5 (etiqueta llama en metadatos) |
| Parametros totales | 2.516.756.480 (~2,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (etiqueta long-context) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
La informacion disponible indica que el modelo base pertenece a la familia MiniCPM5 de openbmb, con arquitectura transformer y etiqueta "llama" en los metadatos del repositorio. La variante "heretic-ara" procede de un proceso de abliteration (eliminacion de direcciones de rechazo) aplicado sobre el modelo original, lo que produce una version descensurada. No se detallan en la informacion proporcionada el numero de capas, dimensiones de atencion, mecanismos de atencion ni innovaciones tecnicas concretas.

Los datasets listados en la model card incluyen openbmb/Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609, lo que sugiere un entrenamiento en fases de preentrenamiento, SFT y RL. No se especifica el volumen de tokens ni la composicion exacta del dataset.

## Capacidades
- Generacion de texto conversacional en ingles y chino.
- Soporte de tool calling / function calling (etiqueta tool-calling).
- Capacidad de contexto largo (etiqueta long-context), aunque la longitud concreta no esta disponible.
- Orientado a despliegue en dispositivo y edge AI (etiquetas on-device, edge-ai).
- Variante descensurada/abliterated que reduce los rechazos del modelo original.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso
- Asistente local en dispositivo: el modelo cabe en 1,1-2,8 GB segun cuantizacion, por lo que puede ejecutarse en portatiles, mini-PCs o moviles con llama.cpp u Ollama para conversaciones privadas sin conexion.
- Automatizacion de agentes con tool calling: la etiqueta tool-calling permite integrarlo en pipelines que invocan funciones externas (APIs, calculadoras, busquedas) en flujos multi-paso.
- Procesamiento de documentos largos: la etiqueta long-context lo hace adecuado para resumen o extraccion sobre textos extensos, aunque la ventana exacta debe verificarse en el modelo base.
- Generacion de codigo asistida en entornos con recursos limitados: el modelo puede completar fragmentos o explicar codigo en local sin depender de la nube.
- Chatbots de atencion al cliente en ingles o chino: su tamano reducido permite baja latencia y despliegue en servidores modestos.
- Prototipado rapido de aplicaciones NLP: las multiples cuantizaciones permiten ajustar el equilibrio calidad/memoria en funcion del hardware disponible.
- Investigacion sobre modelos descensurados: util para estudiar el efecto de la abliteration en el comportamiento del modelo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 1,5-2 GB con Q4_K_M (1,7 GB de pesos mas overhead); ~3 GB con Q8_0; ~5,5 GB con f16.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090 o superiores para mayor throughput; A100/H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas, y tambien en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (con soporte GGUF), TGI (segun compatibilidad), transformers con el modelo base.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM5-2B-heretic-ara-GGUF | ~2,5B | no disponible | Apache 2.0 | GGUF | Variante descensurada cuantizada |
| MiniCPM5-2B (base) | ~2,5B | no disponible | Apache 2.0 | safetensors | Modelo original sin abliteration |
| Qwen2.5-1.5B / 3B | 1,5B / 3B | 32K (segun version) | Apache 2.0 | safetensors, GGUF | Alternativa multilingue popular |
| Llama 3.2 1B / 3B | 1B / 3B | 128K | Llama 3.2 Community | safetensors, GGUF | Alternativa de Meta |

Nota: los datos de contexto y rendimiento de los modelos comparados no se han verificado en la informacion proporcionada; se incluyen como referencia general de categoria.

## Limitaciones y advertencias
- La abliteration reduce los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido inapropiado o danino; no es recomendable en produccion sin filtros adicionales.
- Riesgo de alucinacion inherente a modelos de 2B de parametros; la precision factica sera limitada.
- Idiomas soportados solo ingles y chino; el rendimiento en castellano no esta garantizado.
- La longitud de contexto exacta no esta documentada en la informacion disponible.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan notablemente la calidad; se recomienda Q4_K_M o superior para uso real.
- Aunque la licencia Apache 2.0 permite uso comercial, el proceso de abliteration puede conllevar implicaciones legales o eticas que el usuario debe evaluar.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria.

## Enlaces
- Hugging Face (GGUF): https://huggingface.co/mradermacher/MiniCPM5-2B-heretic-ara-GGUF
- Modelo base: https://huggingface.co/fesfes1/MiniCPM5-2B-heretic-ara
- Pagina de conveniencia de mradermacher: https://hf.tst.eu/model#MiniCPM5-2B-heretic-ara-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
