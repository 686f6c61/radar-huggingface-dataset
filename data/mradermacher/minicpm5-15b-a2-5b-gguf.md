# mradermacher/MiniCPM5-15B-A2.5B-GGUF

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por OpenBMB, del que esta ficha describe la version cuantizada en formato GGUF publicada por mradermacher. El modelo original cuenta con 15.002.556.640 parametros totales (unos 15.000 millones) y activa aproximadamente 2.500 millones por token, segun indica el propio nombre del modelo. Esta orientado a generacion de texto, contexto largo, tool calling y despliegue en dispositivos de borde (edge-ai), lo que lo posiciona como una alternativa eficiente para inferencia local sin renunciar a una ventana de contexto amplia.

La relevancia de esta publicacion radica en que mradermacher ofrece una bateria completa de cuantizaciones estaticas GGUF (desde Q2_K hasta Q8_0), lo que permite ejecutar el modelo en hardware de consumo mediante llama.cpp u Ollama. El repositorio ocupa 102,5 GB en total, aunque cada fichero individual de cuantizacion pesa entre 5,7 GB (Q2_K) y 16,1 GB (Q8_0), de modo que las variantes de 4 bits caben en GPUs consumer de 8-12 GB de VRAM.

El modelo base esta publicado bajo licencia Apache 2.0, lo que facilita su uso comercial, y se entreno sobre un conjunto de datasets de OpenBMB que incluyen Ultra-FineWeb, UltraData-Math, UltraData-Code y datos especificos de SFT y RL para agentes. Los idiomas declarados en la model card son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en transformer, segun la etiqueta `moe` de la model card |
| Parametros totales | 15.002.556.640 (15,0 mil millones) |
| Parametros activos | Aproximadamente 2.500 millones (deducido del nombre A2.5B) |
| Longitud de contexto | no disponible (la model card solo indica la etiqueta `long-context` sin cifra concreta) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); variantes imatrix en el repo i1-GGUF |
| Idiomas soportados | Ingles y chino (segun el campo `language` de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado por mradermacher); pesos originales en safetensors en el repo base |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts con 15.000 millones de parametros totales y unos 2.500 millones activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. La model card no detalla el numero de expertos, la estrategia de enrutamiento ni la longitud exacta de contexto, aunque las etiquetas `long-context`, `on-device` y `edge-ai` sugieren un diseno optimizado para eficiencia y ventanas de contexto amplias.

El entrenamiento se realizo sobre datasets publicos de OpenBMB: Ultra-FineWeb, UltraX-Preview y Ultra-FineWeb-L3 para datos web, UltraData-Math y UltraData-Code para dominios especializados, y UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609 para las fases de ajuste supervisado y aprendizaje por refuerzo orientadas a agentes y tool calling. La model card no especifica el numero total de tokens de entrenamiento ni los detalles del pipeline de RLHF/DPO. La publicacion de mradermacher es una conversion a GGUF de los pesos originales, sin reentrenamiento.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y matematicas, respaldado por el dataset UltraData-Math.
- Generacion de codigo, respaldado por UltraData-Code.
- Tool calling y function calling, con datasets SFT especificos para agentes (UltraData-SFT-Agent-2609).
- Razonamiento multi-paso y flujos de agente, con datos de RL para agentes (UltraData-RL-2609).
- Soporte de contexto largo (etiqueta `long-context`), aunque sin cifra publica de ventana.
- Optimizado para despliegue en dispositivo (on-device / edge-ai) gracias a su reducido numero de parametros activos.
- Compatible con endpoints (etiqueta `endpoints_compatible`).

## Casos de uso

- Asistente local en portatil o estacion de trabajo: con la cuantizacion Q4_K_M (9,2 GB) el modelo puede ejecutarse en una GPU consumer de 12 GB o incluso en CPU con llama.cpp, ofreciendo un asistente conversacional privado sin conexion.
- Tool calling en agentes automatizados: los datos de SFT y RL orientados a agentes permiten integrar el modelo en pipelines que invocan APIs externas, consultan bases de datos o ejecutan funciones, con un coste de inferencia bajo gracias a los 2.500 millones de parametros activos.
- Generacion de codigo en entornos con recursos limitados: la cuantizacion Q5_K_M (10,8 GB) permite autocompletado y generacion de fragmentos de codigo en IDE locales, aprovechando el entrenamiento sobre UltraData-Code.
- Razonamiento matematico y resolucion de problemas: util para tutoria automatica o verificacion de calculos en aplicaciones educativas, apoyado en UltraData-Math.
- Procesamiento de documentos largos: la etiqueta de contexto largo sugiere su uso para resumir o extraer informacion de documentos extensos, aunque conviene validar empiricamente la ventana real soportada.
- Despliegue en dispositivos de borde: la etiqueta `edge-ai` y el bajo numero de parametros activos lo hacen candidato para asistentes embebidos en hardware con VRAM limitada, usando cuantizaciones Q2_K o Q3_K.
- Atencion al cliente multilingue (anglo-chino): conversaciones multi-turno en ingles y chino con contexto largo y bajo coste por token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de mradermacher no incluye tablas de MMLU, HumanEval, GSM8K ni metricas equivalentes, y el repositorio base no aporta cifras en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (tamano del fichero, sin contar overhead de contexto): Q2_K 5,7 GB; Q3_K_S 6,7 GB; Q3_K_M 7,3 GB; Q3_K_L 7,9 GB; IQ4_XS 8,2 GB; Q4_K_S 8,7 GB; Q4_K_M 9,2 GB; Q5_K_S 10,5 GB; Q5_K_M 10,8 GB; Q6_K 12,4 GB; Q8_0 16,1 GB. A estos valores hay que sumar la memoria para la cache KV, que depende de la longitud de contexto efectiva.
- GPUs recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para cuantizaciones Q4-Q5; RTX 4090 24 GB para Q6_K y Q8_0 con contexto amplio; A100 o H100 para despliegues de alta concurrencia o contexto maximo.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o mas con cuantizaciones Q2-Q4; las variantes Q5-Q6 requieren 12-16 GB; Q8_0 requiere 16 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; para los pesos originales en safetensors, vLLM o TGI (no confirmado en la informacion disponible).
- Latencia y throughput: no disponibles. Al activar solo unos 2.500 millones de parametros por token, se espera un throughput superior al de un modelo denso de 15.000 millones, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (esta ficha, GGUF) | 15,0 mil millones | ~2,5 mil millones | no disponible | Apache 2.0 | GGUF |
| MiniCPM5-15B-A2.5B (original, safetensors) | 15,0 mil millones | ~2,5 mil millones | no disponible | Apache 2.0 | safetensors |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la informacion proporcionada que permitan una comparacion cuantitativa fiable. La unica comparacion directa posible es entre la version GGUF y el modelo base original, que comparten arquitectura y licencia.

## Limitaciones y advertencias

- Idiomas limitados: la model card solo declara ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- Longitud de contexto sin cifra publica: la etiqueta `long-context` no especifica el numero de tokens, por lo que debe validarse empiricamente antes de usarlo en produccion con documentos largos.
- Riesgo de alucinacion: como todo modelo generativo, puede producir contenido factualmente incorrecto, especialmente en dominios no cubiertos por sus datos de entrenamiento.
- Sesgos: no se documentan evaluaciones de sesgo; los datasets web (Ultra-FineWeb) pueden introducir sesgos linguisticos y culturales.
- Perdida de calidad por cuantizacion: las variantes Q2_K y Q3_K_S reducen la precision; mradermacher recomienda Q4_K_S o Q4_K_M como equilibrio entre velocidad y calidad, y Q6_K como alta calidad.
- Overhead de memoria: los tamanos de fichero no incluyen la cache KV; con contexto largo la VRAM necesaria puede superar ampliamente el tamano del modelo.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento originales de OpenBMB, no detalladas en la informacion disponible.
- La model card de mradermacher es una ficha de cuantizacion: no incluye informacion sobre seguridad, evaluaciones de alineamiento ni limitaciones especificas del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/MiniCPM5-15B-A2.5B-GGUF
- Modelo base original: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/MiniCPM5-15B-A2.5B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#MiniCPM5-15B-A2.5B-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
