# ggufvault/OpenFrogNano-4B-i1-GGUF

## Resumen

OpenFrogNano-4B-i1-GGUF es la version cuantizada en formato GGUF del modelo Tiiny/OpenFrogNano-4B, un modelo de lenguaje de 4.205.751.296 parametros (etiquetado como 4.54B en la model card) especializado en generacion de codigo y agentes de programacion. La cuantizacion la ha realizado el usuario ggufvault mediante llama.cpp con el perfil i1 (iMatrix), orientado a un despliegue local eficiente en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base deriva de la linea Qwen/Qwen3.5-4B y utiliza la arquitectura Qwen3_5ForConditionalGeneration, con una plantilla de chat ChatML compatible con modo thinking. Segun las etiquetas, el entrenamiento del modelo base incluye tecnicas de aprendizaje por refuerzo (DPPO y GRPO) orientadas a tareas de tipo SWE-agent, lo que lo posiciona como una opcion ligera para asistencia de codigo y flujos agenticos en entornos con recursos limitados.

Su relevancia actual radica en que ofrece un modelo de ~4B parametros con capacidades de tool calling y agente de codigo en un formato cuantizado de baja huella (el repositorio completo ocupa 5,8 GB), lo que permite ejecutarlo en GPU de consumo. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer, familia Qwen3.5) |
| Parametros totales | 4.205.751.296 (4,21B; la model card indica 4.54B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (i1-GGUF con iMatrix); Q8_0 y Q6_K en tensor de salida/embedding |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |

## Arquitectura y entrenamiento

El modelo base Tiiny/OpenFrogNano-4B emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer decoder-only de la familia Qwen3.5 con 4,21B parametros. La model card no detalla la composicion exacta del dataset de entrenamiento ni el numero de tokens, pero las etiquetas indican el uso de aprendizaje por refuerzo con DPPO y GRPO, tecnicas habitualmente empleadas para alinear modelos en tareas de razonamiento y agentes (en este caso, SWE-agent y coding-agent). La plantilla de chat es ChatML con soporte para modo thinking, y la plantilla Jinja2 embebida admite referencias a imagenes y videos, aunque no se especifica si el modelo final tiene capacidades multimodales efectivas.

La cuantizacion i1-GGUF de ggufvault se ha generado con llama.cpp usando un corpus de calibracion hibrido denominado bartowski_v6 (GGUFVault v6 Hybrid), que combina chat multi-turno, llamada a funciones/herramientas, razonamiento matematico con cadena de pensamiento y fragmentos de codigo. El dataset de calibracion incluye Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Se aplica proteccion de tensores (perfil sota_protect) con Q8_0 en las capas de salida y embedding para preservar la calidad.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML.
- Generacion de codigo y asistencia de programacion (etiquetas code y coding-agent).
- Soporte de tool calling / function calling mediante el formato de plantilla con bloque de herramientas y etiquetas tool_call.
- Capacidades de agente de software (SWE-agent) derivadas del entrenamiento con RL (DPPO/GRPO).
- Modo thinking (etiquetas think) gestionado por la plantilla de chat Qwen.
- Razonamiento matematico con cadena de pensamiento, reflejado en la inclusion de GSM8K en el corpus de calibracion.
- Multi-turno con system prompt personalizado.
- Compatibilidad con endpoints y jinja (`--jinja`).
- No consta soporte multilingue: solo ingles.
- La plantilla Jinja2 contiene marcas de vision (imagen/video), pero no se declara capacidad multimodal efectiva.

## Casos de uso

- Asistente de codigo local en el IDE: el modelo puede completar, explicar y refactorizar funciones en ingles, integrándose via API local de Ollama o llama.cpp para entornos de desarrollo sin conexion.
- Agente de resolucion de issues (SWE-agent): gracias al entrenamiento con RL orientado a SWE-agent, puede encadenar llamadas a herramientas (lectura de ficheros, ejecucion de comandos) para diagnosticar y proponer parches en repositorios pequenos o medianos.
- Automatizacion de tareas con tool calling: la plantilla ChatML con bloque de herramientas permite definir funciones externas (consulta de APIs, gestion de ficheros) y que el modelo emita llamadas estructuradas en JSON.
- Generacion de codigo en pipelines de CI/CD: se puede desplegar en un contenedor con llama.cpp para revisiones automatizadas de PRs o generacion de tests a partir de descripciones.
- Chatbot tecnico de soporte para desarrolladores: con su contexto de chat multi-turno y plantilla system prompt, sirve como asistente de documentacion y resolucion de dudas de programacion en ingles.
- Prototipado rapido en estaciones de trabajo sin GPU dedicada: las cuantizaciones IQ4_XS e IQ4_NL permiten ejecutar inferencia en CPU con llama.cpp sobre 5,8 GB de pesos, adecuado para pruebas y demos locales.
- Educacion y formacion tecnica: uso en notebooks y entornos docentes para ensenar integracion de modelos cuantizados con Ollama y LM Studio.

## Benchmarks y rendimiento

La model card referencia una imagen de benchmarks del modelo base (Tiiny/OpenFrogNano-4B), pero no incluye cifras numericas en texto. No se han publicado resultados de benchmarks cuantitativos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 2,5 a 3 GB para IQ4_XS/IQ4_NL con 4K de contexto; el repositorio completo pesa 5,8 GB por incluir varios ficheros de cuantizacion.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM (RTX 3050 8GB, RTX 4060, RTX 3060, RTX 4090). Tambien puede ejecutarse en CPU via llama.cpp.
- GPU recomendadas para produccion ligera: RTX 4090, L4, A10G o A100 para mayor throughput; en modelos de 4B la A100 es sobredimensionada.
- Opciones de despliegue: llama.cpp (runtime de referencia del GGUF), Ollama, LM Studio, Jan, Open WebUI. vLLM y TGI no estan declarados como compatibles con este formato GGUF concreto, aunque el modelo base puede servirse en safetensors.
- Latencia y throughput: no disponible (no se publican cifras).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Notas |
|---|---|---|---|---|---|
| OpenFrogNano-4B-i1-GGUF | 4,21B | no disponible | apache-2.0 | si (IQ4_NL, IQ4_XS) | Derivado de Qwen3.5-4B, RL para agentes de codigo |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | segun Qwen | no disponible | Modelo base de la linea Qwen3.5 |
| Tiiny/OpenFrogNano-4B | 4,21B | no disponible | apache-2.0 | safetensors (original) | Version sin cuantizar del mismo modelo |
| ggufvault/OpenFrogNano-4B-GGUF | 4,21B | no disponible | apache-2.0 | si (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | K-quants estaticas alternativas del mismo base |

## Limitaciones y advertencias

- Modelo solo en ingles: no se ha validado su comportamiento en castellano ni en otros idiomas.
- La model card no documenta la longitud de contexto soportada; debe verificarse antes de usarlo en tareas con prompts largos.
- Riesgo de alucinacion habitual en modelos de 4B; conviene validar salidas de codigo con tests.
- Las cuantizaciones IQ4_NL/IQ4_XS introducen perdida de calidad frente a safetensors o Q8_0, especialmente en tareas matematicas o de generacion larga.
- No hay cifras publicadas de benchmarks del modelo cuantizado; el rendimiento es una aproximacion basada en el modelo base.
- El entrenamiento con RL no garantiza alineacion robusta: revisar comportamiento en produccion.
- La plantilla incluye marcas de vision pero no se confirma capacidad multimodal; no asumir soporte de imagen/video.
- Licencia Apache 2.0: permite uso comercial con atribucion, sin restricciones adicionales conocidas.
- Verificar el compliance de marcas y seguridad antes de exponer el modelo publicamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ggufvault/OpenFrogNano-4B-i1-GGUF
- Modelo base: https://huggingface.co/Tiiny/OpenFrogNano-4B
- Linea Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Version K-quants estaticas: https://huggingface.co/ggufvault/OpenFrogNano-4B-GGUF
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del cuantizador ggufvault: https://huggingface.co/ggufvault
