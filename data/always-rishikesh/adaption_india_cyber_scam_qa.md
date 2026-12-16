# always-rishikesh/adaption_india_cyber_scam_qa

## Resumen

ScamShield India (adaption_india_cyber_scam_qa) es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen3-4B-Base, desarrollado por el usuario always-rishikesh en el marco del HackCulture x Adaption "Adaptive Intelligence Challenge". Su proposito es responder preguntas sobre estafas online y telefonicas en India, ofreciendo un veredicto claro (si es o no una estafa), las razones, los pasos inmediatos a seguir y los canales oficiales de denuncia (linea de ayuda 1930 y cybercrime.gov.in).

El adaptador se entrena mediante SFT con la plataforma AutoScientist de Adaption sobre el dataset sintetico india_cyber_scam_qa, que parte de unas 1.000 pares pregunta-respuesta generados con la herramienta "Invent a Dataset" y se amplia hasta 19.330 filas mediante aumento de dominio y diversidad. El modelo base Qwen3-4B-Base aporta la arquitectura transformer subyacente; el adaptador anade conocimiento especializado en deteccion de fraude con un coste de almacenamiento de aproximadamente 0,5 GB.

La relevancia actual radica en que las estafas digitales en India (UPI, OTP, KYC, falsas ofertas de empleo, "arresto digital") son un problema creciente, y este adaptador demuestra un flujo de trabajo reproducible de fine-tuning ligero con LoRA sobre un modelo de 4B parametros que puede desplegarse en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B-Base) con adaptador LoRA |
| Parametros totales | 4B (modelo base) + adaptador LoRA (r=64, alpha=128) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles; hindi y otras lenguas indias solo ligeramente cubiertas) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-4B-Base, un transformer de 4.000 millones de parametros. El fine-tuning se realiza con SFT (supervised fine-tuning) en formato chat, usando LoRA con rango 64, alpha 128, dropout 0, learning rate 1e-5, 7 epocas, batch size maximo, scheduler coseno con 0,5 ciclos, warmup ratio 0,05, weight decay 0,01 y max_grad_norm 1. Los modulos entrenables del LoRA son k_proj, up_proj, o_proj, q_proj, down_proj, v_proj y gate_proj. No se entrena sobre las entradas (train_on_inputs=false).

Los datos de entrenamiento son sinteticos: se parte de aproximadamente 1.000 pares pregunta-respuesta generados con la herramienta "Invent a Dataset" de Adaption, con preguntas cotidianas en ingles sencillo, a veces mezcladas con terminos en hindi. Las respuestas incluyen veredicto, razonamiento, pasos de accion inmediata y canales de denuncia. La augmentacion de dominio y diversidad de Adaption expande el conjunto a 19.330 filas con la siguiente distribucion: tecnologia (52%), gobernanza (14%), how-to (10%), finanzas personales (5%), corporativo-negocio (5%), codigo (4%), matematicas (3%), legal (2%), carrera-lugar de trabajo (2%), escritura-edicion-comunicacion (2%) y lenguaje (1%). El autor advierte explicitamente que los datos son sinteticos y no fueron escritos ni verificados por profesionales de prevencion de fraude.

## Capacidades

- Generacion de texto conversacional en ingles sobre estafas online y telefonicas en India.
- Emite un veredicto claro (si es estafa o no), razonamiento, pasos inmediatos y canales oficiales de denuncia (1930 y cybercrime.gov.in).
- Cubre UPI, codigos QR, OTP, KYC, bloqueo de SIM, falsas ofertas de empleo con "tarifa de registro", acoso de apps de prestamos, llamadas de mensajeria/paqueteria y "arresto digital", loterias, premios y cashback.
- Responde sobre que hacer despues de una estafa y donde denunciarla.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta modo thinking, vision ni audio.
- Capacidades multilingues limitadas: entrenado principalmente en ingles; hindi y otras lenguas indias solo ligeramente cubiertas.

## Casos de uso

- Asistente de primera linea para victimas de fraude: el modelo puede recibir la descripcion de una situacion sospechosa y devolver un veredicto con pasos inmediatos y el numero 1930, gracias a su entrenamiento especifico en el dominio.
- Chatbot de concienciacion en portales bancarios o de telecomunicaciones: integrado como componente de respuesta a preguntas frecuentes sobre UPI, OTP y KYC, con respuestas en lenguaje sencillo y calmado.
- Filtro previo en lineas de atencion al cliente: clasificar consultas entrantes como "posible estafa" y derivar a un agente humano con el contexto y los pasos recomendados.
- Generacion de material educativo: producir respuestas tipo FAQ sobre modalidades de fraude (falsas ofertas de empleo, prestamos, "arresto digital") para campanas de concienciacion.
- Soporte a ONG y organismos de consumo: como borrador asistido de respuestas a consultas ciudadanas, siempre con revision humana antes de publicar.
- Prototipado de sistemas de deteccion de fraude: el adaptador sirve como componente de razonamiento en un pipeline mayor que combine reglas y clasificadores, aprovechando su tamano reducido (4B) para despliegue en hardware modesto.
- Investigacion academica sobre fine-tuning LoRA: caso reproducible de adaptacion de dominio con AutoScientist sobre Qwen3-4B-Base, util como referencia metodologica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor reporta unicamente win rates de la comparacion automatizada de Adaption AutoScientist frente al modelo base:

| Evaluacion | Win rate vs. modelo base |
|---|---|
| Global (conjunto del proyecto) | 84 frente a 16 |
| Dominio tecnologia | 91% |

El propio autor advierte que estos win rates proceden de una comparacion automatizada de Adaption, no de un benchmark de precision general ni de una auditoria independiente de correccion de respuestas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa para un modelo de 4B en precision completa serian necesarios aproximadamente 8-10 GB; en cuantizacion de 4 bits, del orden de 3-4 GB, aunque estos valores no estan confirmados por el autor.
- GPU recomendadas: no disponible. El codigo de ejemplo usa device_map="auto", por lo que el modelo puede repartirse entre GPU y CPU.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 8 GB o mas en cuantizacion, pero no hay datos confirmados en la model card.
- Opciones de despliegue: transformers + peft + accelerate (segun el ejemplo del autor, con merge_and_unload() para fusionar el LoRA y acelerar la inferencia). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas por el autor frente a alternativas. Como referencia estructural, el modelo se puede situar frente a otros adaptadores LoRA sobre modelos de 4B y frente al propio Qwen3-4B-Base sin adaptar:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_india_cyber_scam_qa (LoRA sobre Qwen3-4B-Base) | 4B + LoRA | no disponible | win rate 84 vs 16 frente al base (evaluacion Adaption) | other | Hugging Face, 31 descargas, 1 like |
| Qwen/Qwen3-4B-Base | 4B | no disponible | referencia base | no disponible en esta ficha | Hugging Face |
| Otros adaptadores LoRA de dominio sobre Qwen3-4B | 4B + LoRA | no disponible | no disponible | variable | no disponible |

No se conocen modelos comparables especificos de deteccion de estafas en India con datos publicos en la informacion disponible.

## Limitaciones y advertencias

- Modelo pequeno (4B) fine-tuneado mayoritariamente sobre datos sinteticos: puede dar respuestas incorrectas o incompletas.
- Los datos de entrenamiento no fueron escritos ni verificados por profesionales de prevencion de fraude.
- Cobertura linguistica limitada: principalmente ingles; hindi y otras lenguas indias solo ligeramente cubiertas.
- Los numeros de telefono de ayuda y sitios web pueden cambiar; el autor recomienda confirmarlos siempre en fuentes oficiales.
- No constituye asesoramiento legal, financiero ni policial, y no debe ser la unica salvaguarda en un sistema de prevencion de fraude.
- Riesgo de alucinacion en un dominio sensible: el modelo podria inventar procedimientos o canales de denuncia.
- Licencia "other": no se detallan los terminos exactos en la informacion disponible, por lo que el uso comercial requiere revisar la licencia del repositorio y la del modelo base Qwen3-4B-Base.
- Los win rates reportados (84 vs 16 global, 91% en tecnologia) proceden de una comparacion automatizada de Adaption, no de una auditoria independiente.
- En caso de fraude, el autor indica llamar al 1930 (National Cyber Crime Helpline) o denunciar en cybercrime.gov.in, y contactar inmediatamente con el banco; nunca compartir OTP, PIN ni contrasenas.

## Enlaces

- Hugging Face: https://huggingface.co/always-rishikesh/adaption_india_cyber_scam_qa
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset: https://huggingface.co/datasets/always-rishikesh/india_cyber_scam_qa
- Adaption: https://adaptionlabs.ai
- Portal oficial de denuncia de ciberdelitos en India: https://cybercrime.gov.in
- Linea de ayuda nacional de ciberdelitos (India): 1930
