# ggufvault/Foundation-Sec-8B-GGUF

## Resumen

Foundation-Sec-8B-GGUF es la version cuantizada en formato GGUF del modelo Foundation-Sec-8B, desarrollado originalmente por fdtn-ai y derivado de la arquitectura Llama 3.1 8B. Esta variante ha sido producida por el usuario ggufvault mediante conversion estatica con llama.cpp, y su proposito es facilitar el despliegue local del modelo en herramientas como Ollama, LM Studio, Jan y llama.cpp, sin necesidad de infraestructura de servidor.

El modelo base esta especializado en tareas de ciberseguridad, con enfasis en inteligencia de amenazas (CTI, Cyber Threat Intelligence), y se distribuye bajo licencia Apache 2.0. Con 8.031 millones de parametros y una ventana de contexto de 131.072 tokens, cubre casos de analisis de amenazas, clasificacion de incidentes y generacion de informes tecnicos de seguridad.

Su relevancia actual radica en que ofrece una alternativa cuantizada y ejecutable en hardware de consumo para tareas de seguridad que normalmente requieren modelos de mayor tamano o servicios en la nube, manteniendo un rendimiento competitivo frente a Llama 3.1 8B y acercandose a Llama 3.1 70B en benchmarks especificos de ciberseguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 8.031.309.888 (8.03B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); variantes iMatrix IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura LlamaForCausalLM de tipo transformer decoder-only, heredada de Llama 3.1 8B, con 8.031 millones de parametros y una ventana de contexto maxima de 131.072 tokens. La version GGUF aqui descrita es una conversion estatica mediante llama.cpp con cuantizacion K-Quant en cuatro niveles (Q8_0, Q6_K, Q5_K_M y Q4_K_M), calibrada con el corpus bartowski_v6 (mezcla hibrida de chat, tool calling, codigo y chain-of-thought).

El corpus de calibracion combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, lo que busca preservar precision en conversacion multi-turno, llamadas a funciones, razonamiento matematico y fragmentos de codigo. No se dispone de informacion detallada sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset original, uso de RLHF o DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto en ingles con soporte de conversaciones multi-turno.
- Razonamiento especializado en ciberseguridad: analisis de inteligencia de amenazas (CTI), clasificacion de incidentes y evaluacion de riesgos.
- Soporte de tool calling y function calling, segun la mezcla de calibracion empleada.
- Capacidad de razonamiento multi-paso y chain-of-thought para problemas tecnicos y matematicos.
- Generacion y analisis de codigo, incluyendo scripts de automatizacion y analisis de seguridad.
- Capacidades matematicas basicas e intermedias (calibrado con gsm8k).
- Ventana de contexto extensa de 131.072 tokens, adecuada para documentos tecnicos largos como informes de vulnerabilidades o logs.
- No se ha documentado soporte de vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Analisis de inteligencia de amenazas (CTI): el modelo puede procesar informes tecnicos extensos de hasta 131.072 tokens y resumir indicadores de compromiso (IoC), tacticas MITRE ATT&CK y patrones de ataque, aprovechando su especializacion en ciberseguridad.
- Clasificacion y triaje de alertas de seguridad: integrado en un pipeline SOC, el modelo evalua descripciones de alertas y asigna severidad o categoria, con soporte de tool calling para consultar sistemas internos.
- Generacion de informes de vulnerabilidades: a partir de descripciones CVE y resultados de escaneo, el modelo redacta resumenes tecnicos y recomendaciones de mitigacion en ingles.
- Asistente de analisis de codigo seguro: revision de fragmentos de codigo para detectar patrones inseguros, con la ventaja de ejecutarse localmente mediante llama.cpp u Ollama sin enviar codigo propietario a servicios externos.
- Automatizacion de respuesta a incidentes: el modelo puede generar borradores de runbooks o playbooks de respuesta a partir de descripciones de incidentes, aprovechando su contexto largo para incluir politicas y procedimientos internos.
- Despliegue en entornos air-gapped: gracias al formato GGUF y a la licencia Apache 2.0, el modelo puede ejecutarse en estaciones de trabajo sin conexion a internet, algo critico en entornos de seguridad con requisitos de confidencialidad.
- Chatbot de soporte tecnico especializado en seguridad: conversaciones multi-turno con usuarios internos sobre politicas, procedimientos o dudas tecnicas de ciberseguridad.

## Benchmarks y rendimiento

Los siguientes resultados corresponden al modelo base antes de la cuantizacion, copiados de la model card de fdtn-ai/Foundation-Sec-8B:

| Benchmark | Foundation-Sec-8B | Llama 3.1 8B | Llama 3.1 70B |
|---|---|---|---|
| CTI-MCQA | 67.39 | 64.14 | 68.23 |
| CTI-RCM | 75.26 | 66.43 | 72.66 |

No se han publicado resultados de benchmarks especificos para las versiones cuantizadas GGUF en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia segun cuantizacion (datos de la model card):
  - Q8_0: ~10,4 GB, archivo de 8,54 GB.
  - Q6_K: ~8,4 GB, archivo de 6,88 GB.
  - Q5_K_M: ~7,4 GB, archivo de 6,10 GB.
  - Q4_K_M: ~6,6 GB, archivo de 5,36 GB (recomendado como equilibrio velocidad/calidad).
- GPU recomendadas: no disponible de forma explicita en la informacion; por tamano, Q4_K_M cabe en GPUs consumer con 8 GB o mas de VRAM (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090) y en GPUs de datacenter como A100 o H100 con margen amplio.
- Cabe en GPU consumer: si, con cuantizaciones Q4_K_M y Q5_K_M en GPUs de 8 GB o mas; Q8_0 requiere al menos ~10,4 GB.
- Opciones de despliegue: llama.cpp (CLI y servidor OpenAI-compatible), Ollama, LM Studio, Jan, KoboldCpp y Open WebUI. La model card incluye comandos para llama serve, ollama run y llama-server.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CTI-MCQA | CTI-RCM | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Foundation-Sec-8B (base) | 8.03B | 131.072 | 67.39 | 75.26 | Apache 2.0 | Hugging Face (fdtn-ai) |
| Foundation-Sec-8B-GGUF | 8.03B | 131.072 | no disponible (cuantizado) | no disponible (cuantizado) | Apache 2.0 | Hugging Face (ggufvault) |
| Llama 3.1 8B | 8B | 131.072 | 64.14 | 66.43 | Llama 3.1 Community | Hugging Face (meta-llama) |
| Llama 3.1 70B | 70B | 131.072 | 68.23 | 72.66 | Llama 3.1 Community | Hugging Face (meta-llama) |

Foundation-Sec-8B supera a Llama 3.1 8B en CTI-MCQA (+3,25 puntos) y CTI-RCM (+8,83 puntos), y en CTI-RCM supera incluso a Llama 3.1 70B (+2,6 puntos), lo que indica una especializacion efectiva en tareas de ciberseguridad con un coste computacional mucho menor.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al derivar de Llama 3.1 8B, es previsible heredar los sesgos del modelo original.
- Riesgo de alucinacion: presente, como en cualquier modelo de 8B; en dominios de seguridad, las alucinaciones sobre vulnerabilidades o IoC pueden tener consecuencias graves, por lo que se recomienda verificacion humana.
- Limitaciones de idioma: el modelo solo soporta ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificaciones; aun asi, al derivar de Llama 3.1, conviene revisar las condiciones de la licencia original de Meta en el modelo base.
- Caveat para produccion: los benchmarks publicados corresponden al modelo base sin cuantizar; el rendimiento real de las versiones GGUF puede variar y no se han publicado mediciones especificas.
- La cuantizacion Q4_K_M introduce perdida de precision respecto a BF16; para tareas criticas de seguridad se recomienda Q6_K o Q8_0.
- El repositorio tiene 0 likes y fue creado recientemente; la trazabilidad y el mantenimiento continuado por parte del cuantizador no estan garantizados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Foundation-Sec-8B-GGUF
- Modelo base: https://huggingface.co/fdtn-ai/Foundation-Sec-8B
- Variantes iMatrix (IQ4_NL, IQ4_XS, IQ3_M): https://huggingface.co/ggufvault/Foundation-Sec-8B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Linea upstream (Llama 3.1 8B): https://huggingface.co/meta-llama/Llama-3.1-8B
- llama.cpp: https://github.com/ggml-org/llama.cpp
