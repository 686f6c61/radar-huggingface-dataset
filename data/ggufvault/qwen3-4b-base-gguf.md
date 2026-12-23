# ggufvault/Qwen3-4B-Base-GGUF

## Resumen

`ggufvault/Qwen3-4B-Base-GGUF` es una recopilacion de pesos cuantizados en formato GGUF del modelo base Qwen3-4B-Base, publicado por el usuario ggufvault. No se trata de un modelo entrenado desde cero, sino de una conversion estatica mediante `llama.cpp` de los pesos originales de Qwen en cuatro niveles de cuantizacion K-Quant: Q8_0, Q6_K, Q5_K_M y Q4_K_M. El objetivo es facilitar el despliegue local en entornos como Ollama, llama.cpp, LM Studio, Jan u Open WebUI sin necesidad de GPU de gama alta.

El modelo subyacente es un transformer causal de 4.022 millones de parametros con una ventana de contexto maxima de 32.768 tokens, arquitectura `Qwen3ForCausalLM` y licencia Apache 2.0. Al ser la variante Base (no instruct), esta pensado para fine-tuning, investigacion y tareas de continuacion de texto, aunque la plantilla de chat ChatML embebida permite usarlo tambien en conversaciones.

Su relevancia practica radica en que ofrece una via sencilla de ejecutar un modelo Qwen3 de 4B en hardware de consumo, con archivos ya preparados para motores de inferencia locales y sin dependencias de infraestructura en la nube. El repositorio ocupa 13,3 GB e incluye los distintos niveles de cuantizacion en un unico lugar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal) |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); variantes iMatrix en repo separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (generado con llama.cpp); tambien disponible en transformers |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Base emplea la arquitectura `Qwen3ForCausalLM`, un transformer causal denso de 4,02B parametros. Esta version GGUF no incorpora entrenamiento adicional: es una conversion de pesos con cuantizacion K-Quant estatica realizada con `llama.cpp`, que reduce la precision de los pesos a bloques de 8, 6, 5 o 4 bits segun la variante. La cuantizacion Q4_K_M es la mas agresiva en tamano y la Q8_0 la mas cercana al modelo original en fidelidad numerica.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas del entrenamiento original de Qwen3-4B-Base. La model card solo documenta la plantilla de chat ChatML embebida (4.116 caracteres), los tokens de parada `<|im_end|>` y `<|im_start|>`, y el soporte de etiquetas think en la plantilla Jinja2 para modos de razonamiento. Existe un repositorio hermano con cuantizaciones iMatrix (`IQ4_NL`, `IQ4_XS`, `IQ3_M`, etc.) para quienes necesiten mayor compresion.

## Capacidades

- Generacion de texto autoregresiva en modo continuacion (modelo base) y en modo conversacional gracias a la plantilla ChatML embebida.
- Soporte de tool calling / function calling mediante el formato `<tool_call>` documentado en la plantilla Jinja2.
- Soporte de razonamiento multi-paso y etiquetas think en la plantilla de chat, orientado a modos de pensamiento.
- Capacidad multilingue: no confirmada en la informacion disponible (los idiomas del modelo base no se detallan en la model card).
- Compatibilidad con motores de inferencia locales: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Compatibilidad con el pipeline `text-generation` de transformers y con endpoints compatibles.
- No se documentan capacidades de vision, audio ni otras modalidades.

## Casos de uso

- Ejecucion local en portatiles o equipos sin GPU dedicada: las cuantizaciones Q4_K_M y Q5_K_M permiten cargar el modelo en RAM o VRAM modesta mediante Ollama o llama.cpp, ideal para prototipos y pruebas offline.
- Fine-tuning y experimentacion academica: al ser la variante Base, sirve como punto de partida para ajuste supervisado en dominios especificos (legal, medico, codigo) sin las restricciones de un modelo ya alineado.
- Generacion de texto y continuacion en pipelines de procesamiento por lotes: con 32K de contexto puede procesar documentos largos y producir resumenes o completados en entornos sin conexion.
- Asistentes conversacionales autoalojados: la plantilla ChatML y el soporte de tool calling permiten integrarlo en Open WebUI o LM Studio como chatbot con llamadas a funciones.
- Agentes sencillos con llamadas a herramientas: el formato `<tool_call>` y la logica multi-step de la plantilla Jinja2 permiten encadenar consultas a APIs o ejecucion de funciones en flujos controlados.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye cuatro niveles K-Quant en un mismo lugar, lo que facilita medir el impacto de Q8_0 frente a Q4_K_M en calidad y velocidad para un caso concreto.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente, los datos no salen del equipo, adecuado para prototipos con informacion sensible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion y overhead de llama.cpp): Q8_0 en torno a 4,5-5 GB; Q6_K en torno a 3,5-4 GB; Q5_K_M en torno a 3,2-3,5 GB; Q4_K_M en torno a 2,7-3 GB. Con contexto completo de 32K la KV cache anade varios cientos de MB adicionales.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) es suficiente para Q4_K_M y Q5_K_M; para Q8_0 conviene 8 GB o mas. En datacenter, A100, H100 o L40S sobran para este tamano.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 6 GB o mas; tambien es viable en CPU con RAM suficiente (8-16 GB).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; tambien transformers con los pesos originales.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del hardware y del nivel de cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/Qwen3-4B-Base-GGUF | 4,02B | 32.768 | apache-2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Cuantizacion K-Quant de Qwen3-4B-Base |
| Qwen/Qwen3-4B-Base | 4,02B | 32.768 | apache-2.0 | safetensors | Modelo original sin cuantizar |
| ggufvault/Qwen3-4B-Base-i1-GGUF | 4,02B | 32.768 | apache-2.0 | GGUF iMatrix (IQ4_NL, IQ4_XS, IQ3_M, ...) | Variante iQuant del mismo modelo base |
| Otros modelos 4B comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

## Limitaciones y advertencias

- Es un modelo Base, no instruct: sin fine-tuning adicional puede no seguir instrucciones de forma fiable y tiende a continuar texto en lugar de responder.
- Riesgo de alucinacion inherente a modelos de 4B; conviene validar salidas en tareas factuales.
- La cuantizacion introduce perdida de precision; Q4_K_M puede degradar tareas de razonamiento o codigo frente a Q8_0.
- Idiomas soportados no confirmados en la informacion disponible; no asumir cobertura multilingue sin verificar.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3-4B-Base conviene revisar tambien los terminos del modelo original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion comunitaria ni de pruebas de calidad publicadas.
- La plantilla de chat embebida incluye logica de etiquetas think; en modo Base el comportamiento puede diferir del esperado en modelos instruct.
- No se documentan capacidades de vision, audio ni tool calling verificado mas alla de la plantilla.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3-4B-Base-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Repositorio iMatrix hermano: https://huggingface.co/ggufvault/Qwen3-4B-Base-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
