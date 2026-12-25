# aa-adnane/anti-scam-qwen2.5-1.5b-gguf

## Resumen

Anti-Scam 1.5B v3 es un ajuste fino mediante LoRA (con Unsloth) del modelo Qwen2.5-1.5B-Instruct, orientado a la deteccion de fraudes en mensajes de texto, correos y anuncios de compraventa en un contexto canadiense y bilingue frances/ingles. Lo publica el usuario aa-adnane en Hugging Face en formato GGUF (cuantizacion Q8_0), pensado para ejecutarse de forma local en Ollama sin necesidad de plantilla de sistema. Resuelve un problema concreto: dar a usuarios no tecnicos una evaluacion rapida y estructurada del riesgo de un mensaje sospechoso antes de interactuar con enlaces, cuentas o pagos.

El modelo es pequeno (1.5B parametros) y su relevancia PRACTICA radica en dos factores. Primero, la licencia Apache 2.0 y el formato GGUF permiten despliegue offline en portailes, equipos portatiles o incluso telefonos, algo critico cuando la consulta contiene datos sensibles que no deberian enviarse a servicios en la nube. Segundo, cubre un nicho especifico y facilmente subestimado: suplantaciones locales canadienses (CRA/ARC, Revenu Quebec, SAAQ, Service Canada, peajes 407 ETR, Interac, bancos como Desjardins, TD, RBC, BMO o Scotiabank, y operadores como Bell, Rogers, Telus, Fido o Hydro-Quebec).

La tercera version (v3) anade generacion bilingue automatica —responde en el mismo idioma de la entrada— y amplia la deteccion a estafas de compraventa en Kijiji (compradores ausentes, codigos 2FA), estafas de tareas en Telegram o WhatsApp, falsos soportes tecnicos, alquileres fraudulentos, inversiones en criptomonedas y suplantacion familiar ("Hi Mum" / "Allo maman").

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-1.5B-Instruct) con adaptador LoRA fusionado en el torso, cuantizado a GGUF |
| Parametros totales | 1.5B (segun el nombre y la model card; el recuento oficial no esta verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0 (unico formato publicado en este repositorio; ~1.53 GB por archivo) |
| Idiomas soportados | ingles y frances (bilingue, con deteccion automatica del idioma de entrada) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con Ollama y llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen2.5-1.5B-Instruct`, un transformer decoder-only de 1.5B parametros con atencion completa y entrenamiento instruccional previo. Sobre esa base se aplico un ajuste fino por LoRA en varias iteraciones con la libreria Unsloth; en la version v3 los hiperparametros declarados son 2 epocas y learning rate 4e-5. El dataset empleado (`anti_scam_ca_v3.jsonl`) contiene 188 ejemplos bilingues frances/ingles que cubren estafas tipicas canadienses, alertas legitimas y entradas que no son mensajes a analizar.

La innovacion practica no reside en la arquitectura —es un LoRA estandar— sino en el formato de salida forzado y en la ausencia de prompt de sistema. El fine-tuning ensena al modelo a emitir siempre cuatro campos estructurados en el idioma de la entrada: `Risk Level` / `Niveau de risque` (`HIGH`/`ÉLEVÉ`, `LOW`/`FAIBLE`, `NOT APPLICABLE`/`NON APPLICABLE`), `Verdict`/`Verdict`, `Red Flags`/`Signaux d'alerte` y `Recommended Action`/`Action recommandée`. Esto permite integrarlo en Ollama con `ollama run hf.co/aa-adnane/anti-scam-qwen2.5-1.5b-gguf:Q8_0` y sin Modelfile ni SYSTEM prompt. El autor no informa sobre RLHF, DPO ni otras fases de optimizacion posteriores al LoRA.

## Capacidades

- Clasificacion de riesgo de mensajes sospechosos con salida estructurada en cuatro campos.
- Deteccion de phishing, smishing y anuncios fraudulentos de compraventa (Kijiji y similares).
- Identificacion de estafas de compraventa sin comprador, solicitudes de codigos 2FA, estafas de tareas en Telegram/WhatsApp, falsos soportes tecnicos (Geek Squad, Amazon Prime, McAfee), alquileres fraudulentos, fraude de inversiones cripto y suplantacion familiar.
- Reconocimiento de entidades canadienses legitimas para contrastar: CRA/ARC, Revenu Quebec, SAAQ, Service Canada, 407 ETR, Interac, Desjardins, TD, RBC, BMO, Scotiabank, Bell, Rogers, Telus, Fido, Hydro-Quebec, Canada Post.
- Generacion bilingue automatica (frances si la entrada es frances, ingles si es ingles).
- Discriminacion de entradas no relacionadas con mensajes sospechosos mediante la etiqueta `NOT APPLICABLE`.
- No soporta de forma declarada tool calling, function calling, agente multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Filtrado preliminar de SMS y correos en el correo o el cliente de mensajeria del usuario: el modelo se ejecuta en local via Ollama y devuelve nivel de riesgo y accion recomendada con una latencia minima por ser 1.5B.
- Atencion al cliente de operadores, bancos o agencias publicas: los equipos de soporte pueden peg ar un mensaje reenviado por el cliente para obtener una evaluacion estandarizada antes de escalar un caso.
- Formacion y concienciacion en ciberseguridad: los formadores pueden alimentar ejemplos reales canadienes (bell-paiement-ca.xyz, 407etr-pay-ca.xyz, etc.) y mostrar la salida estructurada como guion didactico.
- Extension de navegador o bot de chat para usuarios finales no tecnicos que pegan un mensaje sospechoso y reciben una respuesta en su idioma.
- Triaje en plataformas de segunda mano (Kijiji, marketplaces locales): integracion en un flujo de moderacion para marcar conversaciones con patrones de comprador ausente o solicitudes de codigo 2FA.
- Aplicaciones de teleasistencia o banca personal para mayores: el modelo puede funcionar offline y advertir sobre suplantacion familiar ("Hi Mum" / "Allo maman") o falsos soportes de suscripcion.
- Prototipado de asistentes antifraude bilingues en Canada federal: la licencia Apache 2.0 permite empotrarlo sin obligaciones de redistribucion, y el formato GGUF facilita despliegues en equipos sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q8_0 ocupa aproximadamente 1.53 GB. En la practica el modelo requiere entre 2 y 3 GB de VRAM/RAM para cargarse en Ollama o llama.cpp con su contexto por defecto, dependiendo del backend.
- GPU recomendadas: cualquier GPU consumer moderna con >=4 GB de VRAM, como RTX 3050, RTX 4060, GTX 1660 Super; tambien funciona en CPU en portatiles y en Apple Silicon (M1 o superior) via llama.cpp.
- Cabe sin problemas en GPU consumer. No requiere A100 ni H100.
- Opciones de despliegue: Ollama (soporte nativo via `ollama run hf.co/aa-adnane/anti-scam-qwen2.5-1.5b-gguf:Q8_0` o la variante del hub `a-adnane/anti-scam-1.5b:v3`), llama.cpp, y cualquier servidor compatible con GGUF y formato de chat de Qwen.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al tratarse de un 1.5B en Q8_0, en GPU consumer cabe esperar generaciones de decenas de tokens por segundo, pero no se aportan mediciones.
- El autor recomienda temperatura 0.1 y stop `[|im_end|]` para obtener salidas deterministas.

## Comparativa con modelos similares

| Aspecto | Anti-Scam 1.5B v3 | Qwen2.5-1.5B-Instruct (base) | Qwen2.5-0.5B-Instruct |
|---|---|---|---|
| Parametros | 1.5B | 1.5B | 0.5B |
| Contexto | no disponible | 32K (segun model card de Qwen; el repo no lo especifica) | 32K (segun model card de Qwen) |
| Enfoque | Deteccion antifraude bilingue Canada | Instruccional generico | Instruccional generico |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 |
| Formato de pesos | GGUF Q8_0 | safetensors (y GGUF comunitarios) | safetensors (y GGUF comunitarios) |
| Disponibilidad | Hugging Face + Ollama Hub | Hugging Face | Hugging Face |

No se han encontrado benchmarks comparativos publicados para este modelo.

## Limitaciones y advertencias

- El autor lo describe explicitamente como una herramienta ligera de triaje y concienciacion, no como un veredicto de seguridad garantizado.
- Riesgo de alucinacion: al estar entrenado sobre solo 188 ejemplos, el modelo puede generalizar mal ante estafas no representadas en el dataset o emitir advertencias sobre mensajes legitimos poco frecuentes.
- Contexto en el que esta entrenado muy acotado (mensajes SMS, correos, anuncios): otros dominios pueden recibir `NOT APPLICABLE` indebidamente.
- Sesgo geografico y linguistico: solo cubre Canada, frances e ingles. Marcas y organismos de otros paises pueden no ser reconocidos.
- La cuantizacion Q8_0 puede degradar ligeramente la precision respecto al modelo LoRA en precision completa; no se publica comparativa.
- Licencia Apache 2.0: permite uso comercial sin obligacion de redistribucion, pero no se ofrece garantia de idoneidad.
- La salida sigue un formato estricto de cuatro campos; las integraciones deben parsearla con cuidado para no romper el flujo cuando el modelo alucine un campo.
- El tamano del repositorio (6.6 GB) es notablemente superior al peso del archivo Q8_0 individual, lo que suele indicar la inclusion de cuantizaciones adicionales o ficheros auxiliares; conviene revisar el listado de ficheros antes de descargarlo.
- El recuento oficial de parametros no esta verificado segun la informacion de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/aa-adnane/anti-scam-qwen2.5-1.5b-gguf
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Ollama: https://ollama.com
