# ggufvault/Arch-Router-1.5B-GGUF

## Resumen

Arch-Router-1.5B-GGUF es la version cuantizada en formato GGUF del modelo katanemo/Arch-Router-1.5B, un modelo de 1,54 mil millones de parametros disenado especificamente para enrutamiento de peticiones y modelado de preferencias en ingles. Lo publica el usuario ggufvault, que no es el autor original del modelo base sino el responsable de la conversion a GGUF mediante llama.cpp.

El modelo hereda la arquitectura Qwen2ForCausalLM de Qwen2.5-1.5B-Instruct y una ventana de contexto de 32.768 tokens. Su proposito principal es actuar como router: dada una consulta y un conjunto de opciones o destinos, seleccionar la opcion mas adecuada segun preferencias. Es relevante porque permite desplegar localmente un componente de enrutamiento de bajo coste computacional, algo util en sistemas de orquestacion de multiples modelos o agentes.

La ficha describe un artefacto de inferencia (GGUF con cuantizaciones estaticas K-Quant) mas que un modelo entrenado desde cero. Su utilidad practica depende del modelo base original y de la calidad de la cuantizacion aplicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 1.543.714.304 (1,54B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); IQ4_NL, IQ4_XS, IQ3_M y otras iQuants en el repo ggufvault/Arch-Router-1.5B-i1-GGUF |
| Idiomas soportados | ingles (en) |
| Licencia | other |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Qwen2 (Qwen2ForCausalLM), derivado de Qwen2.5-1.5B-Instruct, con 1.543.714.304 parametros y ventana de contexto de 32.768 tokens. No se dispone de detalles sobre el entrenamiento especifico de la tarea de enrutamiento y preferencias del modelo katanemo (numero de tokens, composicion del dataset, uso de RLHF o DPO), ya que esa informacion no aparece en la documentacion proporcionada.

La version GGUF se genero mediante conversion estatica K-Quant con llama.cpp. La calibracion utilizo el corpus bartowski_v6 en su variante GGUFVault v6 Hybrid, compuesta por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, orientada a cubrir chat multi-turno, function/tool calling, razonamiento matematico con cadena de pensamiento y fragmentos de codigo. La plantilla de chat es ChatML (heredada del modelo base, compatible con `--jinja`), con tokens de parada `<|im_start|>` y `<|im_end|>`. Los valores por defecto de muestreo del modelo fuente son temperature=0.7, top_p=0.8, top_k=20 y repetition_penalty=1.1.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML.
- Enrutamiento y seleccion entre opciones o destinos segun preferencias (capacidad principal declarada por las etiquetas del modelo).
- Soporte de tool calling / function calling mediante etiquetas XML `<tool_call>` y `<tool_response>` definidas en la plantilla Jinja2.
- Razonamiento multi-paso y cadenas de pensamiento, reforzado durante la calibracion con datos de gsm8k.
- Generacion de codigo, con datos de calibracion de instrucciones Python.
- Capacidad multilingue limitada: solo ingles declarado.
- Compatibilidad con motores que consumen GGUF (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).
- Capacidades de vision, audio o thinking no disponibles.

## Casos de uso

- Enrutamiento de consultas entre multiples LLM: el modelo recibe la consulta del usuario y una lista de modelos o rutas candidatas y devuelve la opcion seleccionada, aprovechando su entrenamiento orientado a preferencias y enrutamiento.
- Orquestacion de agentes multi-modelo: se integra como primer eslabon de un pipeline donde decide si una peticion debe ir a un modelo de codigo, uno de razonamiento o uno de chat general.
- Clasificacion de intenciones en produccion: con 32.768 tokens de contexto puede clasificar conversaciones largas y elegir el flujo adecuado, con un coste de inferencia bajo al tener solo 1,54B de parametros.
- Despliegue local en estaciones de desarrollo: al existir cuantizaciones Q4_K_M y Q5_K_M, puede ejecutarse en portatiles o GPUs de consumo con llama.cpp u Ollama para prototipar sistemas de routing sin depender de la nube.
- A/B testing y evaluacion de preferencias: usado para puntuar o elegir entre respuestas candidatas en pipelines de evaluacion automatica de modelos, dado su entrenamiento en modelado de preferencias.
- Integracion en asistentes con function calling: la plantilla ChatML con etiquetas `<tool_call>` permite invocar herramientas desde un asistente local, util en entornos con requisitos de privacidad.
- Filtrado previo en sistemas RAG: decidir si la consulta requiere recuperacion documental o puede responderse directamente, con solo 1,54B de parametros y 32K de contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): aproximadamente 0,85-0,9 GB en Q4_K_M, 1,0-1,1 GB en Q5_K_M, 1,2-1,3 GB en Q6_K y 1,6-1,7 GB en Q8_0; ademas hay que sumar la KV cache, que con 32K de contexto puede ser de varios cientos de MB a 1 GB segun cuantizacion de la cache.
- El repositorio completo ocupa 5,2 GB, por lo que conviene descargar solo el archivo de la cuantizacion deseada.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM es suficiente; cabe en RTX 3050, RTX 4060, RTX 4090, A10, A100 o H100 sin problemas. No requiere GPUs de centro de datos.
- Cabe en GPU de consumo y en CPU mediante llama.cpp (incluso en equipos con 8 GB de RAM).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; tambien puede servirse a traves de servidores compatibles con la API de OpenAI, dado que el repositorio incluye la etiqueta `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles en la documentacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Arch-Router-1.5B-GGUF | 1,54B | 32.768 | Enrutamiento y preferencias (GGUF) | other | Hugging Face |
| katanemo/Arch-Router-1.5B | 1,54B | 32.768 | Enrutamiento y preferencias (safetensors) | other | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | 32.768 | Chat general en ingles/multilingue | Qwen License (Apache-like) | Hugging Face |
| RouteLLM / sistemas de enrutamiento basados en BERT | variable | variable | Enrutamiento clasico | variable | Repositorios de investigacion |

La comparativa directa con modelos de enrutamiento especializados en formato GGUF es limitada: la informacion disponible no permite confirmar alternativas equivalentes cuantizadas por otros autores.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero al derivar de Qwen2.5 y estar entrenado principalmente en ingles, es previsible un sesgo hacia contenido en ese idioma.
- Riesgo de alucinacion: el modelo esta orientado a elegir entre opciones, no a generar respuestas factuales; usarlo como generador de texto libre aumenta el riesgo de invenciones.
- Limitaciones de contexto e idioma: solo se declara ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Restricciones de licencia: la licencia `other` remite a la licencia del modelo base katanemo/Arch-Router-1.5B; conviene revisar sus terminos antes de uso comercial, ya que no es una licencia permisiva estandar.
- La cuantizacion K-Quant introduce perdida de precision frente al modelo original en safetensors; el impacto concreto en la tarea de enrutamiento no se ha medido en la documentacion.
- La tarea declarada (routing/preference) implica que el modelo puede no comportarse como un asistente generalista aunque comparta arquitectura con Qwen2.5-1.5B-Instruct.
- Los archivos iQuant (IQ4_NL, IQ4_XS, IQ3_M) se encuentran en otro repositorio (ggufvault/Arch-Router-1.5B-i1-GGUF) y no estan cubiertos por esta ficha.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Arch-Router-1.5B-GGUF
- Modelo base: https://huggingface.co/katanemo/Arch-Router-1.5B
- Linea de ascendencia (Qwen2.5-1.5B-Instruct): https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio de iQuants del mismo autor: https://huggingface.co/ggufvault/Arch-Router-1.5B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
