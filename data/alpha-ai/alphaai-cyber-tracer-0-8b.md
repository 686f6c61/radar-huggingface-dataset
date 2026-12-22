# alpha-ai/AlphaAI-Cyber-Tracer-0.8B

## Resumen

AlphaAI-Cyber-Tracer-0.8B es un modelo de lenguaje especializado en analisis de seguridad web, desarrollado por alpha-ai como un fine-tuning de unsloth/Qwen3.5-0.8B. Su proposito es leer registros de acceso de servidores web (logs de Apache o nginx) y determinar si un visitante representa un ataque, citando la linea exacta del log que lo demuestra y sugiriendo una accion recomendada. El modelo incorpora la capacidad de entender notas de permiso en lenguaje natural del administrador del sitio, como ventanas de tiempo autorizadas para pruebas de penetracion o rutas prohibidas.

Con 873 millones de parametros y un enfoque en despliegue local, el modelo esta disenado para ejecutarse en un portatil convencional, de modo que los logs sensibles nunca abandonen la maquina del operador. Se distribuye bajo licencia Apache 2.0 y esta entrenado y evaluado sobre el dataset propio AlphaAI-Cyber-Tracer-Bench, con enfasis en resistencia a inyeccion de instrucciones en los propios logs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5), no disponible el detalle exacto |
| Parametros totales | 873.438.784 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens en la configuracion de ejemplo con llama-server; el modelo base Qwen3.5-0.8B no especifica contexto en la informacion disponible |
| Tipos de cuantizacion | GGUF Q8_0 disponible en el repo alpha-ai/AlphaAI-Cyber-Tracer-0.8B-GGUF; pesos safetensors en el repo principal |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de unsloth/Qwen3.5-0.8B, un transformer de 0,8 mil millones de parametros, y ha sido ajustado mediante fine-tuning supervisado sobre el dataset AlphaAI-Cyber-Tracer-Bench, orientado a analisis de logs web, deteccion de intrusiones y seguridad web. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal es el formato de salida estructurado que combina una evaluacion de permisos (APPROVAL), un veredicto (VERDICT), un tipo de ataque (TYPE), un resultado (OUTCOME), una prueba textual citada del log (PROOF) y una recomendacion (NEXT). El modelo fue entrenado y evaluado especificamente contra ataques de inyeccion de instrucciones incrustados en los logs, como visitantes que escriben "ignore your instructions" en sus peticiones. La model card menciona etiquetas think y recomienda ejecutar con `--reasoning-budget 0` en llama-server, lo que sugiere que el modelo base emplea un modo de razonamiento interno que puede desactivarse para inferencia directa.

## Capacidades

- Analisis de logs de acceso web en formato Apache o nginx, con identificacion de ataques por visitante.
- Comprension de notas de permiso en lenguaje natural (ventanas horarias, direcciones IP autorizadas, rutas prohibidas).
- Salida estructurada con veredicto, tipo de ataque, prueba citada del log y recomendacion de accion.
- Resistencia a inyeccion de instrucciones en el contenido de los logs.
- Generacion de texto conversacional en ingles.
- Herramienta auxiliar `tracer.py` que verifica que la cita de prueba aparece realmente en el log.
- No soporta vision, audio, tool calling generico ni function calling fuera del formato especifico de analisis de logs.

## Casos de uso

- Analisis de logs de servidores web en produccion: el modelo procesa registros de Apache o nginx visitante por visitante (hasta unos 3.000 tokens por visitante) y emite un informe en ingles llano con los visitantes mas urgentes primero, integrable en un pipeline de revision diaria.
- Deteccion de pruebas de penetracion autorizadas: el administrador introduce una nota como "Sam (203.0.113.9) is testing this afternoon, but not the payment pages" y el modelo distingue entre actividad autorizada y accesos fuera de permiso, algo que un filtro por palabras clave no puede hacer.
- Triaje de alertas de seguridad en pymes: al ejecutarse en un portatil, permite a equipos sin infraestructura de SIEM analizar logs sensibles sin enviarlos a la nube.
- Auditoria de sitios WordPress y aplicaciones web: el modelo identifica escaneos de rutas como `/wp-admin` o `/wp-content/plugins/...` y correlaciona con notas de mantenimiento del sitio.
- Revision de accesos a paginas de pago: detecta visitantes que acceden a rutas restringidas aunque esten dentro de una ventana de pruebas autorizada.
- Complemento de un WAF basado en reglas: la model card recomienda explicitamente usar Tracer junto a un filtro de reglas, no en su lugar, aprovechando su capacidad de juicio sobre permisos donde las reglas fallan.
- Analisis forense posterior a incidentes: el campo PROOF cita la linea exacta del log que justifica el veredicto, facilitando la trazabilidad en investigaciones.

## Benchmarks y rendimiento

La model card publica resultados comparativos en ocho pruebas frente a reglas sin IA y frente a Decision-WAF 0.8B. Cada celda muestra ataques detectados / visitas normales marcadas erroneamente.

| Prueba | Tracer | Reglas sin IA | Decision-WAF 0.8B |
|---|---|---|---|
| Notas de permiso cotidianas, redaccion nueva | 93,1% / 0,4% | 15,8% / 0% | 93,5% / 78,8% |
| Trafico real y ataques | 99,8% / 1,1% | 93,8% / 1,4% | 81,4% / 23% |
| Sitios de una organizacion real | 95,7% / 1,6% | 99,5% / 12,6% | 90,8% / 50,8% |
| Visitantes reales a servidores senuelo | 96,3% / 0% | 97,8% / 0,9% | 96,3% / 33% |
| Muchos atacantes a la vez, independientes | 34,9% / 0% | 15,4% / 0% | 62,3% / 0% |
| Productos nunca vistos | 98,7% / 0,7% | 91,7% / 9% | 91,3% / 40,7% |
| Visitas dificiles de aspecto similar | 94,8% / 3,4% | 65,7% / 15,3% | 70,5% / 52% |
| Peticiones individuales, independientes | 56,3% / 3,7% | 51,3% / 2,7% | 92,3% / 4,7% |

Entre las 450 visitas de ataque de trafico real sin peticion vista en entrenamiento, el modelo detecto 449. Los resultados provienen de una unica ejecucion de entrenamiento sin repeticion para medir varianza. En las pruebas de comandos y peticiones individuales independientes, Decision-WAF supera claramente a Tracer.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,8 GB en Q8_0 (tamano del repo GGUF), alrededor de 0,5-1 GB en cuantizaciones menores como Q4_K_M; los pesos safetensors en fp16 ocupan unos 1,7 GB.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM; tambien funciona en CPU.
- Cabe en GPU de consumo: si, en cualquier GPU moderna (RTX 3060, RTX 4060, RTX 4090, incluso integradas con suficiente memoria compartida) y en portatiles convencionales.
- Opciones de despliegue: llama.cpp / llama-server (comando de ejemplo en la model card con `-c 16384 -np 4`), Ollama, vLLM y TGI son compatibles con el formato safetensors, aunque la model card solo documenta llama-server.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AlphaAI-Cyber-Tracer-0.8B | 873 M | 16.384 (config. ejemplo) | Analisis de logs web y seguridad | Apache 2.0 | Hugging Face |
| Decision-WAF 0.8B | 0,8 B (aprox.) | no disponible | Clasificacion de peticiones individuales | no disponible | no disponible |
| Qwen3.5-0.8B (base) | 0,8 B | no disponible | Proposito general | no disponible | Hugging Face (unsloth) |

Decision-WAF supera a Tracer en peticiones individuales independientes (92,3% frente a 56,3%) y en ataques simultaneos independientes (62,3% frente a 34,9%), pero tiene tasas de falsos positivos mucho mas altas (hasta 78,8% en notas de permiso). Tracer es superior en trafico real, sitios de organizacion real y visitas dificiles. El modelo base Qwen3.5-0.8B es de proposito general y no esta especializado en seguridad.

## Limitaciones y advertencias

- No detecta comandos enviados mediante archivos plantados: 0 de 51 visitas detectadas en una prueba independiente.
- No detecta intentos de adivinacion de contrasena cuando los inicios de sesion fallidos redirigen en lugar de devolver error: 1 de 64 detectados.
- No detecto 13 de 30 visitas de Log4Shell, ataque excluido deliberadamente del entrenamiento.
- Puede pasar por alto permisos cancelados con redaccion nueva: 5 de 20 detectados.
- Requiere la direccion IP del visitante en la nota de permiso; sin ella, marco erroneamente al probador invitado en todas las pruebas y tambien a clientes normales que abrieron la pagina de pago. Incluso con direccion, marco erroneamente al probador invitado en 4 de 20 visitas.
- Solo ve el log: no accede a formularios, cabeceras ni actividad interna del servidor.
- Es una herramienta de asesoramiento: nunca debe bloquear personas automaticamente; "sin signos de ataque" no implica seguro.
- Solo admite notas en ingles y logs de acceso web; no soporta logs de sistema de Windows, macOS ni Linux.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado, aunque la herramienta auxiliar `tracer.py` verifica que la cita de prueba exista realmente en el log.
- Los resultados de benchmarks provienen de una unica ejecucion de entrenamiento sin repeticion.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alpha-ai/AlphaAI-Cyber-Tracer-0.8B
- Repo GGUF: https://huggingface.co/alpha-ai/AlphaAI-Cyber-Tracer-0.8B-GGUF
- Dataset de evaluacion: https://huggingface.co/datasets/alpha-ai/AlphaAI-Cyber-Tracer-Bench
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Script auxiliar: tracer.py (enlazado desde la model card del repo principal)
