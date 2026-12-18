# ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-GGUF

## Resumen

Meta-Llama-3.1-8B-Instruct-abliterated-GGUF es un repositorio de cuantizaciones GGUF del modelo mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated, una variante "abliterated" (sin las capas de rechazo del modelo original) del Meta-Llama-3.1-8B-Instruct de Meta. Lo publica el usuario ggufvault, que se limita a convertir los pesos a formatos K-Quant compatibles con llama.cpp para su despliegue local.

El modelo base tiene 8.030.261.312 parametros (8,03B) con arquitectura LlamaForCausalLM y una ventana de contexto de 131.072 tokens. La cuantizacion permite ejecutarlo en GPUs de consumo con 8-12 GB de VRAM segun el formato elegido, lo que lo hace relevante para desarrolladores que necesitan un modelo conversacional local sin restricciones de contenido.

La relevancia actual radica en la combinacion de tres factores: la ventana de 128K tokens del Llama 3.1 original, la eliminacion de los mecanismos de rechazo (abliteration) y la disponibilidad de cuantizaciones listas para Ollama, LM Studio y llama.cpp. Todo ello bajo licencia llama3.1, con las restricciones que esta implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 8.030.261.312 (8,03B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); IQ4_NL, IQ4_XS, IQ3_M en repositorio i1-GGUF separado |
| Idiomas soportados | No disponible en la model card (heredados del Llama 3.1 original) |
| Licencia | llama3.1 |
| Formato de pesos | GGUF (cuantizado desde safetensors del modelo base) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only denso de 8,03B parametros, identico en arquitectura al Meta-Llama-3.1-8B-Instruct de Meta. La variante "abliterated" ha sido modificada mediante tecnicas de abliteration (eliminacion de direcciones de rechazo en los pesos) para reducir la tendencia del modelo a negarse a responder peticiones. No se dispone de informacion detallada sobre el proceso de abliteration ni sobre los datos de entrenamiento adicionales utilizados en la model card proporcionada.

La cuantizacion GGUF se realizo con llama.cpp mediante K-Quants estaticos. El corpus de calibracion empleado es "bartowski_v6" (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con 40 chunks de 512 tokens (~20.480 tokens de calibracion). Esta mezcla estratificada cubre chat multi-turno, tool calling, razonamiento matematico y codigo. El chat template es el de Llama 3, embebido en el GGUF y listo para `--jinja`.

## Capacidades

- Generacion de texto conversacional multi-turno con formato de chat Llama 3.
- Razonamiento y resolucion de problemas, con rendimiento reducido respecto al original segun los benchmarks reportados.
- Generacion de codigo y comprension de instrucciones de programacion (el corpus de calibracion incluye instrucciones de codigo Python).
- Soporte de tool calling / function calling (heredado del Llama 3.1 Instruct original y reforzado en la calibracion).
- Ventana de contexto larga de 131.072 tokens, adecuada para documentos extensos.
- Comportamiento "uncensored": el proceso de abliteration reduce los rechazos a peticiones que el modelo original bloquearia.
- Capacidades multilingues heredadas del Llama 3.1 original (no se especifican idiomas en la model card).
- No dispone de vision, audio ni modo de razonamiento explicito (thinking mode).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 131.072 tokens de ventana, manteniendo el historial completo de la interaccion sin truncar.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar tests, con la ventaja de ejecutarse localmente sin enviar codigo propietario a terceros.
- Asistentes de escritorio y aplicaciones offline: al estar cuantizado en GGUF, se puede desplegar con Ollama o LM Studio en portatiles con GPU de consumo, ofreciendo un asistente conversacional sin conexion.
- Investigacion sobre seguridad y alineacion: la variante abliterated permite estudiar el comportamiento del modelo sin las capas de rechazo, util para analisis de sesgos y jailbreaks en entornos controlados.
- Procesamiento de documentos largos: con 128K de contexto, puede resumir, extraer informacion o responder preguntas sobre contratos, informes o articulos extensos en una sola pasada.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido donde el modelo original aplicaria filtros de contenido, con la advertencia de que el usuario asume la responsabilidad del output.
- Prototipado rapido de agentes: la combinacion de tool calling y despliegue local facilita iterar sobre flujos agente multi-paso sin costes de API.

## Benchmarks y rendimiento

Los benchmarks reportados corresponden al modelo base mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated (copiados en la model card), no a las cuantizaciones GGUF especificas:

| Benchmark | Puntuacion |
|---|---|
| IFEval (0-Shot) (strict accuracy) | 73,29 |
| BBH (3-Shot) (normalized accuracy) | 27,13 |
| MATH Lvl 5 (4-Shot) (exact match) | 6,42 |
| GPQA (0-shot) (acc_norm) | 0,89 |
| MuSR (0-shot) (acc_norm) | 3,21 |
| MMLU-PRO (5-shot) (accuracy) | 27,81 |

No se han publicado resultados de benchmarks especificos para los archivos GGUF cuantizados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q8_0 ~10,4 GB; Q6_K ~8,3 GB; Q5_K_M ~7 GB (estimado por tamano de archivo de 5,31 GB no disponible para Q5, ver tabla de archivos); Q4_K_M ~5,31 GB de archivo, con minimo recomendado de ~6-7 GB de VRAM.
- GPU recomendadas: RTX 3060 12GB, RTX 4070, RTX 4080, RTX 4090 para cuantizaciones Q4_K_M a Q8_0; A100/H100 para despliegues de mayor concurrencia o contexto completo de 128K.
- Cabe en GPU de consumo: si, en cualquier GPU con 8 GB o mas para Q4_K_M o Q5_K_M; 10-12 GB para Q6_K y Q8_0.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el chat template esta preparado para `--jinja`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Tamano total del repositorio: 26,8 GB (incluye todas las cuantizaciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-GGUF | 8,03B | 131.072 | llama3.1 | GGUF en HF | Variante abliterated cuantizada |
| mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated | 8,03B | 131.072 | llama3.1 | safetensors en HF | Modelo base sin cuantizar |
| meta-llama/Meta-Llama-3.1-8B-Instruct | 8,03B | 131.072 | llama3.1 | safetensors en HF | Modelo original con filtros de rechazo |
| ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-i1-GGUF | 8,03B | 131.072 | llama3.1 | GGUF en HF | Cuantizaciones iMatrix (IQ4_NL, IQ4_XS, IQ3_M) |

La diferencia principal frente al modelo original de Meta es la ausencia de mecanismos de rechazo; frente al modelo base de mlabonne, la ventaja es la disponibilidad inmediata en GGUF para despliegue local. El repositorio i1-GGUF ofrece cuantizaciones mas agresivas (IQ3_M, IQ4_XS) para entornos con menos VRAM.

## Limitaciones y advertencias

- La abliteration elimina los filtros de rechazo, lo que aumenta el riesgo de generar contenido danino, sesgado o inapropiado; no es apto para despliegues publicos sin moderacion adicional.
- Riesgo de alucinacion inherente a un modelo de 8B, agravado por la perdida de calidad de las cuantizaciones mas agresivas (Q4_K_M y menores).
- Los benchmarks reportados muestran un rendimiento bajo en tareas de razonamiento (MATH Lvl 5: 6,42; GPQA: 0,89), lo que sugiere que la abliteration puede degradar capacidades complejas respecto al Llama 3.1 original.
- Licencia llama3.1: restringe el uso comercial y exige cumplir la politica de uso aceptable de Meta, que puede entrar en conflicto con el comportamiento "uncensored" del modelo.
- No se especifican los idiomas soportados en la model card; el soporte multilingue es el heredado del Llama 3.1 original.
- El contexto de 131.072 tokens no esta verificado en las cuantizaciones GGUF; el rendimiento real puede degradarse con contextos muy largos.
- No hay informacion sobre latencia, throughput ni calidad especifica de cada cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-GGUF
- Modelo base (mlabonne): https://huggingface.co/mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated
- Modelo upstream (Meta): https://huggingface.co/meta-llama/Meta-Llama-3.1-8B-Instruct
- Repositorio i1-GGUF (cuantizaciones iMatrix): https://huggingface.co/ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
