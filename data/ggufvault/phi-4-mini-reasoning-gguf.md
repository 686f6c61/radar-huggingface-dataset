# ggufvault/Phi-4-mini-reasoning-GGUF

## Resumen

Phi-4-mini-reasoning-GGUF es la version cuantizada en formato GGUF del modelo microsoft/Phi-4-mini-reasoning, un modelo de razonamiento de 3,84 mil millones de parametros disenado por Microsoft para tareas de matematicas, codigo y razonamiento encadenado (chain-of-thought). Esta reproduccion la publica ggufvault, un repositorio comunitario especializado en conversiones GGUF estaticas K-Quant mediante llama.cpp, pensada para despliegue local en Ollama, LM Studio, llama.cpp, Jan y Open WebUI.

El modelo base emplea la arquitectura Phi3ForCausalLM con una ventana de contexto de 131.072 tokens, lo que permite mantener conversaciones o documentos extensos en memoria. Su tamano reducido (3,84B parametros) lo hace especialmente interesante para ejecucion en GPU de consumo o incluso en CPU con RAM suficiente, manteniendo capacidades de razonamiento estructurado.

Es relevante ahora porque la cuantizacion GGUF reduce el peso a archivos entre 2,64 GB (Q4_K_M) y 4,08 GB (Q8_0), facilitando su uso en portatiles y estaciones de trabajo sin GPU dedicada, mientras conserva el formato de chat Phi y los tokens de parada originales. La licencia MIT del modelo base permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Phi3ForCausalLM (transformer decoder-only) |
| Parametros totales | 3.836.021.856 (~3,84B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticos via llama.cpp) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (tambien disponible el modelo base en safetensors en microsoft/Phi-4-mini-reasoning) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only con arquitectura Phi3ForCausalLM, de 3,84B parametros y ventana de contexto de 131.072 tokens. Esta especializado en razonamiento matematico y generacion de codigo, con soporte de modo conversacional y plantilla de chat Phi con tokens de parada `<|end|>` y `<|endoftext|>`.

Esta version GGUF se ha generado mediante conversion K-Quant estatica con llama.cpp. El corpus de calibracion empleado por ggufvault es "bartowski_v6 — GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", una mezcla estratificada multidominio compuesta por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, orientada a preservar capacidades de chat multiturno, function/tool calling, razonamiento matematico encadenado y fragmentos de codigo. No se dispone de informacion sobre el proceso completo de entrenamiento del modelo base (tokens, RLHF/DPO, etc.) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional con plantilla Phi (`<|system|>`, `<|user|>`, `<|assistant|>`, `<|end|>`).
- Razonamiento matematico encadenado (chain-of-thought), reforzado por la inclusion de `openai/gsm8k` en el corpus de calibracion.
- Generacion y asistencia de codigo (el corpus incluye instrucciones de codigo Python).
- Soporte de function/tool calling mediante el bloque `<|tool|>...<|/tool|>` en la plantilla Jinja2.
- Modo conversacional multiturno con rol de sistema personalizable.
- Ventana de contexto larga (128K tokens) para documentos extensos o hilos largos.
- Plantilla Jinja2 embebida compatible con `--jinja` de llama.cpp.
- Idioma: ingles (unico idioma declarado en la model card).

## Casos de uso

- Tutor de matematicas y resolucion de problemas paso a paso: el modelo puede generar cadenas de razonamiento con verificacion intermedia, adecuado para ejercicios escolares o universitarios y para integrarse en plataformas de aprendizaje con la ventana de 128K tokens para contexto de curso.
- Asistente de programacion local: con soporte de codigo Python y tool calling, puede integrarse en editores o IDEs offline (via llama.cpp u Ollama) para autocompletado, explicacion de funciones y generacion de tests unitarios sin enviar codigo a la nube.
- Chat de atencion al cliente en ingles con contexto largo: la ventana de 128K permite mantener historiales extensos de conversaciones multiturno con politicas y documentacion inyectadas en el prompt de sistema.
- Agente de razonamiento multi-paso en pipelines locales: la plantilla admite tool calling en formato Phi, lo que permite orquestar llamadas a funciones externas (busqueda, calculo, acceso a APIs) en flujos de automatizacion.
- Analisis de documentos tecnicos extensos en ingles: dado el contexto de 128K, puede resumir, extraer entidades o responder preguntas sobre informes, papers o manuales en un solo pase sin fragmentacion.
- Prototipado rapido en estaciones sin GPU dedicada: al caber en 2,64 GB (Q4_K_M) o 4,08 GB (Q8_0), es viable en portatiles con CPU y 8-16 GB de RAM para demos de razonamiento y chat offline.
- Generacion de explicaciones educativas sobre conceptos matematicos: su entrenamiento orientado a CoT produce justificaciones intermedias utiles para materiales didacticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion (segundo la tabla del autor):
  - Q8_0: 4,08 GB de archivo, ~5,0 GB minimos de RAM/VRAM.
  - Q6_K: 3,30 GB de archivo, ~4,0 GB minimos.
  - Q5_K_M: 2,96 GB de archivo, ~3,7 GB minimos.
  - Q4_K_M: 2,64 GB de archivo, ~3,2 GB minimos (recomendado por equilibrio calidad/velocidad, ~4,85 bpw).
- Cabe ampliamente en GPU de consumo: cualquier GPU con 6 GB o mas de VRAM (RTX 3060 6GB, RTX 4060, RTX 4070, RTX 4090) puede cargar Q8_0 con margen; tarjetas con 4 GB pueden alojar Q4_K_M/Q5_K_M con contexto moderado.
- Tambien apto para ejecucion en CPU con 8-16 GB de RAM (Q4_K_M o Q5_K_M) usando llama.cpp/Ollama.
- Opciones de despliegue: llama.cpp (`llama serve -hf ggufvault/Phi-4-mini-reasoning-GGUF:Q4_K_M -ngl 99 -fa auto --jinja`), Ollama, LM Studio, Jan y Open WebUI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Recomendacion de contexto: 128K tokens es el maximo declarado; memorias KV adicionales deben tenerse en cuenta en GPU de baja VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad | Notas |
|---|---|---|---|---|---|
| Phi-4-mini-reasoning-GGUF (este) | 3,84B | 128K | MIT | GGUF Q8_0/Q6_K/Q5_K_M/Q4_K_M | Cuantizacion comunitaria de ggufvault; idioma ingles |
| microsoft/Phi-4-mini-reasoning (base) | 3,84B | 128K | MIT | safetensors | Modelo original en precision completa (BF16); requiere mas VRAM |
| ggufvault/Phi-4-mini-reasoning-i1-GGUF | 3,84B | 128K | MIT | GGUF con iMatrix iQuants (IQ4_NL, IQ4_XS, IQ3_M...) | Variante alternativa del mismo autor con cuantizaciones ponderadas; distinto tradeoff calidad/tamano |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se han incluido modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Idioma: la model card solo declara ingles (`en`); el rendimiento en castellano u otros idiomas no esta garantizado y no se ha evaluado.
- Riesgo de alucinacion: como modelo de 3,84B especializado en razonamiento, puede producir cadenas de pensamiento incorrectas que aparentan coherencia; conviene verificar respuestas matematicas y de codigo.
- Sesgos: no hay informacion sobre evaluaciones de sesgo en la documentacion del repositorio; el modelo hereda los sesgos de los datos del modelo base.
- Restricciones de licencia: MIT, permite uso comercial sin restricciones; el modelo base original tambien es MIT.
- Cuantizacion: las versiones Q4/Q5/Q6 aplican cuantizacion K-Quant con el corpus de calibracion indicado; la calidad puede degradarse en tareas sensibles frente al BF16 original. No hay evaluaciones comparativas cuantizadas-publicadas en el repositorio.
- Plantilla de chat: es obligatorio usar la plantilla Phi con los tokens de parada correctos (`<|end|>`, `<|endoftext|>`). Si la interfaz no aplica la plantilla, la calidad de las respuestas puede caer.
- Contexto 128K: solo es alcanzable con suficiente memoria KV; en GPU de consumo con cuantizaciones bajas habria que reducir el contexto efectivo.
- Repositorio comunitario: ggufvault es un cuantizador tercero; para mayor trazabilidad se recomienda consultar el repositorio original de Microsoft.
- La plantilla Jinja2 incluye un prompt de sistema por defecto ("Your name is Phi, an AI math expert developed by Microsoft"); conviene revisarlo si se modifica la personalidad deseada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Phi-4-mini-reasoning-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Variante i1-GGUF (iMatrix iQuants): https://huggingface.co/ggufvault/Phi-4-mini-reasoning-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
