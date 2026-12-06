# mradermacher/Phronesis-GGUF

## Resumen

Phronesis-GGUF es la distribucion en formato GGUF del modelo Phronesis, desarrollado originalmente por el usuario 34zY y cuantizado por mradermacher. Se trata de un modelo de lenguaje de 494 millones de parametros (aproximadamente 0,5B) especializado en tareas de seguridad informatica, en concreto en la generacion de scripts NSE (Nmap Scripting Engine) y tareas de reconocimiento y pentesting. El modelo esta disenado para ejecutarse en dispositivo (on-device) mediante llama.cpp, lo que lo hace adecuado para entornos con recursos limitados.

La relevancia de esta ficha radica en que cubre un nicho muy concreto: la automatizacion de tareas de reconocimiento de red y generacion de scripts de seguridad, un area donde los modelos generalistas suelen fallar por falta de conocimiento especifico del dominio. Su tamano reducido (menos de 500M de parametros) permite desplegarlo en hardware modesto, incluso en CPU, manteniendo una huella de memoria inferior a 1 GB en cuantizaciones de 4 bits.

El modelo esta publicado bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en herramientas de seguridad. Esta ficha se centra en la version GGUF cuantizada, que es la distribucion practica para inferencia local, y advierte que la informacion disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla la variante exacta) |
| Parametros totales | 494.032.768 (aproximadamente 0,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base 34zY/Phronesis mas alla de que se trata de un transformer con 494 millones de parametros. El modelo esta etiquetado con `library_name: transformers` y dispone de pesos en safetensors en su repositorio original, lo que confirma que se trata de un modelo de la familia transformer estandar. No se especifica si emplea atencion lineal, decodificacion especulativa u otras innovaciones tecnicas.

Respecto al entrenamiento, no se han publicado datos sobre el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Las etiquetas del modelo (nmap, nse, security, recon, pentesting) sugieren un ajuste fino sobre un corpus especializado en seguridad informatica y scripts NSE, pero no hay confirmacion oficial en la informacion proporcionada.

## Capacidades

- Generacion de texto especializada en dominios de seguridad informatica y reconocimiento de red.
- Generacion y asistencia en la creacion de scripts NSE (Nmap Scripting Engine).
- Soporte para tareas de pentesting y reconocimiento (recon).
- Capacidad conversacional (etiqueta `conversational`).
- Ejecucion on-device mediante llama.cpp, sin necesidad de GPU dedicada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Generacion de scripts NSE para Nmap: el modelo puede asistir en la redaccion de scripts Lua para el motor NSE, un nicho donde los modelos generalistas carecen de ejemplos de entrenamiento especificos. Su tamano reducido permite integrarlo en un flujo de trabajo local sin depender de APIs externas.
- Automatizacion de reconocimiento de red: dado su ajuste en tareas de recon, puede emplearse para generar comandos y plantillas de escaneo adaptadas a distintos escenarios, reduciendo el tiempo de preparacion en auditorias.
- Asistente en entornos air-gapped: al ejecutarse con llama.cpp y ocupar menos de 1 GB en cuantizacion Q4, es viable en maquinas aisladas o con recursos limitados donde no se permite el acceso a servicios en la nube.
- Formacion y laboratorios de seguridad: util como herramienta didactica para que estudiantes practiquen la generacion de scripts y comandos de reconocimiento en un entorno controlado y local.
- Integracion en pipelines de CI/CD de seguridad: puede incorporarse como paso de generacion de plantillas de escaneo o validacion de scripts NSE antes de su despliegue en produccion.
- Prototipado rapido de herramientas de pentesting: su licencia Apache 2.0 y su bajo coste de inferencia permiten embeberlo en utilidades CLI o extensiones de editores para asistir durante pruebas de penetracion.
- Despliegue en dispositivos de borde: al caber en CPU y en GPUs de gama baja, puede ejecutarse en equipos de campo o dispositivos con poca memoria durante operaciones de reconocimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en cuantizaciones de 4 bits (Q4_K_M ocupa 0,5 GB); aproximadamente 0,6 GB en Q8_0 y 1,1 GB en f16.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente; tambien funciona en CPU sin GPU dedicada. No requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1050, RTX 2060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. El modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponible en la informacion proporcionada, aunque por su tamano se espera una latencia muy baja en CPU y practicamente instantanea en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Phronesis-GGUF | 0,5B | no disponible | Apache 2.0 | Seguridad / NSE | GGUF + safetensors |
| Modelos generalistas pequenos (p. ej. Qwen2.5-0.5B) | 0,5B | 32K (tipico) | Apache 2.0 | Proposito general | Multiples formatos |
| Modelos de seguridad especializados | Variable | Variable | Variable | Seguridad | No disponible |

La comparativa con alternativas especializadas en seguridad no esta disponible en la informacion proporcionada. Frente a modelos generalistas del mismo tamano, Phronesis ofrece un ajuste de dominio en NSE y pentesting, a costa de un conocimiento general presumiblemente menor y soporte unicamente en ingles.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo especializado en seguridad y entrenado presumiblemente con datos tecnicos, puede presentar sesgos hacia terminologia y practicas de un nicho concreto.
- Riesgo de alucinacion: elevado en un modelo de 0,5B, especialmente en la generacion de scripts NSE que pueden contener errores sintacticos o logicos; se recomienda validacion manual antes de ejecutar cualquier script generado.
- Limitaciones de contexto o idioma: solo soporta ingles y la longitud de contexto no esta documentada, lo que limita conversaciones largas o documentos extensos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base podria tener condiciones adicionales no reflejadas; conviene revisar el repositorio original 34zY/Phronesis.
- Caveats para produccion: la ausencia de benchmarks y de documentacion sobre entrenamiento impide garantizar calidad en produccion; el uso en tareas de seguridad debe acompanarse de revision humana y cumplimiento legal (autorizacion expresa para pruebas de penetracion).
- No se dispone de informacion sobre tool calling ni soporte de agentes, lo que limita su integracion en pipelines automatizados complejos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Phronesis-GGUF
- Modelo base: https://huggingface.co/34zY/Phronesis
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Phronesis-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
