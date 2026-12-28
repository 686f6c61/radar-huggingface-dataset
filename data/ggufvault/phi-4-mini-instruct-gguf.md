# ggufvault/Phi-4-mini-instruct-GGUF

## Resumen
Phi-4-mini-instruct-GGUF es una colección de archivos cuantizados en formato GGUF del modelo microsoft/Phi-4-mini-instruct, publicada por el usuario ggufvault el 21 de diciembre de 2026. El modelo original es un transformer causal de 3.836 millones de parámetros (3,84B) con arquitectura Phi3ForCausalLM y una ventana de contexto máxima de 131.072 tokens.

El repositorio ofrece cuatro cuantizaciones estáticas K-Quant generadas con llama.cpp (Q8_0, Q6_K, Q5_K_M y Q4_K_M), pensadas para despliegue local con Ollama, llama.cpp, LM Studio, Jan y Open WebUI. El modelo base está orientado a generación de texto, conversación, código y multilenguaje.

Su relevancia radica en que permite ejecutar un modelo de 3,84B con contexto de 128K en GPU de consumo, con licencia MIT y un peso de tan solo 2,64 GB en Q4_K_M, lo que facilita su integración en entornos locales sin depender de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Phi3ForCausalLM (transformer causal) |
| Parametros totales | 3.836.021.856 (3,84B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticos via llama.cpp) |
| Idiomas soportados | multilenguaje; arabigo (ar), chino (zh), checo (cs), danes (da), neerlandes (nl), ingles (en), finlandes (fi) |
| Licencia | MIT |
| Formato de pesos | GGUF (tambien safetensors en el modelo base) |

## Arquitectura y entrenamiento
El modelo base microsoft/Phi-4-mini-instruct emplea una arquitectura transformer causal identificada como Phi3ForCausalLM, con 3,84B de parámetros y una ventana de contexto de 131.072 tokens. Esta ficha corresponde a las conversiones estáticas K-Quant publicadas por ggufvault mediante llama.cpp, no al proceso de entrenamiento original.

El repositorio documenta el corpus de calibración empleado para las cuantizaciones: GGUFVault v6 Hybrid (Chat + Tool + Code + CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla combina chat multi-turno, llamada a funciones y herramientas, razonamiento matemático y fragmentos de código. No se proporcionan datos sobre número de tokens de entrenamiento, composición del dataset original del modelo base ni técnicas de alineación como RLHF o DPO.

Las cuantizaciones ofrecidas van desde Q8_0 (4,08 GB) hasta Q4_K_M (2,64 GB), con una plantilla de chat Phi embebida en `tokenizer.chat_template` y soporte para `--jinja`. El repositorio indica además la existencia de cuantizaciones con iMatrix iQuants (IQ4_NL, IQ4_XS, IQ3_M) en otro repositorio separado.

## Capacidades
- Generación de texto y conversación multi-turno con formato de chat Phi.
- Razonamiento matemático, orientado a tareas de cadena de pensamiento (el corpus de calibración incluye GSM8K).
- Generación de código, con ejemplos de instrucciones de programación en Python en el corpus de calibración.
- Soporte de tool calling / function calling mediante la plantilla de chat Phi con etiquetas tool.
- Capacidades multilingües para árabe, chino, checo, danés, neerlandés, inglés y finlandés.
- Contexto extendido de 128K tokens, adecuado para documentos largos.
- Compatible con pipelines de texto (pipeline_tag: text-generation) y con transformadores de Hugging Face.

## Casos de uso
- Asistente local de programación: en Q4_K_M (2,64 GB) se puede ejecutar en una GPU de consumo y ofrecer autocompletado, generación de funciones y soporte de tool calling en entornos de desarrollo integrados con LM Studio o Ollama.
- Atención al cliente automatizada: el modelo soporta conversaciones multi-turno con una ventana de 131.072 tokens, lo que permite mantener historiales extensos y contexto de producto en una sola sesión.
- Razonamiento matemático asistido: al haber sido calibrado con datos de GSM8K, puede resolver problemas verbales y explicar el razonamiento paso a paso en aplicaciones educativas.
- Integración en agentes y herramientas: la plantilla Jinja con etiquetas tool permite invocar funciones externas desde el modelo, útil para asistentes que consultan APIs o bases de datos.
- Documentación técnica multilingüe: con soporte para siete idiomas y 128K de contexto, puede resumir, traducir o responder preguntas sobre manuales extensos sin fragmentar el documento.
- Despliegue embebido en edge: gracias a los 3,84B parámetros y a las cuantizaciones Q4_K_M (2,64 GB) o Q5_K_M (2,96 GB), es viable ejecutarlo en estaciones de trabajo o portátiles con GPU modesta usando llama.cpp o Open WebUI.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia según cuantización:
  - Q8_0: ~5,0 GB mínimo (archivo de 4,08 GB).
  - Q6_K: ~4,0 GB mínimo (archivo de 3,30 GB).
  - Q5_K_M: ~3,7 GB mínimo (archivo de 2,96 GB).
  - Q4_K_M: ~3,2 GB mínimo (archivo de 2,64 GB).
- GPU recomendadas: el repositorio no especifica modelos concretos; por tamaño de memoria, la serie Q4_K_M puede ejecutarse en GPU de consumo con 4 GB o más de VRAM, y Q8_0 requiere GPU con 6-8 GB de VRAM. Las GPU de datacenter (A100, H100) son compatibles pero sobredimensionadas para 3,84B en GGUF.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones desde GPUs con 4 GB de VRAM; la cuantización Q4_K_M es la recomendada por relación calidad-velocidad (≈4,85 bpw).
- Opciones de despliegue: llama.cpp (incluido `llama serve` con `-hf`), Ollama (`ollama run hf.co/...`), LM Studio, Jan, Open WebUI; el modelo base también es compatible con transformers.
- Latencia y throughput estimados: no disponible (el repositorio no publica mediciones).

## Comparativa con modelos similares
No se han proporcionado datos de comparativa en la información disponible. A modo orientativo, los modelos de la misma familia (Phi-4-mini-instruct en safetensors) son la referencia directa, pero no se dispone de cifras comparativas de rendimiento en el material facilitado.

## Limitaciones y advertencias
- No se han publicado evaluaciones de sesgo, toxicidad o tasa de alucinación en la información disponible; conviene validar en producción.
- El modelo base está entrenado principalmente en inglés y otros idiomas listados; el rendimiento en castellano no está documentado.
- La ventana de 131.072 tokens requiere técnicas de atención eficiente y puede degradar la calidad en posiciones muy lejanas; no se documenta el comportamiento en contextos largos.
- Aunque la licencia indicada es MIT, conviene verificar las condiciones del modelo base microsoft/Phi-4-mini-instruct, ya que la ficha del repositorio cuantizado solo indica MIT.
- Los archivos GGUF divididos en shards deben cargarse pasando el shard `00001` a llama.cpp, Ollama o LM Studio para que se autocarguen el resto.
- El repositorio incluye una etiqueta `custom_code` en los metadatos, lo que puede requerir la carga con `trust_remote_code` en transformers y debe revisarse por seguridad.
- No se aportan métricas de latencia, throughput ni consumo energético.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ggufvault/Phi-4-mini-instruct-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Repositorio de iQuants (IQ4_NL, IQ4_XS, IQ3_M): https://huggingface.co/ggufvault/Phi-4-mini-instruct-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Archivo Q4_K_M directo: https://huggingface.co/ggufvault/Phi-4-mini-instruct-GGUF/resolve/main/Phi-4-mini-instruct-Q4_K_M.gguf
- Archivo Q8_0 directo: https://huggingface.co/ggufvault/Phi-4-mini-instruct-GGUF/resolve/main/Phi-4-mini-instruct-Q8_0.gguf
- Archivo Q6_K directo: https://huggingface.co/ggufvault/Phi-4-mini-instruct-GGUF/resolve/main/Phi-4-mini-instruct-Q6_K.gguf
- Archivo Q5_K_M directo: https://huggingface.co/ggufvault/Phi-4-mini-instruct-GGUF/resolve/main/Phi-4-mini-instruct-Q5_K_M.gguf
