# KRAFTON/Raon-1-nano-litert-lm

## Resumen

Raon-1 nano es un modelo de lenguaje denso de 3,2 mil millones de parametros desarrollado por KRAFTON AI, la division de inteligencia artificial de la editora de videojuegos surcoreana KRAFTON. Este repositorio concreto contiene el paquete LiteRT-LM del modelo base KRAFTON/Raon-1-nano, es decir, una version cuantizada a 4 bits con GPTQ y activaciones en fp16, pensada para ejecucion en dispositivo (on-device) mediante el runtime LiteRT-LM de Google.

El modelo destaca por una arquitectura hibrida poco habitual en su rango de tamano: 24 capas de las cuales 18 son de atencion lineal (Raon Delta Attention) y solo 6 son de atencion completa (Gated MLA), lo que reduce drasticamente el coste de la cache KV. Ademas incorpora innovaciones propias como Raon-mHC (una variante simplificada de las manifold-constrained hyper-connections de DeepSeek) y embeddings por capa de 256 dimensiones. El modelo base soporta una ventana de contexto de 262.144 tokens, aunque esta version LiteRT-LM la recorta a 4.096 tokens.

La relevancia de esta ficha radica en que el bundle LiteRT-LM responde sin modo de razonamiento (thinking desactivado), lo que lo hace adecuado para inferencia de baja latencia en moviles y dispositivos embebidos, manteniendo la licencia Apache 2.0 del modelo original. Esta pensado principalmente para instrucciones, conversacion multi-turno y llamada de herramientas en coreano e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido (18 capas Raon Delta Attention + 6 capas Gated MLA), Raon-mHC con 4 flujos residuales, embeddings por capa de 256 dim, NoPE |
| Parametros totales | 3,2B (incluye tabla de embeddings por capa de 1,6B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens en este bundle LiteRT-LM (262.144 en el modelo base) |
| Tipos de cuantizacion | Pesos 4 bits GPTQ, activaciones fp16 |
| Idiomas soportados | Coreano e ingles (segun model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (bundle .litertlm); el modelo base ofrece safetensors, GGUF y MLX |
| Tamano del repositorio | 3,9 GB |
| Capas | 24 |
| Dimension oculta | 1.536 |
| Cabezas de atencion | 16 (RDA) / 32 (Gated MLA) |
| Dimension de cabeza | 128 (RDA) / 192 QK y 128 V (Gated MLA) |
| FFN intermedio | 6.144, SwiGLU |
| Vocabulario | 259.840 tokens |
| LM head | Atado con el embedding de entrada |

## Arquitectura y entrenamiento

Raon-1 nano usa una arquitectura densa de 24 capas con atencion hibrida: 18 capas de Raon Delta Attention (atencion lineal con regla delta, puertas separadas de borrado y escritura y estado recurrente de tamano fijo) y 6 capas de Gated MLA (Multi-head Latent Attention con rango LoRA de 512 para query y KV). Esta combinacion mantiene solo una cache KV pequena en las capas MLA (aproximadamente 7 KiB por token en BF16), lo que abarata enormemente el contexto largo frente a un transformer convencional. El modelo no usa codificacion posicional (NoPE).

Entre las innovaciones tecnicas destacan Raon-mHC, que reduce el coste computacional de las manifold-constrained hyper-connections de DeepSeek acelerando el entrenamiento, y los embeddings por capa: cada capa dispone de un embedding propio de 256 dimensiones que ajusta la salida de su MLP antes de propagarla. El vocabulario es muy amplio (259.840 tokens), coherente con el soporte de coreano e ingles. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; la model card no los detalla. El bundle LiteRT-LM aplica cuantizacion GPTQ de 4 bits sobre los pesos del modelo base y mantiene activaciones en fp16.

## Capacidades

- Generacion de texto e instrucciones en coreano e ingles.
- Conversacion multi-turno con contexto de hasta 4.096 tokens en este bundle.
- Llamada de herramientas (tool calling / function calling), segun los ejemplos de la model card.
- Razonamiento agentico y de varios pasos (la model card incluye ajustes de muestreo especificos para tareas agenticas y de codigo).
- Modo de razonamiento (etiquetas think) en el modelo base; este bundle LiteRT-LM responde sin thinking.
- Generacion de codigo (mencionada en los ajustes de muestreo recomendados).
- Inferencia en dispositivo sin conexion gracias al runtime LiteRT-LM.
- No se documentan capacidades de vision ni de audio.

## Casos de uso

- Asistentes en dispositivo movil: el bundle LiteRT-LM de 3,9 GB y 4 bits permite ejecutar un LLM de 3,2B en telefonos y tablets sin conexion, gestionando conversaciones de hasta 4.096 tokens con baja latencia.
- Atencion al cliente automatizada en coreano e ingles: el modelo mantiene contexto multi-turno y sigue instrucciones, adecuado para chatbots integrados en apps nativas.
- Agente de llamada de herramientas en apps moviles: puede invocar funciones del sistema (calendario, busqueda, APIs internas) mediante function calling, con los parametros de muestreo agenticos recomendados (temperatura 1.0, presence penalty 0.0).
- Generacion de codigo asistida en IDE o editor local: el modelo soporta tareas de codigo y puede integrare en asistentes de programacion que corren en el portatil del desarrollador.
- Traduccion y asistencia bilingue coreano-ingles: su vocabulario de 259.840 tokens y el entrenamiento en ambos idiomas lo hacen util para herramientas de traduccion y redaccion.
- Procesamiento de documentos y Q&A sobre texto: con 4.096 tokens de contexto puede resumir correos, articulos o contratos de longitud moderada en local.
- Prototipado rapido de agentes: al ser Apache 2.0 y no requerir solicitud de acceso, sirve para experimentar con pipelines agenticos en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card referencia una imagen de resultados de benchmarks (benchmark-results.svg) pero no incluye los valores en texto, por lo que no se pueden reproducir cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB con pesos de 4 bits y activaciones fp16 (el repositorio ocupa 3,9 GB, incluyendo metadatos y posible overhead del bundle).
- GPU recomendadas: cualquier GPU consumer moderna con al menos 4 GB de VRAM; el modelo base tambien se distribuye en GGUF para CPU, Apple silicon, NVIDIA y AMD, y en MLX para Apple silicon.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y en chips Apple M-series.
- Opciones de despliegue: LiteRT-LM (objetivo principal de este bundle), ademas de Transformers, vLLM, llama.cpp y MLX para el modelo base.
- Latencia y throughput estimados: no disponibles; dependen del dispositivo y del runtime LiteRT-LM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| Raon-1 nano (LiteRT-LM) | 3,2B denso | 4.096 (bundle) / 262.144 (base) | Apache 2.0 | LiteRT-LM, GGUF, MLX, safetensors | Hibrido RDA + MLA, bilingue coreano-ingles |
| Qwen2.5-3B | 3,1B denso | 32.768 | Apache 2.0 | safetensors, GGUF | Multilingue amplio, sin atencion hibrida |
| Llama 3.2 3B | 3,2B denso | 131.072 | Llama 3.2 Community License | safetensors, GGUF | Restricciones de licencia para uso comercial a gran escala |
| Gemma 2 2B | 2,6B denso | 8.192 | Gemma Terms of Use | safetensors, GGUF | Requiere aceptacion de terminos |

La comparativa se basa en caracteristicas publicas de cada familia; no se dispone de resultados de benchmarks comparativos del Raon-1 nano en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto reducido en este bundle: solo 4.096 tokens frente a los 262.144 del modelo base, lo que limita tareas de contexto largo.
- Sin modo de razonamiento: el bundle LiteRT-LM responde sin thinking, por lo que pierde la capacidad de razonamiento extendido del modelo base.
- Idiomas limitados: solo coreano e ingles segun la model card; el rendimiento en castellano no esta garantizado ni documentado.
- Riesgo de alucinacion: como todo LLM de 3,2B, puede generar informacion falsa o inventar hechos, especialmente en tareas de conocimiento abierto.
- Sesgos: no se documentan evaluaciones de sesgo; al entrenarse principalmente en coreano e ingles puede reflejar sesgos culturales de esos datos.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero el bundle hereda las limitaciones tecnicas del runtime LiteRT-LM.
- Dependencia del runtime: el formato LiteRT-LM requiere el runtime correspondiente; para otros entornos conviene usar el modelo base en GGUF, MLX o safetensors.
- No hay informacion sobre datos de entrenamiento, RLHF ni evaluaciones de seguridad, lo que dificulta auditar su comportamiento en produccion.

## Enlaces

- Hugging Face (este bundle): https://huggingface.co/KRAFTON/Raon-1-nano-litert-lm
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Organizacion KRAFTON en Hugging Face: https://huggingface.co/KRAFTON
- Web de KRAFTON AI: https://krafton.ai/en/
- Playground de Raon: https://raon-console.krafton.ai/playground/guest
- Cuenta de X de KRAFTON AI: https://x.com/Krafton_AI
- Discord de la comunidad: https://discord.gg/sDG7mmZPnc
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
