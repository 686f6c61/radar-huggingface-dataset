# ggufvault/Phi-4-mini-instruct-GGUF

## Resumen

Phi-4-mini-instruct-GGUF es la version cuantizada en formato GGUF del modelo microsoft/Phi-4-mini-instruct, publicada por el usuario ggufvault. Se trata de un modelo de lenguaje causal de 3,84 mil millones de parametros orientado a generacion de texto, conversacion, codigo y razonamiento, con una ventana de contexto maxima de 131.072 tokens. Su proposito es facilitar el despliegue local en entornos con recursos limitados mediante cuantizaciones estaticas K-Quant generadas con llama.cpp.

La relevancia de esta publicacion radica en que permite ejecutar el modelo base de Microsoft en herramientas ampliamente adoptadas como Ollama, llama.cpp, LM Studio, Jan y Open WebUI, sin necesidad de GPU de gama alta. El repositorio ofrece cuatro variantes de cuantizacion (Q8_0, Q6_K, Q5_K_M y Q4_K_M) que cubren desde un uso de maxima fidelidad hasta el equilibrio recomendado entre velocidad y calidad con Q4_K_M (2,64 GB).

El modelo esta publicado bajo licencia MIT, soporta conversaciones multi-turno con plantilla de chat Phi y admite tool calling mediante la plantilla Jinja incrustada en el fichero GGUF. No es un modelo multimodal ni incorpora vision o audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Phi3ForCausalLM (transformer decoder-only) |
| Parametros totales | 3.836.021.856 (3,84 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); variantes iQuant IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | Multilingue; etiquetados: arabe, chino, checo, danes, neerlandes, ingles y finlandes |
| Licencia | MIT |
| Formato de pesos | GGUF |

Tamanos de fichero y requisitos minimos de memoria:

| Cuantizacion | Tamano | RAM / VRAM minima | Comentario del autor |
|---|---|---|---|
| Q8_0 | 4,08 GB | ~5,0 GB | Maxima calidad GGUF, practicamente indistinguible de BF16 |
| Q6_K | 3,30 GB | ~4,0 GB | Alta calidad, recomendada |
| Q5_K_M | 2,96 GB | ~3,7 GB | Equilibrio calidad/memoria, recomendada |
| Q4_K_M | 2,64 GB | ~3,2 GB | Mejor relacion velocidad-calidad (~4,85 bpw), opcion mas popular |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Phi-3/Phi-4 de Microsoft y sigue la arquitectura Phi3ForCausalLM, un transformer causal decoder-only con 3,84 mil millones de parametros. No se dispone en la informacion proporcionada de detalles sobre numero de capas, dimensiones de atencion, composicion del dataset original de entrenamiento ni etapas de RLHF o DPO aplicadas por Microsoft.

La aportacion especifica de este repositorio es la cuantizacion. ggufvault ha generado las variantes K-Quant mediante llama.cpp y ha documentado el corpus de calibracion empleado: el llamado GGUFVault v6 Hybrid, que combina el fichero calibration_datav5.txt de Bartowski con teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. El objetivo de esta mezcla estratificada es cubrir de forma equilibrada conversacion multi-turno, llamadas a herramientas y funciones, razonamiento matematico con cadena de pensamiento y fragmentos de codigo, de modo que las cuantizaciones conserven bien el comportamiento en esos dominios concretos.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat Phi (system, user, assistant).
- Razonamiento y matematicas de tipo cadena de pensamiento, con calibracion especifica sobre GSM8K.
- Generacion y comprension de codigo, calibrada sobre instrucciones de programacion en Python.
- Soporte de tool calling / function calling mediante la plantilla Jinja incrustada en el GGUF, con marcadores de herramienta en los mensajes de sistema.
- Capacidad multilingue, con cobertura declarada para arabe, chino, checo, danes, neerlandes, ingles y finlandes, ademas de la etiqueta generica multilingue.
- Encaje en pipelines de agentes y razonamiento en varios pasos gracias a la ventana de 131.072 tokens y a la plantilla compatible con descripcion de herramientas.
- Tokens de parada configurados: `<|end|>`, `<|endoftext|>`, y etiquetas propias de la plantilla Phi.
- No se declara soporte de vision, audio ni modos de pensamiento extendido especificos.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con memoria amplia gracias a la ventana de 131.072 tokens, lo que permite mantener historiales largos y contexto de cliente sin recortar sistematicamente.
- Asistentes de codigo en local: con 3,84 B de parametros y cuantizacion Q5_K_M (2,96 GB) se puede desplegar en portatiles con GPU de consumo y ofrecer autocompletado, generacion de funciones y explicaciones de codigo calibradas sobre instrucciones Python.
- Agentes con tool calling: la plantilla Jinja incrustada admite descripcion de herramientas en el mensaje de sistema, lo que permite integrar el modelo en flujos de agente que llamen a APIs externas en entornos sin conexion a proveedores en la nube.
- Tutorizacion matematica basica: la inclusion de GSM8K en el corpus de calibracion busca preservar el razonamiento paso a paso en problemas aritmeticos y de enunciado, adecuado para aplicaciones educativas en local.
- Analisis de documentos extensos: los 128 K de contexto permiten resumir, extraer claves y responder preguntas sobre contratos, informes o logs largos dentro de un unico prompt sin troceado agresivo.
- Prototipado e investigacion reproducible: investigadores que necesiten un modelo pequeno y determinista pueden correr las mismas cuantizaciones en llama.cpp u Ollama para comparar calidad entre niveles de compresion.
- Despliegue privado en hardware modesto: con Q4_K_M (2,64 GB, ~3,2 GB de RAM/VRAM) cabe en mini-PC y Raspberry-like con GPU integrada, evitando la salida de datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye tablas con MMLU, HumanEval, GSM8K ni comparaciones numericas entre cuantizaciones; solo documenta el corpus de calibracion y la recomendacion cualitativa de cada nivel.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (segun fichero publicado): ~3,2 GB con Q4_K_M, ~3,7 GB con Q5_K_M, ~4,0 GB con Q6_K y ~5,0 GB con Q8_0, sumando siempre margen para el contexto activo y el runtime.
- GPU recomendadas: cualquier GPU consumer con al menos 6 GB de VRAM como RTX 3060, RTX 4060, RTX 4070 o superior; en tarjetas profesionales, A10, L4, A100 o H100 ofrecen margen sobrado y mayor throughput, aunque el modelo esta claramente optimizado para entornos modestos.
- Cabe en GPU de consumo: si, en tarjetas de 6 GB o mas incluso con Q8_0; en GPUs integradas o Apple Silicon con 8 GB de memoria unificada funciona con Q4_K_M.
- Opciones de despliegue: llama.cpp (CLI y servidor OpenAI-compatible), Ollama (`ollama run hf.co/ggufvault/Phi-4-mini-instruct-GGUF:Q4_K_M`), LM Studio, Jan y Open WebUI. El autor incluye el flag `--jinja` para activar la plantilla de chat embebida.
- Latencia y throughput: no disponible. El autor no publica mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Phi-4-mini-instruct-GGUF (este) | 3,84 B | 131.072 | MIT | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Cuantizacion estatica K-Quant por ggufvault |
| microsoft/Phi-4-mini-instruct | 3,84 B | 131.072 | MIT | safetensors (BF16) | Modelo original de Microsoft, sin cuantizar |
| ggufvault/Phi-4-mini-instruct-i1-GGUF | 3,84 B | 131.072 | MIT | GGUF (iQuants IQ4_NL, IQ4_XS, IQ3_M) | Variante con cuantizacion iMatrix del mismo autor |

No se dispone en la informacion proporcionada de datos de rendimiento para comparar frente a otros modelos GGUF de tamano similar (por ejemplo, derivados de Llama 3.2 3B o Qwen2.5 3B); la comparativa se limita a variantes del mismo modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada; se asumen los del modelo base microsoft/Phi-4-mini-instruct, que no constan en este repositorio.
- Riesgo de alucinacion: inherente a un modelo de 3,84 B; el repositorio no incluye evaluaciones de fidelidad factual.
- Limitaciones de contexto e idioma: aunque la ventana es de 131.072 tokens, el rendimiento real con contextos muy largos puede degradarse y no se aportan mediciones de calidad por longitud. Los idiomas etiquetados son arabe, chino, checo, danes, neerlandes, ingles y finlandes; el castellano no figura explicitamente entre los idiomas etiquetados.
- Restricciones de licencia: MIT permite uso comercial, modificacion y redistribucion siempre que se conserve el aviso de copyright; no se imponen restricciones adicionales en este repo, pero conviene verificar los terminos del modelo base de Microsoft.
- La plantilla de chat debe aplicarse correctamente (`--jinja` en llama.cpp o `tokenizer.chat_template`); sin ella, la calidad conversacional cae notablemente.
- Al ser cuantizaciones estaticas K-Quant, la perdida de precision crece al bajar de Q5_K_M; el autor recomienda Q6_K o Q5_K_M cuando la calidad sea critica.
- El autor distingue entre este repositorio y las variantes iQuant en otro repo; no mezclar ficheros de ambos en un mismo despliegue.
- Se ha generado en diciembre de 2026 y el repositorio ha recibido 1.609 descargas hasta la fecha; no hay validaciones independientes publicas recogidas en esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Phi-4-mini-instruct-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Variante iQuant del mismo autor: https://huggingface.co/ggufvault/Phi-4-mini-instruct-i1-GGUF
- Autor ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Fichero Q4_K_M recomendado: https://huggingface.co/ggufvault/Phi-4-mini-instruct-GGUF/resolve/main/Phi-4-mini-instruct-Q4_K_M.gguf
