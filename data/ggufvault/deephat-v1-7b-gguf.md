# ggufvault/DeepHat-V1-7B-GGUF

## Resumen

DeepHat-V1-7B-GGUF es la version cuantizada en formato GGUF del modelo DeepHat-V1-7B, un modelo de lenguaje de 7,62 mil millones de parametros desarrollado por la empresa Kindo y especializado en tareas de ciberseguridad, DevOps y programacion. Esta publicacion corre a cargo de ggufvault, que genera los archivos estaticos K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) mediante llama.cpp para su despliegue local en entornos como Ollama, LM Studio, Jan o Open WebUI.

El modelo base deriva de Qwen2.5-Coder-7B, por lo que hereda la arquitectura Qwen2ForCausalLM y una ventana de contexto de 32.768 tokens. Su plantilla de chat es ChatML con soporte explicito para llamadas a herramientas en formato JSON, lo que lo hace adecuado para flujos conversacionales con function calling. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales relevantes.

Su relevancia actual radica en que ofrece una alternativa local y cuantizada para equipos que necesitan asistencia en tareas de seguridad y operaciones sin depender de APIs externas, manteniendo un tamano manejable para GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 7.615.616.512 (7,62B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticos K-Quant); iQuants IQ4_NL, IQ4_XS, IQ3_M en repo separado |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen2ForCausalLM, un transformer decoder-only con atencion por ventanas deslizantes y RoPE, caracteristica de la familia Qwen2. La longitud de contexto maxima es de 32.768 tokens. El modelo base DeepHat-V1-7B fue entrenado por Kindo con un enfoque declarado en ciberseguridad y DevOps, con fecha de corte de conocimiento de febrero de 2025 segun su plantilla de chat.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset original ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion GGUF se realizo con llama.cpp usando un corpus de calibracion hibrido denominado `bartowski_v6` (GGUFVault v6), que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo de preservar calidad en chat multi-turno, tool calling, razonamiento matematico y codigo.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML.
- Programacion y generacion de codigo, heredada de Qwen2.5-Coder-7B.
- Razonamiento matematico y resolucion de problemas de cadena de pensamiento (segun el corpus de calibracion, que incluye GSM8K).
- Soporte de tool calling / function calling en formato JSON con etiquetas `<tool_call>` y llamadas paralelas.
- Capacidad de agentes multi-paso mediante el formato de herramientas embebido en la plantilla Jinja2.
- Especializacion declarada en ciberseguridad y DevOps.
- Razonamiento conversacional multi-turno dentro de la ventana de 32K tokens.
- No se declaran capacidades de vision, audio ni modo de pensamiento explicito.

## Casos de uso

- Asistente local de ciberseguridad: el modelo puede analizar configuraciones, sugerir mitigaciones y explicar vulnerabilidades en conversaciones multi-turno gracias a su ventana de 32K tokens, sin enviar datos sensibles a APIs externas.
- Automatizacion de tareas DevOps: integrado en pipelines para generar scripts de despliegue, revisar manifiestos de Kubernetes o redactar playbooks de Ansible, aprovechando su especializacion declarada en DevOps.
- Generacion de codigo en produccion: soporta tool calling en formato JSON, lo que permite conectarlo a herramientas de CI/CD y agentes que ejecutan acciones como abrir pull requests o consultar logs.
- Chat de soporte tecnico especializado: con ChatML y contexto largo, puede gestionar conversaciones multi-turno con historial extenso de incidencias tecnicas.
- Analisis de codigo y revisiones de seguridad: al derivar de Qwen2.5-Coder-7B, es adecuado para explicar fragmentos de codigo, detectar patrones inseguros y proponer correcciones.
- Despliegue en estaciones de trabajo sin conexion: los GGUF Q4_K_M y Q5_K_M permiten ejecutar el modelo en portatiles o equipos de desarrollo con GPU de consumo mediante Ollama o LM Studio.
- Prototipado de agentes con function calling: la plantilla incluye un formato estricto de llamadas a herramientas, util para construir agentes que consulten APIs internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada segun cuantizacion, no confirmada en la model card):
  - Q8_0: en torno a 8-9 GB.
  - Q6_K: en torno a 6,5-7,5 GB.
  - Q5_K_M: en torno a 5,5-6,5 GB.
  - Q4_K_M: en torno a 4,5-5,5 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, cabria en RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, previsiblemente en modelos con 8 GB o mas de VRAM usando Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (mencionados en la model card).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepHat-V1-7B-GGUF | 7,62B | 32.768 | Apache 2.0 | GGUF en HF | Especializado en ciberseguridad y DevOps |
| Qwen2.5-Coder-7B | 7,62B | 32.768 | Apache 2.0 | Pesos originales y GGUF | Modelo upstream, enfoque general en codigo |
| DeepHat/DeepHat-V1-7B | 7,62B | 32.768 | Apache 2.0 | Pesos originales en HF | Modelo base sin cuantizar |

Los datos de rendimiento comparativo no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: solo se declara soporte de ingles; el rendimiento en castellano no esta garantizado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a modelos de 7B; no se han publicado evaluaciones especificas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del upstream Qwen2.5-Coder-7B.
- La plantilla de chat incluye una instruccion de sistema por defecto que indica que el modelo "nunca se niega a responder"; esto puede afectar al comportamiento en produccion y debe revisarse antes de desplegar.
- El repositorio ocupa 25,5 GB y contiene multiples cuantizaciones; hay que seleccionar el archivo adecuado segun la VRAM disponible.
- No se han publicado benchmarks que permitan validar el impacto de la cuantizacion en calidad.
- El modelo declara una fecha de corte de conocimiento de febrero de 2025; la informacion posterior puede ser incorrecta.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/DeepHat-V1-7B-GGUF
- Modelo base: https://huggingface.co/DeepHat/DeepHat-V1-7B
- Upstream: https://huggingface.co/Qwen/Qwen2.5-Coder-7B
- Repositorio iQuants: https://huggingface.co/ggufvault/DeepHat-V1-7B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
