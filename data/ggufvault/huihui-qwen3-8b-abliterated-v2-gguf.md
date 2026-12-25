# ggufvault/Huihui-Qwen3-8B-abliterated-v2-GGUF

## Resumen
Huihui-Qwen3-8B-abliterated-v2-GGUF es la version cuantizada en formato GGUF del modelo Huihui-Qwen3-8B-abliterated-v2, publicado por ggufvault. Se trata de una variante "abliterated" (sin los mecanismos habituales de rechazo) de Qwen/Qwen3-8B, un transformer causal de 8.190.735.360 parametros con ventana de contexto de 40.960 tokens. Resuelve el problema de desplegar localmente un modelo de chat de 8B con un comportamiento menos restrictivo que el original, en equipos de consumo y con runtimes como llama.cpp, Ollama o LM Studio.

El repositorio ofrece cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, lo que permite elegir el equilibrio entre calidad y huella de memoria segun el hardware disponible. El modelo base hereda el linaje de Qwen3-8B y una plantilla de chat ChatML (Qwen / Thinking-Ready) con capacidad de invocacion de herramientas y modo de razonamiento.

Es relevante porque la cuantizacion GGUF reduce la barrera de entrada para ejecutar un modelo de 8B en GPU consumer o incluso CPU, y porque la variante abliterated atrae a quienes necesitan un modelo local sin filtros de contenido para investigacion, generacion creativa o tareas de red-teaming, siempre con las advertencias legales y eticas correspondientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 8.190.735.360 (8,19B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo es un transformer causal denso de 8,19B de parametros basado en Qwen3-8B. La cuantizacion se realizada por ggufvault mediante conversion K-Quant estatica con llama.cpp, con un corpus de calibracion propio (bartowski_v6, GGUFVault v6 Hybrid) que combina chat multi-turno, tool calling, codigo y chain-of-thought. Segun la model card, la composicion del dataset de calibracion incluye Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con parametros de calibracion de 40 chunks de 512 tokens (aproximadamente 20.480 tokens).

La variante "abliterated" de huihui-ai modifica los pesos del Qwen3-8B original para reducir los mecanismos de rechazo, una tecnica conocida como abliteration (abliteracion) que elimina direcciones de activacion asociadas a conductas de negativa. No se detallan en la informacion proporcionada los datos de entrenamiento originales del modelo base Qwen3-8B ni informacion sobre RLHF o DPO especifica para esta variante.

## Capacidades
- Generacion de texto conversacional multi-turno en formato ChatML.
- Razonamiento y modo thinking: la plantilla de chat esta preparada para contenido de razonamiento separado (etiquetas think) heredado de Qwen3.
- Tool calling y function calling mediante bloques `<tool_call>` con argumentos JSON dentro de etiquetas XML `<tools>`.
- Flujos de agentes y razonamiento multi-paso, con gestion de respuestas de herramienta (`<tool_response>`).
- Generacion de codigo y matematicas, parcialmente reforzada por el corpus de calibracion (gsm8k y codigo Python).
- Comportamiento "uncensored" o sin filtros, consecuencia de la abliteracion.
- Compatible con endpoints y runtimes de llama.cpp, Ollama y LM Studio.

## Casos de uso
- Chat local sin censura: ejecutar el modelo en una GPU consumer con Q4_K_M o Q5_K_M para conversaciones personales sin restricciones de contenido, aprovechando la variante abliterated.
- Asistente de escritura creativa: redaccion de narrativa, guiones o dialogos sin negativas por tematicas sensibles, con contexto largo de 40.960 tokens para proyectos extensos.
- Desarrollo de agentes locales con tool calling: integrar el modelo en pipelines de agentes que invocan funciones JSON en local para tareas de automatizacion dentro de una red sin salida a Internet.
- Generacion de codigo en cuadernos o IDE local: usar el modelo con Q5_K_M o Q6_K para asistencia de codigo en entornos privados donde no se quiere enviar el codigo a la nube.
- Investigacion en seguridad de IA y red-teaming: analizar prompts adversarios y comportamientos del modelo sin filtros para estudios academicos de alineacion y jailbreaks.
- Evaluacion de modelos cuantizados: comparar calidad y rendimiento entre Q8_0, Q6_K, Q5_K_M y Q4_K_M sobre un mismo modelo base para perspectivas de despliegue.
- Prototipos conversacionales en LM Studio u Ollama: probar rapidamente aplicaciones de chat o agentes con una interfaz grafica y sin necesidad de escribir codigo de servidor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia segun cuantizacion (aprox., 8,19B de parametros):
  - Q8_0: entorno a 8,5-9 GB.
  - Q6_K: entorno a 6,5-7 GB.
  - Q5_K_M: entorno a 5,5-6 GB.
  - Q4_K_M: entorno a 4,5-5 GB.
- GPU recomendadas para despliegue comodo: A100 40 GB, H100 80 GB, L40S 48 GB o RTX 4090 24 GB (cualquiera de estas soporta Q8_0 con contexto completo).
- GPU consumer: cabe en RTX 4090, RTX 3090, RTX 4080, RTX 4070 Ti y tarjetas con 8-12 GB usando Q4_K_M o Q5_K_M. En GPU de 6-8 GB el contexto debera reducirse.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI. Los archivos GGUF son compatibles con estos runtimes y con la libreria transformers via llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen de la cuantizacion, la GPU y la longitud del contexto.
- Tambien es posible la ejecucion en CPU con llama.cpp, con penalizacion de velocidad segun numero de nucleos y cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3-8B-abliterated-v2-GGUF | 8,19B | 40.960 | Apache 2.0 | GGUF | Cuantizacion K-Quant de variante abliterated |
| Qwen/Qwen3-8B | 8,19B | 40.960 | Apache 2.0 | safetensors | Modelo original con filtros de seguridad |
| huihui-ai/Huihui-Qwen3-8B-abliterated-v2 | 8,19B | 40.960 | Apache 2.0 | safetensors | Variante abliterated sin cuantizar |
| ggufvault/Huihui-Qwen3-8B-abliterated-v2-i1-GGUF | 8,19B | 40.960 | Apache 2.0 | GGUF | Cuantizaciones iMatrix/iQuants (IQ4_NL, IQ4_XS, IQ3_M, etc.) |

## Limitaciones y advertencias
- La abliteracion elimina o reduce los filtros de rechazo, lo que incrementa el riesgo de generar contenido danino, ilegal o eticamente problematico; no debe desplegarse en produccion publica sin moderacion adicional.
- Sesgos conocidos: no disponibles de forma especifica en la informacion proporcionada, pero hereda los sesgos del modelo Qwen3-8B original.
- Riesgo de alucinacion: presente como en cualquier modelo de 8B; no debe usarse como fuente de verdad sin verificacion.
- Idiomas soportados no documentados en la ficha; el linaje Qwen3 soporta principalmente ingles y chino, con capacidad limitada en otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero el uso de la variante abliterated para fines comerciales puede conllevar responsabilidades legales y reputacionales por contenido generado.
- La cuantizacion K-Quant introduce perdida de precision: Q4_K_M y Q5_K_M pueden mostrar degradaciones frente al modelo original en tareas de razonamiento complejo o tool calling.
- El modelo base es de diciembre de 2025 (actualizacion del repositorio), con posibles cambios derivados de la version del tokenizer y de la plantilla de chat incrustada en el GGUF.
- No hay informacion sobre temperatura y parametros de muestreo recomendados mas alla de los valores por defecto del `generation_config.json` del modelo fuente (temperature=0.6, top_p=0.95, top_k=20).

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ggufvault/Huihui-Qwen3-8B-abliterated-v2-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3-8B-abliterated-v2
- Modelo original Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Version i1-GGUF (iMatrix/iQuants): https://huggingface.co/ggufvault/Huihui-Qwen3-8B-abliterated-v2-i1-GGUF
- Organizacion ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
