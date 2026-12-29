# ggufvault/granite-4.1-3b-base-GGUF

## Resumen

Granite 4.1 3B Base es un modelo de lenguaje de 3.400 millones de parámetros desarrollado por IBM, publicado como modelo base (sin instrucciones ni ajuste conversacional) bajo la familia Granite 4.1. La entrada analizada es una conversión a GGUF realizada por el usuario ggufvault a partir de `ibm-granite/granite-4.1-3b-base`, pensada para ejecución local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo emplea la arquitectura `GraniteForCausalLM` (transformer decoder-only) con una ventana de contexto de 131.072 tokens y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. Su relevancia práctica radica en ofrecer una ventana de contexto muy amplia para un tamaño de 3B, apto para GPU de consumo, con cuantizaciones estáticas K-Quants (Q8_0 a Q4_K_M) que caben desde ~2,8 GB de memoria.

Al tratarse de un checkpoint base, no incluye ajuste de instrucciones ni alineamiento conversacional; está orientado a fine-tuning posterior, evaluación de modelos y tareas de continuación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`GraniteForCausalLM`) |
| Parametros totales | 3.402.836.480 (~3,40B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticas); iQuants (IQ4_NL, IQ4_XS, IQ3_M, ...) en repositorio separado `ggufvault/granite-4.1-3b-base-i1-GGUF` |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado desde safetensors/BF16 del modelo base) |

Detalle de ficheros GGUF disponibles:

| Cuantizacion | Tamano | RAM/VRAM minima | Notas |
|---|---|---|---|
| Q8_0 | 3,62 GB | ~4,4 GB | Calidad maxima del repositorio |
| Q6_K | 2,87 GB | ~3,5 GB | Recomendada por el autor |
| Q5_K_M | 2,52 GB | ~3,1 GB | Recomendada por el autor |
| Q4_K_M | 2,18 GB | ~2,8 GB | ~4,85 bpw, opcion de uso diario |

## Arquitectura y entrenamiento

La entrada no documenta la arquitectura interna del modelo original ni los datos de preentrenamiento (tokens, composición del corpus, RLHF/DPO). Lo único confirmado es el identificador de arquitectura `GraniteForCausalLM`, propio de la familia Granite de IBM, y que se distribuye como modelo base sin ajuste por instrucciones.

El proceso de cuantización sí está documentado: conversión estática K-Quant mediante `llama.cpp` y un corpus de calibración denominado `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`; es decir, una mezcla estratificada de chat multi-turno, tool calling, razonamiento matemático y código. No se han publicado métricas de degradación de precisión tras la cuantización (perplexity o benchmarks) en la información disponible.

## Capacidades

- Generación de texto autoregresiva y continuación de texto (es la función principal de un checkpoint base).
- Base para fine-tuning supervisado y ajuste con instrucciones.
- Capacidad potencial de tool calling, código y matemáticas en función de los datos de ajuste posteriores que se apliquen (la calibración de la cuantización incluye dominios de código y GSM8K, no confirma capacidades del modelo).
- Ventana de contexto de 131.072 tokens, adecuada para procesamiento de documentos largos.
- No dispone de modo conversacional ni de plantilla de chat predefinida propia del checkpoint base; cualquier formato de prompt debe añadirse externamente.
- No se documentan capacidades de visión, audio, modo think ni razonamiento en varios pasos.

## Casos de uso

- Fine-tuning específico de dominio: al ser un modelo base Apache 2.0 de 3B con 131.072 tokens de contexto, es una base económica para ajustes supervisados en sectores regulados (sanidad, legal, financiero) donde se requiere controlar el corpus de entrenamiento.
- Continuación de texto y generación de codigo en local: con Q4_K_M (2,18 GB) puede ejecutarse en GPU de consumo para completar código o documentación sin salida a red, integrándose en flujos de IDE o scripts con llama.cpp.
- Procesamiento de documentos extensos: su ventana de 131.072 tokens permite tareas de resumen, extracción y clasificación sobre contratos o informes completos sin truncar, si bien hay que configurar `-c` en el servidor (llama-server admite al menos 32.768 en los ejemplos del autor).
- Prototipado de evaluación de cuantizaciones: el repositorio ofrece Q8_0 a Q4_K_M con el mismo corpus de calibración, lo que facilita medir la degradación por bit-width en pipelines de investigación.
- Despliegue en equipos sin red o periféricos: con Ollama (`ollama run hf.co/ggufvault/granite-4.1-3b-base-GGUF:Q4_K_M`) o LM Studio se pueden soportar asistentes internos sobre portátiles con 3-5 GB de memoria libre.
- Base para investigación en decodificación con contexto largo: el tamaño reducido y la ventana de 128K permiten experimentar con atención lineal, cacheo KV o streaming sobre GPU única.
- Servicio de inferencia local compatible con OpenAI: el ejemplo `llama-server ... --port 8080` permite exponer un endpoint HTTP local para integración con herramientas existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM mínima por cuantización: Q8_0 ~4,4 GB; Q6_K ~3,5 GB; Q5_K_M ~3,1 GB; Q4_K_M ~2,8 GB (cifras del propio autor).
- GPU de consumo: yes. Cualquier GPU con 4-6 GB de VRAM (RTX 3060 6 GB, RTX 4060 8 GB, GTX 1660 6 GB) ejecuta Q4_K_M a Q8_0 con offload completo (`-ngl 99`). En Apple Silicon (M1/M2/M3 con 8 GB de memoria unificada o más) funciona sin problemas.
- GPU de datacenter: A100, H100, L40S sin problema, aunque sobredimensionadas para 3B; con vLLM se pueden servir múltiples copias o lotes grandes.
- Opciones de despliegue: `llama.cpp` (CLI y servidor OpenAI-compatible), Ollama, LM Studio, Jan, KoboldCpp, Open WebUI. No se documenta soporte específico de vLLM o TGI para estos ficheros GGUF (vLLM requiere safetensors/BF16; el modelo base original debería poder servirse con vLLM diario).
- Configuraciones sugeridas por el autor: `llama serve -hf ...:Q4_K_M -ngl 99 -fa auto`; `llama-server ... -c 32768 --port 8080`; Modelfile de Ollama con `num_ctx 32768` y `temperature 0.7`.
- Latencia y throughput: no disponibles. Como referencia cualitativa, un 3B en Q4_K_M en RTX 4090 alcanza normalmente decenas a centenares de tokens/s, pero no hay medidas oficiales en la información proporcionada.

## Comparativa con modelos similares

No se ha publicado tabla comparativa en la información disponible. Como referencia del mismo rango de parámetros y licencia permisiva cabe considerar Llama 3.2 3B (Meta, licencia Llama 3.2 con restricciones), Qwen2.5 3B (Apache 2.0, contexto 32K) y Phi-3.5-mini (3,8B, MIT), pero no se dispone de datos comparativos en la entrada analizada. El diferencial del Granite 4.1 3B Base frente a esos modelos sería la ventana de 131.072 tokens, aunque no hay benchmarks que lo respalden en este texto.

## Limitaciones y advertencias

- Es un checkpoint base sin alineamiento ni ajuste de instrucciones: responderá por continuación y puede emular preguntas en lugar de contestarlas; no debe usarse directamente como asistente en producción sin SFT/instrucción posterior.
- Riesgo de alucinación: habitual en modelos 3B; sin datos de benchmarks publicados no se puede cuantificar.
- Sesgos: no se documentan, pero cualquier modelo de 3B entrenado en corpus web presenta sesgos de género, raza y lengua; se desconoce el idioma de entrenamiento e idiomas realmente soportados (el apartado `Languages` del Hub indica "no disponibles").
- Licencia Apache 2.0: uso comercial permitido, sin restricciones adicionales conocidas; mantener avisos de atribución.
- La cuantización introduce pérdida de precisión; el autor no cuantifica la degradación. Q4_K_M es una apuesta por velocidad y tamaño; para tareas sensibles usar Q6_K o Q8_0.
- La longitud de contexto efectiva en runtime depende de la configuración (`-c`); los ejemplos del autor usan 16K-32K aunque el modelo declara 131.072 tokens. Con 128K en un 3B la memoria de la caché KV aumenta considerablemente, por lo que hay que planificar VRAM adicional.
- Repositorio recién creado (2026-12-29) y con 0 descargas: no hay evidencia comunitaria de que la cuantización esté validada en profundidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/granite-4.1-3b-base-GGUF
- Modelo base original: https://huggingface.co/ibm-granite/granite-4.1-3b-base
- Repositorio iQuants: https://huggingface.co/ggufvault/granite-4.1-3b-base-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Descarga directa Q4_K_M: https://huggingface.co/ggufvault/granite-4.1-3b-base-GGUF/resolve/main/granite-4.1-3b-base-Q4_K_M.gguf
- Descarga directa Q8_0: https://huggingface.co/ggufvault/granite-4.1-3b-base-GGUF/resolve/main/granite-4.1-3b-base-Q8_0.gguf
- Descarga directa Q6_K: https://huggingface.co/ggufvault/granite-4.1-3b-base-GGUF/resolve/main/granite-4.1-3b-base-Q6_K.gguf
- Descarga directa Q5_K_M: https://huggingface.co/ggufvault/granite-4.1-3b-base-GGUF/resolve/main/granite-4.1-3b-base-Q5_K_M.gguf
