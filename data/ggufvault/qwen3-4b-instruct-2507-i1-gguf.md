# ggufvault/Qwen3-4B-Instruct-2507-i1-GGUF

## Resumen

Qwen3-4B-Instruct-2507-i1-GGUF es una coleccion de pesos cuantizados en formato GGUF del modelo Qwen/Qwen3-4B-Instruct-2507, publicada por el usuario ggufvault. La cuantizacion se ha realizado con llama.cpp y emplea el metodo iMatrix ("i1-GGUF"), con variantes no lineales IQ4_NL, IQ4_XS e IQ3_M y proteccion de tensores de salida y embedding en Q8_0. Incluye plantilla de chat ChatML embebida en los metadatos del GGUF, lista para motores locales como llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo base es un transformer causal de 4.022.468.096 parametros (4,02 B) con clase de arquitectura Qwen3ForCausalLM y una ventana de contexto declarada de 262.144 tokens. Los archivos estan calibrados con un corpus hibrido de chat multi-turno, tool calling, razonamiento matematico y codigo (bartowski_v6), lo que busca preservar el comportamiento de funcionamiento y codigo despues de cuantizar a 4 y 3 bits.

Su relevancia practica es directa: permite ejecutar un modelo instructivo de 4 B con contexto muy largo en GPU de consumo y en CPU, con licencia Apache 2.0, sin depender de servicios en la nube. El repositorio ocupa 6,9 GB en total y acumula 2.664 descargas en el Hub desde su creacion el 13 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso, clase Qwen3ForCausalLM |
| Parametros totales | 4.022.468.096 (4,02 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (256 K) |
| Tipos de cuantizacion | GGUF: IQ4_NL, IQ4_XS, IQ3_M con matriz de importancia (imatrix); tensores de salida y embedding en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de transformadores con libreria llama.cpp/Ollama/LM Studio) |

Datos adicionales del repositorio: tamano total 6,9 GB; perfil de cuantizacion "sota_protect" con corpus de referencia bartowski_v6; calibracion con `--chunks 40 --chunk 512` (unos 20.480 tokens de calibracion); parametros de muestreo por defecto del modelo base: temperature=0,7, top_p=0,8, top_k=20; tokens de parada `<|im_end|>` y `<|im_start|>`.

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso de 4,02 B de parametros. Esta ficha describe la version cuantizada, por lo que no hay informacion en la documentacion proporcionada sobre la composicion del dataset de preentrenamiento, el numero de tokens vistos, ni sobre si se aplicaron fases de RLHF, DPO o supervision de procesos en el modelo original. Tampoco se detalla el esquema de atencion concreto (GQA, ventanas deslizantes o RoPE parcial), mas alla de la clase de arquitectura Qwen3ForCausalLM y la ventana de 262.144 tokens.

La parte especifica de esta publicacion es el proceso de cuantizacion. Se han generado cuantizaciones no lineales IQ (IQ4_NL, IQ4_XS, IQ3_M) mediante llama.cpp con una matriz de importancia derivada de un corpus calibrado llamado bartowski_v6, definido por el autor como un hibrido de chat, tool calling, codigo y cadena de pensamiento: la base de calibracion de Bartowski `calibration_datav5.txt` combinada con teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. La calibracion se ejecuto con 40 fragmentos de 512 tokens, es decir, unos 20.480 tokens. Se aplica un perfil de proteccion de tensores ("sota_protect") que mantiene las capas de embedding y de salida en Q8_0 para reducir la degradacion de la perplejidad en cuantizaciones de bajo bit. El chat template ChatML del modelo base se ha copiado integro en la clave `tokenizer.chat_template` del GGUF, con soporte para la etiqueta jinja2 y para el formato de herramientas en XML.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML y tokens de parada especificos.
- Razonamiento y resolucion de problemas, con datos de calibracion que incluyen cadenas de pensamiento y GSM8K.
- Generacion y edicion de codigo, reforzada en la calibracion con instrucciones de Python.
- Tool calling / function calling segun el esquema documentado: los JSON de herramientas se pasan entre las etiquetas `<tools>` y el modelo responde con `<tool_call>` y un objeto `{"name", "arguments"}`.
- Uso en agentes simples, con el bucle de llamada a herramienta y respuesta en el turno de rol `tool`.
- Contexto de hasta 262.144 tokens, adecuado para documentos largos y conversaciones extensas.
- Capacidades multilingues: no disponibles (no declaradas en el repositorio).
- Capacidades de vision, audio o modo thinking explícito: no disponibles en la informacion proporcionada.
- Empaquetado listo para llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con plantilla jinja2 embebida.

## Casos de uso

- Asistente local de desarrollo en portatil o escritorio: con la cuantizacion IQ4_XS o IQ4_NL se carga en GPU de 4-6 GB de VRAM o en CPU, permitiendo autocompletado, explicacion de codigo y generacion de tests sin enviar codigo a terceros; la licencia Apache 2.0 no impone restricciones de redistribucion.
- Automatizacion de pipeline de CI: el modelo, servido con llama.cpp o Ollama, puede revisar diffs y sugerir parches en un paso previo a la integracion, con llamadas a herramientas para consultar informacion del repositorio mediante el esquema de `<tool_call>`.
- Agente de consulta documental con contexto largo: aprovechando la ventana de 262.144 tokens, se pueden inyectar manuales, actas o especificaciones extensas y preguntar de forma iterativa sin recuperacion externa obligatoria.
- Educacion y tutoria de matematicas: el calibrado incluye GSM8K y cadenas de razonamiento, adecuado para generar explicaciones paso a paso en un entorno local sin conexion.
- Prototipado de agentes y evaluacion de herramientas: el formato de function calling documentado permite probar coordinadores de agentes que encadenan llamadas JSON, con poca latencia en GPU de consumo.
- Generacion de texto en entornos sin red o con restricciones regulatorias: despliegue completamente en local (Ollama o llama.cpp) en equipos de cliente, evitando el tratamiento de datos en servicios externos.
- Simulacion de conversaciones multi-turno para evaluacion de calidad: la ventana larga por defecto permite mantener historicos de chat extensos y analizar consistencia entre turnos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. El repositorio menciona la etiqueta `eval-results` y el uso de GSM8K y Python como datos de calibracion, pero no incluye tablas de evaluacion ni cifras comparativas por cuantizacion. No se deben interpretar esos datos como resultados de rendimiento.

## Requisitos de hardware

- VRAM aproximada de inferencia (depende de la longitud de contexto y del backend): IQ3_M alrededor de 2,3-2,8 GB de pesos; IQ4_XS en torno a 2,8-3,4 GB; IQ4_NL en torno a 3,0-3,6 GB. A estos valores hay que sumar KV cache y buffers; con 262.144 tokens el coste de KV crece de forma significativa, por lo que en GPU de consumo conviene limitar el contexto.
- GPU recomendadas: NVIDIA RTX 3060 12 GB, RTX 4070, RTX 4090, L4, A10G, A100 y H100 funcionan sin problema por capacidad; el modelo es de tamano pequeno y no requiere A100 ni H100, que solo aportarian mas throughput en servido por lotes.
- Cabe en GPU de consumo: si, en tarjetas de 4-6 GB de VRAM en cuantizacion IQ3_M o IQ4_XS con contexto moderado; en 6-8 GB se maneja con holgura un contexto de decenas de miles de tokens.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama, LM Studio, Jan, Open WebUI. El repo indica libreria transformers, pero al ser GGUF el runtime principal es llama.cpp. No se indica soporte de vLLM o TGI en la documentacion proporcionada; ambos requieren normalmente pesos safetensors, no GGUF, por lo que no estan garantizados para esta publicacion.
- Latencia y throughput: no disponibles. Al ser un modelo de 4 B cuantizado a 3-4 bits, cabe esperar decenas de tokens por segundo en GPU de consumo, pero no se ha publicado ninguna medicion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Tipo |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507-i1-GGUF (esta publicacion) | 4,02 B | 262.144 tokens | Apache 2.0 | GGUF en el Hub | Cuantizacion IQ de terceros |
| Qwen/Qwen3-4B-Instruct-2507 | 4,02 B | 262.144 tokens | Apache 2.0 | Peso original en safetensors | Modelo base |
| ggufvault/Qwen3-4B-Instruct-2507-GGUF | 4,02 B | 262.144 tokens | Apache 2.0 | GGUF K-quants (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Otra variante del mismo autor |
| Otros cuantizadores del mismo base (no disponibles en la informacion) | 4,02 B | 262.144 tokens | Apache 2.0 | GGUF | no disponible |

La comparativa de rendimiento numerico no esta disponible: no hay cifras de MMLU, HumanEval, GSM8K ni medidas de perplejidad por cuantizacion. La unica diferencia objetiva documentada entre esta publicacion y su hermana de K-quants es el metodo de cuantizacion: IQ no lineal con imatrix y proteccion de embedding/salida en esta frente a Q-quants estaticos en la otra.

## Limitaciones y advertencias

- Sesgos: no disponibles; la model card no documenta sesgos evaluados. El modelo base Qwen deberia heredar los sesgos de sus datos de preentrenamiento.
- Riesgo de alucinacion: inherente a un modelo de 4 B de parametros; no se aportan datos de evaluacion de herramientas o veracidad.
- Perdida de calidad por cuantizacion: las variantes IQ3_M e IQ4_XS introducen degradacion medible frente a los pesos originales; para tareas sensibles a formato estricto o codigo complejo conviene usar IQ4_NL o los Q-quants mas altos publicados en el repositorio hermano.
- El chat template se ha copiado del modelo base; no se ha verificado en esta ficha su comportamiento completo con todas las herramientas y versiones de llama.cpp. Requiere EOS/LOS correctos: `<|im_end|>` y `<|im_start|>`.
- Idiomas soportados: no disponibles en el repositorio; no se debe asumir cobertura multilingue mas alla de lo que declare el modelo base.
- Licencia Apache 2.0: permite uso comercial y modificaciones con atribucion, pero no existe garantia ni responsabilidad del autor de la cuantizacion ni de Qwen.
- Al ser una cuantizacion de terceros, la responsabilidad sobre la calidad de los pesos recae en el autor ggufvault; los datos de descargas (2.664) y likes (0) sugieren poca validacion comunitaria.
- Contexto de 262.144 tokens: activar el contexto completo exige memoria considerable al margen de los pesos y degrada el rendimiento en GPU de consumo; conviene limitar `--ctx-size` segun el equipo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3-4B-Instruct-2507-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Variante K-quants del mismo autor: https://huggingface.co/ggufvault/Qwen3-4B-Instruct-2507-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Corpus de calibracion bartowski: https://huggingface.co/datasets/bartowski/calibration_v5
- Dataset OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset Python code instructions: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
