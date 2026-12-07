# Cold-ServeLabs/Mimic-Soseki-JP-LoRA

## Resumen

Mimic - Soseki (Mimic - 漱石) es un adaptador LoRA de estilo literario en japones desarrollado por Cold-Serve Labs, un laboratorio independiente de IA. Se construye sobre el modelo base `thinkingmachines/Inkling-2-Mini`, una arquitectura MoE de 26,4B parametros totales con 5,4B activos en inferencia, y su objetivo es reproducir el registro estilistico de Natsume Soseki a partir de obras de dominio publico de Aozora Bunko (kanji y kana modernos).

El adaptador no pretende suplantar al autor: segun la model card, busca recuperar un tono de observacion sobria y pausada, evitando listas y conclusiones vacias tipicas de los modelos genericos. Funciona sin system prompt, mantiene el encoder visual del modelo base congelado (puede describir imagenes) y esta afinado mediante DPO para reducir muletillas de IA y preservar el registro cortes.

Es relevante porque demuestra que un adaptador ligero sobre un MoE de 5,4B activos puede competir en calidad estilistica con modelos frontera en japones creativo, con licencia Apache-2.0 y pesos distribuidos en safetensors y GGUF. El repositorio ocupa 3,1 GB y acumula 97 descargas desde su publicacion en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE (base: Inkling-2-Mini, 26B-A5B) |
| Parametros totales | 812.285.952 (pesos del adaptador en safetensors); base: 26,4B |
| Parametros activos | 5,4B en inferencia (modelo base MoE) |
| Longitud de contexto | no disponible (evaluado hasta 4.096 tokens en la model card) |
| Tipos de cuantizacion | GGUF y GGUF-LoRA (etiquetas del repo); cuantizaciones concretas no disponibles |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT), GGUF, GGUF-LoRA |

## Arquitectura y entrenamiento

El adaptador es un LoRA aplicado sobre `thinkingmachines/Inkling-2-Mini`, un modelo MoE con 26,4B parametros totales y 5,4B activos por token. El encoder visual del modelo base permanece congelado, por lo que el adaptador conserva capacidad de descripcion de imagenes. El ajuste se realizo sobre obras de Natsume Soseki de dominio publico procedentes de Aozora Bunko en formato de kanji y kana modernos, complementado con una fase de DPO orientada a suprimir formulas repetitivas de IA y a mantener el registro cortes en conversacion.

La model card documenta el proceso de evaluacion con temperatura 0,80 y top_p 0,92 sin system prompt, incluyendo pruebas de robustez en generaciones largas de hasta 4.096 tokens con tres semillas distintas (24 ensayos). No se especifican el numero total de tokens de entrenamiento ni la composicion exacta del dataset mas alla de la fuente literaria citada.

## Capacidades

- Generacion de texto creativo en japones con estilo literario de ensayo y prosa de observacion.
- Escritura de ficcion corta, esbozos literarios, satira social sobria y conversacion en registro cortes (`desu-masu`).
- Descripcion de imagenes gracias al encoder visual congelado del modelo base.
- Generacion sin necesidad de system prompt: el estilo se activa por defecto.
- Coherencia en generaciones largas de hasta 4.096 tokens, con 0/8 bucles de repeticion reportados en la evaluacion.
- Capacidad multilingue limitada al japones segun la model card.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso agentico.

## Casos de uso

- Generacion de ficcion literaria en japones: el adaptador produce prosa de estilo Soseki sin necesidad de instrucciones de estilo, adecuado para relatos cortos y esbozos de ciudad o naturaleza.
- Redaccion de ensayo personal y cronica urbana: su sesgo hacia la observacion pausada y la ausencia de conclusiones apresuradas encaja en columnas de opinion y diarios literarios.
- Localizacion creativa de contenido: traduccion estilizada de textos al japones con registro literario, manteniendo coherencia en pasajes de hasta 4.096 tokens.
- Descripcion de imagenes con voz literaria: al conservar el encoder visual, puede generar pies de foto y descripciones de obras de arte (la model card cita a Hiroshige) con tono de epoca.
- Chatbot de acompanamiento lector o educacion literaria: conversacion multi-turno en registro cortes sobre obras de Soseki y literatura japonesa moderna.
- Prototipado de personajes narrativos: creacion de voces consistentes para videojuegos narrativos o novelas visuales en japones, con bajo coste de inferencia al activar solo 5,4B parametros.
- Investigacion en transferencia de estilo: base reproducible (Apache-2.0, pesos abiertos) para estudiar LoRA y DPO sobre MoE en lenguas no inglesas.

## Benchmarks y rendimiento

Resultados reportados por el autor (T = 0,80, top_p = 0,92, sin system prompt), con juicio ciego de Claude Opus 5.5 y Gemini 4 Neon:

| Evaluacion | Resultado |
|---|---|
| 4 modelos, 20 preguntas en japones moderno, rango medio Opus | 2,05 (empatado en primer puesto con Claude Opus 5.5) |
| 1 contra 1 frente al base sin prompt (Opus) | 18-2-0 (90,0%), puntuacion media 3,61 frente a 2,65 |
| 1 contra 1 frente al base sin prompt (Neon) | 15-4-1 (75,0%), 3,68 frente a 2,61 |
| 1 contra 1 frente al base con prompt de Soseki (Opus) | 16-4-0 (80,0%), 3,46 frente a 2,80 |
| Texto largo 8 preguntas a 4.096 tokens (Opus) | 7-1-0 (87,5%), 3,53 frente a 2,31; 0/8 bucles |
| Robustez 3 semillas, 24 ensayos largos | 0/24 truncamientos, 23/24 finalizacion limpia (95,8%) |
| Frecuencia de formulas de IA por 1.000 caracteres | 0,11 (frente a 0,66 del base y 0,48 del base con prompt) |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador pesa 812M parametros y el repo ocupa 3,1 GB, pero la inferencia requiere cargar el modelo base MoE de 26,4B (5,4B activos).
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano del base, se requiere una GPU con memoria suficiente para 26B en cuantizacion, tipicamente A100/H100 o RTX 4090 con cuantizacion agresiva.
- Cabe en GPU de consumo: probable solo con cuantizaciones GGUF del modelo base; no confirmado en la model card.
- Opciones de despliegue: llama.cpp y Ollama mediante GGUF-LoRA; vLLM y TGI requeririan conversion del adaptador al modelo base, no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mimic - Soseki | 812M (LoRA) sobre 26,4B MoE / 5,4B activos | no disponible (probado a 4.096) | Estilo literario japones (Soseki) | Apache-2.0 | Hugging Face |
| Inkling-2-Mini (base) | 26,4B MoE / 5,4B activos | no disponible | Proposito general | Apache-2.0 | Hugging Face |
| Mimic-Twain | no disponible | no disponible | Estilo literario ingles (Twain) | Apache-2.0 | Hugging Face |
| Mimic-Wilde | no disponible | no disponible | Estilo literario ingles (Wilde) | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo esta especializado en japones; su uso en otros idiomas no esta soportado ni evaluado.
- Riesgo de alucinacion en datos facticos: es un adaptador de estilo, no un modelo de conocimiento verificado.
- La evaluacion la realiza el propio autor con jueces LLM (Claude Opus 5.5, Gemini 4 Neon), sin replicacion externa; los resultados deben tomarse con cautela.
- El estilo puede resultar inadecuado para textos tecnicos, juridicos o comerciales que exijan concision y estructura.
- La longitud de contexto real del modelo base no se documenta; las pruebas se limitan a 4.096 tokens.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base `thinkingmachines/Inkling-2-Mini` antes de un despliegue comercial.
- El adaptador requiere cargar el modelo base completo, con el coste de memoria asociado a un MoE de 26,4B.

## Enlaces

- Hugging Face: https://huggingface.co/Cold-ServeLabs/Mimic-Soseki-JP-LoRA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Pagina de la serie Mimic: https://coldservelabs.com/mimic
- Mimic-Human: https://huggingface.co/Cold-ServeLabs/Inkling-2-Mini-Mimic-Human-LoRA
- Mimic-Twain: https://huggingface.co/Cold-ServeLabs/Mimic-Twain-LoRA
- Mimic-Wilde: https://huggingface.co/Cold-ServeLabs/Mimic-Wilde-LoRA
- Apoyo al autor (Ko-fi): https://ko-fi.com/coldservelabs
