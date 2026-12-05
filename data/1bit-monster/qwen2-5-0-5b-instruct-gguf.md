# 1bit-MONSTER/Qwen2.5-0.5B-Instruct-GGUF

## Resumen

Este repositorio es un espejo (mirror) del archivo GGUF Q4_K_M publicado originalmente por Qwen para su modelo Qwen2.5-0.5B-Instruct. El autor, 1bit-MONSTER, no ha cuantizado ni convertido los pesos: se limita a re-alojar los bytes de Qwen en una revision concreta y a anadir mediciones de rendimiento propias sobre hardware Strix Halo (AMD Ryzen AI Max+ 395 con Radeon 8060S) usando su motor de inferencia basado en llama.cpp.

El modelo subyacente es un transformer decoder-only de la familia Qwen2.5 en su variante Instruct, con 630.167.424 parametros totales (aproximadamente 0,63 mil millones) y una ventana de contexto nativa de 32.768 tokens. Es un modelo conversacional de proposito general, disenado para instrucciones, con soporte declarado de tool calling y capacidades multilingues en la familia Qwen2.5.

La relevancia de este repositorio es doble: por un lado, ofrece un artefacto GGUF listo para usar con llama.cpp en entornos de bajos recursos; por otro, incluye una advertencia explicita del propio autor de que la cuantizacion Q4_K_M no alcanza su umbral de calidad interno (87,1 % de coincidencia top-1 frente a BF16, con un umbral declarado del 95 %), recomendando Q8_0 o superior para uso sensible a la calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5) |
| Parametros totales | 630.167.424 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (nativo de Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | Q4_K_M en este repositorio; el repositorio oficial de Qwen ofrece otras variantes GGUF |
| Idiomas soportados | no disponible en esta ficha (la familia Qwen2.5 declara soporte multilingue, sin listado detallado aqui) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `qwen2.5-0.5b-instruct-q4_k_m.gguf`) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-0.5B-Instruct es un transformer decoder-only denso con atencion causal estandar, normalizacion RMSNorm, activacion SwiGLU y sesgos QKV, siguiendo el diseno habitual de la familia Qwen2.5. Al tratarse de un espejo, este repositorio no aporta informacion adicional sobre el entrenamiento: no se detallan en la model card el numero de tokens de preentrenamiento, la composicion del dataset ni las etapas de alineacion (SFT, RLHF o DPO) del modelo original.

La unica innovacion tecnica documentada en este repositorio es de infraestructura, no de modelado: el autor publica mediciones reproducibles del archivo Q4_K_M sobre el motor 1bit (ruta llama.cpp GGUF) en un AMD Ryzen AI Max+ 395 con GPU integrada Radeon 8060S, usando `llama-bench -p 512 -n 128 -r 3` con `--device HRX0 -ngl 99`. Ademas, incluye una evaluacion de degradacion por cuantizacion: 87,1 % de coincidencia top-1 y KLD medio de 0,0544 frente al BF16 del modelo base, sobre 16 ventanas de 512 tokens de wikitext-2 en CPU (fecha 2026-11-29).

## Capacidades

- Generacion de texto conversacional multi-turno, con formato de chat instruct.
- Razonamiento basico y respuesta a instrucciones de complejidad baja o media, acorde a su tamano de 0,63B parametros.
- Generacion de codigo y matematicas elementales; sin datos de benchmark publicados en este repositorio.
- Soporte de tool calling / function calling heredado de la familia Qwen2.5-Instruct (no verificado de forma independiente en esta ficha).
- Capacidades multilingues declaradas por la familia Qwen2.5; el listado concreto de idiomas no esta disponible en la informacion proporcionada.
- Sin capacidades de vision ni audio: es un modelo exclusivamente de texto.
- Sin modo de razonamiento extendido (thinking mode) documentado.

## Casos de uso

- Clasificacion y enrutado de intenciones en pipelines ligeros: con 0,63B parametros y un GGUF Q4_K_M de aproximadamente 0,5 GB, puede ejecutarse en CPU o GPU integrada para etiquetar consultas entrantes antes de derivarlas a un modelo mayor.
- Prototipado rapido de asistentes conversacionales: sirve para validar prompts, plantillas de chat y flujos multi-turno en local antes de escalar a modelos de mayor tamano, con contexto suficiente (32.768 tokens) para conversaciones largas.
- Generacion de texto en dispositivos de borde: su huella reducida permite desplegarlo en mini-PC, portatiles o placas con GPU integrada mediante llama.cpp u Ollama, sin depender de la nube.
- Tareas de extraccion y resumen de documentos cortos: resumir correos, actas o fragmentos de documentacion tecnica donde la latencia importa mas que la profundidad de razonamiento.
- Educacion y demos interactivas: el throughput medido (294 tok/s en generacion y 11.679 tok/s en prefill sobre Strix Halo) permite respuestas casi instantaneas en entornos de demostracion o aula.
- Filtrado y preprocesado en pipelines de datos: normalizacion, reformateo y limpieza de texto a gran escala donde el coste por token es el factor dominante.
- Base para experimentos de cuantizacion: util como referencia para comparar calidad y velocidad entre Q4_K_M, Q8_0 y BF16 en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo incluye metricas de rendimiento y de fidelidad de cuantizacion:

| Metrica | Valor | Entorno |
|---|---|---|
| Coincidencia top-1 vs BF16 | 87,1 % | 16 x 512 tokens wikitext-2, CPU, 2026-11-29 |
| KLD medio vs BF16 | 0,0544 | mismo experimento |
| Umbral de calidad declarado por el autor | 95 % | criterio interno de 1bit-MONSTER |
| Prefill pp512 | 11.679 ± 52 tok/s | Ryzen AI Max+ 395, Radeon 8060S, llama.cpp build 5776842df |
| Generacion tg128 | 294 ± 1,7 tok/s | mismo entorno |
| Prefill pp512 (backend Vulkan, retirado) | 14.483 tok/s | medicion de 2026-09 |
| Generacion tg128 (backend Vulkan, retirado) | 348 tok/s | medicion de 2026-09 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,5 GB para el archivo Q4_K_M; en torno a 1 GB para una variante Q8_0 del mismo modelo.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre; el autor valida explicitamente AMD Ryzen AI Max+ 395 con Radeon 8060S mediante el backend HRX.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU discreta o integrada moderna (GTX 1050 Ti, RTX 3050, RX 6400, iGPU Radeon 780M/8060S, Apple Silicon).
- Opciones de despliegue: llama.cpp (ruta usada por el autor), Ollama, servidores compatibles con la API de OpenAI (`endpoints_compatible` en los tags), y el motor 1bit mediante `1bit serve -m qwen2.5-0.5b-instruct-q4_k_m.gguf --device hrx`.
- Latencia y throughput: 294 tok/s de generacion y 11.679 tok/s de prefill en Strix Halo con `-ngl 99`; en CPU convencional el throughput sera sustancialmente menor, aunque el modelo sigue siendo viable por su tamano.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct (BF16) | 0,63B | 32.768 | Apache 2.0 | Hugging Face oficial | Referencia de calidad; requiere mas memoria |
| Qwen2.5-0.5B-Instruct-GGUF (Qwen) | 0,63B | 32.768 | Apache 2.0 | Hugging Face oficial | Mismo archivo Q4_K_M que este espejo, sin mediciones propias |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Apache 2.0 | Hugging Face oficial | Mayor calidad a costa de ~3x memoria |
| Llama 3.2 1B Instruct | 1,24B | 128.000 | Llama 3.2 Community License | Meta / Hugging Face | Contexto mayor, licencia con restricciones de uso |

## Limitaciones y advertencias

- Calidad de cuantizacion por debajo del umbral del propio autor: 87,1 % de coincidencia top-1 frente al 95 % que exige para anunciar una cuantizacion; para uso sensible a la calidad recomienda Q8_0 o superior.
- Riesgo de alucinacion elevado: con 0,63B parametros, la fiabilidad factua es limitada y no debe usarse como fuente de verdad sin verificacion.
- Razonamiento y matematicas complejas fuera de su alcance; el modelo esta pensado para tareas ligeras.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; es esperable que herede los sesgos de los datos de entrenamiento de Qwen2.5.
- Idiomas: el listado concreto no esta disponible en esta ficha; conviene validar el rendimiento en castellano antes de desplegarlo en produccion.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero el espejo no anade garantias sobre los pesos originales.
- Repositorio de muy baja traccion (186 descargas, 0 likes): no hay senales de mantenimiento comunitario ni de validacion independiente de las mediciones.
- Las metricas de rendimiento provienen de una unica ventana en una maquina compartida, segun el propio autor; no deben extrapolarse a otros entornos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen2.5-0.5B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- GGUF oficial de Qwen: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF
- Revision espejada: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/tree/9217f5db79a29953eb74d5343926648285ec7e67
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Pagina de familias del autor: https://huggingface.co/1bit-MONSTER#families
