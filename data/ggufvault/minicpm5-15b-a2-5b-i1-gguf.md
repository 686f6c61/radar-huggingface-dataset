# ggufvault/MiniCPM5-15B-A2.5B-i1-GGUF

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de arquitectura MoE (mezcla de expertos) desarrollado por OpenBMB, distribuido en este repositorio como cuantizacion GGUF de tipo i1 (con matriz de importancia) por el usuario ggufvault. El modelo base cuenta con 15.000 millones de parametros totales, de los cuales solo 2.500 millones se activan por token, lo que permite un equilibrio entre capacidad y eficiencia computacional. Su ventana de contexto alcanza los 524.288 tokens, orientandolo a tareas de contexto largo y despliegue en dispositivos de borde.

La relevancia de esta ficha radica en que se trata de una cuantizacion IQ4_NL (4 bits no lineal con matriz de importancia) que reduce el peso del modelo a 8,74 GB, haciendolo apto para GPUs de consumo con alrededor de 10,6 GB de VRAM libre. Esto democratiza el acceso a un modelo MoE de 15B con contexto de 512K en hardware local, algo impensable hace pocos anos.

El modelo esta disenado para generacion de texto conversacional, soporte de tool calling y razonamiento multi-paso, con soporte nativo de ingles y chino. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, lo que lo convierte en una opcion atractiva para integraciones en produccion y prototipado rapido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPM5MoEForCausalLM (minicpm5_moe), transformer con mezcla de expertos |
| Parametros totales | 15.002.556.640 (15,00B) |
| Parametros activos | 2,5B (A2.5B) |
| Longitud de contexto | 524.288 tokens (512K) |
| Tipos de cuantizacion | IQ4_NL (i1, con imatrix); el repo incluye unicamente esta cuantizacion |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer con mezcla de expertos (MoE) bajo la clase `MiniCPM5MoEForCausalLM`. Con 15.000 millones de parametros totales y solo 2.500 millones activos por token, el modelo sigue el patron de eficiencia computacional propio de los MoE modernos: alta capacidad de representacion con coste de inferencia reducido. La ventana de contexto de 524.288 tokens sugiere el uso de tecnicas de atencion eficiente o extrapolacion de contexto, aunque la model card no detalla el mecanismo concreto.

Los datos de entrenamiento provienen de los datasets de OpenBMB: Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code y UltraData-SFT-2605. Esta composicion indica un entrenamiento en multiples fases que cubre texto web de alta calidad, matematicas, codigo y ajuste supervisado (SFT). No se especifica en la informacion disponible el numero total de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion de este repositorio utiliza una matriz de importancia (imatrix) calibrada con el corpus `bartowski_v6` (40 chunks) y una estrategia de proteccion de tensores denominada `sota_protect`, que preserva los tensores mas sensibles a la cuantizacion.

## Capacidades

- Generacion de texto conversacional multi-turno con formato ChatML.
- Razonamiento multi-paso y agentes: el modelo soporta flujos de razonamiento encadenado.
- Tool calling / function calling nativo mediante el bloque `<tools>` y las etiquetas `tool_call` en el prompt.
- Contexto largo de hasta 512K tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Capacidades matematicas y de codigo, respaldadas por los datasets UltraData-Math y UltraData-Code.
- Soporte multilingue limitado a ingles y chino.
- Optimizado para despliegue en dispositivo (on-device) y edge AI gracias a su bajo numero de parametros activos.
- Compatible con Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo (hasta 512K tokens) gracias a su ventana extendida, manteniendo el hilo de la conversacion y consultando historiales completos sin truncamiento.
- Generacion de codigo en produccion: con soporte de tool calling y entrenamiento en UltraData-Code, puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar pruebas unitarias, invocando herramientas externas mediante function calling.
- Analisis de documentos extensos: la ventana de 512K permite procesar informes, contratos o expedientes completos en una sola pasada, extrayendo resumenes y respuestas sobre el contenido sin necesidad de fragmentacion.
- Asistente de razonamiento en dispositivos de borde: con solo 2,5B parametros activos y cuantizacion IQ4_NL de 8,74 GB, puede ejecutarse en portatiles con GPU de consumo para tareas de asistencia local sin conexion.
- Agentes autonomos multi-paso: el soporte nativo de tool calling y el razonamiento encadenado permiten construir agentes que planifican, invocan APIs y sintetizan resultados en entornos controlados.
- Prototipado rapido en investigacion: la licencia Apache 2.0 y el formato GGUF facilitan experimentos locales con llama.cpp u Ollama sin costes de infraestructura en la nube.
- Generacion de contenido bilingue ingles-chino: util para equipos que trabajan con documentacion o soporte en ambos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10,6 GB minimos con la cuantizacion IQ4_NL (archivo de 8,74 GB mas overhead de contexto y KV cache).
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 4070 Ti Super (16 GB) para offload completo; A100 o H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4080) con offload total o parcial.
- Opciones de despliegue: llama.cpp (CLI y servidor compatible con OpenAI), Ollama, LM Studio, Jan, KoboldCpp y Open WebUI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del hardware y del numero de capas offloaded a GPU (`-ngl`).

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (este) | 15,00B | 2,5B | 512K | Apache 2.0 | GGUF / safetensors |
| Modelos MoE de 15B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas densas de ~7-8B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Idiomas limitados: solo ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad factual.
- La cuantizacion IQ4_NL introduce perdida de precision respecto al modelo base en safetensors; para tareas de alta exigencia se recomienda validar contra el modelo original.
- No se dispone de informacion sobre sesgos conocidos ni sobre evaluaciones de seguridad.
- El contexto maximo de 512K puede degradar el rendimiento y aumentar el consumo de memoria KV cache; en la practica se recomienda limitar `num_ctx` a 16K-32K para despliegues locales.
- Aunque la licencia es Apache 2.0 (permite uso comercial), conviene verificar las condiciones del modelo base en openbmb/MiniCPM5-15B-A2.5B por si existieran terminos adicionales no reflejados en esta ficha.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: cuantizacion de terceros sin validacion comunitaria extensa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/MiniCPM5-15B-A2.5B-i1-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Archivo de cuantizacion IQ4_NL: https://huggingface.co/ggufvault/MiniCPM5-15B-A2.5B-i1-GGUF/resolve/main/MiniCPM5-15B-A2.5B.i1-IQ4_NL.gguf
- Matriz de importancia: https://huggingface.co/ggufvault/MiniCPM5-15B-A2.5B-i1-GGUF/resolve/main/imatrix.dat
- llama.cpp: https://github.com/ggml-org/llama.cpp
