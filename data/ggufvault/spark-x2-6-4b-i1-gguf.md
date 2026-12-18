# ggufvault/Spark-X2.6-4B-i1-GGUF

## Resumen

Spark-X2.6-4B-i1-GGUF es la versión cuantizada en formato GGUF del modelo XHToken/Spark-X2.6-4B, publicada por el usuario ggufvault. Se trata de un modelo de lenguaje causal de 4.112.079.360 parámetros (aproximadamente 4,11B) con arquitectura Spark2_5ForCausalLM y una ventana de contexto máxima de 1.048.576 tokens (1024K), orientado a generación de texto conversacional. El modelo base fue desarrollado por XHToken y esta ficha cubre la variante cuantizada con cuantizaciones no lineales de tipo iMatrix (IQ4_NL, IQ4_XS, IQ3_M).

La relevancia de esta publicación radica en que permite ejecutar localmente un modelo de 4B con contexto de un millón de tokens en hardware de consumo, mediante llama.cpp, Ollama, LM Studio, Jan o Open WebUI. La cuantización se realizó con llama.cpp y una corpus de calibración híbrido (bartowski_v6) que combina chat multi-turno, tool calling, razonamiento matemático y código, con protección de tensores de salida y embeddings en Q8_0.

La licencia es Apache 2.0 y los idiomas declarados son inglés (en) y chino (zh). El repositorio ocupa 7,2 GB y en el momento de la consulta registra 894 descargas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Spark2_5ForCausalLM (transformer causal) |
| Parametros totales | 4.112.079.360 (~4,11B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.048.576 tokens (1024K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M disponibles en repositorio separado |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Spark2_5ForCausalLM, un transformer causal con 4,11B de parámetros y una ventana de contexto declarada de 1.048.576 tokens. El repositorio cuantizado no proporciona detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO; estos datos no están disponibles en la información proporcionada.

La cuantización se generó con llama.cpp usando cuantizaciones no lineales IQ* (iMatrix) con protección de tensores de salida y embeddings en Q8_0. La calibración empleó el corpus bartowski_v6 (GGUFVault v6 Hybrid, que mezcla chat, tool calling, código y cadena de pensamiento), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Los parámetros de calibración fueron `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibración). El perfil de cuantización es tensor-protected (`sota_protect`, corpus de referencia `bartowski_v6`).

El chat template Jinja2 se copia del tokenizador base (4.766 caracteres, compatible con `--jinja`) e incluye soporte para un canal de razonamiento con `thinking_effort` configurable (`low` o `high`) y para herramientas (tools) en el prompt de sistema.

## Capacidades

- Generación de texto conversacional multi-turno con contexto muy largo (hasta 1.048.576 tokens).
- Modo de razonamiento con esfuerzo configurable (`thinking_effort` en `low` o `high`) mediante etiquetas think en el chat template.
- Soporte de tool calling / function calling: el chat template acepta un bloque `tools` con definiciones de funciones en JSON.
- Capacidades multilingües limitadas a inglés y chino.
- Compatibilidad con endpoints y runtimes de inferencia local (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).
- No se declaran capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto extenso gracias a su ventana de 1.048.576 tokens, manteniendo el hilo de conversaciones largas sin truncar historial.
- Asistentes locales con tool calling: al aceptar definiciones de herramientas en el prompt de sistema, puede integrarse en flujos donde el modelo decide invocar funciones (consultas a APIs, búsquedas, cálculos) en un entorno de escritorio con Ollama o LM Studio.
- Análisis de documentos extensos: con 1024K de contexto, es adecuado para resumir, extraer información o responder preguntas sobre documentos largos en inglés o chino sin fragmentación previa.
- Razonamiento matemático y de cadena de pensamiento: el modo `thinking_effort=high` permite activar un canal de razonamiento explícito para problemas de matemáticas o lógica, útil en entornos donde se requiere trazabilidad del razonamiento.
- Generación y asistencia de código en local: la calibración incluyó instrucciones de código Python, por lo que el modelo puede usarse como asistente de programación en entornos sin conexión o con requisitos de privacidad.
- Despliegue en estaciones de trabajo sin GPU dedicada: al estar cuantizado en IQ4_NL/IQ4_XS/IQ3_M, puede ejecutarse en CPU con llama.cpp para prototipado y pruebas de concepto.
- Chat conversacional en chino e inglés: para aplicaciones bilingües que requieran ambos idiomas sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio únicamente documenta los parámetros de calibración de la cuantización (corpus bartowski_v6, 40 chunks de 512 tokens), sin métricas de evaluación como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa 7,2 GB, por lo que los archivos IQ4_NL/IQ4_XS/IQ3_M individuales serán de menor tamaño (orientativamente entre 2 y 3 GB para un modelo de 4,11B en 4 y 3 bits).
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no se especifica; por el tamaño de los archivos cuantizados, es plausible su ejecución en GPU de consumo con 6-8 GB de VRAM, aunque no hay confirmación en la model card.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (mencionados explícitamente).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada para establecer una comparación cuantitativa con modelos de la misma categoría.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Spark-X2.6-4B-i1-GGUF (esta ficha) | 4,11B | 1.048.576 | apache-2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) |
| Spark-X2.6-4B-GGUF | 4,11B | 1.048.576 | apache-2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |
| XHToken/Spark-X2.6-4B (base) | 4,11B | 1.048.576 | apache-2.0 | Pesos originales (transformers) |
| XHToken/Spark-X2.6-4B-Base | no disponible | no disponible | no disponible | Pesos base |

No se han identificado en la información proporcionada otros modelos comparables de terceros con los que contrastar rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card; al estar entrenado principalmente en inglés y chino, el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación: no se proporciona información sobre mitigaciones; como todo modelo generativo, existe riesgo de generar contenido incorrecto, especialmente en contextos muy largos.
- Limitaciones de contexto o idioma: el contexto máximo declarado es de 1.048.576 tokens, pero no hay datos sobre degradación del rendimiento en ventanas extremas; los idiomas soportados se limitan a inglés y chino.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, el modelo base y el repositorio cuantizado deben cumplir las condiciones de la licencia Apache 2.0.
- Caveats para producción: el repositorio es una cuantización de terceros (ggufvault), no la publicación oficial del modelo base; la calidad de la cuantización depende del corpus de calibración y del perfil `sota_protect`. El chat template requiere `--jinja` en llama.cpp para funcionar correctamente. No hay benchmarks publicados que validen el rendimiento tras la cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Spark-X2.6-4B-i1-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Linaje upstream (base): https://huggingface.co/XHToken/Spark-X2.6-4B-Base
- Cuantizaciones K-Quants estándar: https://huggingface.co/ggufvault/Spark-X2.6-4B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
