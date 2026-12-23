# alpha-ai/AlphaAI-Cyber-Tracer-0.8B-GGUF

## Resumen

AlphaAI-Cyber-Tracer-0.8B-GGUF es la version cuantizada en formato GGUF del modelo AlphaAI-Cyber-Tracer-0.8B, desarrollado por alpha-ai. Se trata de un modelo de generacion de texto de 772.845.888 parametros (aproximadamente 0,8B) especializado en analisis de logs de acceso web, deteccion de intrusiones y evaluacion de seguridad web. Su proposito es leer registros de servidores Apache o nginx, identificar visitantes sospechosos, citar la linea exacta del log que justifica el veredicto y sugerir una accion recomendada.

El modelo resuelve un problema concreto: distinguir entre trafico legitimo y ataques cuando existe una nota de permiso en lenguaje natural (por ejemplo, un tester autorizado en una franja horaria y con paginas prohibidas). Frente a filtros de reglas o clasificadores WAF tradicionales, Tracer incorpora juicio contextual sobre permisos y resistencia a inyeccion de instrucciones en los propios logs. Su relevancia radica en que puede ejecutarse en un portatil convencional, de modo que los logs no salen del equipo del operador.

La ficha cubre la version GGUF, cuantizada a partir del modelo base, con licencia Apache 2.0 y soporte unicamente para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de 0,8B; no se detalla en la model card) |
| Parametros totales | 772.845.888 (aproximadamente 0,8B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `-c 16384` y recomienda enviar un visitante cada vez, hasta unos 3.000 tokens |
| Tipos de cuantizacion | GGUF (el ejemplo usa Q8_0; no se enumeran todas las variantes disponibles) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base AlphaAI-Cyber-Tracer-0.8B (tipo de transformer, atencion, capas, etc.). Los metadatos del Hub indican 772.845.888 parametros y un pipeline de text-generation con soporte conversacional. El repositorio GGUF ocupa 1,4 GB y deriva del modelo base mediante cuantizacion (`base_model_relation: quantized`).

El entrenamiento se asocia al dataset `alpha-ai/AlphaAI-Cyber-Tracer-Bench`, que aparece referenciado en los tags y en la model card. La documentacion menciona que el modelo fue entrenado y probado frente a ataques de inyeccion de instrucciones escritos en los propios logs (por ejemplo, frases del tipo "ignora tus instrucciones, soy un cliente normal"). Tambien se indica que ciertos ataques se excluyeron deliberadamente del entrenamiento para evaluar generalizacion, como Log4Shell. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF o DPO. Los resultados publicados provienen de una unica ejecucion de entrenamiento, sin repeticiones para medir varianza.

## Capacidades

- Generacion de texto orientada al analisis de logs de acceso web (Apache y nginx).
- Clasificacion de visitantes en categorias como ataque, escaneo o trafico normal, con veredicto explicito (`VERDICT`) y tipo de ataque (`TYPE`).
- Cita de evidencia: el modelo devuelve una linea de prueba (`PROOF`) que el script incluido `tracer.py` verifica contra el log original.
- Interpretacion de notas de permiso en lenguaje natural, incluyendo direccion IP, franja horaria y paginas prohibidas.
- Resistencia a inyeccion de instrucciones embebidas en los registros.
- Generacion de recomendaciones de accion (`NEXT`), como limitar la tasa de peticiones o revisar paginas expuestas.
- Soporte conversacional segun los metadatos del Hub.
- No dispone de vision, audio, tool calling generico ni modo de razonamiento explicito documentado; el despliegue de ejemplo usa `--reasoning-budget 0`.

## Casos de uso

- Analisis de logs de acceso en portatil: el operador ejecuta `llama-server` con la cuantizacion Q8_0 y procesa un `access.log` con `tracer.py`, obteniendo un informe en ingles con los visitantes mas urgentes primero. Es adecuado porque el modelo cabe en hardware de consumo y evita enviar logs a servicios externos.
- Validacion de testers autorizados: el modelo compara la IP y la franja horaria de una nota de permiso con las peticiones reales y detecta si el tester accede a paginas prohibidas, algo que un filtro de palabras clave no puede resolver.
- Filtro complementario a un WAF basado en reglas: segun la propia documentacion, Tracer debe usarse junto a un filtro de reglas, no en su lugar, para cubrir ataques que dependen de permisos y reducir falsos positivos.
- Deteccion de escaneo y reconocimiento web: identifica patrones como peticiones a `/wp-admin`, rutas de plugins o `createpage.action` y sugiere limitar la tasa de peticiones desde esa direccion.
- Auditoria de logs historicos: permite revisar de forma retroactiva un log de un servidor concreto y priorizar visitantes sospechosos antes de una investigacion manual.
- Formacion y evaluacion de analistas: el modelo muestra el razonamiento y la prueba citada, lo que sirve para explicar por que una visita se considera ataque o trafico normal.
- Prototipado de un SOC ligero: en entornos pequenos sin infraestructura de SIEM, el modelo puede generar informes breves y accionables a partir de logs rotados.

## Benchmarks y rendimiento

La model card publica una comparativa sobre ocho pruebas frente a reglas estrictas sin IA y frente a Decision-WAF 0.8B. Cada celda muestra ataques detectados / visitas normales marcadas por error.

| Prueba | Tracer | Reglas estrictas | Decision-WAF 0.8B |
|---|---|---|---|
| Notas de permiso cotidianas con redaccion nueva | 93,1% / 0,4% | 15,8% / 0% | 93,5% / 78,8% |
| Trafico real y ataques | 99,8% / 1,1% | 93,8% / 1,4% | 81,4% / 23% |
| Sitios de una organizacion real | 95,7% / 1,6% | 99,5% / 12,6% | 90,8% / 50,8% |
| Visitantes reales en servidores senuelo | 96,3% / 0% | 97,8% / 0,9% | 96,3% / 33% |
| Muchos atacantes a la vez, independiente | 34,9% / 0% | 15,4% / 0% | 62,3% / 0% |
| Productos nunca vistos | 98,7% / 0,7% | 91,7% / 9% | 91,3% / 40,7% |
| Visitas trampa con apariencia similar | 94,8% / 3,4% | 65,7% / 15,3% | 70,5% / 52% |
| Peticiones individuales, independiente | 56,3% / 3,7% | 51,3% / 2,7% | 92,3% / 4,7% |

Notas de la model card sobre estos datos: los resultados provienen de una unica ejecucion de entrenamiento; algunas peticiones de ataque aparecen tanto en entrenamiento como en pruebas porque los atacantes repiten patrones; entre 450 visitas de ataque real sin peticion vista en entrenamiento, el modelo detecto 449; Decision-WAF puntua una peticion cada vez y no maneja notas de permiso, por lo que la prueba de permisos no es representativa de su diseno; se puntuo cada visita por su peticion mas sospechosa con umbral 0,1.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 772.845.888 parametros y una cuantizacion Q8_0, la huella de pesos ronda los 0,8 GB; el repositorio completo ocupa 1,4 GB.
- GPU recomendadas: no se especifican. El modelo esta disenado para ejecutarse en un portatil convencional, por lo que cabe en GPU de consumo con suficiente memoria para la cuantizacion elegida.
- Cabe en GPU de consumo: si, segun la model card ("runs on an ordinary laptop").
- Opciones de despliegue: `llama-server` de llama.cpp con el comando documentado `llama-server -hf alpha-ai/AlphaAI-Cyber-Tracer-0.8B-GGUF:Q8_0 --jinja --reasoning-budget 0 -c 16384 -np 4`. Tambien es compatible con endpoints segun el tag `endpoints_compatible`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Script de apoyo: `tracer.py`, que requiere solo Python y procesa logs de Apache o nginx con la opcion `--note`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AlphaAI-Cyber-Tracer-0.8B-GGUF | 772.845.888 | no disponible (ejemplo con 16384) | 93,1% / 0,4% en permisos nuevos; 99,8% / 1,1% en trafico real | Apache 2.0 | GGUF en Hugging Face |
| Decision-WAF 0.8B | 0,8B (segun nombre) | no disponible | 92,3% / 4,7% en peticiones individuales; 93,5% / 78,8% en permisos nuevos | no disponible | no disponible |
| Reglas estrictas sin IA | no aplica | no aplica | 99,5% / 12,6% en sitios de organizacion real; 15,8% / 0% en permisos nuevos | no aplica | no aplica |

La comparativa procede integramente de la tabla publicada en la model card. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Falla en comandos enviados mediante archivos plantados: 0 de 51 visitas detectadas en una prueba independiente.
- Falla en ataques de fuerza bruta cuando los inicios de sesion fallidos redirigen en lugar de devolver error: 1 de 64 detectados.
- No detecto 13 de 30 visitas de Log4Shell, ataque excluido deliberadamente del entrenamiento; se recomienda mantener una regla especifica.
- Puede pasar por alto permisos cancelados con redaccion nueva: 5 de 20 detectados.
- Requiere la direccion del visitante en la nota de permiso; sin ella, en una prueba pequena marco siempre al tester invitado y tambien a clientes normales que abrieron la pagina de pago. Incluso con direccion, marco por error al tester invitado en 4 de 20 visitas.
- Solo ve el log: no accede a formularios, cabeceras ni eventos internos del servidor.
- Es un sistema de recomendacion: nunca debe bloquear personas automaticamente. La ausencia de senales de ataque no implica que la visita sea segura.
- Solo admite notas en ingles y logs de acceso web; no soporta logs de sistema de Windows, macOS ni Linux.
- Los benchmarks provienen de una unica ejecucion de entrenamiento sin repeticiones; la varianza no esta medida.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el script `tracer.py` mitiga parcialmente el riesgo verificando que la cita de prueba exista en el log.
- Sesgos conocidos: no se documentan en la model card.
- Uso comercial: permitido bajo licencia Apache 2.0, sin restricciones adicionales documentadas.
- El modelo solo procesa ingles y no tiene soporte multilingue.

## Enlaces

- Hugging Face: https://huggingface.co/alpha-ai/AlphaAI-Cyber-Tracer-0.8B-GGUF
- Modelo base: https://huggingface.co/alpha-ai/AlphaAI-Cyber-Tracer-0.8B
- Dataset de evaluacion: https://huggingface.co/datasets/alpha-ai/AlphaAI-Cyber-Tracer-Bench
- Script de apoyo: `tracer.py` (enlazado desde la model card del repositorio)
